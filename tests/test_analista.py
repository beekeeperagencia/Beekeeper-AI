"""Testes do Analista: qualidade de leads e comparação de períodos (dados SINTÉTICOS)."""

import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "scripts"))

import bk  # noqa: E402
from beekeeper import leads, meta, periodo, relatorio  # noqa: E402

DADOS = RAIZ / "tests" / "dados"


class Leads(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        registros, colunas, categorias = leads.ler(DADOS / "leads_SINTETICO.csv")
        cls.a = leads.analisar(registros, colunas, categorias)
        cls.categorias = categorias

    def test_contagens(self):
        self.assertEqual(self.a.total, 10)
        self.assertEqual(self.a.respondidos, 8)
        self.assertEqual(self.a.vendas, 2)
        self.assertEqual(self.a.orcamentos, 5)
        self.assertEqual(len(self.a.tempos), 8)

    def test_classificacao_dos_motivos(self):
        self.assertEqual(self.a.motivos["oferta"], 3)
        self.assertEqual(self.a.motivos["lead_sumiu"], 1)
        self.assertEqual(self.a.motivos["atendimento"], 1)
        self.assertEqual(self.a.motivos["midia"], 1)
        self.assertEqual(self.a.motivos["sem_motivo"], 1)
        self.assertEqual(self.a.nao_classificados, ["queria saber de outro assunto"])
        self.assertNotIn(None, self.a.motivos)

    def test_motivos_avulsos(self):
        c = self.categorias
        self.assertEqual(leads.classificar_motivo("Vendedor não respondeu", c), "atendimento")
        self.assertEqual(leads.classificar_motivo("Não respondeu mais", c), "lead_sumiu")
        self.assertEqual(leads.classificar_motivo("", c), "sem_motivo")

    def test_diagnostico_dominante_com_n(self):
        texto = " ".join(leads.diagnostico(self.a))
        self.assertIn("oferta", texto)
        self.assertIn("n = 8", texto)

    def test_maioria_sem_motivo_aponta_crm(self):
        a = leads.Analise(total=10, motivos={"sem_motivo": 6, "oferta": 2})
        self.assertIn("registro", " ".join(leads.diagnostico(a)))

    def test_bloqueia_dado_pessoal(self):
        with tempfile.TemporaryDirectory() as pasta:
            caminho = Path(pasta) / "leads.csv"
            caminho.write_text("Nome,Telefone,venda\nFulano,62999990000,sim\n", encoding="utf-8")
            with self.assertRaises(leads.DadoPessoal):
                leads.ler(caminho)


class Periodos(unittest.TestCase):
    def setUp(self):
        exp = meta.ler(DADOS / "meta_SINTETICO_dois_periodos.csv")
        self.anterior, self.atual = bk.separar_periodos(exp.linhas)

    def test_separa_dois_periodos(self):
        self.assertEqual(len(self.anterior), 2)
        self.assertEqual(len(self.atual), 3)

    def test_variacao(self):
        comp = {nome: {i[0]: i for i in itens} for nome, itens, _ in periodo.comparar(self.atual, self.anterior,
                                                                                     "anuncio")}
        self.assertAlmostEqual(comp["Video prova"]["Custo/resultado"][3], 100.0)
        self.assertIsNone(comp["Arte nova"]["Resultados"][3])  # sem período anterior: não calculável
        self.assertIsNone(periodo.variacao(5, 0))

    def test_relatorio_periodico(self):
        exp = meta.ler(DADOS / "meta_SINTETICO_dois_periodos.csv")
        comp = periodo.markdown(periodo.comparar(self.atual, self.anterior, "anuncio"))
        texto = relatorio.periodico("Cliente Demonstração", "Meta Ads", exp, self.atual, self.anterior, comp, True)
        for secao in ("## 1. Período e fonte", "## 2. Limitações", "## 3. Métricas", "## 4. Funil",
                      "## 5. Insights", "## 6. Decisões", "## 7. Próximos passos", "08/10/2026 a 14/10/2026"):
            with self.subTest(secao=secao):
                self.assertIn(secao, texto)
        self.assertGreaterEqual(texto.count(relatorio.SELO), 8)


if __name__ == "__main__":
    unittest.main()
