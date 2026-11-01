"""Testes do parser de exports do Meta e das métricas (dados SINTÉTICOS em tests/dados/).

Uso: py -3 -m unittest discover -s tests -v
"""

import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "scripts"))

from beekeeper import meta, metricas, numeros  # noqa: E402

DADOS = RAIZ / "tests" / "dados"


_PASTA_TEMP = tempfile.TemporaryDirectory()  # apagada automaticamente ao fim da execução
_contador = [0]


def temporario(conteudo_bytes, sufixo=".csv"):
    _contador[0] += 1
    caminho = Path(_PASTA_TEMP.name) / f"sintetico_{_contador[0]}{sufixo}"
    caminho.write_bytes(conteudo_bytes)
    return caminho


def mensagens(exp, nivel=None):
    return [a.mensagem for a in exp.avisos if nivel is None or a.nivel == nivel]


class Numeros(unittest.TestCase):
    def test_formato_brasileiro(self):
        self.assertEqual(numeros.parse_numero("1.234,56", ","), 1234.56)
        self.assertEqual(numeros.parse_numero("R$ 1.234,56", ","), 1234.56)
        self.assertEqual(numeros.parse_numero("0,00", ","), 0.0)
        self.assertEqual(numeros.parse_numero("37.500", ","), 37500.0)

    def test_formato_americano(self):
        self.assertEqual(numeros.parse_numero("1,234.56", "."), 1234.56)
        self.assertEqual(numeros.parse_numero("1.79", "."), 1.79)

    def test_zero_diferente_de_ausente(self):
        self.assertEqual(numeros.parse_numero("0", ","), 0.0)
        for vazio in ["", "  ", "-", "--", None]:
            with self.subTest(vazio=vazio):
                self.assertIsNone(numeros.parse_numero(vazio, ","))

    def test_texto_invalido(self):
        with self.assertRaises(numeros.ErroValor):
            numeros.parse_numero("abc", ",")

    def test_detectar_decimal(self):
        self.assertEqual(numeros.detectar_decimal(["1.234,56", "15,00", "300"]), ",")
        self.assertEqual(numeros.detectar_decimal(["1,234.56", "15.00", "300"]), ".")
        self.assertIsNone(numeros.detectar_decimal(["1.234", "300"]))  # ambíguo

    def test_datas(self):
        self.assertEqual(numeros.parse_data("01/10/2026"), date(2026, 10, 1))
        self.assertEqual(numeros.parse_data("2026-10-15"), date(2026, 10, 15))
        self.assertIsNone(numeros.parse_data(""))
        with self.assertRaises(numeros.ErroValor):
            numeros.parse_data("10/31/2026")  # MM/DD não é aceito

    def test_formatacao(self):
        self.assertEqual(numeros.fmt_brl(1234.5), "R$ 1.234,50")
        self.assertEqual(numeros.fmt_pct(1.2267), "1,23%")
        self.assertEqual(numeros.fmt_num(37500), "37.500")
        self.assertEqual(numeros.fmt_brl(None), "não disponível")


class ExportPortugues(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.exp = meta.ler(DADOS / "meta_SINTETICO_pt_anuncio.csv")

    def test_nivel_e_colunas(self):
        self.assertEqual(self.exp.nivel, "anúncio")
        self.assertEqual(self.exp.decimal, ",")
        self.assertIn("ctr_link", self.exp.reconhecidas)
        self.assertEqual(self.exp.ignoradas, [])

    def test_total_separado_e_duplicata_removida(self):
        self.assertEqual(len(self.exp.totais), 1)
        self.assertEqual(self.exp.totais[0]["valor_usado"], 1234.56)
        self.assertEqual(len(self.exp.linhas), 4)
        self.assertTrue(any("duplicada" in m for m in mensagens(self.exp, "alerta")))

    def test_valores_e_vazios(self):
        por_nome = {r["anuncio"]: r for r in self.exp.linhas}
        self.assertEqual(por_nome["Video prova"]["impressoes"], 20000.0)
        self.assertEqual(por_nome["Video prova"]["inicio"], date(2026, 10, 1))
        self.assertEqual(por_nome["Arte preco"]["cliques_link"], 0.0)
        self.assertIsNone(por_nome["Arte preco"]["cpc_link"])
        self.assertIsNone(por_nome["Video depoimento"]["resultados"])

    def test_soma_bate_com_total_e_sem_erro(self):
        self.assertFalse(any("difere do total" in m for m in mensagens(self.exp)))
        self.assertEqual(self.exp.erros, [])
        self.assertFalse(any("CTR de link informado" in m for m in mensagens(self.exp)))


class ExportIngles(unittest.TestCase):
    def test_cabecalho_ingles_e_decimal_ponto(self):
        exp = meta.ler(DADOS / "meta_SINTETICO_en_campanha.csv")
        self.assertEqual(exp.nivel, "campanha")
        self.assertEqual(exp.decimal, ".")
        self.assertEqual(exp.linhas[0]["valor_usado"], 1234.56)
        self.assertEqual(exp.linhas[0]["fim"], date(2026, 10, 15))
        self.assertEqual(exp.erros, [])


class Problemas(unittest.TestCase):
    def test_conflito_mesma_chave(self):
        exp = meta.ler(DADOS / "meta_SINTETICO_conflito.csv")
        self.assertEqual(len(exp.linhas), 1)
        self.assertTrue(any("valores diferentes" in m for m in mensagens(exp, "erro")))

    def test_periodo_sobreposto_entre_arquivos(self):
        a = meta.ler(DADOS / "meta_SINTETICO_en_campanha.csv")
        b = meta.ler(DADOS / "meta_SINTETICO_sobreposto.csv")
        base = meta.combinar([a, b])
        self.assertTrue(any("período sobreposto" in m for m in mensagens(base, "erro")))

    def test_mesmo_arquivo_duas_vezes_vira_duplicata(self):
        a = meta.ler(DADOS / "meta_SINTETICO_en_campanha.csv")
        b = meta.ler(DADOS / "meta_SINTETICO_en_campanha.csv")
        base = meta.combinar([a, b])
        self.assertEqual(len(base.linhas), 2)
        self.assertFalse(any("período sobreposto" in m for m in mensagens(base)))

    def test_niveis_diferentes(self):
        a = meta.ler(DADOS / "meta_SINTETICO_pt_anuncio.csv")
        b = meta.ler(DADOS / "meta_SINTETICO_en_campanha.csv")
        self.assertTrue(any("níveis diferentes" in m for m in mensagens(meta.combinar([a, b]), "erro")))

    def test_cabecalho_desconhecido(self):
        exp = meta.ler(temporario("coluna a,coluna b\n1,2\n".encode("utf-8")))
        self.assertTrue(exp.erros)
        self.assertEqual(exp.linhas, [])

    def test_bom_ponto_e_virgula_e_utf16(self):
        conteudo = ("Nome da campanha;Valor usado (BRL);Impressões;Cliques no link\n"
                    "[SINTETICO] X;1.234,56;10.000;50\n")
        for dados in [b"\xef\xbb\xbf" + conteudo.encode("utf-8"), conteudo.encode("utf-16")]:
            with self.subTest(codificacao=dados[:2]):
                exp = meta.ler(temporario(dados))
                self.assertEqual(exp.linhas[0]["valor_usado"], 1234.56)
                self.assertEqual(exp.linhas[0]["campanha"], "[SINTETICO] X")

    def test_decimal_ambiguo_avisa(self):
        exp = meta.ler(temporario("Nome da campanha,Impressões,Cliques no link\nX,1.234,12\n".encode("utf-8")))
        self.assertTrue(any("ambíguo" in m for m in mensagens(exp, "alerta")))

    def test_ctr_incoerente_avisa(self):
        exp = meta.ler(temporario(("Nome da campanha,Impressões,Cliques no link,CTR (taxa de cliques no link)\n"
                                   "X,10000,100,\"5,00\"\n").encode("utf-8")))
        self.assertTrue(any("CTR de link informado" in m for m in mensagens(exp, "alerta")))

    def test_indicadores_misturados(self):
        exp = meta.ler(temporario(("Nome da campanha,Indicador de resultados,Resultados\n"
                                   "A,Leads,10\nB,Conversas por mensagem iniciadas,20\n").encode("utf-8")))
        self.assertTrue(any("mistura" in m for m in mensagens(exp, "alerta")))


class DetalhamentoPorIdade(unittest.TestCase):
    """Formato do primeiro export real (31/10/2026): 'Encerramento dos relatórios', 'Valor gasto', faixa de idade."""

    @classmethod
    def setUpClass(cls):
        cls.exp = meta.ler(DADOS / "meta_SINTETICO_idade.csv")
        cls.por_anuncio = {r["anuncio"]: r for r in cls.exp.linhas}

    def test_faixas_nao_viram_conflito(self):
        self.assertEqual(self.exp.erros, [])
        self.assertEqual(len(self.exp.detalhado), 6)
        self.assertEqual(len(self.exp.linhas), 2)

    def test_cabecalhos_do_export_real(self):
        for campo in ("fim", "valor_usado", "veiculacao", "idade"):
            self.assertIn(campo, self.exp.reconhecidas)

    def test_soma_por_anuncio(self):
        a = self.por_anuncio["[SINTETICO] Vídeo A"]
        self.assertAlmostEqual(a["valor_usado"], 55.0)
        self.assertEqual(a["resultados"], 5)
        self.assertEqual(a["impressoes"], 2000)
        self.assertEqual(a["alcance"], 1650)  # idade separa pessoas: alcance somável
        self.assertAlmostEqual(a["ctr_link"], 1.0)  # (1,0 × 1000 + 2,0 × 500 + vazio) ÷ 2000
        self.assertEqual(a["fim"], date(2026, 10, 30))

    def test_todas_as_faixas_vazias_ficam_ausentes(self):
        b = self.por_anuncio["[SINTETICO] Vídeo B"]
        self.assertIsNone(b["resultados"])
        self.assertIsNone(b["ctr_link"])
        self.assertAlmostEqual(b["valor_usado"], 2.25)

    def test_avisa_vazio_tratado_como_zero(self):
        alertas = mensagens(self.exp, "alerta")
        self.assertTrue(any("'Resultados' vazio em 1 de 6" in m for m in alertas))
        self.assertTrue(any("sem 'Cliques no link'" in m for m in alertas))

    def test_posicionamento_nao_soma_alcance(self):
        texto = ("Nome do anúncio,Posicionamento,Impressões,Alcance,Valor gasto (BRL)\n"
                 "X,Feed,100,90,1.5\nX,Stories,50,45,0.5\n")
        exp = meta.ler(temporario(texto.encode("utf-8")))
        self.assertEqual(len(exp.linhas), 1)
        self.assertIsNone(exp.linhas[0]["alcance"])
        self.assertTrue(exp.linhas[0]["_alcance_nao_somavel"])


class InicioDeVeiculacao(unittest.TestCase):
    """H11: período de 31 dias, 2 conjuntos de R$ 25/dia e gasto de 11 dias. Sem 'Início', o gasto por dia
    pelo período do relatório sugere subentrega falsa; o parser tem de avisar para perguntar ao Jonas."""

    def test_sem_inicio_avisa(self):
        exp = meta.ler(DADOS / "meta_SINTETICO_inicio_tardio.csv")
        self.assertEqual(exp.erros, [])
        self.assertAlmostEqual(sum(r["valor_usado"] for r in exp.linhas), 550.0)  # 2 × 25 × 11 dias
        self.assertTrue(any("sem 'Início'" in m and "H11" in m for m in mensagens(exp, "alerta")))

    def test_inicio_dos_relatorios_nao_e_inicio_de_veiculacao(self):
        exp = meta.ler(DADOS / "meta_SINTETICO_inicio_tardio.csv")
        self.assertEqual(exp.reconhecidas["inicio"], "Início dos relatórios")
        self.assertNotIn("inicio_veiculacao", exp.reconhecidas)

    def test_com_inicio_nao_avisa(self):
        texto = ("Início dos relatórios,Encerramento dos relatórios,Início,Nome do anúncio,Valor gasto (BRL)\n"
                 "2026-10-01,2026-10-31,2026-10-20,[SINTETICO] X,275.00\n")
        exp = meta.ler(temporario(texto.encode("utf-8")))
        self.assertEqual(exp.linhas[0]["inicio_veiculacao"], "2026-10-20")
        self.assertFalse(any("H11" in m for m in mensagens(exp)))


class Metricas(unittest.TestCase):
    def test_razao(self):
        m = metricas.razao("CTR", "c ÷ i", 460, 37500, 100)
        self.assertAlmostEqual(m.valor, 1.2267, places=4)
        self.assertEqual(metricas.razao("x", "", 5, 0).motivo, "não calculável: denominador zero")
        self.assertIn("ausente", metricas.razao("x", "", None, 10).motivo)

    def test_agregar_nao_soma_alcance(self):
        exp = meta.ler(DADOS / "meta_SINTETICO_pt_anuncio.csv")
        total = metricas.agregar(exp.linhas)[0]
        self.assertEqual(total["valor_usado"], 1234.56)
        self.assertEqual(total["impressoes"], 37500)
        self.assertIsNone(total["alcance"])
        self.assertIsNone(total["resultados"])  # uma linha sem dado: soma parcial seria enganosa
        self.assertIsNone(metricas.derivadas(total)["frequencia"].valor)

    def test_confianca(self):
        lim = {"confianca": {"baixa_abaixo_de": 30, "media_abaixo_de": 100}}
        self.assertEqual(metricas.confianca(2, lim)[0], "baixa")
        self.assertEqual(metricas.confianca(50, lim)[0], "média")
        self.assertEqual(metricas.confianca(500, lim)[1], "confiança alta (n = 500)")


if __name__ == "__main__":
    unittest.main()
