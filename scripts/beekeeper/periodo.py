"""Comparação entre dois períodos (relatório semanal/mensal), por campanha ou outro nível.

Variação só é calculada quando os dois lados têm o dado. Taxas carregam o n do período atual.
"""

from . import metricas
from .numeros import fmt_brl, fmt_num, fmt_pct

INDICADORES = [
    ("Valor usado", "valor_usado", fmt_brl),
    ("Resultados", "resultados", fmt_num),
    ("Custo/resultado", "custo_resultado", fmt_brl),
    ("CTR de link", "ctr_link", fmt_pct),
    ("CPM", "cpm", fmt_brl),
]


def valor(g, chave):
    if chave in ("custo_resultado", "ctr_link", "cpm", "cpc_link"):
        return metricas.derivadas(g)[chave].valor
    return g.get(chave)


def variacao(atual, anterior):
    if atual is None or anterior is None or anterior == 0:
        return None
    return (atual - anterior) / anterior * 100


def comparar(linhas_atual, linhas_anterior, por="campanha"):
    atual = {g[por]: g for g in metricas.agregar(linhas_atual, por)} if por else \
        {"total": metricas.agregar(linhas_atual)[0]}
    anterior = {g[por]: g for g in metricas.agregar(linhas_anterior, por)} if por else \
        {"total": metricas.agregar(linhas_anterior)[0]}
    saida = []
    for nome in list(atual) + [n for n in anterior if n not in atual]:
        a, b = atual.get(nome, {}), anterior.get(nome, {})
        itens = []
        for rotulo, chave, fmt in INDICADORES:
            va, vb = valor(a, chave) if a else None, valor(b, chave) if b else None
            itens.append((rotulo, va, vb, variacao(va, vb), fmt))
        saida.append((nome, itens, a.get("resultados")))
    return saida


def markdown(comparacao):
    linhas = ["| Entidade | Indicador | Atual | Anterior | Variação |", "|---|---|---|---|---|"]
    for nome, itens, n in comparacao:
        for rotulo, va, vb, var, fmt in itens:
            texto_var = "não calculável" if var is None else f"{'+' if var >= 0 else ''}{fmt_num(var, 0)}%"
            linhas.append(f"| {nome} | {rotulo} | {fmt(va)} | {fmt(vb)} | {texto_var} |")
        nivel, texto = metricas.confianca(n) if n is not None else ("", "n não disponível")
        linhas.append(f"| {nome} | Confiança das taxas | {texto} | | |")
    return "\n".join(linhas)
