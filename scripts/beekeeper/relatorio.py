"""Rascunho de relatório no formato de templates/relatorio.md (contrato de qualidade, briefing seção 7).

O script preenche o que é dado (escopo, fonte, métricas, achados das heurísticas). O que exige julgamento
(impacto, ordem de implementação, critério de sucesso, compliance) sai marcado com [COMPLETAR] para o agente.
Com dados sintéticos, cada seção leva o selo DEMONSTRAÇÃO.
"""

from datetime import date
from pathlib import Path

from . import metricas
from .heuristicas import ACOES
from .numeros import fmt_brl, fmt_data, fmt_num, fmt_pct

SELO = "**DEMONSTRAÇÃO: DADOS SINTÉTICOS**"

COLUNAS_META = [
    ("Valor usado", lambda r, m: fmt_brl(r.get("valor_usado"))),
    ("Impressões", lambda r, m: fmt_num(r.get("impressoes"))),
    ("Alcance", lambda r, m: fmt_num(r.get("alcance"))),
    ("Frequência", lambda r, m: fmt_num(r.get("frequencia") if r.get("frequencia") is not None
                                        else m["frequencia"].valor, 2)),
    ("Cliques no link", lambda r, m: fmt_num(r.get("cliques_link"))),
    ("CTR de link", lambda r, m: fmt_pct(m["ctr_link"].valor)),
    ("CPC de link", lambda r, m: fmt_brl(m["cpc_link"].valor)),
    ("CPM", lambda r, m: fmt_brl(m["cpm"].valor)),
    ("Resultados", lambda r, m: fmt_num(r.get("resultados"))),
    ("Custo/resultado", lambda r, m: fmt_brl(m["custo_resultado"].valor)),
]

COLUNAS_GOOGLE = [
    ("Custo", lambda r, m: fmt_brl(r.get("custo"))),
    ("Impr.", lambda r, m: fmt_num(r.get("impressoes"))),
    ("Cliques", lambda r, m: fmt_num(r.get("cliques"))),
    ("CTR", lambda r, m: fmt_pct(metricas.razao("CTR", "", r.get("cliques"), r.get("impressoes"), 100).valor)),
    ("CPC méd.", lambda r, m: fmt_brl(metricas.razao("CPC", "", r.get("custo"), r.get("cliques")).valor)),
    ("Conversões", lambda r, m: fmt_num(r.get("conversoes"), 1)),
    ("Custo/conv.", lambda r, m: fmt_brl(metricas.razao("c", "", r.get("custo"), r.get("conversoes")).valor)),
]

FORMULAS_META = [
    "CTR de link = cliques no link ÷ impressões × 100 (não é o CTR (todos))",
    "CPC de link = valor usado ÷ cliques no link",
    "CPM = valor usado ÷ impressões × 1.000",
    "Custo por resultado = valor usado ÷ resultados (tipo de resultado na fonte)",
    "Frequência = impressões ÷ alcance. No total, alcance não é somável: frequência do total não disponível",
]
FORMULAS_GOOGLE = [
    "CTR = cliques ÷ impressões × 100",
    "CPC médio = custo ÷ cliques",
    "Custo por conversão = custo ÷ conversões (conversão como configurada na conta)",
]


def _selo(sintetico):
    return f"\n{SELO}\n" if sintetico else ""


def tabela(linhas, colunas, campos_nome, total=None):
    cab = "| Entidade | " + " | ".join(c for c, _ in colunas) + " |"
    sep = "|---|" + "---|" * len(colunas)
    corpo = []
    for r in linhas + ([total] if total else []):
        nome = " / ".join(r.get(c) for c in campos_nome if r.get(c)) or ("**Total**" if r is total else "?")
        m = metricas.derivadas(r)
        corpo.append(f"| {nome} | " + " | ".join(f(r, m) for _, f in colunas) + " |")
    return "\n".join([cab, sep] + corpo)


def secao_funil(funil):
    if not funil:
        return "Dados de funil não disponíveis (orçamentos, vendas, receita). Ver ação em 'Dados que faltam'."
    from . import funil as modulo_funil
    return modulo_funil.markdown(modulo_funil.calcular(funil))


def periodico(cliente, canal, exp, linhas_atual, linhas_anterior, comparacao_md, sintetico=False, funil=None,
              leads_md=None, data_extracao=None):
    """Relatório semanal/mensal: período, fonte, limitações, métricas, insights, decisões, próximos passos."""
    ia = min((r["inicio"] for r in linhas_atual if r.get("inicio")), default=None)
    fa = max((r["fim"] for r in linhas_atual if r.get("fim")), default=None)
    ib = min((r["inicio"] for r in linhas_anterior if r.get("inicio")), default=None)
    fb = max((r["fim"] for r in linhas_anterior if r.get("fim")), default=None)
    s = _selo(sintetico)
    arquivos = ", ".join(Path(a).name for a in exp.arquivo.split(" + "))
    partes = [
        f"# Relatório de performance: {cliente} · {canal} · {fmt_data(ia)} a {fmt_data(fa)}"
        + (" · DEMONSTRAÇÃO" if sintetico else ""),
        "",
        f"> Gerado em: {date.today().isoformat()} por `scripts/bk.py` · Status: rascunho, não revisado por Jonas",
        f"> {SELO}" if sintetico else "> Dados reais do cliente: não circular fora da tarefa deste cliente.",
        "",
        "## 1. Período e fonte" + s,
        f"- Atual: {fmt_data(ia)} a {fmt_data(fa)} · Comparado com: {fmt_data(ib)} a {fmt_data(fb)}",
        f"- Fonte: {arquivos} · Data de extração: {data_extracao or 'não informada'}",
        "",
        "## 2. Limitações" + s,
    ]
    partes += [f"- {a}" for a in exp.avisos if a.nivel != "info"] or ["- Sem avisos de qualidade do export."]
    if (fa and ia and fb and ib) and (fa - ia) != (fb - ib):
        partes.append("- Períodos com durações diferentes: comparar taxas, não totais.")
    partes += ["- Variação com base pequena engana: ver a linha de confiança de cada entidade.",
               "", "## 3. Métricas" + s, comparacao_md, "",
               "## 4. Funil" + s, secao_funil(funil)]
    if leads_md:
        partes += ["", "### Qualidade dos leads", leads_md]
    partes += ["", "## 5. Insights" + s,
               "[COMPLETAR] 3 a 5 leituras, cada uma com evidência (número e n), hipótese e confiança. "
               "Separar dado de hipótese.", "",
               "## 6. Decisões" + s, "[COMPLETAR] o que foi decidido no período e por quem (ou 'nenhuma').", "",
               "## 7. Próximos passos" + s,
               "[COMPLETAR] ações em manter / testar / corrigir / pausar somente após aprovação / dados que faltam."]
    return "\n".join(partes) + "\n"


def rascunho(cliente, canal, exp, achados, colunas, formulas, campos_nome, sintetico=False, funil=None,
             data_extracao=None):
    hoje = date.today().isoformat()
    inicio = min((r["inicio"] for r in exp.linhas if r.get("inicio")), default=None)
    fim = max((r["fim"] for r in exp.linhas if r.get("fim")), default=None)
    total = metricas.agregar(exp.linhas)[0] if exp.linhas else None
    arquivos = ", ".join(Path(a).name for a in exp.arquivo.split(" + "))
    s = _selo(sintetico)
    titulo_extra = " · DEMONSTRAÇÃO" if sintetico else ""
    partes = [
        f"# Relatório de auditoria: {cliente} · {canal} · {fmt_data(inicio)} a {fmt_data(fim)}{titulo_extra}",
        "",
        f"> Gerado em: {hoje} por `scripts/bk.py` · Status: rascunho, não revisado por Jonas",
        f"> {SELO}" if sintetico else "> Dados reais do cliente: não circular fora da tarefa deste cliente.",
        "",
        "## 1. Escopo" + s,
        f"- Cliente: {cliente} · Canal: {canal} · Nível: {exp.nivel or 'não identificado'}",
        f"- Período: {fmt_data(inicio)} a {fmt_data(fim)} · Data de extração: {data_extracao or 'não informada'}",
        "",
        "## 2. Fonte e limitações" + s,
        f"- Origem: {arquivos} (export manual) · Moeda: BRL · Separador decimal lido: '{exp.decimal}'",
        f"- Colunas usadas: {', '.join(exp.reconhecidas)}",
        "- Janela de atribuição: não disponível no export.",
        "- Zero é diferente de ausente: célula vazia aparece como 'não disponível'.",
    ]
    partes += [f"- {a}" for a in exp.avisos if a.nivel != "info"] or ["- Sem avisos de qualidade do export."]
    partes += ["", "## 3. Métricas" + s, tabela(exp.linhas, colunas, campos_nome, total), "",
               "Fórmulas:"] + [f"- {f}" for f in formulas]
    partes += ["", "### Funil", secao_funil(funil)]
    partes += ["", "## 4. Diagnóstico" + s,
               "Achados levantados pelas heurísticas do playbook. Conferir cada um no contexto antes de concluir.", ""]
    partes += [a.markdown() for a in achados] or ["- Nenhum achado automático. [COMPLETAR] análise manual."]
    partes += ["", "[COMPLETAR] impacto potencial de cada achado (em conversas, orçamento ou venda).", "",
               "## 5. Ações" + s]
    for tipo in ACOES:
        itens = [a for a in achados if a.acao_tipo == tipo]
        partes.append(f"- **{tipo.capitalize()}:** " + ("; ".join(f"{a.entidade}: {a.acao}" for a in itens)
                                                         if itens else "[COMPLETAR ou 'nenhuma']"))
    partes += ["", "## 6. Ordem de implementação" + s,
               "Regra: duplicar conjunto (e pausar o antigo só com aprovação) em vez de editar o que tem histórico.",
               "[COMPLETAR] sequência.", "",
               "## 7. Validação" + s,
               "[COMPLETAR] critério de sucesso, condição de parada e janela mínima proporcional ao volume "
               "(sem prazo universal).", "",
               "## 8. Compliance" + s,
               "[COMPLETAR] checagem da seção do cliente em `knowledge/agency/compliance-matrix.md` e das políticas "
               "de anúncio (skill revisao-entrega)."]
    return "\n".join(partes) + "\n"
