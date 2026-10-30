"""GMN (Google Perfil da Empresa): post, produto, resposta a avaliação e resumo de avaliações.

Regras do playbook estilo-conteudo: sem hashtag, blocos de pergunta e resposta (AEO), abertura com resposta
direta, sinais de localização, CTA WhatsApp, endereço completo e site. Produto: título até 58 caracteres.
Limites da plataforma marcados como "a validar": conferir na interface vigente do Google.
"""

import re
from collections import Counter
from datetime import date

from .conhecimento import procurar_pii
from .numeros import normalizar_texto
from .revisor import HASHTAG, Ocorrencia

LIMITES = {
    "post_caracteres": 1500,        # limite de texto do post no Perfil da Empresa (a validar)
    "produto_titulo": 58,           # playbook
    "produto_descricao": 1000,      # limite da descrição de produto (a validar)
    "resposta_caracteres": 4096,    # limite da resposta a avaliação (a validar)
    "abertura_palavras": 40,
    "dias_sem_resposta": 7,         # proposta: avaliação sem resposta há mais de 7 dias vira pendência
}


def _contem(texto, trecho):
    return normalizar_texto(trecho) in normalizar_texto(texto)


def validar_post(texto, endereco=None, site=None, cidade=None, bairro=None):
    oc = []
    corpo = texto.strip()
    if len(corpo) > LIMITES["post_caracteres"]:
        oc.append(Ocorrencia("erro", "post GMN", f"{len(corpo)} caracteres (limite {LIMITES['post_caracteres']})"))
    if HASHTAG.search(corpo):
        oc.append(Ocorrencia("erro", "post GMN", "hashtag em post de GMN"))
    paragrafos = [p for p in re.split(r"\n\s*\n", corpo) if p.strip()]
    if paragrafos and len(paragrafos[0].split()) > LIMITES["abertura_palavras"]:
        oc.append(Ocorrencia("alerta", "post GMN", f"abertura com {len(paragrafos[0].split())} palavras: começar "
                                                   "com a resposta direta"))
    if not re.search(r"\?\s*$", corpo, re.M):
        oc.append(Ocorrencia("alerta", "post GMN", "sem bloco de pergunta e resposta (AEO)"))
    if "whatsapp" not in normalizar_texto(corpo):
        oc.append(Ocorrencia("erro", "post GMN", "sem CTA para WhatsApp"))
    if endereco and not _contem(corpo, endereco):
        oc.append(Ocorrencia("erro", "post GMN", "endereço completo do cadastro não aparece"))
    if site and site.split("//")[-1].strip("/") not in corpo:
        oc.append(Ocorrencia("erro", "post GMN", "site não aparece"))
    for nome, valor in (("cidade", cidade), ("bairro", bairro)):
        if valor and not _contem(corpo, valor):
            oc.append(Ocorrencia("alerta", "post GMN", f"{nome} '{valor}' não aparece (sinal de localização)"))
    return oc


def validar_produto(titulo, descricao=""):
    oc = []
    if len(titulo) > LIMITES["produto_titulo"]:
        oc.append(Ocorrencia("erro", "produto GMN", f"título com {len(titulo)} caracteres (até "
                                                    f"{LIMITES['produto_titulo']})"))
    if len(descricao) > LIMITES["produto_descricao"]:
        oc.append(Ocorrencia("erro", "produto GMN", f"descrição com {len(descricao)} caracteres"))
    if HASHTAG.search(titulo + " " + descricao):
        oc.append(Ocorrencia("erro", "produto GMN", "hashtag"))
    return oc


def validar_resposta(texto):
    """Resposta a avaliação: curta, sem dado pessoal, sem confirmar que a pessoa é paciente/cliente em saúde."""
    oc = []
    if len(texto) > LIMITES["resposta_caracteres"]:
        oc.append(Ocorrencia("erro", "resposta", f"{len(texto)} caracteres"))
    pii = procurar_pii(texto)
    if pii:
        oc.append(Ocorrencia("erro", "resposta", f"dado pessoal na resposta pública ({', '.join(pii)})"))
    if re.search(r"\b(seu|sua) (tratamento|procedimento|consulta|diagn[oó]stico|exame)\b", texto, re.I):
        oc.append(Ocorrencia("alerta", "resposta", "cita tratamento/consulta da pessoa: em saúde, não confirmar "
                                                   "publicamente que ela é paciente"))
    return oc


def resumo_avaliacoes(avaliacoes, hoje=None, dias=None):
    """avaliacoes: [{"nota": 1-5, "data": "AAAA-MM-DD", "respondida": bool, "texto": str}] (sem nome do autor)."""
    hoje = hoje or date.today()
    dias = dias or LIMITES["dias_sem_resposta"]
    notas = [a["nota"] for a in avaliacoes if a.get("nota") is not None]
    pendentes = []
    for a in avaliacoes:
        if a.get("respondida"):
            continue
        idade = (hoje - date.fromisoformat(a["data"])).days if a.get("data") else None
        if idade is None or idade > dias:
            pendentes.append((a.get("nota"), idade))
    palavras = Counter()
    for a in avaliacoes:
        if a.get("nota") is not None and a["nota"] <= 3:
            palavras.update(p for p in re.findall(r"\w{5,}", normalizar_texto(a.get("texto", ""))))
    return {
        "total": len(avaliacoes),
        "media": sum(notas) / len(notas) if notas else None,
        "distribuicao": {n: notas.count(n) for n in range(5, 0, -1)},
        "respondidas": sum(1 for a in avaliacoes if a.get("respondida")),
        "pendentes": pendentes,
        "temas_negativos": palavras.most_common(5),
    }
