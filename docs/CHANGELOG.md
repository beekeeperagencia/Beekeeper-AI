# Changelog

## 30/10/2026 · Sessão 3, hooks
- Problema conhecido R-02: o analisador de PowerShell do Claude Code falha em todo comando ("Linha de comando muito longa"), então a lista allow do settings nunca vale. Deny continua valendo (teste 4). Registrado em `docs/SECURITY.md` e `docs/INTEGRATIONS.md`.
- Hook P-01 `scripts/hooks/guarda_shell.py`: deny para exclusão, push, Beekeeper-Privado, caminho montado e ofuscação; ask para Python fora da regra; allow para a lista da D-015 em comando simples (contorna o R-02).
- Hook `scripts/hooks/registro_isolamento.py`: registra acesso a pastas de cliente em `logs/isolamento.jsonl`.
- `tests/test_guarda_shell.py` e `tests/test_registro_isolamento.py` (29 testes). Teste 5 com `claude -p`.
- `.gitignore`: `logs/`. `SECURITY.md`: removida duplicata em "Outros limites".

## 30/10/2026 · Início da Sessão 3, aprovações pendentes
- D-011 (LESSONS fora de tarefas de cliente) e D-012 (compliance em fonte única) aprovadas por Jonas; OQ-12 resolvida.

## 30/10/2026 · Sessão 2, decisões finais de Jonas (3º commit)
- `settings.json`: allow de Python restrito a `py -3 scripts/*` (+ `scripts\*`) e `py -3 -m unittest*` (D-015 revisada; R-01 atualizado).
- Hooks de shell (P-01) e de isolamento aprovados para a Sessão 3 (D-017).
- Beekeeper-Privado sem conteúdo sensível; barreira real adiada (D-018).
- 9Eixos: escopo = Kanban (D-019); risco do BM aceito e plano de migração em `knowledge/clients/9eixos-brasil/decisoes.md` (D-020, OQ-18).
- 9Eixos: criado `campanhas.md` com o dia 1 (28/09/2026), que faltava na importação do SEED.

## 30/10/2026 · Sessão 2, ajustes pós-revisão de Jonas (2º commit)
- Recriados 6 arquivos do `_TEMPLATE` (marca, oferta, campanhas, kpis, decisoes, fontes); D-013 atualizada.
- `settings.json`: lista allow para `py -3 *`, `git status/add/commit/log/diff` (D-015).
- Teste 3 (comandos compostos): compostos com texto literal negados; caminho montado por concatenação leu o arquivo-canário do Beekeeper-Privado. Registrado como risco R-01 em `docs/SECURITY.md`, com proposta de hook PreToolUse P-01 (não implementado; OQ-16) e barreira real (OQ-17). D-016.
- CLAUDE.md: regra explícita de nunca acessar o Beekeeper-Privado, nem por caminho montado.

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

**Não feito por decisão de Jonas:** cadastro da Aprova Brasil.

## 29/10/2026 · Sessão 1 / Fase 0: diagnóstico
- Auditoria do ambiente e arquitetura aprovadas (somente leitura).
