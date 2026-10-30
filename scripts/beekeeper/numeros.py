"""Números, datas e formatação de exports (formato brasileiro e americano).

Regra: célula vazia vira None ("não disponível"); "0" vira 0. Zero é diferente de ausente.
"""

import json
import re
import unicodedata
from datetime import date, datetime

from . import MAPEAMENTOS

VAZIOS = {"", "-", "--", "—", "n/a", "na", "nan", "none", "null", "não disponível"}
RUIDO = re.compile(r"r\$|brl|usd|%|\s| ", re.I)


class ErroValor(ValueError):
    pass


def eh_vazio(texto):
    return texto is None or str(texto).strip().lower() in VAZIOS


def limpar(texto):
    return RUIDO.sub("", str(texto))


def _classificar(s):
    """',' (decimal BR), '.' (decimal US), 'int' ou None (ambíguo)."""
    s = s.lstrip("-")
    if re.fullmatch(r"\d+", s):
        return "int"
    if "," in s and "." in s:
        return "," if s.rfind(",") > s.rfind(".") else "."
    sep = "," if "," in s else "."
    partes = s.split(sep)
    if len(partes) > 2:
        # 1.234.567 (BR milhar) ou 1,234,567 (US milhar): o outro separador é o decimal.
        return "." if sep == "," else ","
    if len(partes[1]) == 3:
        return None  # "1.234" pode ser mil e duzentos ou um vírgula dois
    return sep


def detectar_decimal(valores):
    """Separador decimal mais provável de uma coluna ou arquivo: ',' '.' ou None (sem evidência)."""
    votos = {",": 0, ".": 0}
    for v in valores:
        if eh_vazio(v):
            continue
        s = limpar(v)
        if not re.fullmatch(r"-?[\d.,]+", s):
            continue
        tipo = _classificar(s)
        if tipo in votos:
            votos[tipo] += 1
    if votos[","] == votos["."]:
        return None
    return "," if votos[","] > votos["."] else "."


def parse_numero(texto, decimal=","):
    """Converte texto em float. Vazio → None. Texto não numérico → ErroValor."""
    if eh_vazio(texto):
        return None
    s = limpar(texto)
    if not re.fullmatch(r"-?[\d.,]+", s):
        raise ErroValor(f"valor não numérico: {texto!r}")
    if decimal == ",":
        s = s.replace(".", "").replace(",", ".")
    else:
        s = s.replace(",", "")
    try:
        return float(s)
    except ValueError:
        raise ErroValor(f"valor não numérico: {texto!r}") from None


FORMATOS_DATA = ("%d/%m/%Y", "%Y-%m-%d", "%d/%m/%y", "%d-%m-%Y")


def parse_data(texto, formatos=FORMATOS_DATA):
    """DD/MM/AAAA ou AAAA-MM-DD. Vazio → None. MM/DD não é aceito (ambíguo)."""
    if eh_vazio(texto):
        return None
    s = str(texto).strip()
    for fmt in formatos:
        try:
            return datetime.strptime(s, fmt).date()
        except ValueError:
            continue
    raise ErroValor(f"data fora do formato DD/MM/AAAA ou AAAA-MM-DD: {texto!r}")


def normalizar_texto(texto):
    """Minúsculas, sem acento, espaços colapsados. Usado para casar cabeçalhos."""
    t = unicodedata.normalize("NFKD", str(texto)).encode("ascii", "ignore").decode("ascii")
    return re.sub(r"\s+", " ", t).strip().lower()


def _milhar(inteiro):
    return f"{inteiro:,}".replace(",", ".")


def fmt_num(valor, casas=0):
    if valor is None:
        return "não disponível"
    texto = f"{abs(valor):.{casas}f}"
    inteiro, _, frac = texto.partition(".")
    sinal = "-" if valor < 0 and float(texto) != 0 else ""
    return sinal + _milhar(int(inteiro)) + ("," + frac if frac else "")


def fmt_brl(valor):
    return "não disponível" if valor is None else "R$ " + fmt_num(valor, 2)


def fmt_pct(valor, casas=2):
    return "não disponível" if valor is None else fmt_num(valor, casas) + "%"


def fmt_data(d):
    return "não disponível" if d is None else d.strftime("%d/%m/%Y")


def carregar_mapa(nome):
    with open(MAPEAMENTOS / nome, encoding="utf-8") as f:
        return json.load(f)


def ler_texto(caminho):
    """Lê export com BOM UTF-8, UTF-16 (Google Ads) ou cp1252 (Excel antigo)."""
    with open(caminho, "rb") as f:
        dados = f.read()
    if dados.startswith((b"\xff\xfe", b"\xfe\xff")):
        return dados.decode("utf-16"), "utf-16"
    try:
        return dados.decode("utf-8-sig"), "utf-8"
    except UnicodeDecodeError:
        return dados.decode("cp1252"), "cp1252"


def detectar_delimitador(linhas):
    """Vírgula, ponto e vírgula ou tabulação, pelo cabeçalho mais provável."""
    melhor, contagem = ",", -1
    for d in (",", ";", "\t"):
        c = max((l.count(d) for l in linhas[:10]), default=0)
        if c > contagem:
            melhor, contagem = d, c
    return melhor
