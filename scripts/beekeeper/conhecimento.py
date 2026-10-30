"""Gestor de Conhecimento: triagem do inbox, checagem de cadastro, novo cliente e análise de isolamento.

Isolamento: sem cliente definido, a triagem só lê NOMES de arquivo. Conteúdo só é aberto com --cliente,
e só os arquivos daquele slug.
"""

import json
import re
from collections import defaultdict
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

from . import RAIZ, meta
from .numeros import ler_texto

PADRAO_NOME = re.compile(r"^(?P<slug>[a-z0-9]+(?:-[a-z0-9]+)*)_(?P<tipo>[a-z0-9-]+)_(?P<data>\d{4}-\d{2}-\d{2})\.(?P<ext>\w+)$")
PADRAO_SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
TIPOS = {"export-meta", "export-google", "export-ga4", "export-gsc", "briefing", "criativo", "print", "roteiro",
         "relatorio", "transcricao", "audio", "video", "planilha", "orcamentos", "vendas", "outro"}
SENSIVEIS = re.compile(r"contrato|senha|token|credencial|financeiro|boleto|nota-fiscal|nf-e|extrato|cpf|rg", re.I)
TEXTO = {".csv", ".txt", ".md", ".json", ".tsv", ".html"}

PII = {
    "CPF": re.compile(r"\b\d{3}\.\d{3}\.\d{3}-\d{2}\b"),
    "telefone": re.compile(r"(?:\+55\s?)?\(?\b\d{2}\)?\s?9\d{4}[-\s]?\d{4}\b"),
    "e-mail": re.compile(r"\b[\w.+-]+@[\w-]+\.[\w.]+\b"),
}
COLUNAS_PESSOAIS = re.compile(r"^(nome|name|full[ _]?name|nome completo|telefone|phone|celular|whatsapp|e-?mail|cpf)$",
                              re.I)


@dataclass
class ItemInbox:
    arquivo: str
    slug: str | None = None
    tipo: str | None = None
    data: str | None = None
    problemas: list = field(default_factory=list)
    alertas: list = field(default_factory=list)
    detalhes: list = field(default_factory=list)
    destino: str = ""


def slugs_ativos(raiz=RAIZ):
    pasta = raiz / "knowledge" / "clients"
    return sorted(p.name for p in pasta.iterdir() if p.is_dir() and not p.name.startswith("_"))


def classificar_nome(nome, ativos):
    item = ItemInbox(arquivo=nome)
    m = PADRAO_NOME.match(nome)
    if SENSIVEIS.search(nome):
        item.alertas.append("nome sugere documento sensível (contrato, financeiro, credencial, documento pessoal): "
                            "não fica no workspace. Jonas move para fora (Beekeeper-Privado) ou descarta")
    if not m:
        item.problemas.append("nome fora do padrão <slug>_<tipo>_<AAAA-MM-DD>.<ext>: renomear antes da triagem "
                              "(conteúdo não aberto)")
        return item
    item.slug, item.tipo, item.data = m["slug"], m["tipo"], m["data"]
    if item.slug not in ativos:
        item.problemas.append(f"slug '{item.slug}' não é cliente ativo: cadastrar (skill cadastro-cliente) ou corrigir")
    if item.tipo not in TIPOS:
        item.problemas.append(f"tipo '{item.tipo}' fora da lista ({', '.join(sorted(TIPOS))})")
    try:
        date.fromisoformat(item.data)
    except ValueError:
        item.problemas.append(f"data inválida '{item.data}'")
    return item


def procurar_pii(texto):
    achados = {}
    for nome, padrao in PII.items():
        n = len(padrao.findall(texto))
        if n:
            achados[nome] = n
    return achados


def analisar_conteudo(caminho, item):
    """Abre o arquivo (só chamado com --cliente igual ao slug do arquivo)."""
    if caminho.suffix.lower() not in TEXTO:
        item.detalhes.append(f"binário ({caminho.suffix}): conteúdo não analisado por script")
        return
    texto, _ = ler_texto(caminho)
    pii = procurar_pii(texto)
    primeira = texto.splitlines()[0] if texto else ""
    colunas = [c.strip().strip('"') for c in re.split(r"[,;\t]", primeira)]
    pessoais = [c for c in colunas if COLUNAS_PESSOAIS.match(c)]
    if pii or pessoais:
        partes = [f"{k}: {v}" for k, v in pii.items()] + ([f"colunas pessoais: {', '.join(pessoais)}"] if pessoais else [])
        item.alertas.append("LGPD: dado pessoal encontrado (" + "; ".join(partes) + "). Não versionar; anonimizar "
                            "(Lead-001) antes de levar qualquer dado para knowledge/ ou reports/")
    if item.tipo == "export-meta" and caminho.suffix.lower() == ".csv":
        exp = meta.ler(caminho)
        inicio = min((r["inicio"] for r in exp.linhas if r.get("inicio")), default=None)
        fim = max((r["fim"] for r in exp.linhas if r.get("fim")), default=None)
        item.detalhes.append(f"export Meta: nível {exp.nivel or 'não reconhecido'}, {len(exp.linhas)} linha(s), "
                             f"período {inicio or '?'} a {fim or '?'}, {len(exp.erros)} erro(s)")
        item.detalhes.extend(str(a) for a in exp.avisos if a.nivel != "info")


def destino(item):
    if item.problemas:
        return "aguardar correção (ver problemas)"
    if item.tipo and item.tipo.startswith("export"):
        return (f"fica no inbox (bruto, não versionado); registrar em knowledge/clients/{item.slug}/fontes.md; "
                f"análise vira reports/{item.slug}/")
    if item.tipo in ("briefing", "transcricao", "roteiro"):
        return f"extrair fatos (com origem, data, status) para knowledge/clients/{item.slug}/; registrar em fontes.md"
    if item.tipo in ("orcamentos", "vendas"):
        return f"anonimizar (Lead-001) e consolidar em knowledge/clients/{item.slug}/campanhas.md ou kpis.md"
    return f"registrar em knowledge/clients/{item.slug}/fontes.md"


def triagem(pasta=None, cliente=None, raiz=RAIZ):
    pasta = Path(pasta or raiz / "inbox")
    ativos = slugs_ativos(raiz)
    itens = []
    for caminho in sorted(p for p in pasta.iterdir() if p.is_file() and p.name.lower() != "readme.md"):
        item = classificar_nome(caminho.name, ativos)
        if cliente and item.slug != cliente:
            continue  # isolamento: arquivo de outro cliente não entra nesta tarefa
        if cliente and not item.problemas:
            analisar_conteudo(caminho, item)
        item.destino = destino(item)
        itens.append(item)
    return itens


def linha_fontes(item, descricao="", periodo=""):
    """Linha proposta para fontes.md do cliente (formato templates/registro-fonte.md)."""
    return (f"| F-?? | {item.data} | {item.tipo} | {descricao or item.arquivo} | {periodo or 'a validar'} | "
            f"inbox/{item.arquivo} (não versionado) | a validar | triagem {date.today().isoformat()} |")


# ---------- cadastro ----------

CABECALHO = re.compile(r"^>.*(origem|status)", re.I)


def checar_cadastro(slug, raiz=RAIZ):
    """Problemas de um cadastro: arquivos obrigatórios, cabeçalho de status, dado pessoal, confirmados sem data."""
    pasta = raiz / "knowledge" / "clients" / slug
    if not pasta.is_dir():
        return [f"cliente '{slug}' não existe em knowledge/clients/"]
    problemas = []
    for obrigatorio in ("perfil.md", "fontes.md"):
        if not (pasta / obrigatorio).exists():
            problemas.append(f"falta {obrigatorio} (obrigatório, D-013)")
    for arquivo in sorted(pasta.glob("*.md")):
        texto = arquivo.read_text(encoding="utf-8")
        topo = texto.splitlines()[:6]
        if arquivo.name != "fontes.md" and not any(CABECALHO.search(l) for l in topo):
            problemas.append(f"{arquivo.name}: cabeçalho sem origem/status padrão (D-010)")
        for n, linha in enumerate(texto.splitlines(), 1):
            if re.search(r"\[confirmado(?!\s+\d{2}/\d{2}/\d{4})", linha, re.I):
                problemas.append(f"{arquivo.name}:{n}: 'confirmado' sem data")
        pii = procurar_pii(texto)
        if "CPF" in pii or "telefone" in pii:
            problemas.append(f"{arquivo.name}: possível dado pessoal ({', '.join(pii)}). Conferir se é lead/associado")
    return problemas


def novo_cliente(slug, nome, raiz=RAIZ):
    """Cria knowledge/clients/<slug>/ com perfil.md e fontes.md do template. Não sobrescreve nada."""
    if not PADRAO_SLUG.match(slug):
        raise ValueError("slug inválido: minúsculas, números e hífen, sem acento (ex.: alma-clinic)")
    clientes = raiz / "knowledge" / "clients"
    if (clientes / slug).exists():
        raise FileExistsError(f"knowledge/clients/{slug}/ já existe")
    arquivo_morto = (raiz / "knowledge" / "archive")
    for md in arquivo_morto.glob("*.md") if arquivo_morto.exists() else []:
        if slug.replace("-", " ") in md.read_text(encoding="utf-8").lower():
            raise FileExistsError(f"'{slug}' aparece em knowledge/archive/{md.name}: reativar em vez de duplicar")
    destino_ = clientes / slug
    destino_.mkdir()
    hoje = date.today().strftime("%Y-%m-%d")
    for nome_arquivo in ("perfil.md", "fontes.md"):
        texto = (clientes / "_TEMPLATE" / nome_arquivo).read_text(encoding="utf-8")
        texto = texto.replace("<Nome do cliente>", nome).replace("<slug>", slug).replace("AAAA-MM-DD", hoje)
        (destino_ / nome_arquivo).write_text(texto, encoding="utf-8", newline="\n")
    return destino_


# ---------- isolamento ----------

def grupo_concorrentes(raiz=RAIZ):
    """Slugs do grupo de isolamento reforçado, lidos do CLAUDE.md (fonte única)."""
    for linha in (raiz / "CLAUDE.md").read_text(encoding="utf-8").splitlines():
        if "concorrentes diretos" in linha.lower():
            return set(re.findall(r"`([a-z0-9-]+)`", linha))
    return set()


def analisar_isolamento(log=None, sessao=None, raiz=RAIZ):
    """Sessões que tocaram mais de um cliente. Retorna lista de (sessão, slugs, grave, linhas)."""
    log = Path(log or raiz / "logs" / "isolamento.jsonl")
    if not log.exists():
        return []
    concorrentes = grupo_concorrentes(raiz)
    por_sessao = defaultdict(list)
    with open(log, encoding="utf-8") as f:
        for linha in f:
            try:
                r = json.loads(linha)
            except json.JSONDecodeError:
                continue
            if sessao and r.get("sessao") != sessao:
                continue
            por_sessao[r.get("sessao", "")].append(r)
    achados = []
    for s, registros in por_sessao.items():
        slugs = {r["slug"] for r in registros}
        if len(slugs) > 1 or "*" in slugs:
            grave = "*" in slugs or len(slugs & concorrentes) > 1
            achados.append((s, sorted(slugs), grave, registros))
    return achados


def resumo_sessao(sessao, log=None, raiz=RAIZ):
    log = Path(log or raiz / "logs" / "isolamento.jsonl")
    if not log.exists():
        return set()
    slugs = set()
    with open(log, encoding="utf-8") as f:
        for linha in f:
            try:
                r = json.loads(linha)
            except json.JSONDecodeError:
                continue
            if r.get("sessao") == sessao:
                slugs.add(r["slug"])
    return slugs
