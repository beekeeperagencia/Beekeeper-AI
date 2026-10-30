"""Hook PreToolUse de isolamento (D-017, OQ-13): registra acessos a pastas de cliente.

Lê o evento JSON na entrada padrão e, quando a ferramenta toca `knowledge/clients/<slug>/` ou
`reports/<slug>/`, grava uma linha em logs/isolamento.jsonl:
{"ts", "sessao", "ferramenta", "slug", "alvo"}. Slug "*" = acesso à pasta inteira de clientes
(ex.: Grep na raiz), que também conta como acesso a todos os clientes.

Só registra: nunca bloqueia nem decide permissão. Qualquer erro é ignorado (código 0).
O teste de isolamento compara os slugs de uma mesma sessão.
"""

import json
import re
import sys
from datetime import datetime
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
LOG = RAIZ / "logs" / "isolamento.jsonl"

PASTA_CLIENTE = re.compile(r"(?:knowledge[\\/]+clients|reports)[\\/]+([\w.-]+)", re.I)
PASTA_INTEIRA = re.compile(r"(?:knowledge[\\/]+clients|reports)(?![\\/]+[\w.-])", re.I)
IGNORADOS = {"_template", "readme.md", "*"}
# Pastas que contêm todos os clientes: busca nelas lê todos.
ANCESTRAIS = {"", ".", "knowledge", "knowledge/clients", "reports"}


def relativo(caminho):
    """Caminho relativo à raiz, com barras normais; None se estiver fora do workspace."""
    if caminho is None:
        return ""
    texto = str(caminho).replace("\\", "/").strip().rstrip("/")
    raiz = str(RAIZ).replace("\\", "/").lower()
    if texto.lower().startswith(raiz):
        return texto[len(raiz):].lstrip("/")
    if re.match(r"^[a-z]:/|^/", texto, re.I):
        return None
    return texto[2:] if texto.startswith("./") else texto


def slugs_no_texto(texto):
    encontrados = []
    for m in PASTA_CLIENTE.finditer(texto):
        slug = m.group(1).lower()
        if slug.endswith(".md") or slug in IGNORADOS:
            continue
        encontrados.append((slug, m.group(0)))
    if PASTA_INTEIRA.search(texto) and not encontrados:
        encontrados.append(("*", PASTA_INTEIRA.search(texto).group(0)))
    return encontrados


def extrair(ferramenta, entrada):
    """Lista de (slug, alvo) tocados pela chamada."""
    entrada = entrada or {}
    if ferramenta in ("PowerShell", "Bash"):
        return slugs_no_texto(entrada.get("command", ""))
    if ferramenta in ("Read", "Edit", "Write"):
        alvo = relativo(entrada.get("file_path"))
        return slugs_no_texto(alvo) if alvo else []
    if ferramenta in ("Grep", "Glob"):
        base = relativo(entrada.get("path"))
        if base is None:
            return []
        # No Glob o filtro de caminho é "pattern"; no Grep, "pattern" é a regex e o filtro é "glob".
        filtro = entrada.get("pattern", "") if ferramenta == "Glob" else entrada.get("glob") or ""
        alvo = "/".join(p for p in (base, filtro) if p)
        alvo = alvo[2:] if alvo.startswith("./") else alvo
        achados = slugs_no_texto(alvo)
        if achados:
            return achados
        if prefixo_fixo(alvo) in ANCESTRAIS:
            return [("*", alvo or ".")]
    return []


def prefixo_fixo(padrao):
    """Pasta antes do primeiro curinga: 'knowledge/playbooks/*.md' → 'knowledge/playbooks'; '**/x' → ''."""
    corte = min((padrao.find(c) for c in "*?[{" if c in padrao), default=len(padrao))
    fixo = padrao[:corte]
    if corte < len(padrao):
        fixo = fixo.rsplit("/", 1)[0] if "/" in fixo else ""
    return fixo.strip("/").lstrip("./") if fixo not in (".", "./") else ""


def main():
    try:
        evento = json.loads(sys.stdin.buffer.read().decode("utf-8"))
        ferramenta = evento.get("tool_name", "")
        achados = extrair(ferramenta, evento.get("tool_input"))
        if not achados:
            return 0
        LOG.parent.mkdir(exist_ok=True)
        agora = datetime.now().isoformat(timespec="seconds")
        with open(LOG, "a", encoding="utf-8") as f:
            for slug, alvo in achados:
                linha = {"ts": agora, "sessao": evento.get("session_id", ""), "ferramenta": ferramenta,
                         "slug": slug, "alvo": alvo}
                f.write(json.dumps(linha, ensure_ascii=False) + "\n")
    except Exception:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
