"""Hook PreToolUse P-01 (docs/SECURITY.md): guarda de comandos de shell.

Lê o evento JSON na entrada padrão (ferramentas PowerShell e Bash) e decide:
- deny (código de saída 2 + motivo): exclusão, git push, Beekeeper-Privado, ofuscação;
- ask: Python com -c, Python fora de scripts/ e tests/, ou scripts/tests com mudança sem commit;
- allow: lista estreita da D-015, só para comando simples. Contorna o analisador quebrado (R-02);
- sem decisão: o fluxo normal de permissões do Claude Code decide.

Falha fechada: erro interno bloqueia o comando.
Registro: logs/guarda_shell.log com data, ferramenta, decisão e regra (nunca o comando).
Limite: lê texto. Reduz o risco acidental; não é barreira contra intenção.
"""

import json
import os
import re
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
# GUARDA_SHELL_LOG só é usado pelos testes, para não sujar o log real.
LOG = Path(os.environ.get("GUARDA_SHELL_LOG") or RAIZ / "logs" / "guarda_shell.log")

# Strings literais: here-string de aspas simples, aspas simples, aspas duplas sem $ nem crase.
LITERAIS = re.compile(r"@'\r?\n.*?\r?\n'@|'(?:[^']|'')*'|\"[^\"$`]*\"", re.S)

EXCLUSAO = re.compile(
    r"(?<![\w-])(remove-item|ri|rm|del|erase|rmdir|rd|clear-content)(?![\w-])"
    r"|(?<![\w-])git\s+clean(?![\w-])"
    r"|\[(system\.)?io\.(file|directory)\]::delete"
    r"|shutil\.rmtree|os\.(remove|unlink|rmdir|removedirs)\b|\.unlink\(|\.delete\("
    # Google Drive dos clientes (estúdio na nuvem): rclone só copia; apagar/mover/espelhar passa pelo Jonas.
    r"|(?<![\w-])rclone\s+(?:\S+\s+)*?(delete|deletefile|purge|rmdir|rmdirs|sync|move|moveto|cleanup|dedupe|bisync)(?![\w-])"
)
PUSH = re.compile(r"(?<![\w-])git(?![\w-]).*?(?<![\w-])push(?![\w-])", re.S)
BASE_USUARIO = re.compile(r"\$env:userprofile|\$env:homepath|\$home\b|\$\{home\}|%userprofile%|~[\\/]")
DOCUMENTS = re.compile(r"(?<![\w-])documents(?![\w-])")
MONTAGEM = re.compile(
    r"\+|join-path|-join\b|::combine|\s-f\s|-replace|\.replace\(|os\.path\.join|path\.home|expanduser"
)
OUTRA_VARIAVEL = re.compile(r"\$[\w{(]")
OFUSCACAO = re.compile(
    r"frombase64string|invoke-expression|(?<![\w-])iex(?![\w-])|scriptblock\]::create"
    r"|invoke-command|base64\s+(-d|--decode)"
)
SHELL_PS = re.compile(r"(?<![\w-])(pwsh|powershell)(\.exe)?(?![\w-])")
PYTHON = re.compile(r"(?<![\w-])(py|python3?)(\.exe)?(?![\w-])")
# -c logo depois de py, py -3, python ou python3 (não pega grep -c, wc -c, git -c nem "arquivo.py -c").
PYTHON_C = re.compile(r"(?<![\w.-])(py|python3?)(\.exe)?(\s+-3(\.\d+)?)?\s+-c")

# Comando simples: depois de remover literais, só estes caracteres (sem ; | & < > $ ( ) { } @ crase nem quebra de linha).
SIMPLES = re.compile(r"[\w \-./\\:=,%~^'\"]*")
GIT_LIBERADOS = {"status", "log", "diff", "add", "commit"}
GIT_OPCOES_PROIBIDAS = ("--output", "--ext-diff", "--exec")


class Decisao:
    def __init__(self, decisao, regra, motivo):
        self.decisao = decisao
        self.regra = regra
        self.motivo = motivo

    def __repr__(self):
        return f"Decisao({self.decisao!r}, {self.regra!r})"


def normalizar(comando):
    """Minúsculas, sem crase (escape do PowerShell) e sem circunflexo (escape do cmd)."""
    return comando.lower().replace("`", "").replace("^", "")


def sem_literais(comando):
    return LITERAIS.sub("''", comando)


def compactar(texto):
    """Remove o que serve para montar texto em pedaços: espaços, +, aspas, vírgulas, parênteses, barras invertidas."""
    return re.sub(r"[\s+'\"`^\\,()]", "", texto.lower())


def eh_git_commit(comando):
    return re.match(r"\s*git\s+commit(?![\w-])", comando, re.I) is not None


def pendencias_codigo():
    """True se scripts/ ou tests/ têm arquivo novo ou alterado sem commit (ou se não der para checar)."""
    git = shutil.which("git")
    if git is None:
        return True
    try:
        r = subprocess.run(
            [git, "status", "--porcelain", "--untracked-files=all", "--", "scripts", "tests"],
            cwd=RAIZ, capture_output=True, timeout=10,
        )
    except (OSError, subprocess.TimeoutExpired):
        return True
    return r.returncode != 0 or bool(r.stdout.strip())


PUSH_OPCOES_PROIBIDAS = ("-f", "--force", "--force-with-lease", "-d", "--delete", "--mirror",
                         "--all", "--tags", "--prune", "-o", "--push-option", "--no-verify")


def eh_sessao_nuvem():
    """Sessão do Claude Code na nuvem (iPad/claude.ai/code), não o notebook."""
    return os.environ.get("CLAUDE_CODE_REMOTE", "").lower() == "true"


def push_da_nuvem_liberado(comando):
    """D-025: na nuvem, só `git push [-u] origin claude/<ramo>` simples. Nunca main, força ou exclusão.

    O notebook continua sem push pelo Claude: quem envia lá é o mensageiro (scripts/sincronizar).
    """
    if not eh_sessao_nuvem():
        return False
    resto = sem_literais(comando).strip()
    if not SIMPLES.fullmatch(resto):
        return False
    tokens = resto.split()
    if tokens[:2] != ["git", "push"]:
        return False
    args = [t for t in tokens[2:] if t not in ("-u", "--set-upstream")]
    if any(a.lower().startswith(PUSH_OPCOES_PROIBIDAS) for a in args):
        return False
    if len(args) != 2 or args[0] != "origin":
        return False
    ramo = args[1]
    return ramo.startswith("claude/") and ":" not in ramo and ".." not in ramo and not ramo.startswith("+")


def regra_deny(comando):
    """Regras 1 a 4 do P-01. Mensagem de commit literal não conta como código."""
    codigo = sem_literais(comando) if eh_git_commit(comando) else comando
    t = normalizar(codigo)
    if EXCLUSAO.search(t):
        return Decisao("deny", "exclusao", "exclusão de arquivo passa pelo Jonas (D-003)")
    if PUSH.search(t) and not push_da_nuvem_liberado(comando):
        return Decisao("deny", "push", "git push é proibido aqui; na nuvem só `git push origin claude/<ramo>` (D-025)")
    if "privado" in compactar(codigo):
        return Decisao("deny", "privado", "referência ao Beekeeper-Privado (D-006)")
    base_var = BASE_USUARIO.search(t)
    if (base_var or DOCUMENTS.search(t)) and MONTAGEM.search(t):
        return Decisao("deny", "caminho-montado", "caminho montado a partir da pasta do usuário (R-01)")
    if base_var and OUTRA_VARIAVEL.search(BASE_USUARIO.sub("", t)):
        return Decisao("deny", "caminho-montado", "caminho montado a partir da pasta do usuário (R-01)")
    if OFUSCACAO.search(t):
        return Decisao("deny", "ofuscacao", "execução de código ofuscado ou dinâmico (P-01)")
    if SHELL_PS.search(t):
        for token in re.findall(r"(?<!\S)-(e\w*)", t):
            if token == "ec" or "encodedcommand".startswith(token):
                return Decisao("deny", "ofuscacao", "PowerShell com comando codificado (P-01)")
    return None


def caminho_python_liberado(arquivo):
    arquivo = arquivo.strip("'\"").replace("\\", "/")
    raiz = str(RAIZ).replace("\\", "/").lower() + "/"
    if arquivo.lower().startswith(raiz):
        arquivo = arquivo[len(raiz):]
    if arquivo.startswith("./"):
        arquivo = arquivo[2:]
    return arquivo.startswith(("scripts/", "tests/")) and ".." not in arquivo


def regra_python(tokens, pendencias):
    """Regra 5 do P-01 e D-015. Retorna Decisao ask, 'liberado' ou None (não é Python)."""
    if not tokens or not PYTHON.fullmatch(tokens[0].lower()):
        return None
    args = tokens[1:]
    if args[:1] == ["-3"]:
        args = args[1:]
    if not args or args[0].startswith("-c"):
        return Decisao("ask", "python-c", "Python com -c ou interativo pede aprovação (D-015)")
    if args[:2] == ["-m", "unittest"]:
        alvo_ok = True
    elif args[0].lower().endswith(".py"):
        alvo_ok = caminho_python_liberado(args[0])
    else:
        alvo_ok = False
    if not alvo_ok:
        return Decisao("ask", "python-fora", "Python fora de scripts/ e tests/ pede aprovação (D-015)")
    if pendencias():
        return Decisao("ask", "python-sem-commit",
                       "scripts/ ou tests/ têm código novo ou alterado sem commit: revisar o diff antes")
    return "liberado"


def regra_allow(comando, pendencias):
    """Lista estreita da D-015, só para comando simples."""
    resto = sem_literais(comando).strip()
    if not SIMPLES.fullmatch(resto):
        return None
    tokens = resto.split()
    python = regra_python(tokens, pendencias)
    if isinstance(python, Decisao):
        return python
    if python == "liberado":
        return Decisao("allow", "lista-d015", "comando liberado na D-015")
    if len(tokens) >= 2 and tokens[0].lower() == "git" and tokens[1].lower() in GIT_LIBERADOS:
        if any(t.lower().startswith(GIT_OPCOES_PROIBIDAS) for t in tokens[2:]):
            return None
        return Decisao("allow", "lista-d015", "comando liberado na D-015")
    return None


def avaliar(comando, pendencias=pendencias_codigo):
    """Decisão para um comando de shell, ou None quando o hook não opina."""
    if not comando or not comando.strip():
        return None
    decisao = regra_deny(comando)
    if decisao:
        return decisao
    decisao = regra_allow(comando, pendencias)
    if decisao:
        return decisao
    # Python dentro de comando composto: ainda vale a regra 5.
    if PYTHON_C.search(normalizar(comando)):
        return Decisao("ask", "python-c", "Python com -c pede aprovação (D-015)")
    return None


def registrar(ferramenta, decisao):
    try:
        LOG.parent.mkdir(exist_ok=True)
        with open(LOG, "a", encoding="utf-8") as f:
            f.write(f"{datetime.now().isoformat(timespec='seconds')}\t{ferramenta}\t{decisao.decisao}\t{decisao.regra}\n")
    except OSError:
        pass


def escrever(fluxo, texto):
    """Sempre UTF-8, independente da página de código do console."""
    fluxo.buffer.write(texto.encode("utf-8"))
    fluxo.flush()


def main():
    try:
        evento = json.loads(sys.stdin.buffer.read().decode("utf-8"))
        ferramenta = evento.get("tool_name", "")
        comando = (evento.get("tool_input") or {}).get("command", "")
        decisao = avaliar(comando)
    except Exception as erro:  # falha fechada
        escrever(sys.stderr, f"guarda_shell: erro interno ({type(erro).__name__}); comando bloqueado por segurança.\n")
        return 2
    if decisao is None:
        return 0
    if decisao.decisao != "allow":
        registrar(ferramenta, decisao)
    if decisao.decisao == "deny":
        escrever(sys.stderr, f"Bloqueado pelo hook guarda_shell ({decisao.regra}): {decisao.motivo}.\n")
        return 2
    saida = {
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": decisao.decisao,
            "permissionDecisionReason": f"guarda_shell ({decisao.regra}): {decisao.motivo}",
        }
    }
    escrever(sys.stdout, json.dumps(saida))
    return 0


if __name__ == "__main__":
    sys.exit(main())
