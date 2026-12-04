"""Leitura genérica de exports CSV de plataformas de anúncio.

O mapeamento de cabeçalhos fica em scripts/mapeamentos/<fonte>.json (editável, não fixo no código).
Trata: cabeçalho PT/EN, linhas de título antes do cabeçalho, números BR/US, datas, vazios,
linhas de total, duplicatas e períodos sobrepostos.
"""

import csv
import io
import re
from dataclasses import dataclass, field

from .numeros import (ErroValor, carregar_mapa, detectar_decimal, detectar_delimitador, eh_vazio,
                      ler_texto, normalizar_texto, parse_data, parse_numero)

NIVEIS = ("info", "alerta", "erro")


@dataclass
class Aviso:
    nivel: str
    mensagem: str

    def __str__(self):
        return f"[{self.nivel}] {self.mensagem}"


@dataclass
class Export:
    arquivo: str
    fonte: str
    linhas: list = field(default_factory=list)
    totais: list = field(default_factory=list)
    avisos: list = field(default_factory=list)
    reconhecidas: dict = field(default_factory=dict)  # campo -> cabeçalho original
    ignoradas: list = field(default_factory=list)
    decimal: str = ","
    codificacao: str = "utf-8"
    nivel: str = ""
    preambulo: list = field(default_factory=list)
    detalhado: list = field(default_factory=list)  # linhas por faixa (idade, sexo...) antes da consolidação

    def avisar(self, nivel, mensagem):
        self.avisos.append(Aviso(nivel, mensagem))

    @property
    def erros(self):
        return [a for a in self.avisos if a.nivel == "erro"]


def indice_cabecalhos(mapa):
    indice = {}
    for campo, nomes in mapa["colunas"].items():
        for nome in nomes:
            indice[normalizar_texto(nome)] = campo
    return indice


def achar_cabecalho(linhas_csv, indice, minimo=2):
    """Posição da primeira linha com pelo menos `minimo` cabeçalhos conhecidos (pula título e período)."""
    for i, linha in enumerate(linhas_csv[:20]):
        conhecidos = sum(1 for c in linha if normalizar_texto(c) in indice)
        if conhecidos >= minimo:
            return i
    return None


def eh_total(registro, campos_texto, padroes):
    textos = [registro.get(c) for c in campos_texto if c in registro]
    preenchidos = [t for t in textos if t]
    if not preenchidos:
        return True
    primeiro = normalizar_texto(preenchidos[0])
    return any(primeiro == p or primeiro.startswith(p + ":") or primeiro.startswith(p + " ") for p in padroes)


def ler(caminho, fonte, decimal=None, identidade=("campanha",)):
    """Lê um export. `identidade` são os campos de texto que identificam a linha."""
    mapa = carregar_mapa(f"{fonte}.json")
    indice = indice_cabecalhos(mapa)
    texto, codificacao = ler_texto(caminho)
    linhas_texto = texto.splitlines()
    delim = detectar_delimitador(linhas_texto)
    linhas_csv = list(csv.reader(io.StringIO(texto), delimiter=delim))
    exp = Export(arquivo=str(caminho), fonte=fonte, codificacao=codificacao)

    pos = achar_cabecalho(linhas_csv, indice)
    if pos is None:
        exp.avisar("erro", "cabeçalho não reconhecido: nenhum nome de coluna do mapeamento encontrado "
                           f"(scripts/mapeamentos/{fonte}.json)")
        return exp
    if pos > 0:
        exp.preambulo = [" ".join(l) for l in linhas_csv[:pos]]
        exp.avisar("info", f"{pos} linha(s) de título antes do cabeçalho ignorada(s)")
    cabecalho = linhas_csv[pos]
    colunas = {}
    for i, nome in enumerate(cabecalho):
        campo = indice.get(normalizar_texto(nome))
        if campo and campo not in exp.reconhecidas:
            colunas[i] = campo
            exp.reconhecidas[campo] = nome
        elif nome.strip():
            exp.ignoradas.append(nome)

    tipos = mapa["tipos"]
    dados = [l for l in linhas_csv[pos + 1:] if any(c.strip() for c in l)]
    numericos = [l[i] for l in dados for i, c in colunas.items() if c in tipos["numero"] and i < len(l)]
    if decimal is None:
        decimal = detectar_decimal(numericos)
        if decimal is None:
            decimal = mapa.get("decimal_padrao", ",")
            if any(re.search(r"[.,]", v) for v in numericos):
                exp.avisar("alerta", f"separador decimal ambíguo no arquivo; usado '{decimal}'. Conferir um valor "
                                     "na plataforma antes de usar os números")
    exp.decimal = decimal

    for n, linha in enumerate(dados, start=pos + 2):
        registro = {"_linha": n}
        for i, campo in colunas.items():
            bruto = linha[i] if i < len(linha) else ""
            try:
                if campo in tipos["numero"]:
                    registro[campo] = parse_numero(bruto, decimal)
                elif campo in tipos["data"]:
                    registro[campo] = parse_data(bruto)
                else:
                    registro[campo] = None if eh_vazio(bruto) else bruto.strip()
            except ErroValor as erro:
                registro[campo] = None
                exp.avisar("erro", f"linha {n}, coluna '{exp.reconhecidas[campo]}': {erro}")
        if eh_total(registro, [c for c in identidade if c in exp.reconhecidas], mapa.get("linha_total", [])):
            exp.totais.append(registro)
        else:
            exp.linhas.append(registro)
    if exp.totais:
        exp.avisar("info", f"{len(exp.totais)} linha(s) de total separada(s) dos dados")
    return exp


def chave(registro, identidade):
    return tuple(registro.get(c) for c in identidade)


def remover_duplicatas(exp, identidade, com_periodo=True):
    """Duplicata exata é removida; mesma chave com valores diferentes vira erro (conflito)."""
    vistos = {}
    unicas = []
    for r in exp.linhas:
        k = chave(r, identidade) + ((r.get("inicio"), r.get("fim")) if com_periodo else ())
        conteudo = {c: v for c, v in r.items() if not c.startswith("_")}
        if k in vistos:
            if vistos[k][1] == conteudo:
                exp.avisar("alerta", f"linha {r['_linha']} duplicada da linha {vistos[k][0]['_linha']}: removida")
                continue
            exp.avisar("erro", f"linhas {vistos[k][0]['_linha']} e {r['_linha']}: mesma entidade e período com "
                               "valores diferentes. Exports de momentos diferentes? Não somar até resolver")
            continue
        vistos[k] = (r, conteudo)
        unicas.append(r)
    exp.linhas = unicas


def sobreposicoes(registros, identidade):
    """Pares da mesma entidade com períodos diferentes que se sobrepõem (somar duplicaria valores)."""
    por_entidade = {}
    for r in registros:
        if r.get("inicio") and r.get("fim"):
            por_entidade.setdefault(chave(r, identidade), []).append(r)
    achados = []
    for k, lista in por_entidade.items():
        lista.sort(key=lambda r: (r["inicio"], r["fim"]))
        for i, a in enumerate(lista):
            for b in lista[i + 1:]:
                mesmo = (a["inicio"], a["fim"]) == (b["inicio"], b["fim"])
                if not mesmo and b["inicio"] <= a["fim"]:
                    achados.append((k, a, b))
    return achados


def periodo(registros):
    inicios = [r["inicio"] for r in registros if r.get("inicio")]
    fins = [r["fim"] for r in registros if r.get("fim")]
    return (min(inicios) if inicios else None, max(fins) if fins else None)


def conferir_total(exp, campos, tolerancia=0.005, total=None):
    """Compara a soma das linhas com a linha de total do próprio export (ou com `total`, se informado)."""
    if total is None:
        if len(exp.totais) != 1:
            return
        total = exp.totais[0]
    for campo in campos:
        esperado = total.get(campo)
        valores = [r.get(campo) for r in exp.linhas]
        if esperado is None or any(v is None for v in valores):
            continue
        soma = sum(valores)
        if abs(soma - esperado) > max(tolerancia * abs(esperado), 0.01):
            exp.avisar("alerta", f"soma de '{campo}' nas linhas ({soma:.2f}) difere do total do export "
                                 f"({esperado:.2f}): filtro, linhas ocultas ou nível misturado")
