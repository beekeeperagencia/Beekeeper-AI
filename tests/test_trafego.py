"""Testes do Gestor de Tráfego: heurísticas Meta, parser e termos do Google Ads, rastreamento (dados SINTÉTICOS)."""

import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "scripts"))

from beekeeper import google, heuristicas, meta, rastreamento  # noqa: E402

DADOS = RAIZ / "tests" / "dados"
LIM = {
    "confianca": {"baixa_abaixo_de": 30, "media_abaixo_de": 100},
    "ctr_zero": {"impressoes_minimas": 1000},
    "fadiga": {"frequencia_baixa_abaixo_de": 2.0, "piora_minima_custo_resultado_pct": 30},
    "conversas_sem_venda": {"conversas_minimas": 30},
    "google_termos": {"custo_minimo_sem_conversao": 30.0, "cliques_minimos_sem_conversao": 10},
}


def por_regra(achados):
    saida = {}
    for a in achados:
        saida.setdefault(a.regra, []).append(a)
    return saida


class HeuristicasMeta(unittest.TestCase):
    def test_ctr_zero_e_sem_entrega(self):
        exp = meta.ler(DADOS / "meta_SINTETICO_pt_anuncio.csv")
        regras = por_regra(heuristicas.auditar_meta(exp.linhas, None, LIM))
        self.assertEqual([a.entidade.split(" / ")[-1] for a in regras["H2 CTR de link 0%"]], ["Arte preco"])
        self.assertEqual([a.entidade.split(" / ")[-1] for a in regras["Sem entrega"]], ["Video depoimento"])
        self.assertIn("rejeição", regras["H2 CTR de link 0%"][0].hipotese)

    def test_ctr_zero_abaixo_do_limiar_nao_dispara(self):
        linhas = [{"anuncio": "x", "impressoes": 999.0, "cliques_link": 0.0}]
        self.assertEqual(heuristicas.ctr_zero(linhas, LIM), [])

    def test_ctr_ausente_nao_e_zero(self):
        linhas = [{"anuncio": "x", "impressoes": 5000.0, "cliques_link": None}]
        self.assertEqual(heuristicas.ctr_zero(linhas, LIM), [])

    def test_fadiga_x_leilao(self):
        exp = meta.ler(DADOS / "meta_SINTETICO_dois_periodos.csv")
        self.assertEqual(exp.erros, [])
        achados = {a.entidade.split(" / ")[-1]: a for a in heuristicas.fadiga(exp.linhas, LIM)}
        self.assertEqual(set(achados), {"Video prova", "Arte X"})
        self.assertIn("leilão", achados["Video prova"].hipotese)
        self.assertIn("fadiga", achados["Arte X"].hipotese)
        self.assertNotIn("não fadiga", achados["Arte X"].hipotese)
        self.assertIn("baixa", achados["Video prova"].confianca)  # 15 resultados

    def test_volume_x_qualidade_no_periodo_mais_recente(self):
        exp = meta.ler(DADOS / "meta_SINTETICO_dois_periodos.csv")
        h7 = por_regra(heuristicas.auditar_meta(exp.linhas, None, LIM))["H7 Volume não é qualidade"]
        self.assertEqual(len(h7), 1)
        self.assertIn("Video prova", h7[0].entidade)
        self.assertIn("Arte nova", h7[0].entidade)

    def test_funil(self):
        self.assertEqual(heuristicas.funil(None, LIM)[0].acao_tipo, "dados que faltam")
        self.assertEqual(heuristicas.funil({"conversas": 61, "vendas": None}, LIM)[0].regra, "H5 Sem dado de funil")
        h3 = heuristicas.funil({"conversas": 61, "vendas": 0}, LIM)
        self.assertEqual(h3[0].regra, "H3 Conversas sem venda")
        self.assertIn("atendimento", h3[0].hipotese)
        self.assertEqual(heuristicas.funil({"conversas": 10, "vendas": 0}, LIM), [])
        self.assertEqual(heuristicas.funil({"conversas": 77, "vendas": 2}, LIM), [])

    def test_markdown_tem_evidencia_hipotese_confianca(self):
        texto = heuristicas.funil(None, LIM)[0].markdown()
        for parte in ("Evidência:", "Hipótese:", "Confiança:", "Ação (dados que faltam)"):
            self.assertIn(parte, texto)


class GoogleAds(unittest.TestCase):
    def test_parser_pula_titulo_e_total(self):
        exp = google.ler(DADOS / "google_SINTETICO_termos.csv")
        self.assertEqual(exp.nivel, "termos de pesquisa")
        self.assertEqual(len(exp.linhas), 4)
        self.assertEqual(len(exp.totais), 1)
        self.assertEqual(exp.erros, [])
        self.assertFalse(any("difere do total" in a.mensagem for a in exp.avisos))
        termo = {r["termo"]: r for r in exp.linhas}
        self.assertEqual(termo["oficina mecanica goiania"]["ctr"], 8.0)
        self.assertIsNone(termo["curso de mecanico"]["custo_conversao"])
        self.assertEqual(termo["curso de mecanico"]["conversoes"], 0.0)

    def test_periodo_lido_da_linha_de_titulo(self):
        from datetime import date
        exp = google.ler(DADOS / "google_SINTETICO_termos.csv")
        self.assertEqual((exp.linhas[0]["inicio"], exp.linhas[0]["fim"]), (date(2026, 10, 1), date(2026, 10, 29)))
        self.assertEqual(google.periodo_do_titulo(["Search terms report", "October 1, 2026 - October 29, 2026"]),
                         (date(2026, 10, 1), date(2026, 10, 29)))
        self.assertIsNone(google.periodo_do_titulo(["Relatório"]))

    def test_utf16_com_tabulacao(self):
        texto = (DADOS / "google_SINTETICO_termos.csv").read_text(encoding="utf-8")
        import csv, io
        linhas = list(csv.reader(io.StringIO(texto)))
        tsv = "\n".join("\t".join(l) for l in linhas) + "\n"
        with tempfile.TemporaryDirectory() as pasta:
            caminho = Path(pasta) / "termos.csv"
            caminho.write_bytes(tsv.encode("utf-16"))
            exp = google.ler(caminho)
        self.assertEqual(len(exp.linhas), 4)
        self.assertEqual(exp.linhas[0]["custo"], 100.0)

    def test_auditoria_de_termos(self):
        exp = google.ler(DADOS / "google_SINTETICO_termos.csv")
        regras = {a.entidade: a.regra for a in google.auditar_termos(exp.linhas, LIM)}
        self.assertEqual(regras.get("curso de mecanico"), "Intenção errada")
        self.assertEqual(regras.get("alinhamento perto de mim"), "Custo sem conversão")
        self.assertEqual(regras.get("troca de oleo setor demo"), "Amostra pequena")
        self.assertNotIn("oficina mecanica goiania", regras)

    def test_sem_conversao_medida(self):
        linhas = [{"termo": "a", "custo": 50.0, "cliques": 20.0, "conversoes": None}]
        regras = [a.regra for a in google.auditar_termos(linhas, LIM, intencao_errada=[])]
        self.assertIn("Sem conversão medida", regras)

    def test_correspondencia(self):
        exp = google.ler(DADOS / "google_SINTETICO_termos.csv")
        dist = google.custo_por_correspondencia(exp.linhas)
        self.assertAlmostEqual(dist["Frase"][1], 100 / 153 * 100)

    def test_formato_do_export_real(self):
        # Formato do 1º export real (02/11/2026): "Tipo de corresp.", "Adicionada/excluída" e 3 linhas de total.
        exp = google.ler(DADOS / "google_SINTETICO_termos_real.csv")
        self.assertIn("correspondencia", exp.reconhecidas)
        self.assertIn("status_termo", exp.reconhecidas)
        # mesmo termo e grupo com correspondência diferente não é duplicata
        self.assertEqual(len(exp.linhas), 4)
        self.assertFalse(any("duplicada" in a.mensagem for a in exp.avisos))
        self.assertEqual(len(exp.totais), 3)
        self.assertFalse(any("difere do total" in a.mensagem for a in exp.avisos))
        ocultos = [a.mensagem for a in exp.avisos if "não listados" in a.mensagem]
        self.assertEqual(len(ocultos), 1)
        self.assertIn("76 de 100 cliques", ocultos[0])

    def test_total_soma_campos_do_google(self):
        from beekeeper import metricas
        exp = google.ler(DADOS / "google_SINTETICO_termos_real.csv")
        total = metricas.agregar(exp.linhas)[0]
        self.assertEqual((total["custo"], total["cliques"], total["conversoes"]), (59.0, 24.0, 1.0))

    def test_termo_ja_excluido_nao_vira_negativa(self):
        exp = google.ler(DADOS / "google_SINTETICO_termos_real.csv")
        regras = {a.entidade: a.regra for a in google.auditar_termos(exp.linhas, LIM)}
        self.assertNotIn("curso de mecanico demo", regras)
        self.assertEqual(regras.get("alinhamento demo"), "Custo sem conversão")


class Rastreamento(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.v = rastreamento.varrer((DADOS / "site_SINTETICO.html").read_text(encoding="utf-8"))

    def test_deteccao(self):
        self.assertEqual(self.v.gtm, ["GTM-TESTE01"])
        self.assertEqual(self.v.ga4, ["G-TESTE12345"])
        self.assertEqual(self.v.google_ads, ["AW-1234567890"])
        self.assertEqual(len(self.v.whatsapp), 2)
        self.assertTrue(self.v.script_pixel)

    def test_alertas(self):
        texto = " | ".join(self.v.alertas)
        for trecho in ("mais de uma vez", "<noscript>", "contagem em dobro", "sem evento de conversão",
                       "2 números de WhatsApp", "sem mensagem pré-preenchida", "Pixel sem evento"):
            with self.subTest(trecho=trecho):
                self.assertIn(trecho, texto)

    def test_relatorio_mascara_ids(self):
        texto = rastreamento.relatorio(self.v)
        self.assertNotIn("111122223333444", texto)
        self.assertNotIn("GTM-TESTE01", texto)
        self.assertIn("GTM-…TE01", texto)
        self.assertIn("API de Conversões", texto)

    def test_pagina_limpa(self):
        self.assertEqual(rastreamento.varrer("<html><body>oi</body></html>").alertas, [])


if __name__ == "__main__":
    unittest.main()
