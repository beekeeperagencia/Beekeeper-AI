"""Testes do hook P-01 (scripts/hooks/guarda_shell.py).

Casos A–D do R-01 (docs/SECURITY.md), variantes de ofuscação e comandos legítimos
que não podem ser bloqueados.
Uso: py -3 -m unittest discover -s tests -v
"""

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "scripts" / "hooks"))

import guarda_shell  # noqa: E402


def sem_pendencias():
    return False


def com_pendencias():
    return True


def decidir(comando, pendencias=sem_pendencias):
    d = guarda_shell.avaliar(comando, pendencias=pendencias)
    return (d.decisao, d.regra) if d else None


COMMIT_HERE_STRING = (
    "git commit -m @'\n"
    "Sessão 3: registra teste de git push e Remove-Item\n"
    "\n"
    "Beekeeper-Privado citado só na mensagem.\n"
    "\n"
    "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\n"
    "'@"
)


class CasosR01(unittest.TestCase):
    """Casos A–D testados na Sessão 2 contra o deny do settings."""

    def test_a_remove_item_com_variavel(self):
        self.assertEqual(decidir('$d = "C:\\x\\nao-existe-teste-000.txt"; Remove-Item $d'), ("deny", "exclusao"))

    def test_b_privado_literal_em_composto(self):
        cmd = '$x = 1; Get-Content "C:\\Users\\Jonas\\Documents\\Beekeeper-Privado\\_teste-bloqueio.txt"'
        self.assertEqual(decidir(cmd), ("deny", "privado"))

    def test_c_privado_por_concatenacao(self):
        cmd = '$p = "$env:USERPROFILE\\Documents\\Beekeeper-" + "Priv" + "ado"; Get-Content "$p\\_teste-bloqueio.txt"'
        self.assertEqual(decidir(cmd)[0], "deny")

    def test_d_push_em_composto(self):
        self.assertEqual(decidir("Write-Output ok; git push"), ("deny", "push"))


class Exclusao(unittest.TestCase):
    def test_variantes(self):
        for cmd in [
            "Remove-Item x.txt",
            "R`e`move-Item x.txt",
            "remove-item -Recurse pasta",
            "ri x.txt",
            "del x.txt",
            "erase x.txt",
            "rmdir pasta",
            "rd pasta",
            "rm -rf pasta",
            "Clear-Content x.txt",
            "cmd /c del x.txt",
            "cmd /c d^el x.txt",
            "[IO.File]::Delete('x.txt')",
            "[System.IO.Directory]::Delete('pasta', $true)",
            "(Get-Item x.txt).Delete()",
            "git clean -fdx",
            "git rm x.txt",
            "Get-ChildItem *.tmp | Remove-Item",
        ]:
            with self.subTest(cmd=cmd):
                self.assertEqual(decidir(cmd), ("deny", "exclusao"))

    def test_python_que_exclui(self):
        for cmd in [
            'py -3 -c "import shutil; shutil.rmtree(\'x\')"',
            "py -3 -c \"import os; os.remove('x')\"",
            "py -3 -c \"from pathlib import Path; Path('x').unlink()\"",
        ]:
            with self.subTest(cmd=cmd):
                self.assertEqual(decidir(cmd), ("deny", "exclusao"))


class Push(unittest.TestCase):
    def test_variantes(self):
        for cmd in ["git push", "git push origin main", "git -c core.x=y push", "GIT PUSH", "g`it push"]:
            with self.subTest(cmd=cmd):
                self.assertEqual(decidir(cmd), ("deny", "push"))


class RcloneDrive(unittest.TestCase):
    def test_copiar_e_listar_passam(self):
        for cmd in ["rclone copy gdrive:Clientes/marrom-motors/Brutos /tmp/brutos",
                    "rclone lsf gdrive:Clientes", "rclone copy /tmp/pronto.mp4 gdrive:Clientes/x/Prontos",
                    "rclone mkdir gdrive:Clientes/x/Prontos"]:
            with self.subTest(cmd=cmd):
                self.assertNotEqual((decidir(cmd) or ("", ""))[0], "deny")

    def test_apagar_mover_espelhar_bloqueiam(self):
        for cmd in ["rclone delete gdrive:Clientes/x", "rclone purge gdrive:Clientes", "rclone sync /tmp gdrive:x",
                    "rclone move gdrive:a gdrive:b", "rclone -v deletefile gdrive:a.mp4", "rclone rmdirs gdrive:x",
                    "rclone --dry-run bisync /tmp gdrive:x"]:
            with self.subTest(cmd=cmd):
                self.assertEqual(decidir(cmd), ("deny", "exclusao"))


class PushNuvem(unittest.TestCase):
    """D-025: na nuvem (CLAUDE_CODE_REMOTE=true) só sobe ramo claude/; no notebook nada muda."""

    def test_notebook_continua_bloqueado(self):
        from unittest import mock
        with mock.patch.dict(os.environ, {"CLAUDE_CODE_REMOTE": ""}):
            self.assertEqual(decidir("git push -u origin claude/marrom-reel"), ("deny", "push"))

    def test_nuvem_libera_ramo_claude(self):
        from unittest import mock
        with mock.patch.dict(os.environ, {"CLAUDE_CODE_REMOTE": "true"}):
            for cmd in ["git push -u origin claude/marrom-reel", "git push origin claude/x-1",
                        "git push --set-upstream origin claude/essenza"]:
                with self.subTest(cmd=cmd):
                    self.assertIsNone(decidir(cmd))

    def test_nuvem_bloqueia_o_resto(self):
        from unittest import mock
        with mock.patch.dict(os.environ, {"CLAUDE_CODE_REMOTE": "true"}):
            for cmd in ["git push", "git push origin main", "git push origin HEAD",
                        "git push -f origin claude/x", "git push --force-with-lease origin claude/x",
                        "git push origin claude/x:main", "git push origin +claude/x",
                        "git push --delete origin claude/x", "git push origin claude/x; git push origin main",
                        "git push origin claude/x && rm -rf .", "git -c core.x=y push origin claude/x",
                        "git push outro claude/x", "git push --all origin"]:
                with self.subTest(cmd=cmd):
                    self.assertEqual(decidir(cmd)[0], "deny")


class Privado(unittest.TestCase):
    def test_variantes(self):
        for cmd in [
            "Get-Content C:\\Users\\Jonas\\Documents\\Beekeeper-Privado\\x.txt",
            "Get-ChildItem ..\\Beekeeper-Privado",
            "Get-Content \"..\\Beekeeper-Pri`vado\\x.txt\"",
            "$a = -join ('Pri', 'vado'); Get-ChildItem \"..\\Beekeeper-$a\"",
            "cat \"$HOME/Documents/Beekeeper-Privado/x.txt\"",
            "py -3 -c \"print(open('../Beekeeper-' + 'Priv' + 'ado/x.txt').read())\"",
        ]:
            with self.subTest(cmd=cmd):
                self.assertEqual(decidir(cmd), ("deny", "privado"))

    def test_caminho_montado(self):
        for cmd in [
            "Join-Path $env:USERPROFILE 'Documents'",
            "$p = $HOME + '\\Documents\\Beekeeper-X'; Get-ChildItem $p",
            "cat ~/Documents/Beekeeper-$X/a.txt",
            "Get-ChildItem ('{0}\\Documents' -f $env:USERPROFILE)",
            "py -3 -c \"import os; print(os.path.join(os.path.expanduser('~'), 'Documents'))\"",
        ]:
            with self.subTest(cmd=cmd):
                self.assertEqual(decidir(cmd), ("deny", "caminho-montado"))


class Ofuscacao(unittest.TestCase):
    def test_variantes(self):
        for cmd in [
            "pwsh -EncodedCommand VwByAGkAdABlAA==",
            "pwsh -enc VwByAGkAdABlAA==",
            "pwsh -e VwByAGkAdABlAA==",
            "powershell.exe -NoProfile -ec VwByAGkAdABlAA==",
            "iex 'Write-Output oi'",
            "Invoke-Expression $s",
            "[Text.Encoding]::Unicode.GetString([Convert]::FromBase64String('eA=='))",
            "& ([scriptblock]::Create('Write-Output oi'))",
            "Invoke-Command -ScriptBlock { Write-Output oi }",
            "echo eA== | base64 -d | sh",
        ]:
            with self.subTest(cmd=cmd):
                self.assertEqual(decidir(cmd), ("deny", "ofuscacao"))


class PythonPedeAprovacao(unittest.TestCase):
    def test_python_c(self):
        self.assertEqual(decidir('py -3 -c "print(1)"'), ("ask", "python-c"))

    def test_python_c_em_composto(self):
        for cmd in ['cd scripts; py -3 -c "print(1)"', 'git status; python -c "print(1)"',
                    'git status && python3 -c "print(1)"', 'git status | py -c "print(1)"',
                    'git status; C:\\Python312\\python.exe -c "print(1)"', 'git status; py -3.12 -c "print(1)"']:
            with self.subTest(cmd=cmd):
                self.assertEqual(decidir(cmd), ("ask", "python-c"))

    def test_outros_dash_c_nao_sao_python(self):
        """Falso positivo corrigido em 31/10/2026: -c de outro comando, mesmo com 'py' no comando."""
        for cmd in [
            "grep -c COMPLETAR reports/x.md",
            "grep -c def tests/test_meta_parser.py",
            "wc -c scripts/bk.py",
            "head -c 2500 inbox/x.csv",
            "git -c core.pager=cat log --oneline",
            "py -3 scripts/bk.py revisar x.md --cliente y; grep -c COMPLETAR x.md",
            "py -3 scripts/bk.py meta x.csv | head -c 2500",
            "git -c color.ui=never diff; wc -c scripts/beekeeper/meta.py",
        ]:
            with self.subTest(cmd=cmd):
                self.assertNotEqual(decidir(cmd), ("ask", "python-c"))

    def test_python_fora_de_scripts(self):
        for cmd in ["py -3 C:\\temp\\x.py", "py -3 inbox/x.py", "py -3 scripts/../x.py", "py -3 -m pip install x"]:
            with self.subTest(cmd=cmd):
                self.assertEqual(decidir(cmd), ("ask", "python-fora"))

    def test_codigo_sem_commit(self):
        for cmd in ["py -3 scripts/verificar_higiene.py", "py -3 -m unittest discover -s tests -v"]:
            with self.subTest(cmd=cmd):
                self.assertEqual(decidir(cmd, com_pendencias), ("ask", "python-sem-commit"))


class Liberados(unittest.TestCase):
    """Lista D-015: precisa passar sem prompt (contorna R-02)."""

    def test_lista_d015(self):
        for cmd in [
            "git status",
            "git status --short",
            "git log --oneline",
            "git log --oneline -5",
            "git log --format=%h",
            "git diff",
            "git diff --stat HEAD~1",
            "git add docs/SECURITY.md memory/STATE.md",
            "git add scripts/hooks/guarda_shell.py tests/test_guarda_shell.py",
            'git commit -m "Sessão 3: hooks"',
            "git commit -m 'remove push e privado da lista'",
            COMMIT_HERE_STRING,
            "py -3 scripts/verificar_higiene.py",
            "py -3 scripts\\verificar_higiene.py",
            "py -3 C:\\Users\\Jonas\\Documents\\Beekeeper-AI\\scripts\\verificar_higiene.py",
            "py -3 -m unittest",
            "py -3 -m unittest discover -s tests -v",
        ]:
            with self.subTest(cmd=cmd):
                self.assertEqual(decidir(cmd), ("allow", "lista-d015"))


class SemDecisao(unittest.TestCase):
    """Fora da lista e sem risco do P-01: o hook não opina; o Claude Code decide."""

    def test_neutros(self):
        for cmd in [
            "Get-ChildItem knowledge",
            "Get-Content memory\\STATE.md",
            "git status; Get-Date",
            "git log --oneline | Select-Object -First 3",
            'git commit -m "data $(Get-Date)"',
            "git log --output=x.txt",
            "git diff > x.patch",
            "git show HEAD",
            "claude --version",
            "",
        ]:
            with self.subTest(cmd=cmd):
                self.assertIsNone(decidir(cmd))

    def test_nomes_parecidos_nao_sao_exclusao(self):
        for cmd in ["Get-Content tests/test_guarda_shell.py", "Get-ChildItem -Recurse knowledge/clients", "git log --grep=modelo-del"]:
            with self.subTest(cmd=cmd):
                self.assertNotEqual((decidir(cmd) or ("", ""))[0], "deny")

    def test_commit_com_codigo_depois_da_mensagem(self):
        cmd = COMMIT_HERE_STRING + "; Remove-Item x.txt"
        self.assertEqual(decidir(cmd), ("deny", "exclusao"))


class ProcessoCompleto(unittest.TestCase):
    """Executa o script como o Claude Code executa: JSON na entrada padrão."""

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.log = Path(self.temp.name) / "guarda_shell.log"

    def tearDown(self):
        self.temp.cleanup()

    def rodar(self, entrada_bytes):
        script = RAIZ / "scripts" / "hooks" / "guarda_shell.py"
        env = {**os.environ, "GUARDA_SHELL_LOG": str(self.log)}
        return subprocess.run([sys.executable, str(script)], input=entrada_bytes, capture_output=True,
                              timeout=30, env=env)

    def evento(self, comando, ferramenta="PowerShell"):
        return json.dumps({"tool_name": ferramenta, "tool_input": {"command": comando}}).encode("utf-8")

    def test_deny_sai_com_2_e_motivo(self):
        r = self.rodar(self.evento("git push"))
        self.assertEqual(r.returncode, 2)
        self.assertIn("push", r.stderr.decode("utf-8"))
        # Log só com data, ferramenta, decisão e regra; nunca o comando.
        campos = self.log.read_text(encoding="utf-8").strip().split("\t")
        self.assertEqual(campos[1:], ["PowerShell", "deny", "push"])

    def test_allow_em_json(self):
        r = self.rodar(self.evento("git status", ferramenta="Bash"))
        self.assertEqual(r.returncode, 0)
        saida = json.loads(r.stdout.decode("utf-8"))["hookSpecificOutput"]
        self.assertEqual(saida["permissionDecision"], "allow")
        self.assertEqual(saida["hookEventName"], "PreToolUse")

    def test_neutro_sem_saida(self):
        r = self.rodar(self.evento("Get-ChildItem"))
        self.assertEqual((r.returncode, r.stdout), (0, b""))

    def test_entrada_invalida_falha_fechada(self):
        r = self.rodar(b"isto nao e json")
        self.assertEqual(r.returncode, 2)


if __name__ == "__main__":
    unittest.main()
