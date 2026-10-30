"""Heurísticas de auditoria (knowledge/playbooks/heuristicas-auditoria.md) aplicadas a dados normalizados.

Cada achado separa evidência (dado), hipótese (causa provável) e ação, com confiança pelo tamanho da amostra.
Os pontos de corte vêm de scripts/mapeamentos/limiares.json (a validar por Jonas).
O script levanta candidatos; a conclusão é do analista, que confere contexto.
"""

from dataclasses import dataclass

from . import metricas
from .numeros import carregar_mapa, fmt_brl, fmt_num, fmt_pct

ACOES = ("manter", "testar", "corrigir", "pausar somente após aprovação", "dados que faltam")


@dataclass
class Achado:
    regra: str
    entidade: str
    evidencia: str
    hipotese: str
    acao_tipo: str
    acao: str
    confianca: str = ""

    def markdown(self):
        return (f"- **{self.regra} · {self.entidade}**\n  - Evidência: {self.evidencia}\n"
                f"  - Hipótese: {self.hipotese}\n  - Confiança: {self.confianca or 'não se aplica'}\n"
                f"  - Ação ({self.acao_tipo}): {self.acao}")


def limiares():
    return carregar_mapa("limiares.json")


def nome(r, campos=("campanha", "conjunto", "anuncio")):
    partes = [r.get(c) for c in campos if r.get(c)]
    return " / ".join(partes) if partes else "conta"


def ctr_zero(linhas, lim=None):
    """H2: entrega relevante e 0 clique no link = rejeição do criativo pelo público."""
    lim = lim or limiares()
    minimo = lim["ctr_zero"]["impressoes_minimas"]
    achados = []
    for r in linhas:
        impr, cliques = r.get("impressoes"), r.get("cliques_link")
        if impr is not None and cliques == 0 and impr >= minimo:
            achados.append(Achado(
                "H2 CTR de link 0%", nome(r),
                f"{fmt_num(impr)} impressões e 0 clique no link ({fmt_brl(r.get('valor_usado'))} usados)",
                "rejeição do criativo pelo público (houve entrega, ninguém clicou), não falta de entrega",
                "testar", "substituir o criativo por variação com outro gancho; desligar este só com aprovação",
                metricas.confianca(impr, lim)[1].replace("n =", "n impressões =")))
    return achados


def sem_entrega(linhas):
    """Anúncio com 0 impressão no período: não foi testado de verdade (não concluir nada sobre ele)."""
    return [Achado("Sem entrega", nome(r), "0 impressão no período",
                   "o criativo não foi testado: não há dado para julgar o desempenho",
                   "testar", "se ainda for relevante, retestar em conjunto com verba própria",
                   "não se aplica")
            for r in linhas if r.get("impressoes") == 0]


def fadiga(linhas, lim=None, identidade=("campanha", "conjunto", "anuncio")):
    """H1: piora de custo por resultado entre os dois períodos mais recentes de cada entidade.

    Frequência baixa → leilão/CPC, não fadiga. Exige linhas da mesma entidade em períodos sem sobreposição.
    """
    lim = lim or limiares()
    corte = lim["fadiga"]["frequencia_baixa_abaixo_de"]
    piora_min = lim["fadiga"]["piora_minima_custo_resultado_pct"]
    por_entidade = {}
    for r in linhas:
        if r.get("inicio"):
            por_entidade.setdefault(tuple(r.get(c) for c in identidade), []).append(r)
    achados = []
    for serie in por_entidade.values():
        if len(serie) < 2:
            continue
        serie.sort(key=lambda r: r["inicio"])
        a, b = serie[-2], serie[-1]
        ca = metricas.derivadas(a)["custo_resultado"].valor
        cb = metricas.derivadas(b)["custo_resultado"].valor
        if ca is None or cb is None or ca == 0:
            continue
        piora = (cb - ca) / ca * 100
        if piora < piora_min:
            continue
        freq = b.get("frequencia") or metricas.derivadas(b)["frequencia"].valor
        cpc_a = metricas.derivadas(a)["cpc_link"].valor
        cpc_b = metricas.derivadas(b)["cpc_link"].valor
        cpm_a = metricas.derivadas(a)["cpm"].valor
        cpm_b = metricas.derivadas(b)["cpm"].valor
        evidencia = (f"custo por resultado {fmt_brl(ca)} → {fmt_brl(cb)} (+{fmt_num(piora, 0)}%); "
                     f"frequência {fmt_num(freq, 2)}; CPC de link {fmt_brl(cpc_a)} → {fmt_brl(cpc_b)}; "
                     f"CPM {fmt_brl(cpm_a)} → {fmt_brl(cpm_b)}")
        n = b.get("resultados")
        if freq is None:
            hipotese = "não dá para separar fadiga de leilão: frequência não disponível"
            acao_tipo, acao = "dados que faltam", "exportar com a coluna Frequência (nível do anúncio) antes de concluir"
        elif freq < corte:
            hipotese = (f"frequência baixa (< {fmt_num(corte, 1)}): a piora aponta para leilão/CPC mais caro, "
                        "não fadiga de criativo")
            acao_tipo, acao = "testar", ("investigar leilão (CPM, concorrência, público, posicionamento) antes de "
                                         "trocar criativo; não pausar o criativo por 'fadiga'")
        else:
            hipotese = f"frequência {fmt_num(freq, 2)} compatível com fadiga de criativo"
            acao_tipo, acao = "testar", ("subir variação de criativo em conjunto duplicado; manter o atual até a "
                                         "variação provar resultado")
        achados.append(Achado("H1 Fadiga x leilão", nome(b), evidencia, hipotese, acao_tipo, acao,
                              metricas.confianca(n, lim)[1] + " resultados no período mais recente"))
    return achados


def volume_x_qualidade(linhas, lim=None):
    """H7: o anúncio com mais resultados pode estar vencendo só por alcance."""
    lim = lim or limiares()
    validos = [r for r in linhas if r.get("resultados") and r.get("valor_usado") is not None]
    if len(validos) < 2:
        return []
    mais = max(validos, key=lambda r: r["resultados"])
    barato = min(validos, key=lambda r: r["valor_usado"] / r["resultados"])
    if mais is barato:
        return []
    cm = mais["valor_usado"] / mais["resultados"]
    cb = barato["valor_usado"] / barato["resultados"]
    ctr_m = metricas.derivadas(mais)["ctr_link"].valor
    ctr_b = metricas.derivadas(barato)["ctr_link"].valor
    n = min(mais["resultados"], barato["resultados"])
    return [Achado(
        "H7 Volume não é qualidade", f"{nome(mais)} x {nome(barato)}",
        f"'{nome(mais)}' tem mais resultados ({fmt_num(mais['resultados'])}, custo {fmt_brl(cm)}, CTR de link "
        f"{fmt_pct(ctr_m)}); '{nome(barato)}' tem o menor custo por resultado ({fmt_brl(cb)}, CTR de link "
        f"{fmt_pct(ctr_b)})",
        "o volume maior pode vir de mais verba/alcance, não de criativo melhor",
        "testar", "comparar avanço no funil (orçamento, venda) por anúncio antes de concentrar verba",
        metricas.confianca(n, lim)[1] + " resultados no menor dos dois")]


def funil(dados, lim=None):
    """H3 e H5: conversas sem venda e ausência de dado de funil."""
    lim = lim or limiares()
    achados = []
    if not dados or dados.get("vendas") is None:
        achados.append(Achado(
            "H5 Sem dado de funil", "conta",
            "vendas (e orçamentos) não disponíveis para o período",
            "sem registro de leads não há diagnóstico de funil: custo por conversa não diz se a mídia vende",
            "dados que faltam", "primeiro item do plano: instrumentar (etiquetas no WhatsApp ou CRM) e pedir "
            "orçamentos e vendas do período ao cliente"))
        return achados
    conversas = dados.get("conversas") or dados.get("leads")
    if conversas and dados["vendas"] == 0 and conversas >= lim["conversas_sem_venda"]["conversas_minimas"]:
        achados.append(Achado(
            "H3 Conversas sem venda", "conta",
            f"{fmt_num(conversas)} conversas/leads e 0 venda no período",
            "gargalo provável no atendimento (tempo de resposta, objeções sem resposta, roteiro), não na mídia",
            "corrigir", "auditar o atendimento antes de mexer em campanha: amostra de conversas, tempo da "
                        "primeira resposta, objeções sem resposta",
            metricas.confianca(conversas, lim)[1]))
    return achados


def auditar_meta(linhas, dados_funil=None, lim=None):
    lim = lim or limiares()
    return (ctr_zero(linhas, lim) + sem_entrega(linhas) + fadiga(linhas, lim)
            + volume_x_qualidade(_periodo_mais_recente(linhas), lim) + funil(dados_funil, lim))


def _periodo_mais_recente(linhas):
    fins = [r["fim"] for r in linhas if r.get("fim")]
    if not fins:
        return linhas
    ultimo = max(fins)
    return [r for r in linhas if r.get("fim") == ultimo]
