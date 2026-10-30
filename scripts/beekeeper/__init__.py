"""Biblioteca do Beekeeper AI OS (Python, biblioteca padrão).

Ponto de entrada de linha de comando: `py -3 scripts/bk.py <comando>`.
"""

from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
MAPEAMENTOS = RAIZ / "scripts" / "mapeamentos"
