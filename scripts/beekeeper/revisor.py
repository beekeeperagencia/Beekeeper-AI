"""Revisor: compliance, estilo e isolamento de uma peça ou relatório antes da entrega.

Compliance: lido de knowledge/agency/compliance-matrix.md (fonte única, D-012). Termos proibidos = termos entre
aspas que aparecem DEPOIS de "proibido", "nunca" ou "não citar" numa linha da seção do cliente.
Assinatura obrigatória = termos entre aspas e registros (CRM-GO 12345) da linha "Assinatura obrigatória".
Estilo: knowledge/playbooks/estilo-conteudo.md. Listas de apoio em scripts/mapeamentos/revisao.json (a validar).

O script acusa ocorrências; o julgamento final (contexto, sentido da palavra) é do agente revisor.
"""

import re
from dataclasses import dataclass, field

from . import RAIZ
from .conhecimento import procurar_pii
from .numeros import carregar_mapa, normalizar_texto

MATRIZ = RAIZ / "knowledge" / "agency" / "compliance-matrix.md"
INDEX = RAIZ / "memory" / "INDEX.md"
GATILHO = re.compile(r"proibid|nunca|n[aã]o citar", re.I)
ASPAS = re.compile(r"\"([^\"]+)\"")
REGISTRO = re.compile(r"\b(CRM|CRO|OAB|CREA|CRP|CRC)-[A-Z]{2}\s?\d+", re.I)
TRAVESSAO = re.compile(r"—|\s–\s")
HASHTAG = re.compile(r"(?<![\w&])#[^\s#]+")
BULLET = re.compile(r"^\s*([-•*–]|\d+[.)])\s+")
MARKDOWN = re.compile(r"\*\*|__|^#{1,6}\s|\[[^\]]+\]\([^)]+\)|^\s*[-*]\s", re.M)
PALAVRAS_COMUNS = {"alpha", "center", "marrom", "clinica", "doutor"}
MIL_SEM_ESPACO = re.compile(r"\b\d+(mil|milh(ões|oes|ão|ao)|bi|mi)\b", re.I)


@dataclass
class Secao:
    titulo: str
    slugs: list
    regras: list = field(default_factory=list)
    proibidos: list = field(default_factory=list)
    obrigatorios: list = field(default_factory=list)


@dataclass
class Ocorrencia:
    nivel: str  # erro | alerta
    regra: str
    detalhe: str
    linha: int = 0

    def __str__(self):
        onde = f"linha {self.linha}: " if self.linha else ""
        return f"[{self.nivel}] {self.regra}: {onde}{self.detalhe}"


def ler_matriz(caminho=MATRIZ):
    secoes, atual = [], None
    for linha in caminho.read_text(encoding="utf-8").splitlines():
        if linha.startswith("## "):
            titulo = linha[3:].strip()
            lista = titulo.split(":", 1)[1] if ":" in titulo else titulo
            slugs = [s.strip() for s in lista.split(",") if re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", s.strip())]
            atual = Secao(titulo, slugs)
            secoes.append(atual)
            continue
        if atual is None or not linha.lstrip().startswith("- "):
            continue
        texto = linha.strip()[2:]
        atual.regras.append(texto)
        m = GATILHO.search(texto)
        if m:
            atual.proibidos += ASPAS.findall(texto[m.start():])
        if "assinatura obrigat" in texto.lower():
            atual.obrigatorios += ASPAS.findall(texto) + [r.group(0) for r in REGISTRO.finditer(texto)]
    return secoes


def regras_do_cliente(slug, caminho=MATRIZ):
    """(seções que valem para o cliente, incluindo as regras gerais)."""
    secoes = ler_matriz(caminho)
    gerais = [s for s in secoes if not s.slugs]
    do_cliente = [s for s in secoes if slug in s.slugs]
    return gerais, do_cliente


def _achar(termo, texto_norm):
    padrao = r"(?<![\w])" + re.escape(normalizar_texto(termo)) + r"(?![\w])"
    return [m.start() for m in re.finditer(padrao, texto_norm)]


def _linha_de(texto_norm, pos):
    return texto_norm.count("\n", 0, pos) + 1


def normalizar_linhas(texto):
    """Normaliza mantendo as quebras de linha (para apontar a linha da ocorrência)."""
    return "\n".join(normalizar_texto(l) for l in texto.split("\n"))


def checar_compliance(texto, slug, tipo="geral", caminho=MATRIZ):
    oc = []
    norm = normalizar_linhas(texto)
    gerais, do_cliente = regras_do_cliente(slug, caminho)
    if not do_cliente:
        oc.append(Ocorrencia("alerta", "compliance", f"cliente '{slug}' sem seção própria na compliance-matrix: "
                                                    "valem só as regras gerais e as políticas das plataformas"))
    for secao in do_cliente:
        for termo in secao.proibidos:
            for pos in _achar(termo, norm):
                oc.append(Ocorrencia("erro", f"termo proibido ({secao.titulo})", f"'{termo}'", _linha_de(norm, pos)))
        if tipo not in ("relatorio", "geral", "artigo"):
            for termo in secao.obrigatorios:
                if not _achar(termo, norm):
                    oc.append(Ocorrencia("erro", f"assinatura obrigatória ({secao.titulo})", f"falta '{termo}'"))
    # Em relatório, "+100%" é variação, não alegação ao público.
    promessas = [] if tipo == "relatorio" else carregar_mapa("revisao.json")["promessas"]["lista"]
    for termo in promessas:
        for pos in _achar(termo, norm):
            oc.append(Ocorrencia("alerta", "promessa/alegação", f"'{termo}': conferir termos do cliente e matriz",
                                 _linha_de(norm, pos)))
    return oc


def checar_estilo(texto, tipo="geral"):
    oc = []
    linhas = texto.split("\n")
    for n, l in enumerate(linhas, 1):
        if TRAVESSAO.search(l):
            oc.append(Ocorrencia("erro", "travessão", "trocar por vírgula, ponto, dois-pontos ou quebra de linha", n))
        if MIL_SEM_ESPACO.search(l):
            oc.append(Ocorrencia("alerta", "número", f"'{MIL_SEM_ESPACO.search(l).group(0)}': escrever com espaço "
                                                     "(ex.: 500 mil)", n))
        if tipo == "gmn" and HASHTAG.search(l):
            oc.append(Ocorrencia("erro", "hashtag em GMN", HASHTAG.search(l).group(0), n))
        if tipo == "legenda" and BULLET.match(l):
            oc.append(Ocorrencia("erro", "bullet em legenda", "legenda em parágrafos, sem bullet ou traço", n))
    if tipo == "youtube" and MARKDOWN.search(texto):
        oc.append(Ocorrencia("erro", "markdown no YouTube", "descrição em texto puro"))
    norm = normalizar_linhas(texto)
    for frase in carregar_mapa("revisao.json")["cara_de_ia"]:
        for pos in _achar(frase, norm):
            oc.append(Ocorrencia("alerta", "cara de IA", f"'{frase}'", _linha_de(norm, pos)))
    if tipo in ("legenda", "gmn", "anuncio") and "whatsapp" not in norm:
        oc.append(Ocorrencia("alerta", "CTA", "CTA padrão é WhatsApp (salvo indicação contrária no pedido)"))
    return oc


def nomes_clientes(caminho=INDEX):
    """{slug: [variações de nome]} a partir da tabela de clientes ativos do INDEX."""
    nomes = {}
    if not caminho.exists():
        return nomes
    for linha in caminho.read_text(encoding="utf-8").splitlines():
        m = re.match(r"\|\s*`([a-z0-9-]+)`\s*\|\s*([^|]+)\|", linha)
        if not m:
            continue
        slug, nome = m.group(1), m.group(2).strip()
        variacoes = {slug, slug.replace("-", " ")}
        primeiro = slug.split("-")[0]
        if "-" in slug and len(primeiro) >= 5 and primeiro not in PALAVRAS_COMUNS:
            variacoes.add(primeiro)  # ex.: "altiv", "9eixos"
        for parte in nome.split("/"):
            parte = parte.strip()
            variacoes.add(parte)
            palavras = parte.split()
            if len(palavras) >= 2:
                variacoes.add(" ".join(palavras[:2]))
        nomes[slug] = sorted(v for v in variacoes if len(v) >= 4)
    return nomes


def checar_isolamento(texto, slug, caminho=INDEX):
    oc = []
    norm = normalizar_linhas(texto)
    for outro, variacoes in nomes_clientes(caminho).items():
        if outro == slug:
            continue
        for v in variacoes:
            posicoes = _achar(v, norm)
            if posicoes:
                oc.append(Ocorrencia("erro", "menção a outro cliente", f"'{v}' ({outro}): remover; isolamento",
                                     _linha_de(norm, posicoes[0])))
                break
    return oc


def checar_entrega(texto, tipo):
    oc = []
    for n, l in enumerate(texto.split("\n"), 1):
        if "[COMPLETAR" in l:
            oc.append(Ocorrencia("erro", "rascunho incompleto", "seção [COMPLETAR] sem preencher", n))
    pii = procurar_pii(texto)
    if pii:
        oc.append(Ocorrencia("erro", "LGPD", f"possível dado pessoal ({', '.join(pii)}): usar Lead-001"))
    return oc


def revisar(texto, slug, tipo="geral", matriz=MATRIZ, index=INDEX):
    return (checar_compliance(texto, slug, tipo, matriz) + checar_estilo(texto, tipo)
            + checar_isolamento(texto, slug, index) + checar_entrega(texto, tipo))


def checklist(slug, matriz=MATRIZ):
    """Regras da matriz que o script não verifica sozinho: o revisor confere à mão."""
    gerais, do_cliente = regras_do_cliente(slug, matriz)
    return [(s.titulo, r) for s in gerais + do_cliente for r in s.regras]
