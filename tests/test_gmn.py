"""Testes do GMN: post, produto, resposta a avaliação e resumo de avaliações (dados SINTÉTICOS)."""

import json
import sys
import unittest
from datetime import date
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "scripts"))

from beekeeper import conteudo, gmn  # noqa: E402

DADOS = RAIZ / "tests" / "dados"
ENDERECO = "Rua Demo, 100, Setor Demo, Goiânia - GO, 74000-000"


def detalhes(oc, nivel=None):
    return " | ".join(o.detalhe for o in oc if nivel is None or o.nivel == nivel)


class Post(unittest.TestCase):
    def setUp(self):
        self.texto = (DADOS / "gmn_post_SINTETICO.txt").read_text(encoding="utf-8")

    def test_post_valido(self):
        oc = gmn.validar_post(self.texto, ENDERECO, "https://oficina-demo.example/", "Goiânia", "Setor Demo")
        self.assertEqual(oc, [])
        self.assertIn("gmn", conteudo.VALIDADORES)

    def test_problemas(self):
        ruim = ("Somos a melhor oficina da região, com anos de experiência, equipe qualificada, estrutura moderna, "
                "atendimento diferenciado e compromisso total com a satisfação de cada cliente que chega até nós "
                "todos os dias, sempre buscando oferecer o melhor serviço automotivo possível. #oficina #goiania")
        erros = detalhes(gmn.validar_post(ruim, ENDERECO, "https://oficina-demo.example", "Goiânia"), "erro")
        for trecho in ("hashtag", "WhatsApp", "endereço completo", "site não aparece"):
            with self.subTest(trecho=trecho):
                self.assertIn(trecho, erros)
        alertas = detalhes(gmn.validar_post(ruim), "alerta")
        self.assertIn("abertura com", alertas)
        self.assertIn("pergunta e resposta", alertas)

    def test_limite_de_caracteres(self):
        longo = self.texto + "\n" + "a" * 1500
        self.assertIn("caracteres", detalhes(gmn.validar_post(longo), "erro"))

    def test_endereco_sem_acento_ainda_casa(self):
        texto = self.texto.replace("Goiânia - GO", "Goiania - GO")
        self.assertEqual(gmn.validar_post(texto, ENDERECO), [])


class Produto(unittest.TestCase):
    def test_titulo(self):
        self.assertEqual(gmn.validar_produto("Alinhamento 3D em Goiânia"), [])
        titulo = "Alinhamento e balanceamento 3D com revisão completa de suspensão"
        self.assertGreater(len(titulo), 58)
        self.assertIn("título com", detalhes(gmn.validar_produto(titulo)))


class Resposta(unittest.TestCase):
    def test_resposta(self):
        self.assertEqual(gmn.validar_resposta("Obrigado pelo retorno! Vamos melhorar o prazo de entrega."), [])
        self.assertIn("dado pessoal", detalhes(gmn.validar_resposta("Ligue para (62) 98888-1111.")))
        self.assertIn("paciente", detalhes(gmn.validar_resposta("Que bom que seu tratamento deu certo!")))


class Avaliacoes(unittest.TestCase):
    def test_resumo(self):
        lista = json.loads((DADOS / "avaliacoes_SINTETICO.json").read_text(encoding="utf-8"))
        r = gmn.resumo_avaliacoes(lista, hoje=date(2026, 10, 30))
        self.assertEqual(r["total"], 5)
        self.assertAlmostEqual(r["media"], 3.8)
        self.assertEqual(r["distribuicao"][5], 2)
        self.assertEqual(r["respondidas"], 2)
        self.assertEqual(sorted(r["pendentes"]), [(2, 25), (4, 10)])  # a de 28/10 ainda está no prazo
        self.assertEqual(r["temas_negativos"][0][0], "demorou")

    def test_vazio(self):
        self.assertIsNone(gmn.resumo_avaliacoes([])["media"])


if __name__ == "__main__":
    unittest.main()
