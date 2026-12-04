"""Exports do Google Ads (termos de pesquisa, palavras-chave, campanhas) e heurísticas de termos."""

import re
from datetime import date

from . import exportes, metricas
from .heuristicas import Achado, limiares
from .numeros import carregar_mapa, fmt_brl, fmt_num, normalizar_texto

IDENTIDADE = ("termo", "palavra_chave", "campanha", "grupo")
# O mesmo termo aparece no mesmo grupo uma vez por tipo de correspondência (export real, 02/11/2026).
CHAVE = IDENTIDADE + ("correspondencia",)


def tipo_relatorio(exp):
    if "termo" in exp.reconhecidas:
        return "termos de pesquisa"
    if "palavra_chave" in exp.reconhecidas:
        return "palavras-chave"
    if "grupo" in exp.reconhecidas:
        return "grupos de anúncios"
    return "campanhas"


MESES = {m: i for i, m in enumerate(
    ["janeiro", "fevereiro", "marco", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro",
     "novembro", "dezembro"], 1)}
MESES.update({m: i for i, m in enumerate(
    ["january", "february", "march", "april", "may", "june", "july", "august", "september", "october",
     "november", "december"], 1)})
DATA_PT = re.compile(r"(\d{1,2}) de (\w+) de (\d{4})")
DATA_EN = re.compile(r"(\w+) (\d{1,2}), (\d{4})")


def periodo_do_titulo(linhas):
    """'1 de outubro de 2026 - 29 de outubro de 2026' ou 'October 1, 2026 - October 29, 2026'."""
    for linha in linhas:
        t = normalizar_texto(linha)
        datas = [date(int(a), MESES[m], int(d)) for d, m, a in DATA_PT.findall(t) if m in MESES]
        if len(datas) < 2:
            datas = [date(int(a), MESES[m], int(d)) for m, d, a in DATA_EN.findall(t) if m in MESES]
        if len(datas) >= 2:
            return datas[0], datas[1]
    return None


def ler(caminho, decimal=None):
    exp = exportes.ler(caminho, "google_ads", decimal=decimal, identidade=IDENTIDADE)
    if exp.erros and not exp.linhas:
        return exp
    exp.nivel = tipo_relatorio(exp)
    if "inicio" not in exp.reconhecidas:
        periodo = periodo_do_titulo(exp.preambulo)
        if periodo:
            for r in exp.linhas:
                r["inicio"], r["fim"] = periodo
        else:
            exp.avisar("alerta", "período não encontrado no export (sem coluna de data nem linha de título)")
    exportes.remover_duplicatas(exp, CHAVE, com_periodo=False)
    # Com várias linhas de total, a 1ª é a das linhas listadas ("Total: Termos de pesquisa", "Total: Campanhas").
    exportes.conferir_total(exp, ["custo", "cliques", "impressoes"], total=exp.totais[0] if exp.totais else None)
    avisar_termos_ocultos(exp)
    if "conversoes" not in exp.reconhecidas:
        exp.avisar("alerta", "export sem coluna de conversões: não dá para avaliar termo nem palavra-chave por "
                             "resultado. Conferir se a conversão está configurada (auditoria-rastreamento)")
    return exp


def avisar_termos_ocultos(exp):
    """'Total: Outros termos de pesquisa' = termos que o Google não lista. A análise por termo só cobre o resto."""
    ocultos = next((t for t in exp.totais if "outros termos" in normalizar_texto(nome(t))), None)
    if ocultos is None:
        return
    geral = next((t for t in exp.totais if t is not ocultos and t is not exp.totais[0]), None)
    if not geral or not geral.get("cliques"):
        return
    exp.avisar("alerta", f"termos não listados pelo Google: {fmt_num(ocultos.get('cliques'))} de "
                         f"{fmt_num(geral.get('cliques'))} cliques e {fmt_brl(ocultos.get('custo'))} de "
                         f"{fmt_brl(geral.get('custo'))}. Achados por termo cobrem só o restante")


def nome(r):
    return r.get("termo") or r.get("palavra_chave") or r.get("grupo") or r.get("campanha") or "?"


def ja_excluido(r):
    return normalizar_texto(r.get("status_termo") or "") in ("excluido", "excluded")


def auditar_termos(linhas, lim=None, intencao_errada=None):
    """Candidatos a negativa e alertas de amostra pequena. Toda negativa passa por revisão humana."""
    lim = lim or limiares()
    corte = lim["google_termos"]
    lista = intencao_errada
    if lista is None:
        lista = carregar_mapa("google_ads.json")["termos_intencao_errada"]["lista"]
    lista = [normalizar_texto(t) for t in lista]
    achados = []
    for r in linhas:
        if ja_excluido(r):  # já é negativa na conta
            continue
        termo = nome(r)
        custo, cliques, conv = r.get("custo"), r.get("cliques"), r.get("conversoes")
        alvo = normalizar_texto(termo)
        palavra = next((t for t in lista if f" {t} " in f" {alvo} "), None)
        if palavra:
            achados.append(Achado(
                "Intenção errada", termo, f"contém '{palavra}'; custo {fmt_brl(custo)}, {fmt_num(cliques)} cliques",
                "busca sem intenção de contratar o serviço", "corrigir",
                f"candidato a negativa '{palavra}' (frase ou exata); confirmar com Jonas antes de subir"))
            continue
        if conv == 0 and custo is not None and cliques is not None and (
                custo >= corte["custo_minimo_sem_conversao"] or cliques >= corte["cliques_minimos_sem_conversao"]):
            achados.append(Achado(
                "Custo sem conversão", termo, f"{fmt_brl(custo)} e {fmt_num(cliques)} cliques, 0 conversão",
                "termo pode não ter intenção de compra, ou a conversão não está sendo medida",
                "corrigir", "conferir a medição de conversão primeiro; se estiver ok, avaliar negativa ou ajuste "
                            "de correspondência",
                metricas.confianca(cliques, lim)[1] + " cliques"))
        elif conv and cliques is not None:
            nivel, texto = metricas.confianca(cliques, lim)
            if nivel == "baixa":
                achados.append(Achado(
                    "Amostra pequena", termo,
                    f"{fmt_num(conv, 1)} conversão(ões) em {fmt_num(cliques)} clique(s)",
                    "taxa de conversão sem base estatística: não usar como prova de que o termo funciona",
                    "manter", "manter e acumular volume antes de escalar ou concluir", texto + " cliques"))
    if linhas and all(r.get("conversoes") is None for r in linhas):
        achados.append(Achado("Sem conversão medida", "conta", "coluna de conversões vazia em todas as linhas",
                              "sem medição de conversão, otimização e diagnóstico ficam cegos",
                              "dados que faltam", "auditar a tag de conversão (auditoria-rastreamento) antes de "
                                                  "mexer em palavra-chave"))
    return achados


def custo_por_correspondencia(linhas):
    """Distribuição do custo por tipo de correspondência (informativo)."""
    total = sum(r.get("custo") or 0 for r in linhas)
    dist = {}
    for r in linhas:
        tipo = r.get("correspondencia") or "não informado"
        dist[tipo] = dist.get(tipo, 0) + (r.get("custo") or 0)
    return {k: (v, v / total * 100 if total else None) for k, v in sorted(dist.items(), key=lambda x: -x[1])}
