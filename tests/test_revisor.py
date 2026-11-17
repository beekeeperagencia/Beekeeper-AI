"""Testes do Revisor: leitura da compliance-matrix real, estilo, isolamento e entrega (textos SINTÉTICOS)."""

import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "scripts"))

from beekeeper import revisor  # noqa: E402


def regras(ocorrencias, nivel=None):
    return [o.regra for o in ocorrencias if nivel is None or o.nivel == nivel]


def detalhes(ocorrencias):
    return " | ".join(o.detalhe for o in ocorrencias)


class MatrizReal(unittest.TestCase):
    """Garante que o parser entende a matriz como ela está escrita hoje (fonte única, D-012)."""

    @classmethod
    def setUpClass(cls):
        cls.secoes = {s.titulo: s for s in revisor.ler_matriz()}

    def secao_de(self, slug):
        return [s for s in self.secoes.values() if slug in s.slugs][0]

    def test_regras_gerais_sem_slug(self):
        self.assertEqual(self.secoes["Regras gerais"].slugs, [])

    def test_saude_mental(self):
        s = self.secao_de("dr-sergio-almeida")
        self.assertEqual(set(s.proibidos), {"psiquiatra", "psiquiatria", "especialista", "especializado"})
        self.assertIn("Médico", s.obrigatorios)
        self.assertIn("CRM-GO 22160", s.obrigatorios)

    def test_protecao_veicular(self):
        s = self.secao_de("maxcar")
        self.assertEqual(set(s.slugs), {"agsmb", "maxcar", "9eixos-brasil", "aprova-brasil", "dr-gabriel-borges"})
        self.assertEqual(set(s.proibidos), {"seguro", "apólice", "seguradora"})

    def test_estetica(self):
        self.assertEqual(len(self.secao_de("alma-clinic").proibidos), 6)

    def test_marca_permitida_nao_vira_proibida(self):
        s = self.secao_de("alpha-solucoes")
        self.assertIn("ALPHA Consórcios", s.proibidos)
        self.assertIn("Belcar", s.proibidos)
        self.assertNotIn("Alpha Soluções", s.proibidos)


class Compliance(unittest.TestCase):
    def test_termo_proibido_sem_acento_e_maiusculo(self):
        oc = revisor.checar_compliance("Proteção completa.\nMelhor que APOLICE de seguradora!", "maxcar", "legenda")
        self.assertEqual(sorted(o.detalhe for o in oc if o.nivel == "erro"), ["'apólice'", "'seguradora'"])
        self.assertEqual([o.linha for o in oc if o.nivel == "erro"], [2, 2])

    def test_assinatura_obrigatoria(self):
        oc = revisor.checar_compliance("Dr. Sérgio Almeida, psiquiatra. Agende.", "dr-sergio-almeida", "legenda")
        texto = detalhes(oc)
        self.assertIn("'psiquiatra'", texto)
        self.assertIn("falta 'CRM-GO 22160'", texto)
        self.assertIn("falta 'Médico'", texto)
        ok = revisor.checar_compliance("Dr. Sérgio Almeida | Médico | CRM-GO 22160. Cuidado em saúde mental.",
                                       "dr-sergio-almeida", "legenda")
        self.assertEqual(regras(ok, "erro"), [])

    def test_relatorio_nao_exige_assinatura(self):
        oc = revisor.checar_compliance("Relatório do período.", "dr-sergio-almeida", "relatorio")
        self.assertEqual(regras(oc, "erro"), [])

    def test_promessa_vira_alerta(self):
        oc = revisor.checar_compliance("Crédito aprovado na hora, garantido.", "altiv-capital", "anuncio")
        self.assertEqual(regras(oc, "alerta").count("promessa/alegação"), 2)

    def test_cliente_sem_secao(self):
        oc = revisor.checar_compliance("texto", "demo", "geral")
        self.assertIn("sem seção própria", detalhes(oc))

    def test_matriz_sintetica(self):
        with tempfile.TemporaryDirectory() as pasta:
            caminho = Path(pasta) / "matriz.md"
            caminho.write_text("## Regras gerais\n- Nunca prometer.\n\n## Grupo: demo-a, demo-b\n"
                               "- Marca \"Demo Certa\" (nunca \"Demo Errada\").\n- Não citar \"Parceiro X\".\n",
                               encoding="utf-8")
            oc = revisor.checar_compliance("Demo Certa com Parceiro X", "demo-b", "geral", caminho)
            self.assertEqual([o.detalhe for o in oc if o.nivel == "erro"], ["'Parceiro X'"])


class Estilo(unittest.TestCase):
    def test_travessao_e_numero(self):
        oc = revisor.checar_estilo("Proteção — sem enrolação.\nAté 500mil de cobertura.", "geral")
        self.assertIn("travessão", regras(oc, "erro"))
        self.assertIn("número", regras(oc, "alerta"))
        self.assertEqual(revisor.checar_estilo("500 mil, 2026-10-30 e 10-20 pessoas", "geral"), [])

    def test_hashtag_so_em_gmn(self):
        self.assertIn("hashtag em GMN", regras(revisor.checar_estilo("Oficina #goiania whatsapp", "gmn")))
        self.assertNotIn("hashtag em GMN", regras(revisor.checar_estilo("Oficina #goiania whatsapp", "legenda")))

    def test_bullet_em_legenda(self):
        self.assertIn("bullet em legenda", regras(revisor.checar_estilo("Texto\n- item\nwhatsapp", "legenda")))

    def test_markdown_no_youtube(self):
        self.assertIn("markdown no YouTube", regras(revisor.checar_estilo("**Título**\nTexto", "youtube")))

    def test_cara_de_ia_e_cta(self):
        oc = revisor.checar_estilo("No mundo de hoje, vamos mergulhar no tema.", "legenda")
        self.assertEqual(regras(oc).count("cara de IA"), 2)
        self.assertIn("CTA", regras(oc))


class Isolamento(unittest.TestCase):
    def test_mencao_a_concorrente(self):
        oc = revisor.checar_isolamento("Na Maxcar vamos repetir o que deu certo na AGSMB.", "maxcar")
        self.assertEqual(len(oc), 1)
        self.assertIn("agsmb", oc[0].detalhe)

    def test_variacoes_de_nome(self):
        for texto, outro in [("como na Altiv", "altiv-capital"), ("igual 9Eixos Brasil", "9eixos-brasil"),
                             ("o Dr. Gabriel Borges disse", "dr-gabriel-borges")]:
            with self.subTest(texto=texto):
                self.assertIn(outro, detalhes(revisor.checar_isolamento(texto, "maxcar")))

    def test_palavra_comum_nao_dispara(self):
        self.assertEqual(revisor.checar_isolamento("A cor marrom e o plano alpha da alma do negócio.", "faktor"), [])


class Entrega(unittest.TestCase):
    def test_rascunho_e_pii(self):
        oc = revisor.checar_entrega("## 5\n[COMPLETAR] sequência\nLead (62) 99999-1234", "relatorio")
        self.assertEqual(sorted(regras(oc)), ["LGPD", "rascunho incompleto"])

    def test_relatorio_demo_passa_sem_erro(self):
        texto = (RAIZ / "reports" / "demo" / "2026-10-30_auditoria-meta-DEMONSTRACAO.md").read_text(encoding="utf-8")
        oc = revisor.revisar(texto, "demo", "relatorio")
        self.assertEqual(regras(oc, "erro"), [], detalhes(oc))


if __name__ == "__main__":
    unittest.main()
