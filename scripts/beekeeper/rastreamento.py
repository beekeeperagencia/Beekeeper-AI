"""Varredura de rastreamento em HTML salvo de uma página (Meta Pixel, GTM, GA4, Google Ads, WhatsApp).

Lê só o HTML entregue ao navegador: tag disparada por GTM, CAPI (servidor) e eventos em script externo
não aparecem aqui. Esses pontos viram "não verificável pelo HTML". IDs são mascarados no relatório.
"""

import re
from dataclasses import dataclass, field

PIXEL_INIT = re.compile(r"fbq\(\s*['\"]init['\"]\s*,\s*['\"](\d{6,})['\"]")
PIXEL_TRACK = re.compile(r"fbq\(\s*['\"](track|trackCustom)['\"]\s*,\s*['\"]([\w ]+)['\"]")
PIXEL_SCRIPT = re.compile(r"connect\.facebook\.net/[\w_]+/fbevents\.js")
GTM = re.compile(r"\bGTM-[A-Z0-9]{4,}\b")
GTM_NOSCRIPT = re.compile(r"googletagmanager\.com/ns\.html", re.I)
GA4 = re.compile(r"\bG-[A-Z0-9]{6,}\b")
GADS = re.compile(r"\bAW-\d{6,}\b")
GADS_CONVERSAO = re.compile(r"send_to['\"]?\s*:\s*['\"](AW-\d{6,}/[\w-]+)['\"]")
WHATSAPP = re.compile(r"(?:https?:)?//(?:wa\.me/|api\.whatsapp\.com/send\?phone=|web\.whatsapp\.com/send\?phone=)"
                      r"(\+?\d{10,15})([^\"'\s<>]*)", re.I)


def mascarar(identificador):
    """Mantém só o prefixo do tipo (GTM-, G-, AW-) e os 4 últimos caracteres."""
    m = re.match(r"[A-Z]+-", identificador)
    return f"{m.group(0) if m else ''}…{identificador[-4:]}"


@dataclass
class Varredura:
    pixels: list = field(default_factory=list)
    eventos_pixel: list = field(default_factory=list)
    script_pixel: bool = False
    gtm: list = field(default_factory=list)
    gtm_noscript: bool = False
    ga4: list = field(default_factory=list)
    google_ads: list = field(default_factory=list)
    conversoes_ads: list = field(default_factory=list)
    whatsapp: list = field(default_factory=list)
    alertas: list = field(default_factory=list)
    nao_verificavel: list = field(default_factory=list)


def varrer(html):
    v = Varredura()
    v.pixels = PIXEL_INIT.findall(html)
    v.eventos_pixel = sorted({e for _, e in PIXEL_TRACK.findall(html)})
    v.script_pixel = bool(PIXEL_SCRIPT.search(html))
    v.gtm = sorted(set(GTM.findall(html)))
    v.gtm_noscript = bool(GTM_NOSCRIPT.search(html))
    v.ga4 = sorted(set(GA4.findall(html)))
    v.google_ads = sorted(set(GADS.findall(html)))
    v.conversoes_ads = sorted(set(GADS_CONVERSAO.findall(html)))
    v.whatsapp = WHATSAPP.findall(html)

    if len(v.pixels) != len(set(v.pixels)):
        v.alertas.append("Pixel da Meta inicializado mais de uma vez com o mesmo ID: eventos podem contar em dobro")
    if len(set(v.pixels)) > 1:
        v.alertas.append(f"{len(set(v.pixels))} Pixels diferentes na página: confirmar se todos são do cliente "
                         "(pixel de outra conta ou da agência é risco)")
    if v.pixels and not v.script_pixel:
        v.alertas.append("fbq('init') sem o script fbevents.js na página: o Pixel pode não carregar")
    if v.pixels and not [e for e in v.eventos_pixel if e != "PageView"]:
        v.alertas.append("Pixel sem evento além do PageView no HTML: conversão (Lead/Contact) não está no código "
                         "da página; pode estar no GTM")
    if len(v.gtm) > 1:
        v.alertas.append(f"{len(v.gtm)} contêineres GTM na página: risco de tag duplicada")
    if v.gtm and not v.gtm_noscript:
        v.alertas.append("GTM sem o trecho <noscript>: instalação incompleta (impacto pequeno, corrigir)")
    if v.gtm and (v.ga4 or v.pixels):
        v.alertas.append("GTM junto com GA4/Pixel direto no código: conferir no contêiner se as mesmas tags não "
                         "disparam de novo (contagem em dobro)")
    if v.google_ads and not v.conversoes_ads:
        v.alertas.append("tag do Google Ads sem evento de conversão no HTML: pode estar no GTM; senão, o Google "
                         "otimiza sem conversão")
    numeros = {n.lstrip("+") for n, _ in v.whatsapp}
    if len(numeros) > 1:
        v.alertas.append(f"{len(numeros)} números de WhatsApp diferentes na página: confirmar qual é o oficial")
    sem_texto = [n for n, resto in v.whatsapp if "text=" not in resto]
    if sem_texto:
        v.alertas.append(f"{len(sem_texto)} link(s) de WhatsApp sem mensagem pré-preenchida (text=): sem ela não dá "
                         "para identificar a origem da conversa no atendimento")
    if v.whatsapp and not (v.gtm or [e for e in v.eventos_pixel if e != "PageView"]):
        v.alertas.append("cliques no WhatsApp não parecem medidos (sem GTM e sem evento do Pixel): a conversa que "
                         "vem do site fica invisível para as plataformas")

    v.nao_verificavel = [
        "API de Conversões da Meta (servidor): conferir no Gerenciador de Eventos",
        "tags e acionadores dentro do GTM: conferir no contêiner (Abency gtm_audit, leitura)",
        "conversões do Google Ads: status e contagem na conta (Metas > Conversões)",
        "consentimento de cookies e disparo efetivo: testar com o Pixel Helper / Tag Assistant",
    ]
    return v


def relatorio(v):
    linhas = ["## Rastreamento encontrado no HTML",
              f"- Meta Pixel: {len(set(v.pixels))} ID(s) {', '.join(mascarar(p) for p in sorted(set(v.pixels))) or ''}"
              f"; eventos no código: {', '.join(v.eventos_pixel) or 'nenhum'}",
              f"- GTM: {', '.join(mascarar(g) for g in v.gtm) or 'não encontrado'}"
              f"{' (com noscript)' if v.gtm_noscript else ''}",
              f"- GA4: {', '.join(mascarar(g) for g in v.ga4) or 'não encontrado no HTML'}",
              f"- Google Ads: {', '.join(mascarar(g) for g in v.google_ads) or 'não encontrado no HTML'}; "
              f"conversões no código: {len(v.conversoes_ads)}",
              f"- Links de WhatsApp: {len(v.whatsapp)}",
              "", "## Alertas"]
    linhas += [f"- {a}" for a in v.alertas] or ["- nenhum"]
    linhas += ["", "## Não verificável pelo HTML"] + [f"- {x}" for x in v.nao_verificavel]
    return "\n".join(linhas)
