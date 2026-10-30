"""SEO de site e blog: nome de arquivo SEO, auditoria factual de página, schema JSON-LD e artigo.

Auditoria factual: só o que está no HTML salvo. Não promete ranking (briefing, skill seo-local).
Limites de caracteres de title/description são referência de exibição no Google, não regra.
"""

import json
import re
import unicodedata
from dataclasses import dataclass, field
from html.parser import HTMLParser

NOME_SEO = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*\.[a-z0-9]+$")
LIMITES = {"title": 60, "description": 160, "primeiro_paragrafo": 60}


def sem_acento(texto):
    return unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode("ascii")


def slug(texto):
    t = sem_acento(texto).lower()
    t = re.sub(r"[^a-z0-9]+", "-", t)
    return t.strip("-")


def nome_arquivo(descricao, cidade, extensao):
    """'Alinhamento 3D', 'Goiânia', 'jpg' → 'alinhamento-3d-goiania.jpg'."""
    base = slug(descricao)
    sufixo = slug(cidade)
    if not base.endswith(sufixo):
        base = f"{base}-{sufixo}"
    return f"{base}.{extensao.lower().lstrip('.')}"


def checar_nome_arquivo(nome, cidade=None):
    problemas = []
    if not NOME_SEO.match(nome):
        problemas.append(f"nome '{nome}' fora do padrão SEO: minúsculas, hífen, sem acento nem espaço")
    if cidade and not nome.rsplit(".", 1)[0].endswith(slug(cidade)):
        problemas.append(f"nome sem sufixo de cidade '-{slug(cidade)}'")
    return problemas


# ---------- auditoria de página ----------

@dataclass
class Pagina:
    lang: str = ""
    title: str | None = None
    description: str | None = None
    robots: str = ""
    canonical: str | None = None
    viewport: bool = False
    headings: list = field(default_factory=list)  # (nível, texto)
    imagens_sem_alt: int = 0
    imagens: int = 0
    jsonld: list = field(default_factory=list)
    jsonld_invalido: int = 0
    texto: str = ""


class _Leitor(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.p = Pagina()
        self._em = None
        self._buffer = []
        self._textos = []
        self._ignorar = 0

    def handle_starttag(self, tag, attrs):
        a = {k: (v or "") for k, v in attrs}
        if tag == "html":
            self.p.lang = a.get("lang", "")
        elif tag == "meta":
            nome = a.get("name", "").lower()
            if nome == "description":
                self.p.description = a.get("content", "").strip()
            elif nome == "robots":
                self.p.robots = a.get("content", "").lower()
            elif nome == "viewport":
                self.p.viewport = True
        elif tag == "link" and "canonical" in a.get("rel", "").lower():
            self.p.canonical = a.get("href")
        elif tag == "img":
            self.p.imagens += 1
            if not a.get("alt", "").strip():
                self.p.imagens_sem_alt += 1
        elif tag == "script" and a.get("type", "").lower() == "application/ld+json":
            self._em, self._buffer = "jsonld", []
        elif tag in ("script", "style"):
            self._ignorar += 1
        elif tag == "title" or re.fullmatch(r"h[1-6]", tag):
            self._em, self._buffer = tag, []

    def handle_endtag(self, tag):
        if self._em == "jsonld" and tag == "script":
            bruto = "".join(self._buffer).strip()
            try:
                dado = json.loads(bruto)
                self.p.jsonld += dado if isinstance(dado, list) else [dado]
            except json.JSONDecodeError:
                self.p.jsonld_invalido += 1
            self._em = None
        elif tag in ("script", "style") and self._ignorar:
            self._ignorar -= 1
        elif tag == self._em:
            texto = re.sub(r"\s+", " ", "".join(self._buffer)).strip()
            if tag == "title":
                self.p.title = texto
            else:
                self.p.headings.append((int(tag[1]), texto))
            self._em = None

    def handle_data(self, data):
        if self._em:
            self._buffer.append(data)
        if not self._ignorar and self._em != "jsonld":
            self._textos.append(data)


def ler_pagina(html):
    leitor = _Leitor()
    leitor.feed(html)
    leitor.p.texto = re.sub(r"\s+", " ", " ".join(leitor._textos))
    return leitor.p


def tipos_schema(pagina):
    tipos = []
    for item in pagina.jsonld:
        grafo = item.get("@graph", [item]) if isinstance(item, dict) else []
        for no in grafo:
            t = no.get("@type") if isinstance(no, dict) else None
            tipos += t if isinstance(t, list) else [t] if t else []
    return tipos


def digitos(texto):
    return re.sub(r"\D", "", texto or "")


def auditar_pagina(html, nap=None, cidade=None):
    """Lista de (nível, mensagem) + objeto Pagina. `nap` = {"nome", "telefone", "endereco"} do cadastro."""
    p = ler_pagina(html)
    oc = []
    if "noindex" in p.robots:
        oc.append(("erro", "meta robots com noindex: a página não entra no Google"))
    if not p.title:
        oc.append(("erro", "sem <title>"))
    elif len(p.title) > LIMITES["title"]:
        oc.append(("alerta", f"title com {len(p.title)} caracteres (até ~{LIMITES['title']} aparecem inteiros)"))
    if not p.description:
        oc.append(("erro", "sem meta description"))
    elif len(p.description) > LIMITES["description"]:
        oc.append(("alerta", f"meta description com {len(p.description)} caracteres (até ~{LIMITES['description']})"))
    h1 = [t for n, t in p.headings if n == 1]
    if not h1:
        oc.append(("erro", "sem H1"))
    elif len(h1) > 1:
        oc.append(("alerta", f"{len(h1)} H1 na página: usar um só"))
    niveis = [n for n, _ in p.headings]
    for a, b in zip(niveis, niveis[1:]):
        if b > a + 1:
            oc.append(("alerta", f"hierarquia de títulos pula de H{a} para H{b}"))
            break
    if p.imagens_sem_alt:
        oc.append(("alerta", f"{p.imagens_sem_alt} de {p.imagens} imagem(ns) sem alt"))
    if not p.canonical:
        oc.append(("alerta", "sem link canonical"))
    if not p.lang:
        oc.append(("alerta", "<html> sem lang (usar pt-BR)"))
    if not p.viewport:
        oc.append(("erro", "sem meta viewport: página não adaptada a celular"))
    if p.jsonld_invalido:
        oc.append(("erro", f"{p.jsonld_invalido} bloco(s) JSON-LD com JSON inválido"))
    tipos = tipos_schema(p)
    if not any("Business" in t or t in TIPOS_LOCAIS for t in tipos):
        oc.append(("alerta", "sem schema LocalBusiness (ou subtipo) na página"))
    if "FAQPage" not in tipos and sum(1 for _, t in p.headings if t.endswith("?")) >= 2:
        oc.append(("alerta", "há perguntas nos títulos mas não há FAQPage em JSON-LD"))
    texto_norm = sem_acento(p.texto).lower()
    if cidade and slug(cidade).replace("-", " ") not in texto_norm:
        oc.append(("alerta", f"cidade '{cidade}' não aparece no texto da página"))
    if nap:
        if nap.get("nome") and sem_acento(nap["nome"]).lower() not in texto_norm:
            oc.append(("erro", "NAP: nome do negócio não aparece igual ao cadastro"))
        if nap.get("telefone") and digitos(nap["telefone"])[-8:] not in digitos(p.texto + " " + html):
            oc.append(("erro", "NAP: telefone do cadastro não aparece na página"))
        if nap.get("endereco") and sem_acento(nap["endereco"]).lower() not in texto_norm:
            oc.append(("alerta", "NAP: endereço não aparece igual ao cadastro (conferir grafia)"))
    return oc, p


TIPOS_LOCAIS = {"AutoRepair", "Dentist", "MedicalClinic", "Physician", "LegalService", "Attorney",
                "AccountingService", "PetStore", "VeterinaryCare", "BeautySalon", "HealthAndBeautyBusiness",
                "InsuranceAgency", "FinancialService", "RealEstateAgent", "Store", "ProfessionalService"}


# ---------- schema ----------

class ErroSchema(ValueError):
    pass


def schema_local(d):
    """JSON-LD LocalBusiness a partir do cadastro. Campos obrigatórios: nome, telefone, url, endereço completo."""
    faltam = [c for c in ("nome", "telefone", "url", "rua", "cidade", "uf", "cep") if not d.get(c)]
    if faltam:
        raise ErroSchema(f"faltam campos do cadastro: {', '.join(faltam)} (não inventar)")
    schema = {
        "@context": "https://schema.org",
        "@type": d.get("tipo", "LocalBusiness"),
        "name": d["nome"],
        "url": d["url"],
        "telephone": d["telefone"],
        "address": {"@type": "PostalAddress", "streetAddress": d["rua"], "addressLocality": d["cidade"],
                    "addressRegion": d["uf"], "postalCode": d["cep"], "addressCountry": "BR"},
    }
    if d.get("bairro"):
        schema["address"]["streetAddress"] += f", {d['bairro']}"
    for chave, campo in (("descricao", "description"), ("imagem", "image"), ("horarios", "openingHours"),
                         ("perfis", "sameAs"), ("area_atendida", "areaServed")):
        if d.get(chave):
            schema[campo] = d[chave]
    if d.get("latitude") and d.get("longitude"):
        schema["geo"] = {"@type": "GeoCoordinates", "latitude": d["latitude"], "longitude": d["longitude"]}
    return schema


def schema_faq(perguntas):
    if len(perguntas) < 2:
        raise ErroSchema("FAQ com menos de 2 perguntas")
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in perguntas]}


def bloco_jsonld(schema):
    return '<script type="application/ld+json">\n' + json.dumps(schema, ensure_ascii=False, indent=2) + "\n</script>"


# ---------- artigo ----------

def validar_artigo(texto):
    """Artigo de blog em Markdown: H1 único, H2, FAQ, resposta direta na abertura, título e meta SEO."""
    from .revisor import Ocorrencia
    oc = []
    linhas = texto.splitlines()
    h1 = [l for l in linhas if re.match(r"^#\s", l)]
    h2 = [l for l in linhas if re.match(r"^##\s", l)]
    if len(h1) != 1:
        oc.append(Ocorrencia("erro", "artigo", f"{len(h1)} H1 (usar exatamente 1)"))
    if len(h2) < 2:
        oc.append(Ocorrencia("alerta", "artigo", "menos de 2 seções H2"))
    perguntas = [l for l in linhas if re.match(r"^#{2,3}\s.*\?\s*$", l)]
    if len(perguntas) < 2:
        oc.append(Ocorrencia("alerta", "artigo", "menos de 2 perguntas em títulos (bloco de FAQ para AEO)"))
    meta = {m.group(1).lower(): m.group(2).strip() for m in
            re.finditer(r"^(T[ií]tulo SEO|Meta descri[cç][aã]o)\s*:\s*(.+)$", texto, re.M | re.I)}
    titulo = next((v for k, v in meta.items() if k.startswith("t")), None)
    descricao = next((v for k, v in meta.items() if k.startswith("m")), None)
    if not titulo or not descricao:
        oc.append(Ocorrencia("erro", "artigo", "faltam as linhas 'Título SEO:' e 'Meta descrição:'"))
    else:
        if len(titulo) > LIMITES["title"]:
            oc.append(Ocorrencia("alerta", "artigo", f"Título SEO com {len(titulo)} caracteres"))
        if len(descricao) > LIMITES["description"]:
            oc.append(Ocorrencia("alerta", "artigo", f"Meta descrição com {len(descricao)} caracteres"))
    if h1:
        depois = linhas[linhas.index(h1[0]) + 1:]
        paragrafo = next((l for l in depois if l.strip() and not l.startswith("#")), "")
        n = len(paragrafo.split())
        if n > LIMITES["primeiro_paragrafo"]:
            oc.append(Ocorrencia("alerta", "artigo", f"primeiro parágrafo com {n} palavras: abrir com resposta "
                                                     "direta e curta (AEO)"))
    return oc
