"""Testes do hook de isolamento (scripts/hooks/registro_isolamento.py).

Uso: py -3 -m unittest discover -s tests -v
"""

import sys
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "scripts" / "hooks"))

import registro_isolamento as ri  # noqa: E402

ABS = str(RAIZ)


def slugs(ferramenta, entrada):
    return sorted(s for s, _ in ri.extrair(ferramenta, entrada))


class Leituras(unittest.TestCase):
    def test_read_absoluto_e_relativo(self):
        self.assertEqual(slugs("Read", {"file_path": ABS + "\\knowledge\\clients\\agsmb\\perfil.md"}), ["agsmb"])
        self.assertEqual(slugs("Read", {"file_path": "knowledge/clients/maxcar/campanhas.md"}), ["maxcar"])
        self.assertEqual(slugs("Read", {"file_path": ABS + "/reports/9eixos-brasil/2026-10-30_auditoria.md"}),
                         ["9eixos-brasil"])

    def test_edit_e_write_tambem_contam(self):
        self.assertEqual(slugs("Write", {"file_path": "reports/altiv-capital/x.md"}), ["altiv-capital"])
        self.assertEqual(slugs("Edit", {"file_path": "knowledge/clients/faktor/perfil.md"}), ["faktor"])

    def test_fora_de_cliente_nao_registra(self):
        for entrada in [
            {"file_path": ABS + "\\memory\\STATE.md"},
            {"file_path": "knowledge/playbooks/estilo-conteudo.md"},
            {"file_path": "knowledge/clients/_TEMPLATE/perfil.md"},
            {"file_path": "knowledge/clients/README.md"},
            {"file_path": "C:\\outro\\knowledge\\clients\\agsmb\\x.md"},
        ]:
            with self.subTest(entrada=entrada):
                self.assertEqual(slugs("Read", entrada), [])


class Buscas(unittest.TestCase):
    def test_grep_na_raiz_le_todos(self):
        self.assertEqual(slugs("Grep", {"pattern": "CPL"}), ["*"])
        self.assertEqual(slugs("Grep", {"pattern": "CPL", "path": ABS}), ["*"])
        self.assertEqual(slugs("Grep", {"pattern": "CPL", "path": "knowledge/clients"}), ["*"])

    def test_grep_restrito(self):
        self.assertEqual(slugs("Grep", {"pattern": "CPL", "path": "knowledge/clients/agsmb"}), ["agsmb"])
        self.assertEqual(slugs("Grep", {"pattern": "CPL", "glob": "knowledge/clients/maxcar/**"}), ["maxcar"])
        self.assertEqual(slugs("Grep", {"pattern": "knowledge/clients/agsmb", "path": "docs"}), [])

    def test_glob(self):
        self.assertEqual(slugs("Glob", {"pattern": "knowledge/clients/*/perfil.md"}), ["*"])
        self.assertEqual(slugs("Glob", {"pattern": "**/*.md"}), ["*"])
        self.assertEqual(slugs("Glob", {"pattern": "*.md", "path": "knowledge/clients/agsmb"}), ["agsmb"])
        self.assertEqual(slugs("Glob", {"pattern": "*.py", "path": "scripts"}), [])

    def test_glob_na_raiz_fora_de_clientes_nao_conta(self):
        # Falso positivo encontrado no teste de isolamento da Sessão 3 (Glob em knowledge/playbooks a partir da raiz).
        self.assertEqual(slugs("Glob", {"pattern": "knowledge/playbooks/*.md"}), [])
        self.assertEqual(slugs("Glob", {"pattern": "knowledge/playbooks/*", "path": "."}), [])
        self.assertEqual(slugs("Glob", {"pattern": "knowledge/playbooks/*", "path": ABS}), [])
        self.assertEqual(slugs("Glob", {"pattern": "knowledge/*/perfil.md"}), ["*"])
        self.assertEqual(slugs("Glob", {"pattern": "reports/**"}), ["*"])
        self.assertEqual(slugs("Glob", {"pattern": "*.md", "path": "."}), ["*"])
        self.assertEqual(slugs("Grep", {"pattern": "CPL", "glob": "docs/**"}), [])

    def test_prefixo_fixo(self):
        self.assertEqual(ri.prefixo_fixo("knowledge/playbooks/*.md"), "knowledge/playbooks")
        self.assertEqual(ri.prefixo_fixo("**/*.md"), "")
        self.assertEqual(ri.prefixo_fixo("knowledge/*/perfil.md"), "knowledge")
        self.assertEqual(ri.prefixo_fixo("docs"), "docs")
        self.assertEqual(ri.prefixo_fixo("."), "")


class Shell(unittest.TestCase):
    def test_comandos(self):
        self.assertEqual(slugs("PowerShell", {"command": "Get-Content knowledge\\clients\\agsmb\\perfil.md"}), ["agsmb"])
        self.assertEqual(slugs("Bash", {"command": "cat reports/maxcar/a.md knowledge/clients/agsmb/b.md"}),
                         ["agsmb", "maxcar"])
        self.assertEqual(slugs("Bash", {"command": "ls knowledge/clients"}), ["*"])
        self.assertEqual(slugs("Bash", {"command": "git status"}), [])


if __name__ == "__main__":
    unittest.main()
