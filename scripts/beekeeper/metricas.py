"""Métricas com fórmula e denominador explícitos (contrato de qualidade, briefing seção 7).

Toda métrica derivada carrega: valor (ou None), fórmula, numerador, denominador e motivo quando ausente.
Alcance não é somável entre linhas (pessoas se repetem): no agregado, alcance e frequência ficam ausentes.
"""

from dataclasses import dataclass

from .numeros import carregar_mapa

SOMAVEIS = ("valor_usado", "resultados", "impressoes", "cliques_link", "conversas", "leads",
            "custo", "cliques", "conversoes")  # os três últimos: Google Ads


@dataclass
class Metrica:
    nome: str
    valor: float | None
    formula: str
    numerador: float | None
    denominador: float | None
    motivo: str = ""

    @property
    def disponivel(self):
        return self.valor is not None


def razao(nome, formula, num, den, fator=1.0):
    if num is None or den is None:
        return Metrica(nome, None, formula, num, den, "não disponível: dado ausente")
    if den == 0:
        return Metrica(nome, None, formula, num, den, "não calculável: denominador zero")
    return Metrica(nome, num / den * fator, formula, num, den)


def derivadas(r):
    """Métricas calculadas a partir das colunas brutas de uma linha (ou agregado)."""
    m = {
        "ctr_link": razao("CTR de link", "cliques no link ÷ impressões × 100", r.get("cliques_link"),
                          r.get("impressoes"), 100),
        "cpc_link": razao("CPC de link", "valor usado ÷ cliques no link", r.get("valor_usado"), r.get("cliques_link")),
        "cpm": razao("CPM", "valor usado ÷ impressões × 1.000", r.get("valor_usado"), r.get("impressoes"), 1000),
        "custo_resultado": razao("Custo por resultado", "valor usado ÷ resultados", r.get("valor_usado"),
                                 r.get("resultados")),
        "frequencia": razao("Frequência", "impressões ÷ alcance", r.get("impressoes"), r.get("alcance")),
    }
    if r.get("_alcance_nao_somavel"):
        m["frequencia"] = Metrica("Frequência", None, "impressões ÷ alcance", r.get("impressoes"), None,
                                  "não disponível: alcance não é somável entre linhas")
    return m


def agregar(linhas, por=None):
    """Soma campos somáveis. `por`: campo de agrupamento (ex.: 'campanha') ou None para total."""
    grupos = {}
    for r in linhas:
        k = r.get(por) if por else "total"
        g = grupos.setdefault(k, {"_n_linhas": 0})
        if por:
            g[por] = k
        g["_n_linhas"] += 1
        for c in SOMAVEIS:
            v = r.get(c)
            if c not in r:
                continue
            if v is None:
                g.setdefault("_ausentes", set()).add(c)
            g[c] = (g.get(c) or 0) + (v or 0) if v is not None else g.get(c)
        g["alcance"] = r.get("alcance") if g["_n_linhas"] == 1 else None
    for g in grupos.values():
        for c in g.pop("_ausentes", set()):
            g[c] = None  # parte das linhas sem dado: soma parcial seria enganosa
        if g["_n_linhas"] > 1:
            g["_alcance_nao_somavel"] = True
    return list(grupos.values())


def confianca(n, limiares=None):
    """Grau de confiança pelo tamanho da amostra (heurística 9). Retorna (nível, texto com n)."""
    lim = (limiares or carregar_mapa("limiares.json"))["confianca"]
    if n is None:
        return "não disponível", "n não disponível"
    n = int(n)
    if n < lim["baixa_abaixo_de"]:
        nivel = "baixa"
    elif n < lim["media_abaixo_de"]:
        nivel = "média"
    else:
        nivel = "alta"
    return nivel, f"confiança {nivel} (n = {n})"
