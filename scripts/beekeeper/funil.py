"""Funil real: conversa/lead → resposta → qualificação → orçamento → venda → receita (CLAUDE.md).

Entrada: dicionário (ou JSON) com as contagens do período. Etapa ausente = não medida (None), diferente de 0.
Em mensalidade recorrente, o valor da venda é mensalidade × permanência (heurística 8), sempre como estimativa.
"""

import json
from dataclasses import dataclass, field

from . import metricas
from .numeros import fmt_brl, fmt_num, fmt_pct

ETAPAS = [
    ("conversas", "Conversas/leads"),
    ("respostas", "Responderam"),
    ("qualificados", "Qualificados"),
    ("orcamentos", "Orçamentos/propostas"),
    ("vendas", "Vendas"),
]


@dataclass
class Funil:
    etapas: list = field(default_factory=list)  # (rótulo, quantidade, taxa, base, custo, confiança)
    gargalo: str = ""
    receita: dict = field(default_factory=dict)
    faltam: list = field(default_factory=list)


def carregar(caminho):
    with open(caminho, encoding="utf-8") as f:
        return json.load(f)


def calcular(d, limiares=None):
    f = Funil()
    investimento = d.get("investimento")
    anterior = None  # (rótulo, quantidade) da última etapa medida
    quedas = []
    for chave, rotulo in ETAPAS:
        q = d.get(chave)
        if q is None:
            f.faltam.append(rotulo)
            f.etapas.append((rotulo, None, None, "não medida", None, ""))
            continue
        custo = metricas.razao(rotulo, "investimento ÷ etapa", investimento, q).valor
        if anterior is None:
            f.etapas.append((rotulo, q, None, "", custo, ""))
        else:
            taxa = metricas.razao(rotulo, "", q, anterior[1], 100).valor
            base = f"÷ {anterior[0].lower()}"
            conf = metricas.confianca(anterior[1], limiares)[1]
            f.etapas.append((rotulo, q, taxa, base, custo, conf))
            if taxa is not None:
                quedas.append((taxa, f"{anterior[0]} → {rotulo}", anterior[1]))
        anterior = (rotulo, q)
    if quedas:
        taxa, passo, n = min(quedas)
        f.gargalo = f"{passo}: {fmt_pct(taxa, 1)} avançam ({metricas.confianca(n, limiares)[1]})"

    vendas = d.get("vendas")
    receita = d.get("receita")
    mensal, perm, adesao = d.get("mensalidade_media"), d.get("permanencia_meses"), d.get("adesao_media")
    f.receita["receita_informada"] = receita
    if vendas is not None and mensal is not None and perm is not None:
        f.receita["recorrente_estimada"] = vendas * mensal * perm + vendas * (adesao or 0)
        f.receita["formula"] = ("vendas × mensalidade média × permanência média"
                                + (" + vendas × adesão média" if adesao else ""))
    if investimento is not None:
        f.receita["custo_por_venda"] = metricas.razao("", "", investimento, vendas).valor
        base = f.receita.get("recorrente_estimada", receita)
        f.receita["retorno"] = metricas.razao("", "", base, investimento).valor
    if mensal is None or perm is None:
        if d.get("recorrente"):
            f.faltam.append("mensalidade média e permanência (receita recorrente)")
    return f


def markdown(f):
    linhas = ["| Etapa | Quantidade | Taxa | Base | Custo por etapa | Confiança |", "|---|---|---|---|---|---|"]
    for rotulo, q, taxa, base, custo, conf in f.etapas:
        linhas.append(f"| {rotulo} | {fmt_num(q)} | {fmt_pct(taxa, 1) if taxa is not None else '-'} | "
                      f"{base or '-'} | {fmt_brl(custo)} | {conf or '-'} |")
    linhas.append("")
    linhas.append(f"- Maior perda: {f.gargalo or 'não calculável (etapas insuficientes)'}")
    r = f.receita
    if "recorrente_estimada" in r:
        linhas.append(f"- Receita recorrente estimada: {fmt_brl(r['recorrente_estimada'])} ({r['formula']}). "
                      "Estimativa: depende da permanência real.")
    linhas.append(f"- Receita informada: {fmt_brl(r.get('receita_informada'))}")
    if "custo_por_venda" in r:
        linhas.append(f"- Custo por venda: {fmt_brl(r['custo_por_venda'])} (investimento ÷ vendas)")
        linhas.append(f"- Retorno sobre investimento em mídia: "
                      f"{fmt_num(r['retorno'], 2) + 'x' if r.get('retorno') is not None else 'não disponível'}")
    if f.faltam:
        linhas.append(f"- Etapas não medidas: {', '.join(f.faltam)}")
    return "\n".join(linhas)
