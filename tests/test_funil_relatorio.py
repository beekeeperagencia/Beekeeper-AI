"""Testes do funil real e do rascunho de relatório (dados SINTÉTICOS)."""

import sys
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "scripts"))

from beekeeper import funil, heuristicas, meta, relatorio  # noqa: E402

DADOS = RAIZ / "tests" / "dados"
LIM = {"confianca": {"baixa_abaixo_de": 30, "media_abaixo_de": 100}}


class Funil(unittest.TestCase):
    def test_etapas_taxas_e_gargalo(self):
        f = funil.calcular({"conversas": 80, "respostas": 60, "qualificados": None, "orcamentos": 30,
                            "vendas": 3, "investimento": 1200.0}, LIM)
        etapas = {e[0]: e for e in f.etapas}
        self.assertAlmostEqual(etapas["Responderam"][2], 75.0)
        self.assertIsNone(etapas["Qualificados"][1])
        self.assertEqual(etapas["Qualificados"][3], "não medida")
        # Orçamentos é comparado com a última etapa medida (respostas), e isso fica explícito.
        self.assertAlmostEqual(etapas["Orçamentos/propostas"][2], 50.0)
        self.assertEqual(etapas["Orçamentos/propostas"][3], "÷ responderam")
        self.assertIn("Orçamentos/propostas → Vendas", f.gargalo)
        self.assertIn("Qualificados", f.faltam)
        self.assertEqual(f.receita["custo_por_venda"], 400.0)

    def test_zero_nao_e_ausente(self):
        f = funil.calcular({"conversas": 61, "vendas": 0, "investimento": 400.0}, LIM)
        vendas = [e for e in f.etapas if e[0] == "Vendas"][0]
        self.assertEqual(vendas[1], 0)
        self.assertIsNone(f.receita["custo_por_venda"])  # denominador zero: não calculável

    def test_receita_recorrente(self):
        f = funil.calcular({"conversas": 77, "orcamentos": 35, "vendas": 2, "investimento": 1000.0,
                            "mensalidade_media": 110.0, "permanencia_meses": 12, "recorrente": True}, LIM)
        self.assertEqual(f.receita["recorrente_estimada"], 2 * 110 * 12)
        self.assertAlmostEqual(f.receita["retorno"], 2.64)
        texto = funil.markdown(f)
        self.assertIn("Estimativa", texto)
        self.assertIn("2,64x", texto)

    def test_recorrente_sem_permanencia_vira_dado_faltante(self):
        f = funil.calcular({"conversas": 10, "vendas": 1, "recorrente": True}, LIM)
        self.assertTrue(any("permanência" in x for x in f.faltam))


class Rascunho(unittest.TestCase):
    def gerar(self, sintetico, dados_funil=None):
        exp = meta.ler(DADOS / "meta_SINTETICO_pt_anuncio.csv")
        achados = heuristicas.auditar_meta(exp.linhas, dados_funil)
        return relatorio.rascunho("Cliente Demonstração", "Meta Ads", exp, achados, relatorio.COLUNAS_META,
                                  relatorio.FORMULAS_META, meta.IDENTIDADE, sintetico, dados_funil)

    def test_contrato_de_qualidade(self):
        texto = self.gerar(True)
        for secao in ("## 1. Escopo", "## 2. Fonte e limitações", "## 3. Métricas", "## 4. Diagnóstico",
                      "## 5. Ações", "## 6. Ordem de implementação", "## 7. Validação", "## 8. Compliance",
                      "Fórmulas:", "Pausar somente após aprovação", "Dados que faltam"):
            with self.subTest(secao=secao):
                self.assertIn(secao, texto)

    def test_selo_em_toda_secao_quando_sintetico(self):
        texto = self.gerar(True)
        self.assertGreaterEqual(texto.count(relatorio.SELO), 9)
        self.assertNotIn(relatorio.SELO, self.gerar(False))

    def test_total_sem_alcance_e_zero_vs_ausente(self):
        texto = self.gerar(True)
        linha_total = [l for l in texto.splitlines() if l.startswith("| **Total**")][0]
        self.assertIn("não disponível", linha_total)
        linha_preco = [l for l in texto.splitlines() if "Arte preco" in l and l.startswith("|")][0]
        self.assertIn("0,00%", linha_preco)

    def test_funil_entra_no_relatorio(self):
        texto = self.gerar(True, {"conversas": 50, "orcamentos": 20, "vendas": 0, "investimento": 1234.56})
        self.assertIn("| Vendas | 0 |", texto)
        self.assertIn("H3 Conversas sem venda", texto)


if __name__ == "__main__":
    unittest.main()
