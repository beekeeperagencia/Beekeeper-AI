# Changelog

## 30/10/2026 · Sessão 2 / Fase 1: fundação local
**Criado**
- Workspace `C:\Users\Jonas\Documents\Beekeeper-AI`, Git local (branch `main`, identidade só no repositório, `core.autocrlf=false`, `.gitattributes` com LF).
- `CLAUDE.md`, `README.md`, `.gitignore`, `.claude/settings.json` (40 deny, 9 ask, `env.PYTHONUTF8=1`).
- `knowledge/agency/` (6 arquivos), `knowledge/playbooks/` (2), `knowledge/clients/` (11 clientes ativos + `_TEMPLATE`), `knowledge/archive/` (3).
- `memory/` (INDEX, STATE, DECISIONS D-001 a D-014, LESSONS L-01 a L-13, OPEN_QUESTIONS OQ-01 a OQ-15).
- `templates/` (6), `docs/` (ENVIRONMENT, ARCHITECTURE, SECURITY, INTEGRATIONS, ROADMAP, CHANGELOG, `briefing/` com os 2 arquivos originais).
- `scripts/verificar_higiene.py`.
- Fora do workspace: `C:\Users\Jonas\Documents\Beekeeper-Privado\_teste-bloqueio.txt` (arquivo-canário).

**Instalado:** Git 2.56.0.windows.3 e VS Code 1.143.1 (winget, autorizados por Jonas).

**Testado:** UTF-8 sem BOM; deny de MCP, Read, PowerShell, `git push`, `Remove-Item`; carregamento do CLAUDE.md; `env` do settings; higiene (0 problemas).

**Não feito por decisão de Jonas:** cadastro da Aprova Brasil; arquivos vazios do `_TEMPLATE`.

## 29/10/2026 · Sessão 1 / Fase 0: diagnóstico
- Auditoria do ambiente e arquitetura aprovadas (somente leitura).
