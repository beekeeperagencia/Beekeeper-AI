"""Testes do Editor de Vídeo: SRT a partir de roteiro, validação de SRT e plano ffmpeg (dados SINTÉTICOS).

Os comandos são testados como texto. Execução real conferida à mão em 12/11/2026 (ffmpeg 9.0.2): 9:16 e 4:5
com legenda e loudnorm.
"""

import sys
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "scripts"))

from beekeeper import video  # noqa: E402

DADOS = RAIZ / "tests" / "dados"


class Srt(unittest.TestCase):
    def setUp(self):
        self.fala = video.fala_do_roteiro((DADOS / "roteiro_SINTETICO.md").read_text(encoding="utf-8"))

    def test_fala_sem_titulos(self):
        self.assertTrue(self.fala.startswith("Eu atendo todo dia"))
        self.assertNotIn("##", self.fala)

    def test_gera_srt_valido(self):
        legendas = video.srt_de_texto(self.fala)
        self.assertEqual([p for p in video.validar_srt(legendas) if p[0] == "erro"], [])
        for l in legendas:
            self.assertLessEqual(len(l.linhas), 2)
            self.assertTrue(all(len(x) <= 42 for x in l.linhas))
        # 2,5 palavras/s: duração total ≈ palavras ÷ 2,5 (mínimo por legenda pode somar um pouco)
        palavras = len(self.fala.split())
        self.assertAlmostEqual(legendas[-1].fim, palavras / 2.5, delta=3)

    def test_ida_e_volta(self):
        legendas = video.srt_de_texto(self.fala)
        relidas = video.ler_srt(video.para_srt(legendas))
        self.assertEqual([(l.indice, l.linhas) for l in relidas], [(l.indice, l.linhas) for l in legendas])
        self.assertAlmostEqual(relidas[-1].fim, legendas[-1].fim, places=2)

    def test_tempo(self):
        self.assertEqual(video.fmt_tempo(3725.5), "01:02:05,500")
        self.assertEqual(video.ler_tempo("01:02:05,500"), 3725.5)
        with self.assertRaises(ValueError):
            video.ler_tempo("1:2:5.5")


class ValidacaoSrt(unittest.TestCase):
    def test_problemas(self):
        texto = ("1\n00:00:00,000 --> 00:00:02,000\nlinha ok\n\n"
                 "3\n00:00:01,500 --> 00:00:01,800\nesta legenda tem texto demais para tão pouco tempo de tela\n\n"
                 "4\n00:00:05,000 --> 00:00:04,000\nfim antes do início\n\n"
                 "5\n00:00:06,000 --> 00:00:08,000\num\ndois\ntrês\n")
        msgs = " | ".join(m for _, m in video.validar_srt(video.ler_srt(texto)))
        for trecho in ("numeração fora de sequência", "sobrepõe a anterior", "caracteres/s", "linha com",
                       "fim antes do início", "3 linhas"):
            with self.subTest(trecho=trecho):
                self.assertIn(trecho, msgs)

    def test_bloco_invalido(self):
        with self.assertRaises(ValueError):
            video.ler_srt("1\nsem tempo\ntexto")


class PlanoFfmpeg(unittest.TestCase):
    def test_reenquadrar_9x16(self):
        cmd = video.plano_ffmpeg("bruto.mp4", "saida/revisao-freio-goiania", "9:16")
        self.assertIn("crop='min(iw,ih*9/16)':'min(ih,iw*16/9)'", cmd)
        self.assertIn("scale=1080:1920", cmd)
        self.assertIn("loudnorm=I=-14", cmd)
        self.assertIn('"saida/revisao-freio-goiania-9x16.mp4"', cmd)
        self.assertTrue(cmd.startswith("ffmpeg -n"))  # -n: nunca sobrescreve

    def test_legenda_e_logo(self):
        cmd = video.plano_ffmpeg(r"C:\videos\bruto.mp4", "x", "4:5", legenda=r"C:\videos\leg.srt", logo="logo.png")
        self.assertIn(r"subtitles='C\:/videos/leg.srt'", cmd)
        self.assertIn("scale=1080:1350", cmd)
        self.assertIn("overlay=W-w-48:48", cmd)
        self.assertIn('-map "[v]" -map 0:a?', cmd)

    def test_pasta_de_fontes(self):
        cmd = video.plano_ffmpeg("a.mp4", "b", "9:16", legenda=r"C:\v\leg.srt", pasta_fontes=r"C:\Fontes")
        self.assertIn(r"subtitles='C\:/v/leg.srt':fontsdir='C\:/Fontes':force_style=", cmd)
        sem = video.plano_ffmpeg("a.mp4", "b", "9:16", legenda=r"C:\v\leg.srt", pasta_fontes=None)
        self.assertNotIn("fontsdir", sem)

    def test_formato_invalido(self):
        with self.assertRaises(ValueError):
            video.plano_ffmpeg("a.mp4", "b", "2:3")


if __name__ == "__main__":
    unittest.main()
