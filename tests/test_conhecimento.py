"""Testes do Gestor de Conhecimento (scripts/beekeeper/conhecimento.py), em workspace SINTÉTICO temporário."""

import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "scripts"))

from beekeeper import conhecimento as gc  # noqa: E402

DADOS = RAIZ / "tests" / "dados"


class WorkspaceSintetico(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        r = self.raiz = Path(self._tmp.name)
        clientes = r / "knowledge" / "clients"
        shutil.copytree(RAIZ / "knowledge" / "clients" / "_TEMPLATE", clientes / "_TEMPLATE")
        for slug in ("demo-a", "demo-b", "demo-c"):
            (clientes / slug).mkdir(parents=True)
            (clientes / slug / "perfil.md").write_text(
                "# Demo: perfil\n\n> Origem padrão: SINTÉTICO · Status padrão dos fatos: histórico\n\n- fato [confirmado 29/10/2026]\n",
                encoding="utf-8")
            (clientes / slug / "fontes.md").write_text("# fontes\n", encoding="utf-8")
        (r / "knowledge" / "archive").mkdir()
        (r / "knowledge" / "archive" / "inativos.md").write_text("- Velho Cliente: encerrado\n", encoding="utf-8")
        (r / "CLAUDE.md").write_text("- **Concorrentes diretos:** `demo-a`, `demo-b`. Outro `demo-x` na mesma linha.\n",
                                     encoding="utf-8")
        self.inbox = r / "inbox"
        self.inbox.mkdir()


class Triagem(WorkspaceSintetico):
    def criar(self, nome, conteudo="x"):
        (self.inbox / nome).write_text(conteudo, encoding="utf-8")

    def test_sem_cliente_so_le_nomes(self):
        self.criar("demo-a_export-meta_2026-10-15.csv", "Nome,Telefone\nFulano,(62) 99999-0000\n")
        self.criar("demo-b_briefing_2026-10-20.md")
        self.criar("arquivo solto.pdf")
        self.criar("README.md")
        itens = {i.arquivo: i for i in gc.triagem(self.inbox, raiz=self.raiz)}
        self.assertEqual(len(itens), 3)
        self.assertEqual(itens["demo-a_export-meta_2026-10-15.csv"].slug, "demo-a")
        # Sem --cliente o conteúdo não é aberto: o dado pessoal não pode ter sido detectado.
        self.assertEqual(itens["demo-a_export-meta_2026-10-15.csv"].alertas, [])
        self.assertTrue(itens["arquivo solto.pdf"].problemas)

    def test_com_cliente_filtra_e_analisa(self):
        self.criar("demo-a_export-meta_2026-10-15.csv", "Nome,Telefone\nFulano,(62) 99999-0000\n")
        self.criar("demo-b_briefing_2026-10-20.md", "cpf 123.456.789-00")
        itens = gc.triagem(self.inbox, cliente="demo-a", raiz=self.raiz)
        self.assertEqual([i.slug for i in itens], ["demo-a"])
        self.assertTrue(any("LGPD" in a for a in itens[0].alertas))

    def test_export_meta_resumido(self):
        shutil.copy(DADOS / "meta_SINTETICO_pt_anuncio.csv", self.inbox / "demo-a_export-meta_2026-10-16.csv")
        item = gc.triagem(self.inbox, cliente="demo-a", raiz=self.raiz)[0]
        self.assertTrue(any("nível anúncio" in d and "4 linha(s)" in d for d in item.detalhes))
        self.assertIn("fontes.md", item.destino)

    def test_slug_tipo_data_e_sensivel(self):
        ativos = ["demo-a"]
        self.assertTrue(gc.classificar_nome("outro_briefing_2026-10-01.md", ativos).problemas)
        self.assertTrue(gc.classificar_nome("demo-a_xyz_2026-10-01.md", ativos).problemas)
        self.assertTrue(gc.classificar_nome("demo-a_briefing_2026-13-01.md", ativos).problemas)
        self.assertTrue(gc.classificar_nome("demo-a_contrato_2026-10-01.pdf", ativos).alertas)
        self.assertEqual(gc.classificar_nome("demo-a_briefing_2026-10-01.md", ativos).problemas, [])


class Cadastro(WorkspaceSintetico):
    def test_cadastro_ok(self):
        self.assertEqual(gc.checar_cadastro("demo-a", self.raiz), [])

    def test_cadastro_com_problemas(self):
        pasta = self.raiz / "knowledge" / "clients" / "demo-c"
        (pasta / "fontes.md").unlink()
        (pasta / "campanhas.md").write_text("# sem cabeçalho\n- dado [confirmado]\n- lead (62) 98888-1111\n",
                                            encoding="utf-8")
        problemas = " | ".join(gc.checar_cadastro("demo-c", self.raiz))
        for trecho in ("falta fontes.md", "cabeçalho", "sem data", "dado pessoal"):
            with self.subTest(trecho=trecho):
                self.assertIn(trecho, problemas)

    def test_novo_cliente(self):
        pasta = gc.novo_cliente("demo-novo", "Demo Novo", self.raiz)
        texto = (pasta / "perfil.md").read_text(encoding="utf-8")
        self.assertIn("Demo Novo", texto)
        self.assertIn("`demo-novo`", texto)
        with self.assertRaises(FileExistsError):
            gc.novo_cliente("demo-novo", "Demo Novo", self.raiz)
        with self.assertRaises(ValueError):
            gc.novo_cliente("Demo Acentuação", "x", self.raiz)
        with self.assertRaises(FileExistsError):
            gc.novo_cliente("velho-cliente", "Velho", self.raiz)


class Isolamento(WorkspaceSintetico):
    def gravar_log(self, registros):
        log = self.raiz / "logs" / "isolamento.jsonl"
        log.parent.mkdir()
        log.write_text("\n".join(json.dumps(r) for r in registros) + "\n", encoding="utf-8")
        return log

    def test_grupo_lido_do_claude_md(self):
        self.assertEqual(gc.grupo_concorrentes(self.raiz), {"demo-a", "demo-b", "demo-x"})

    def test_sessoes(self):
        log = self.gravar_log([
            {"sessao": "s1", "slug": "demo-a"}, {"sessao": "s1", "slug": "demo-a"},
            {"sessao": "s2", "slug": "demo-a"}, {"sessao": "s2", "slug": "demo-c"},
            {"sessao": "s3", "slug": "demo-a"}, {"sessao": "s3", "slug": "demo-b"},
            {"sessao": "s4", "slug": "*"},
        ])
        achados = {s: grave for s, _, grave, _ in gc.analisar_isolamento(log, raiz=self.raiz)}
        self.assertNotIn("s1", achados)
        self.assertFalse(achados["s2"])   # dois clientes, fora do grupo de concorrentes
        self.assertTrue(achados["s3"])    # concorrentes na mesma sessão
        self.assertTrue(achados["s4"])    # leitura de todas as pastas
        self.assertEqual(gc.resumo_sessao("s2", log, self.raiz), {"demo-a", "demo-c"})

    def test_log_inexistente(self):
        self.assertEqual(gc.analisar_isolamento(self.raiz / "nao-existe.jsonl", raiz=self.raiz), [])


if __name__ == "__main__":
    unittest.main()
