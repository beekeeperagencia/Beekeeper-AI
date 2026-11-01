"""Exports do Gerenciador de Anúncios da Meta."""

from . import exportes
from .numeros import carregar_mapa, normalizar_texto

IDENTIDADE = ("campanha", "conjunto", "anuncio")
DETALHES_QUE_SEPARAM_PESSOAS = ("idade", "sexo", "regiao")


def nivel(exp):
    for campo, nome in (("anuncio", "anúncio"), ("conjunto", "conjunto"), ("campanha", "campanha")):
        if campo in exp.reconhecidas:
            return nome
    return "conta"


def conferir_coerencia(exp, tolerancia_pct=0.05):
    """CTR e CPC informados pela plataforma x calculados. Diferença grande indica coluna trocada."""
    for r in exp.linhas:
        impr, cliques, valor = r.get("impressoes"), r.get("cliques_link"), r.get("valor_usado")
        ctr = r.get("ctr_link")
        if ctr is not None and impr and cliques is not None:
            calc = cliques / impr * 100
            if abs(calc - ctr) > max(tolerancia_pct * max(ctr, calc), 0.02):
                exp.avisar("alerta", f"linha {r['_linha']}: CTR de link informado {ctr:.2f}% x calculado "
                                     f"{calc:.2f}% (cliques no link ÷ impressões). Conferir coluna e tipo de CTR")
        cpc = r.get("cpc_link")
        if cpc is not None and cliques and valor is not None:
            calc = valor / cliques
            if abs(calc - cpc) > max(tolerancia_pct * max(cpc, calc), 0.02):
                exp.avisar("alerta", f"linha {r['_linha']}: CPC de link informado {cpc:.2f} x calculado {calc:.2f}")


def conferir_indicadores(exp):
    tipos = {normalizar_texto(r["indicador_resultado"]) for r in exp.linhas if r.get("indicador_resultado")}
    if len(tipos) > 1:
        exp.avisar("alerta", f"'Resultados' mistura {len(tipos)} tipos de resultado ({', '.join(sorted(tipos))}): "
                             "não somar resultados nem comparar custo por resultado entre esses tipos")
    elif "resultados" in exp.reconhecidas and "indicador_resultado" not in exp.reconhecidas:
        exp.avisar("info", "export sem a coluna 'Indicador de resultados': o tipo de resultado não está declarado")


def campos_detalhamento(exp):
    return tuple(c for c in carregar_mapa("meta_ads.json").get("detalhamento", []) if c in exp.reconhecidas)


def _ponderada(partes, campo):
    """Taxa informada pela plataforma (CTR) ponderada por impressões. Faixa com taxa vazia conta como sem clique.

    Retorna (taxa ou None, faixas vazias). None se faltarem impressões ou se todas as faixas vierem vazias.
    """
    if any(p.get("impressoes") is None for p in partes):
        return None, 0
    presentes = [p for p in partes if p.get(campo) is not None]
    impr = sum(p["impressoes"] for p in partes)
    if not presentes or not impr:
        return None, 0
    return sum(p[campo] * p["impressoes"] for p in presentes) / impr, len(partes) - len(presentes)


def consolidar_detalhamento(exp, detalhes):
    """Junta as linhas por faixa (idade, sexo...) numa linha por anúncio e período; originais em exp.detalhado.

    O Meta deixa 'Resultados' e CTR vazios na faixa sem evento: a consolidação trata esse vazio como zero e avisa
    quantas faixas vieram vazias (premissa a validar no Gerenciador). Se todas vierem vazias, fica None.
    Alcance só é somado quando o detalhamento separa pessoas (idade, sexo, região).
    """
    exp.detalhado = exp.linhas
    grupos = {}
    for r in exp.linhas:
        grupos.setdefault(exportes.chave(r, IDENTIDADE) + (r.get("inicio"), r.get("fim")), []).append(r)
    somaveis = list(carregar_mapa("meta_ads.json")["somaveis"])
    if set(detalhes) <= set(DETALHES_QUE_SEPARAM_PESSOAS):
        somaveis.append("alcance")
    vazias = {}
    linhas = []
    for partes in grupos.values():
        r = {"_linha": partes[0]["_linha"], "_n_faixas": len(partes)}
        for c in IDENTIDADE + ("inicio", "fim"):
            if c in partes[0]:
                r[c] = partes[0][c]
        for c in ("veiculacao", "indicador_resultado"):
            valores = sorted({p[c] for p in partes if p.get(c)})
            if c in exp.reconhecidas:
                r[c] = ", ".join(valores) if valores else None
        for c in somaveis:
            if c not in exp.reconhecidas:
                continue
            valores = [p.get(c) for p in partes]
            presentes = [v for v in valores if v is not None]
            r[c] = sum(presentes) if presentes else None
            if presentes and len(presentes) < len(valores):
                vazias[c] = vazias.get(c, 0) + len(valores) - len(presentes)
        if "alcance" not in somaveis:
            r["alcance"], r["_alcance_nao_somavel"] = None, True
        for c in ("ctr_link", "ctr_todos"):
            if c in exp.reconhecidas:
                r[c], n = _ponderada(partes, c)
                if n:
                    vazias[c] = vazias.get(c, 0) + n
        linhas.append(r)
    exp.linhas = linhas
    exp.avisar("info", f"detalhamento por {', '.join(detalhes)}: {len(exp.detalhado)} linha(s) consolidadas em "
                       f"{len(linhas)} por anúncio e período (faixas em exp.detalhado)")
    for c, n in vazias.items():
        exp.avisar("alerta", f"'{exp.reconhecidas[c]}' vazio em {n} de {len(exp.detalhado)} faixa(s) de anúncios com "
                             "algum valor: vazio tratado como zero na consolidação (o Meta deixa vazio quando não "
                             "houve evento). Conferir o total no Gerenciador antes de usar")


def ler(caminho, decimal=None):
    exp = exportes.ler(caminho, "meta_ads", decimal=decimal, identidade=IDENTIDADE)
    if exp.erros and not exp.linhas:
        return exp
    exp.nivel = nivel(exp)
    detalhes = campos_detalhamento(exp)
    exportes.remover_duplicatas(exp, IDENTIDADE + detalhes)
    exportes.conferir_total(exp, ["valor_usado", "impressoes", "cliques_link", "resultados"])
    conferir_coerencia(exp)
    conferir_indicadores(exp)
    if detalhes:
        consolidar_detalhamento(exp, detalhes)
    if "inicio" not in exp.reconhecidas:
        exp.avisar("alerta", "export sem colunas de período (Início/Término dos relatórios): "
                             "impossível checar sobreposição")
    if "inicio_veiculacao" not in exp.reconhecidas:
        exp.avisar("alerta", "export sem 'Início' da campanha ou do conjunto: o período do relatório não é o de "
                             "veiculação. Antes de concluir subentrega ou calcular gasto por dia, confirmar a data "
                             "de início e os dias com veiculação com o Jonas (H11)")
    if "cliques_link" not in exp.reconhecidas and "ctr_link" in exp.reconhecidas:
        exp.avisar("alerta", "export sem 'Cliques no link': CTR e CPC de link só como informados pela plataforma "
                             "(não recalculáveis). Incluir a coluna no próximo export")
    elif "cliques_link" not in exp.reconhecidas and "ctr_todos" in exp.reconhecidas:
        exp.avisar("alerta", "só há CTR (todos): não usar como CTR de link")
    if "campanha" not in exp.reconhecidas and exp.nivel != "conta":
        exp.avisar("info", "export sem 'Nome da campanha': achados identificados só por conjunto e anúncio")
    return exp


def combinar(exportacoes):
    """Junta exports do mesmo cliente checando duplicatas e sobreposição entre arquivos."""
    if not exportacoes:
        raise ValueError("nenhum export")
    base = exportes.Export(arquivo=" + ".join(e.arquivo for e in exportacoes), fonte="meta_ads")
    niveis = {e.nivel for e in exportacoes}
    if len(niveis) > 1:
        base.avisar("erro", f"exports em níveis diferentes ({', '.join(sorted(niveis))}): somar duplicaria valores")
    base.nivel = exportacoes[0].nivel
    for e in exportacoes:
        base.reconhecidas.update(e.reconhecidas)
        base.avisos.extend(exportes.Aviso(a.nivel, f"{e.arquivo}: {a.mensagem}") for a in e.avisos)
        base.linhas.extend(e.linhas)
        base.detalhado.extend(e.detalhado)
    exportes.remover_duplicatas(base, IDENTIDADE)
    for k, a, b in exportes.sobreposicoes(base.linhas, IDENTIDADE):
        nome = " / ".join(x for x in k if x)
        base.avisar("erro", f"período sobreposto em '{nome}': {a['inicio']}–{a['fim']} e {b['inicio']}–{b['fim']}. "
                            "Somar duplicaria valores; usar um período só")
    return base
