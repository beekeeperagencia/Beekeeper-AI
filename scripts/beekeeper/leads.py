"""Qualidade de leads: separar falha de mídia, oferta, atendimento, lead que sumiu e CRM.

Entrada: CSV ANONIMIZADO (Lead-001...), uma linha por lead. Colunas aceitas em scripts/mapeamentos/motivos_perda.json.
Coluna com nome, telefone, e-mail ou CPF bloqueia a análise: anonimizar primeiro (LGPD).
"""

import csv
import io
import statistics
from dataclasses import dataclass, field

from . import metricas
from .conhecimento import COLUNAS_PESSOAIS
from .numeros import (carregar_mapa, detectar_delimitador, eh_vazio, ler_texto, normalizar_texto,
                      parse_numero)

SIM = {"sim", "s", "yes", "y", "1", "true", "x"}
NAO = {"nao", "n", "no", "0", "false"}
ROTULOS = {"midia": "mídia (lead fora do perfil/intenção)", "oferta": "oferta (preço, condição, serviço)",
           "atendimento": "atendimento (demora, sem retorno da empresa)",
           "lead_sumiu": "lead parou de responder", "crm": "CRM/registro", "sem_motivo": "sem motivo registrado",
           "outro": "outro (motivo não classificado)"}


class DadoPessoal(ValueError):
    pass


@dataclass
class Analise:
    total: int = 0
    respondidos: int | None = None
    tempos: list = field(default_factory=list)
    qualificados: int | None = None
    orcamentos: int | None = None
    vendas: int | None = None
    motivos: dict = field(default_factory=dict)
    nao_classificados: list = field(default_factory=list)
    por_origem: dict = field(default_factory=dict)
    avisos: list = field(default_factory=list)


def booleano(valor):
    if eh_vazio(valor):
        return None
    t = normalizar_texto(valor)
    if t in SIM:
        return True
    if t in NAO:
        return False
    return None


def classificar_motivo(texto, categorias):
    if eh_vazio(texto):
        return "sem_motivo"
    t = normalizar_texto(texto)
    for categoria, palavras in categorias.items():
        if any(p in t for p in palavras):
            return categoria
    return "outro"


def ler(caminho):
    mapa = carregar_mapa("motivos_perda.json")
    texto, _ = ler_texto(caminho)
    linhas = list(csv.reader(io.StringIO(texto), delimiter=detectar_delimitador(texto.splitlines())))
    if not linhas:
        raise ValueError("arquivo vazio")
    cabecalho = [c.strip() for c in linhas[0]]
    pessoais = [c for c in cabecalho if COLUNAS_PESSOAIS.match(c)]
    if pessoais:
        raise DadoPessoal(f"colunas com dado pessoal: {', '.join(pessoais)}. Anonimizar (Lead-001) antes de analisar")
    indice = {}
    for campo, nomes in mapa["colunas"].items():
        for i, c in enumerate(cabecalho):
            if normalizar_texto(c) in [normalizar_texto(n) for n in nomes] and campo not in indice:
                indice[campo] = i
    registros = []
    for l in linhas[1:]:
        if not any(x.strip() for x in l):
            continue
        registros.append({campo: (l[i] if i < len(l) else "") for campo, i in indice.items()})
    return registros, set(indice), mapa["categorias"]


def analisar(registros, colunas, categorias):
    a = Analise(total=len(registros))
    def contar(campo):
        if campo not in colunas:
            return None
        valores = [booleano(r[campo]) for r in registros]
        if all(v is None for v in valores):
            return None
        if any(v is None for v in valores):
            a.avisos.append(f"'{campo}' vazio em {sum(v is None for v in valores)} lead(s): contado como não medido")
        return sum(1 for v in valores if v)
    a.respondidos = contar("respondeu")
    a.qualificados = contar("qualificado")
    a.orcamentos = contar("orcamento")
    a.vendas = contar("venda")
    if "tempo_resposta_min" in colunas:
        for r in registros:
            try:
                v = parse_numero(r["tempo_resposta_min"], ",")
            except ValueError:
                v = None
            if v is not None:
                a.tempos.append(v)
    if "motivo_perda" in colunas:
        for r in registros:
            if booleano(r.get("venda", "")) is True:
                continue
            cat = classificar_motivo(r["motivo_perda"], categorias)
            a.motivos[cat] = a.motivos.get(cat, 0) + 1
            if cat == "outro":
                a.nao_classificados.append(r["motivo_perda"])
    if "origem" in colunas:
        for r in registros:
            o = r["origem"] or "não informada"
            g = a.por_origem.setdefault(o, {"leads": 0, "orcamentos": 0, "vendas": 0})
            g["leads"] += 1
            g["orcamentos"] += 1 if booleano(r.get("orcamento", "")) else 0
            g["vendas"] += 1 if booleano(r.get("venda", "")) else 0
    return a


def diagnostico(a):
    """Onde está o gargalo dominante, com a regra aplicada explícita."""
    perdas = {k: v for k, v in a.motivos.items() if k not in ("sem_motivo",)}
    total_perdas = sum(a.motivos.values())
    linhas = []
    if a.respondidos is not None and a.total:
        taxa = a.respondidos / a.total * 100
        linhas.append(f"Responderam: {a.respondidos} de {a.total} ({taxa:.0f}%)")
    if a.tempos:
        linhas.append(f"Tempo da primeira resposta: mediana {statistics.median(a.tempos):.0f} min "
                      f"(n = {len(a.tempos)})")
    if total_perdas:
        sem = a.motivos.get("sem_motivo", 0)
        if sem / total_perdas > 0.5:
            linhas.append(f"Gargalo de registro: {sem} de {total_perdas} perdas sem motivo. Primeiro passo é o CRM "
                          "registrar motivo (heurística 5)")
        elif perdas:
            dominante = max(perdas, key=perdas.get)
            linhas.append(f"Motivo dominante: {ROTULOS[dominante]} ({perdas[dominante]} de {total_perdas} perdas; "
                          f"{metricas.confianca(total_perdas)[1]})")
    return linhas


def markdown(a):
    partes = [f"- Leads analisados: {a.total}"]
    partes += [f"- {l}" for l in diagnostico(a)]
    if a.motivos:
        partes.append("\n| Categoria da perda | Leads |\n|---|---|")
        partes += [f"| {ROTULOS[k]} | {v} |" for k, v in sorted(a.motivos.items(), key=lambda x: -x[1])]
    if a.nao_classificados:
        partes.append(f"\nMotivos não classificados (revisar e, se for o caso, incluir no mapeamento): "
                      f"{'; '.join(sorted(set(a.nao_classificados)))}")
    if a.por_origem:
        partes.append("\n| Origem | Leads | Orçamentos | Vendas |\n|---|---|---|---|")
        partes += [f"| {o} | {g['leads']} | {g['orcamentos']} | {g['vendas']} |" for o, g in a.por_origem.items()]
    partes += [f"- Aviso: {x}" for x in a.avisos]
    return "\n".join(partes)
