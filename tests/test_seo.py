"""Testes do SEO de Blog e Site: auditoria de página, schema e artigo (dados SINTÉTICOS)."""

import json
import sys
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "scripts"))

from beekeeper import conteudo, seo  # noqa: E402

DADOS = RAIZ / "tests" / "dados"
NAP = {"nome": "Oficina Demo", "telefone": "(62) 90000-0000", "endereco": "Rua Demo, 100"}


def mensagens(problemas, nivel=None):
    return " | ".join(m for n, m in problemas if nivel is None or n == nivel)


class AuditoriaPagina(unittest.TestCase):
    def test_pagina_ruim(self):
        html = (DADOS / "pagina_SINTETICO_ruim.html").read_text(encoding="utf-8")
        problemas, pagina = seo.auditar_pagina(html, NAP, "Goiânia")
        erros = mensagens(problemas, "erro")
        for trecho in ("noindex", "sem meta description", "sem meta viewport", "JSON-LD com JSON inválido",
                       "telefone do cadastro"):
            with self.subTest(trecho=trecho):
                self.assertIn(trecho, erros)
        alertas = mensagens(problemas, "alerta")
        for trecho in ("title com", "2 H1", "pula de H1 para H3", "1 de 2 imagem(ns) sem alt", "sem link canonical",
                       "sem lang", "sem schema LocalBusiness", "FAQPage"):
            with self.subTest(trecho=trecho):
                self.assertIn(trecho, alertas)

    def test_pagina_boa(self):
        html = (DADOS / "pagina_SINTETICO_boa.html").read_text(encoding="utf-8")
        problemas, pagina = seo.auditar_pagina(html, NAP, "Goiânia")
        self.assertEqual(problemas, [])
        self.assertEqual(seo.tipos_schema(pagina), ["AutoRepair", "FAQPage"])
        self.assertEqual(pagina.title, "Revisão de freio em Goiânia | Oficina Demo")

    def test_nap_divergente(self):
        html = (DADOS / "pagina_SINTETICO_boa.html").read_text(encoding="utf-8")
        problemas, _ = seo.auditar_pagina(html, dict(NAP, nome="Oficina Outra"), None)
        self.assertIn("nome do negócio", mensagens(problemas, "erro"))

    def test_texto_de_script_nao_conta_como_conteudo(self):
        p = seo.ler_pagina("<html><body><script>var x = 'Goiânia';</script><p>oi</p></body></html>")
        self.assertNotIn("Goiânia", p.texto)


class Schema(unittest.TestCase):
    DADOS = {"nome": "Oficina Demo", "tipo": "AutoRepair", "telefone": "+55 62 90000-0000",
             "url": "https://oficina-demo.example", "rua": "Rua Demo, 100", "bairro": "Setor Demo",
             "cidade": "Goiânia", "uf": "GO", "cep": "74000-000", "horarios": ["Mo-Fr 08:00-18:00"]}

    def test_local_business(self):
        s = seo.schema_local(self.DADOS)
        self.assertEqual(s["@type"], "AutoRepair")
        self.assertEqual(s["address"]["streetAddress"], "Rua Demo, 100, Setor Demo")
        self.assertEqual(s["address"]["addressCountry"], "BR")
        self.assertEqual(s["openingHours"], ["Mo-Fr 08:00-18:00"])
        bloco = seo.bloco_jsonld(s)
        self.assertIn("Goiânia", bloco)  # sem escape â
        _, pagina = seo.auditar_pagina(f"<html><head>{bloco}</head></html>")
        self.assertEqual(seo.tipos_schema(pagina), ["AutoRepair"])

    def test_campo_faltando_nao_inventa(self):
        with self.assertRaises(seo.ErroSchema):
            seo.schema_local({k: v for k, v in self.DADOS.items() if k != "cep"})

    def test_faq(self):
        s = seo.schema_faq([("Quanto tempo leva?", "Menos de uma hora."), ("Precisa agendar?", "Sim.")])
        self.assertEqual(len(s["mainEntity"]), 2)
        json.dumps(s)
        with self.assertRaises(seo.ErroSchema):
            seo.schema_faq([("só uma?", "sim")])


class Artigo(unittest.TestCase):
    def test_artigo_valido(self):
        texto = (DADOS / "artigo_SINTETICO.md").read_text(encoding="utf-8")
        self.assertEqual(seo.validar_artigo(texto), [])
        self.assertIs(conteudo.VALIDADORES["artigo"], seo.validar_artigo)

    def test_artigo_com_problemas(self):
        texto = "# Um\n# Dois\n" + " ".join(["palavra"] * 70) + "\n## Seção\n"
        detalhes = " | ".join(o.detalhe for o in seo.validar_artigo(texto))
        for trecho in ("2 H1", "menos de 2 seções", "perguntas", "Título SEO", "primeiro parágrafo"):
            with self.subTest(trecho=trecho):
                self.assertIn(trecho, detalhes)


if __name__ == "__main__":
    unittest.main()
