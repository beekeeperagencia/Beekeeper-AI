"""Testes do Designer: dimensões, verificação, montagem, nome SEO e render real com Edge (dados SINTÉTICOS)."""

import json
import struct
import sys
import tempfile
import unittest
import zlib
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "scripts"))

from beekeeper import arte, seo  # noqa: E402

DADOS = RAIZ / "tests" / "dados"


def png(largura, altura):
    """PNG mínimo válido (1 cor), gerado na hora."""
    def bloco(tipo, conteudo):
        return (struct.pack(">I", len(conteudo)) + tipo + conteudo
                + struct.pack(">I", zlib.crc32(tipo + conteudo) & 0xFFFFFFFF))
    linhas = b"".join(b"\x00" + b"\x00\x00\x00" * largura for _ in range(altura))
    return (b"\x89PNG\r\n\x1a\n" + bloco(b"IHDR", struct.pack(">IIBBBBB", largura, altura, 8, 2, 0, 0, 0))
            + bloco(b"IDAT", zlib.compress(linhas)) + bloco(b"IEND", b""))


def jpeg(largura, altura):
    """Cabeçalho JPEG com APP0 e SOF0 (suficiente para ler dimensões)."""
    app0 = b"\xff\xe0" + struct.pack(">H", 16) + b"JFIF\x00\x01\x01\x00\x00\x01\x00\x01\x00\x00"
    sof = b"\xff\xc0" + struct.pack(">HBHHB", 11, 8, altura, largura, 1) + b"\x01\x11\x00"
    return b"\xff\xd8" + app0 + sof + b"\xff\xd9"


class Base(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.pasta = Path(self._tmp.name)

    def arquivo(self, nome, conteudo):
        caminho = self.pasta / nome
        caminho.write_bytes(conteudo)
        return caminho


class Verificacao(Base):
    def test_dimensoes_png_e_jpeg(self):
        self.assertEqual(arte.dimensoes(self.arquivo("a.png", png(4, 3))), (4, 3))
        self.assertEqual(arte.dimensoes(self.arquivo("a.jpg", jpeg(1080, 1350))), (1080, 1350))
        with self.assertRaises(arte.ErroArte):
            arte.dimensoes(self.arquivo("a.gif", b"GIF89a"))

    def test_formato_certo_e_errado(self):
        ok = self.arquivo("revisao-freio-goiania.jpg", jpeg(1080, 1350))
        self.assertEqual(arte.verificar(ok, "feed", "Goiânia"), [])
        errado = self.arquivo("revisao-freio-goiania-story.jpg", jpeg(1080, 1350))
        problemas = arte.verificar(errado, "stories", "Goiânia")
        self.assertTrue(any(n == "erro" and "1080×1920" in m for n, m in problemas))
        self.assertTrue(any("sufixo de cidade" in m for n, m in problemas))

    def test_nome_fora_do_padrao(self):
        caminho = self.arquivo("Arte Final Ação.jpg", jpeg(1080, 566))
        self.assertTrue(any("fora do padrão SEO" in m for _, m in arte.verificar(caminho, "horizontal")))


class NomeSeo(unittest.TestCase):
    def test_nome_arquivo(self):
        self.assertEqual(seo.nome_arquivo("Alinhamento 3D", "Goiânia", "JPG"), "alinhamento-3d-goiania.jpg")
        self.assertEqual(seo.nome_arquivo("Troca de óleo em Goiânia", "Goiânia", "png"), "troca-de-oleo-em-goiania.png")
        self.assertEqual(seo.checar_nome_arquivo("alinhamento-3d-goiania.jpg", "Goiânia"), [])


class Montagem(unittest.TestCase):
    def setUp(self):
        self.dados = json.loads((DADOS / "arte_SINTETICO.json").read_text(encoding="utf-8"))

    def test_preenche_e_escapa(self):
        dados = dict(self.dados, titulo="<b>R$ 5 & R$ 20</b>")
        texto = arte.montar("post-texto", "stories", dados)
        self.assertIn("&lt;b&gt;R$ 5 &amp; R$ 20&lt;/b&gt;", texto)
        self.assertIn("height: 1920px", texto)
        self.assertNotIn("{{", texto)

    def test_campo_faltando_e_cor_invalida(self):
        sem = {k: v for k, v in self.dados.items() if k != "rodape"}
        with self.assertRaises(arte.ErroArte):
            arte.montar("post-texto", "feed", sem)
        with self.assertRaises(arte.ErroArte):
            arte.montar("post-texto", "feed", dict(self.dados, cor_fundo="amarelo"))


@unittest.skipIf(arte.edge() is None, "Microsoft Edge não encontrado")
class RenderReal(Base):
    def test_render_nos_tres_formatos(self):
        dados = json.loads((DADOS / "arte_SINTETICO.json").read_text(encoding="utf-8"))
        for formato in ("feed", "horizontal", "stories"):
            with self.subTest(formato=formato):
                html = self.pasta / f"arte-{formato}.html"
                html.write_text(arte.montar("post-texto", formato, dados), encoding="utf-8")
                saida = arte.renderizar(html, formato, self.pasta / f"favo-teste-{formato}-goiania.png")
                self.assertEqual(arte.dimensoes(saida), arte.FORMATOS[formato])
                self.assertEqual([p for p in arte.verificar(saida, formato, "Goiânia") if p[0] == "erro"], [])


if __name__ == "__main__":
    unittest.main()
