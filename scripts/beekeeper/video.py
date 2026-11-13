"""Editor de Vídeo: legenda SRT, validação de SRT e plano de comandos ffmpeg.

ffmpeg 9.0.2 instalado em 12/11/2026 (winget, aprovado pelo Jonas; docs/ENVIRONMENT.md). Os comandos são gerados
como texto para revisão; nada aqui executa ffmpeg. Executar só depois de conferir o plano.
Tempos de legenda gerados a partir do roteiro são ESTIMADOS (palavras por segundo); o ajuste fino vem da
transcrição do vídeo real.
"""

import re
from dataclasses import dataclass

from .conteudo import PARTES_ROTEIRO, blocos_roteiro

LIMITES = {
    "caracteres_linha": 42,     # padrão usual de legenda (a validar com o padrão visual do Breno)
    "linhas": 2,
    "cps_maximo": 17,           # caracteres por segundo confortáveis de leitura
    "duracao_minima": 0.8,
    "duracao_maxima": 7.0,
    "palavras_por_segundo": 2.5,
}
FORMATOS_VIDEO = {"9:16": (1080, 1920), "4:5": (1080, 1350), "1:1": (1080, 1080), "16:9": (1920, 1080)}
TEMPO = re.compile(r"(\d{2}):(\d{2}):(\d{2}),(\d{3})")


@dataclass
class Legenda:
    indice: int
    inicio: float
    fim: float
    linhas: list


def fmt_tempo(segundos):
    ms = round(segundos * 1000)
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"


def ler_tempo(texto):
    m = TEMPO.fullmatch(texto.strip())
    if not m:
        raise ValueError(f"tempo inválido: {texto!r}")
    h, mi, s, ms = map(int, m.groups())
    return h * 3600 + mi * 60 + s + ms / 1000


def quebrar(frase, largura):
    """Quebra uma frase em linhas de até `largura` caracteres, sem cortar palavra."""
    linhas, atual = [], ""
    for palavra in frase.split():
        candidato = f"{atual} {palavra}".strip()
        if len(candidato) <= largura or not atual:
            atual = candidato
        else:
            linhas.append(atual)
            atual = palavra
    if atual:
        linhas.append(atual)
    return linhas


def fala_do_roteiro(texto):
    blocos = blocos_roteiro(texto)
    partes = [blocos[p] for p in PARTES_ROTEIRO if p in blocos]
    fala = " ".join(partes) if partes else texto
    return re.sub(r"\s+", " ", fala).strip()


def srt_de_texto(fala, wps=None, inicio=0.0, limites=LIMITES):
    """Legendas com tempo estimado: cada bloco tem até 2 linhas de 42 caracteres."""
    wps = wps or limites["palavras_por_segundo"]
    frases = [f.strip() for f in re.split(r"(?<=[.!?])\s+", fala) if f.strip()]
    legendas, t = [], inicio
    for frase in frases:
        linhas = quebrar(frase, limites["caracteres_linha"])
        for i in range(0, len(linhas), limites["linhas"]):
            grupo = linhas[i:i + limites["linhas"]]
            n_palavras = sum(len(l.split()) for l in grupo)
            duracao = max(n_palavras / wps, limites["duracao_minima"])
            legendas.append(Legenda(len(legendas) + 1, t, t + duracao, grupo))
            t += duracao
    return legendas


def para_srt(legendas):
    blocos = [f"{l.indice}\n{fmt_tempo(l.inicio)} --> {fmt_tempo(l.fim)}\n" + "\n".join(l.linhas)
              for l in legendas]
    return "\n\n".join(blocos) + "\n"


def ler_srt(texto):
    legendas = []
    for bloco in re.split(r"\n\s*\n", texto.strip().replace("\r\n", "\n")):
        linhas = bloco.split("\n")
        if len(linhas) < 3 or "-->" not in linhas[1]:
            raise ValueError(f"bloco SRT inválido: {bloco[:40]!r}")
        a, b = linhas[1].split("-->")
        legendas.append(Legenda(int(linhas[0]), ler_tempo(a), ler_tempo(b), linhas[2:]))
    return legendas


def validar_srt(legendas, limites=LIMITES):
    """Lista de (nível, mensagem)."""
    problemas = []
    for i, l in enumerate(legendas):
        if l.indice != i + 1:
            problemas.append(("erro", f"legenda {l.indice}: numeração fora de sequência (esperado {i + 1})"))
        duracao = l.fim - l.inicio
        if duracao <= 0:
            problemas.append(("erro", f"legenda {l.indice}: fim antes do início"))
            continue
        if i and l.inicio < legendas[i - 1].fim:
            problemas.append(("erro", f"legenda {l.indice}: sobrepõe a anterior"))
        if len(l.linhas) > limites["linhas"]:
            problemas.append(("erro", f"legenda {l.indice}: {len(l.linhas)} linhas (máximo {limites['linhas']})"))
        for linha in l.linhas:
            if len(linha) > limites["caracteres_linha"]:
                problemas.append(("alerta", f"legenda {l.indice}: linha com {len(linha)} caracteres "
                                            f"(até {limites['caracteres_linha']})"))
        cps = sum(len(x) for x in l.linhas) / duracao
        if cps > limites["cps_maximo"]:
            problemas.append(("alerta", f"legenda {l.indice}: {cps:.0f} caracteres/s (até {limites['cps_maximo']})"))
        if duracao < limites["duracao_minima"]:
            problemas.append(("alerta", f"legenda {l.indice}: {duracao:.2f} s na tela"))
        if duracao > limites["duracao_maxima"]:
            problemas.append(("alerta", f"legenda {l.indice}: {duracao:.1f} s na tela; dividir"))
    return problemas


def caminho_filtro(caminho):
    """Caminho para o filtro subtitles do ffmpeg no Windows: barras normais e ':' escapado."""
    return str(caminho).replace("\\", "/").replace(":", r"\:").replace("'", r"\'")


def pasta_fontes_usuario(fonte="Montserrat"):
    """Pasta de fontes instaladas só para o usuário no Windows, se tiver a fonte pedida.

    O ffmpeg (libass) não enxerga fontes instaladas por usuário: sem `fontsdir`, a legenda sai em fonte
    padrão (conferido em 12/11/2026 com a Montserrat).
    """
    import os
    from pathlib import Path
    base = os.environ.get("LOCALAPPDATA")
    if not base:
        return None
    pasta = Path(base) / "Microsoft" / "Windows" / "Fonts"
    if pasta.is_dir() and any(pasta.glob(f"{fonte.replace(' ', '')}*")):
        return pasta
    return None


def plano_ffmpeg(entrada, saida_base, formato="9:16", legenda=None, logo=None, loudnorm=True,
                 fonte="Montserrat", lufs=-14, pasta_fontes="auto"):
    """Comando ffmpeg (texto) para reenquadrar ao centro, legendar, aplicar logo e normalizar áudio.

    `pasta_fontes`: "auto" procura a fonte nas fontes do usuário; None não indica pasta; ou um caminho.
    """
    if formato not in FORMATOS_VIDEO:
        raise ValueError(f"formato '{formato}' desconhecido ({', '.join(FORMATOS_VIDEO)})")
    largura, altura = FORMATOS_VIDEO[formato]
    a, b = map(int, formato.split(":"))
    crop = f"crop='min(iw,ih*{a}/{b})':'min(ih,iw*{b}/{a})'"
    cadeia = [crop, f"scale={largura}:{altura}", "setsar=1"]
    if legenda:
        estilo = f"FontName={fonte},FontSize=14,Outline=2,MarginV=60"
        if pasta_fontes == "auto":
            pasta_fontes = pasta_fontes_usuario(fonte)
        fontsdir = f":fontsdir='{caminho_filtro(pasta_fontes)}'" if pasta_fontes else ""
        cadeia.append(f"subtitles='{caminho_filtro(legenda)}'{fontsdir}:force_style='{estilo}'")
    entradas = [f'-i "{entrada}"']
    if logo:
        entradas.append(f'-i "{logo}"')
        grafo = f"[0:v]{','.join(cadeia)}[base];[1:v]scale=-1:120[logo];[base][logo]overlay=W-w-48:48[v]"
        video = f'-filter_complex "{grafo}" -map "[v]" -map 0:a?'
    else:
        video = f'-vf "{",".join(cadeia)}"'
    audio = f'-af "loudnorm=I={lufs}:TP=-1.5:LRA=11"' if loudnorm else ""
    sufixo = formato.replace(":", "x")
    saida = f"{saida_base}-{sufixo}.mp4"
    partes = ["ffmpeg -n", *entradas, video, audio,
              "-c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart",
              f'"{saida}"']
    return " ".join(p for p in partes if p)
