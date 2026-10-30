"""Validadores de formato por tipo de peça (knowledge/playbooks/estilo-conteudo.md).

Cada validador recebe o texto e devolve lista de revisor.Ocorrencia. Registrados em VALIDADORES pelo tipo.
Formatos esperados (os mesmos que as Skills pedem):
- carrossel: blocos "## Slide N" com linhas "Título:" e, opcional, "Apoio:";
- roteiro: blocos "## Gancho", "## Desenvolvimento", "## Ponto central", "## Pré-conclusão", "## Fechamento".
"""

import re

from .numeros import normalizar_texto
from .revisor import Ocorrencia
from .seo import validar_artigo

SLIDE = re.compile(r"^#{2,3}\s*slide\s*(\d+)", re.I | re.M)
CAMPO = re.compile(r"^\s*(t[ií]tulo|apoio)\s*:\s*(.*)$", re.I | re.M)
PARTES_ROTEIRO = ["gancho", "desenvolvimento", "ponto central", "pre-conclusao", "fechamento"]
PRIMEIRA_PESSOA = re.compile(r"\b(eu|meu|minha|meus|minhas|me|comigo|nos|nosso|nossa|nossos|nossas|a gente)\b")
CTA = re.compile(r"whatsapp|chama|chame|fale|agende|salve|siga|comente|clique|link|mensagem|envie|ligue", re.I)

LIMITES = {
    "slides_min": 6, "slides_max": 8,          # playbook estilo-conteudo
    "palavras_titulo": 12,                      # CarrosseiA: título curto, até ~12 palavras
    "palavras_apoio": 40,                       # uma ideia por slide (proposta, a validar)
    "legenda_caracteres": 2200,                 # limite do Instagram
    "youtube_caracteres": 5000,                 # limite da descrição do YouTube
}


def palavras(texto):
    return len(re.findall(r"\w+", texto))


def slides(texto):
    """[(número, título, apoio)] a partir de blocos '## Slide N'."""
    marcas = list(SLIDE.finditer(texto))
    saida = []
    for i, m in enumerate(marcas):
        fim = marcas[i + 1].start() if i + 1 < len(marcas) else len(texto)
        bloco = texto[m.end():fim]
        campos = {normalizar_texto(k)[:6]: v.strip() for k, v in CAMPO.findall(bloco)}
        saida.append((int(m.group(1)), campos.get("titulo", ""), campos.get("apoio", "")))
    return saida


def validar_carrossel(texto):
    oc = []
    lista = slides(texto)
    n = len(lista)
    if not (LIMITES["slides_min"] <= n <= LIMITES["slides_max"]):
        oc.append(Ocorrencia("erro", "carrossel", f"{n} slide(s); o padrão é {LIMITES['slides_min']} a "
                                                  f"{LIMITES['slides_max']} (capa + CTA final)"))
    if [s[0] for s in lista] != list(range(1, n + 1)):
        oc.append(Ocorrencia("erro", "carrossel", "slides fora de ordem ou com número repetido"))
    for num, titulo, apoio in lista:
        if not titulo:
            oc.append(Ocorrencia("erro", "carrossel", f"slide {num} sem 'Título:'"))
        elif palavras(titulo) > LIMITES["palavras_titulo"]:
            oc.append(Ocorrencia("alerta", "carrossel", f"slide {num}: título com {palavras(titulo)} palavras "
                                                        f"(até {LIMITES['palavras_titulo']})"))
        if palavras(apoio) > LIMITES["palavras_apoio"]:
            oc.append(Ocorrencia("alerta", "carrossel", f"slide {num}: apoio longo ({palavras(apoio)} palavras); "
                                                        "uma ideia por slide"))
    if lista and not CTA.search(lista[-1][1] + " " + lista[-1][2]):
        oc.append(Ocorrencia("erro", "carrossel", "último slide sem chamada para ação"))
    return oc


def blocos_roteiro(texto):
    """{parte: texto} a partir de títulos '## <parte>' (parte normalizada, sem acento)."""
    marcas = list(re.finditer(r"^#{2,3}\s*(.+)$", texto, re.M))
    saida = {}
    for i, m in enumerate(marcas):
        nome = normalizar_texto(m.group(1)).replace("pre conclusao", "pre-conclusao").strip(" :")
        fim = marcas[i + 1].start() if i + 1 < len(marcas) else len(texto)
        saida[nome] = texto[m.end():fim].strip()
    return saida


def validar_roteiro(texto):
    oc = []
    blocos = blocos_roteiro(texto)
    ordem = [p for p in blocos if p in PARTES_ROTEIRO]
    faltam = [p for p in PARTES_ROTEIRO if p not in blocos]
    if faltam:
        oc.append(Ocorrencia("erro", "roteiro", f"faltam partes: {', '.join(faltam)} "
                                                "(gancho → desenvolvimento → ponto central → pré-conclusão → fechamento)"))
    elif ordem != PARTES_ROTEIRO:
        oc.append(Ocorrencia("erro", "roteiro", "partes fora da ordem do playbook"))
    fala = " ".join(blocos.get(p, "") for p in PARTES_ROTEIRO)
    if fala and not PRIMEIRA_PESSOA.search(normalizar_texto(fala)):
        oc.append(Ocorrencia("erro", "roteiro", "sem primeira pessoa: o roteiro é a fala completa do cliente"))
    frases = [f for f in re.split(r"[.!?]+", fala) if f.strip()]
    curtas = [f for f in frases if palavras(f) <= 4]
    if len(frases) >= 5 and len(curtas) / len(frases) > 0.4:
        oc.append(Ocorrencia("alerta", "roteiro", f"{len(curtas)} de {len(frases)} frases com até 4 palavras: "
                                                  "soa como bordão de propaganda; escrever fala corrida"))
    return oc


def validar_legenda(texto):
    oc = []
    if len(texto) > LIMITES["legenda_caracteres"]:
        oc.append(Ocorrencia("erro", "legenda", f"{len(texto)} caracteres (limite do Instagram: "
                                                f"{LIMITES['legenda_caracteres']})"))
    return oc


def validar_youtube(texto):
    if len(texto) > LIMITES["youtube_caracteres"]:
        return [Ocorrencia("erro", "youtube", f"{len(texto)} caracteres (limite: {LIMITES['youtube_caracteres']})")]
    return []


def repeticao(legenda, roteiro, limite=0.5):
    """Legenda complementa o roteiro, não repete: fração de frases da legenda que já estão no roteiro."""
    norm_rot = normalizar_texto(roteiro)
    frases = [normalizar_texto(f) for f in re.split(r"[.!?\n]+", legenda) if palavras(f) >= 5]
    repetidas = [f for f in frases if f in norm_rot]
    if frases and len(repetidas) / len(frases) > limite:
        return [Ocorrencia("alerta", "legenda", f"{len(repetidas)} de {len(frases)} frases copiadas do roteiro: "
                                                "a legenda deve complementar")]
    return []


def validar_gmn(texto):
    from .gmn import validar_post  # import tardio: gmn importa revisor
    return validar_post(texto)


VALIDADORES = {
    "artigo": validar_artigo,
    "carrossel": validar_carrossel,
    "gmn": validar_gmn,
    "roteiro": validar_roteiro,
    "legenda": validar_legenda,
    "youtube": validar_youtube,
}
