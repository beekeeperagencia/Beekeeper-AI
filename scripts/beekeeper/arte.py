"""Designer: montar arte a partir de modelo HTML, renderizar em PNG (Edge headless) e verificar formato.

Qualidade digital se confere em pixels e peso do arquivo, não em dpi (playbook estilo-conteudo).
Render usa o Microsoft Edge já instalado no Windows (nenhuma instalação). Fontes: as instaladas no sistema;
fonte ausente cai no fallback e muda a arte, por isso a verificação visual continua obrigatória.
"""

import html
import re
import shutil
import struct
import subprocess
from pathlib import Path

from . import RAIZ

FORMATOS = {"feed": (1080, 1350), "horizontal": (1080, 566), "stories": (1080, 1920), "quadrado": (1080, 1080)}
PESO_MAXIMO_MB = 30  # limite de imagem do Meta Ads (a validar na central de ajuda vigente)
MODELOS = RAIZ / "templates" / "arte"
EDGE = [Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
        Path(r"C:\Program Files\Microsoft\Edge\Application\msedge.exe")]
CAMPO = re.compile(r"\{\{(\w+)\}\}")
COR = re.compile(r"^#[0-9a-fA-F]{6}$")


class ErroArte(ValueError):
    pass


def dimensoes(caminho):
    """(largura, altura) de PNG ou JPEG lendo o cabeçalho (biblioteca padrão)."""
    dados = Path(caminho).read_bytes()
    if dados[:8] == b"\x89PNG\r\n\x1a\n":
        return struct.unpack(">II", dados[16:24])
    if dados[:2] == b"\xff\xd8":
        i = 2
        while i < len(dados) - 9:
            if dados[i] != 0xFF:
                i += 1
                continue
            marcador = dados[i + 1]
            if marcador in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
                altura, largura = struct.unpack(">HH", dados[i + 5:i + 9])
                return largura, altura
            tamanho = struct.unpack(">H", dados[i + 2:i + 4])[0]
            i += 2 + tamanho
        raise ErroArte("JPEG sem marcador de dimensão")
    raise ErroArte("formato não suportado (use PNG ou JPEG)")


def verificar(caminho, formato, cidade=None):
    """Lista de (nível, mensagem). Vazia = ok."""
    from .seo import checar_nome_arquivo
    problemas = []
    if formato not in FORMATOS:
        return [("erro", f"formato '{formato}' desconhecido ({', '.join(FORMATOS)})")]
    try:
        largura, altura = dimensoes(caminho)
    except ErroArte as erro:
        return [("erro", str(erro))]
    esperado = FORMATOS[formato]
    if (largura, altura) != esperado:
        problemas.append(("erro", f"{largura}×{altura} px; {formato} pede {esperado[0]}×{esperado[1]} px"))
    peso = Path(caminho).stat().st_size / 1024 / 1024
    if peso > PESO_MAXIMO_MB:
        problemas.append(("erro", f"{peso:.1f} MB; acima de {PESO_MAXIMO_MB} MB"))
    problemas += [("alerta", m) for m in checar_nome_arquivo(Path(caminho).name, cidade)]
    return problemas


def validar_dados(dados):
    for chave in ("cor_fundo", "cor_texto", "cor_destaque"):
        if chave in dados and not COR.match(str(dados[chave])):
            raise ErroArte(f"{chave} deve ser hexadecimal #RRGGBB (veio {dados[chave]!r}): cor sai do marca.md do cliente")


def montar(modelo, formato, dados):
    """HTML final: campos {{...}} preenchidos (texto escapado). Campo sem valor é erro (arte incompleta)."""
    if formato not in FORMATOS:
        raise ErroArte(f"formato '{formato}' desconhecido")
    validar_dados(dados)
    texto = (MODELOS / f"{modelo}.html").read_text(encoding="utf-8")
    valores = {k: html.escape(str(v)) for k, v in dados.items()}
    valores["largura"], valores["altura"] = map(str, FORMATOS[formato])
    faltam = sorted({c for c in CAMPO.findall(texto) if c not in valores})
    if faltam:
        raise ErroArte(f"campos sem valor: {', '.join(faltam)}")
    return CAMPO.sub(lambda m: valores[m.group(1)], texto)


def edge():
    for caminho in EDGE:
        if caminho.exists():
            return caminho
    achado = shutil.which("msedge")
    return Path(achado) if achado else None


def renderizar(arquivo_html, formato, saida, tempo=60):
    """PNG no tamanho exato do formato. Retorna o caminho da saída."""
    navegador = edge()
    if navegador is None:
        raise ErroArte("Microsoft Edge não encontrado: render indisponível")
    largura, altura = FORMATOS[formato]
    saida = Path(saida).resolve()
    if saida.exists():
        raise ErroArte(f"{saida} já existe: não sobrescrevo")
    saida.parent.mkdir(parents=True, exist_ok=True)
    comando = [str(navegador), "--headless", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
               f"--window-size={largura},{altura}", f"--screenshot={saida}",
               Path(arquivo_html).resolve().as_uri()]
    subprocess.run(comando, capture_output=True, timeout=tempo)
    if not saida.exists():
        raise ErroArte("o Edge não gerou o PNG")
    return saida
