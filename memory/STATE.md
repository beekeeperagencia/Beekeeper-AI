# Estado da implantação

> Última atualização: 30/10/2026, fim da Sessão 2.

## Onde estamos
- **Fase 0 (diagnóstico):** concluída 29/10/2026.
- **Fase 1 (fundação local):** concluída 30/10/2026. Workspace, CLAUDE.md, settings com bloqueios testados, cadastros do SEED, memória, docs, Git (3 commits).
- **Próxima: Sessão 3 / Fase 2.**

## Próximo passo (Sessão 3), nesta ordem
1. **Hooks (D-017):** confirmar na versão instalada o formato de hooks `PreToolUse` (entrada JSON, código de saída para bloquear). Implementar em Python stdlib:
   - `guarda_shell` (P-01 em `docs/SECURITY.md`): exclusão, git push, Beekeeper-Privado (inclusive caminho montado), ofuscação;
   - registro de leituras em `knowledge/clients/` e `reports/` para o teste de isolamento.
   Testes `unittest` com os casos A–D do R-01, variantes de ofuscação e comandos legítimos que não podem ser bloqueados. Repetir o teste de bloqueio com `claude -p` (método em `docs/INTEGRATIONS.md`).
2. Confirmar o formato de agents (`.claude/agents/`) e Skills (`.claude/skills/<nome>/SKILL.md`) com teste de reconhecimento.
3. Criar Gestor de Conhecimento e Auditor de Performance (somente leitura).
4. Criar Skills `auditoria-meta-ads`, `relatorio-performance`, `triagem-inbox`.
5. Parser de CSV do Meta (cabeçalhos PT/EN em arquivo editável, números BR, datas DD/MM/AAAA, vazios, totais, duplicatas, sobreposição de período) + `unittest`.
6. Relatório DEMONSTRAÇÃO com dados SINTÉTICOS.
7. Teste de isolamento com o log do hook.
8. Commit + atualizar este arquivo.

## Pendências com Jonas (prioridade)
1. **Exports Meta Ads de set/out da AGSMB até 15/11/2026** (define o piloto: D-008, OQ-08).
2. Aplicar canal `stable` do Claude Code (D-007).
3. Migração do BM da 9Eixos: validar o plano e combinar data com o cliente (OQ-18).
4. Aprovar D-011 e D-012 (OQ-12).
5. Se possível: HTML do sistema multi-cliente de performance e um export real do Meta (cabeçalhos para o parser).
6. Demais OPEN_QUESTIONS (OQ-01 a OQ-09, OQ-14, OQ-15).

## Avisos
- Regras do projeto só valem com o Claude Code aberto dentro de `Beekeeper-AI`.
- Terminais abertos antes da instalação do Git não o enxergam: abrir terminal novo.
- Nada sensível no Beekeeper-Privado (D-018): o bloqueio de shell é contornável (R-01) até o hook P-01 existir.
