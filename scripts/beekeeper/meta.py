"""Exports do Gerenciador de Anúncios da Meta."""

from . import exportes
from .numeros import normalizar_texto

IDENTIDADE = ("campanha", "conjunto", "anuncio")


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


def ler(caminho, decimal=None):
    exp = exportes.ler(caminho, "meta_ads", decimal=decimal, identidade=IDENTIDADE)
    if exp.erros and not exp.linhas:
        return exp
    exp.nivel = nivel(exp)
    exportes.remover_duplicatas(exp, IDENTIDADE)
    exportes.conferir_total(exp, ["valor_usado", "impressoes", "cliques_link", "resultados"])
    conferir_coerencia(exp)
    conferir_indicadores(exp)
    if "inicio" not in exp.reconhecidas:
        exp.avisar("alerta", "export sem colunas de período (Início/Término dos relatórios): "
                             "impossível checar sobreposição")
    if "cliques_link" not in exp.reconhecidas and "ctr_todos" in exp.reconhecidas:
        exp.avisar("alerta", "só há CTR (todos): não usar como CTR de link")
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
    exportes.remover_duplicatas(base, IDENTIDADE)
    for k, a, b in exportes.sobreposicoes(base.linhas, IDENTIDADE):
        nome = " / ".join(x for x in k if x)
        base.avisar("erro", f"período sobreposto em '{nome}': {a['inicio']}–{a['fim']} e {b['inicio']}–{b['fim']}. "
                            "Somar duplicaria valores; usar um período só")
    return base
