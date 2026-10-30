"""Verificação de higiene do workspace antes de commit.

Checa, nos arquivos que o Git versionaria (rastreados + novos não ignorados):
- texto em UTF-8 válido e sem BOM;
- ausência de padrões de segredo (tokens, chaves, URL autenticada de conector);
- CLAUDE.md com menos de 200 linhas.

Uso: py -3 scripts/verificar_higiene.py
Sai com código 1 se encontrar problema.
"""

import re
import shutil
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
EXTENSOES_TEXTO = {".md", ".py", ".json", ".csv", ".txt", ".yml", ".yaml", ".html", ".gitignore", ".gitattributes"}
LIMITE_CLAUDE_MD = 200

PADROES_SEGREDO = {
    "URL autenticada do conector CarrosseiA": re.compile(r"carrosseia\.com\.br/api/mcp/\S+", re.I),
    "token de conector (csa_)": re.compile(r"\bcsa_[A-Za-z0-9_\-]{10,}"),
    "chave da Anthropic": re.compile(r"sk-ant-[A-Za-z0-9_\-]{10,}"),
    "chave genérica sk-": re.compile(r"\bsk-[A-Za-z0-9]{20,}"),
    "JWT (ex.: chave Supabase)": re.compile(r"eyJ[A-Za-z0-9_\-]{10,}\.eyJ[A-Za-z0-9_\-]{10,}"),
    "chave privada": re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    "chave de API do Google": re.compile(r"AIza[0-9A-Za-z_\-]{30,}"),
    "senha em atribuição": re.compile(r"(senha|password|passwd)\s*[:=]\s*['\"][^'\"]{4,}['\"]", re.I),
}


def arquivos_versionaveis():
    git = shutil.which("git")
    if git is None:
        sys.exit("ERRO: git não encontrado no PATH. Abra um terminal novo ou instale o Git.")
    saida = subprocess.run(
        [git, "ls-files", "--cached", "--others", "--exclude-standard", "-z"],
        cwd=RAIZ, capture_output=True, check=True,
    ).stdout.decode("utf-8")
    return [RAIZ / p for p in saida.split("\0") if p]


def verificar(caminho):
    problemas = []
    if caminho.suffix.lower() not in EXTENSOES_TEXTO and caminho.name not in EXTENSOES_TEXTO:
        return problemas
    dados = caminho.read_bytes()
    if dados.startswith(b"\xef\xbb\xbf"):
        problemas.append("tem BOM")
    try:
        texto = dados.decode("utf-8")
    except UnicodeDecodeError as erro:
        return problemas + [f"não é UTF-8 válido ({erro})"]
    # Este script descreve os padrões; não deve ser acusado por eles.
    if caminho.resolve() != Path(__file__).resolve():
        for nome, padrao in PADROES_SEGREDO.items():
            if padrao.search(texto):
                problemas.append(f"possível segredo: {nome}")
    if caminho.name == "CLAUDE.md" and caminho.parent == RAIZ:
        linhas = texto.count("\n") + 1
        if linhas >= LIMITE_CLAUDE_MD:
            problemas.append(f"CLAUDE.md com {linhas} linhas (limite {LIMITE_CLAUDE_MD})")
    return problemas


def main():
    arquivos = arquivos_versionaveis()
    falhas = 0
    for caminho in arquivos:
        for problema in verificar(caminho):
            falhas += 1
            print(f"FALHA  {caminho.relative_to(RAIZ)}: {problema}")
    print(f"{len(arquivos)} arquivos verificados, {falhas} problema(s).")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
