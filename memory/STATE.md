# Estado da implantação

> Última atualização: 30/10/2026, fim da Sessão 2.

## Onde estamos
- **Fase 0 (diagnóstico):** concluída 29/10/2026.
- **Fase 1 (fundação local):** concluída 30/10/2026. Workspace, CLAUDE.md, settings com bloqueios testados, cadastros do SEED, memória, docs, Git com commit inicial.
- **Próxima: Sessão 3 / Fase 2.**

## Próximo passo (Sessão 3)
1. Confirmar na versão instalada o formato de agents (`.claude/agents/`) e Skills (`.claude/skills/<nome>/SKILL.md`) com um teste de reconhecimento antes de escrever os definitivos.
2. Criar Gestor de Conhecimento e Auditor de Performance (somente leitura).
3. Criar Skills `auditoria-meta-ads`, `relatorio-performance`, `triagem-inbox`.
4. Parser de CSV do Meta (cabeçalhos PT/EN em arquivo editável, números BR, datas DD/MM/AAAA, vazios, totais, duplicatas, sobreposição de período) + `unittest`. Reaproveitar a lógica do sistema HTML multi-cliente se Jonas fornecer o arquivo.
5. Relatório DEMONSTRAÇÃO com dados SINTÉTICOS.
6. Teste de isolamento (decidir OQ-13: hook de registro de leituras).
7. Commit + atualizar este arquivo.

## Pendências com Jonas (prioridade)
0. **Segurança (alta):** decidir OQ-16 (hook de shell P-01) e OQ-17 (barreira real para o Beekeeper-Privado). Hoje o deny de shell é contornável com caminho montado (SECURITY R-01), e `py -3 *` está liberado sem confirmação.
1. **Exports Meta Ads de set/out da AGSMB até 15/11/2026** (define o piloto: D-008, OQ-08).
2. Aplicar canal `stable` do Claude Code (comando no resumo da Sessão 2; D-007).
3. Decidir OQ-11 (ativos da 9Eixos no BM da agência) e OQ-10 (escopo da 9Eixos).
4. Aprovar D-011, D-012 (OQ-12) e o hook de isolamento (OQ-13).
5. Se possível, fornecer o HTML do sistema multi-cliente de performance (lógica do parser) e um export real do Meta (cabeçalhos).
6. Demais OPEN_QUESTIONS.

## Avisos
- Regras do projeto só valem com o Claude Code aberto dentro de `Beekeeper-AI`.
- Terminais abertos antes da instalação do Git não o enxergam: abrir terminal novo.
- Se OQ-16 for aprovada antes da Sessão 3, implementar o hook P-01 primeiro (com `tests/test_guarda_shell.py`), possivelmente junto com o hook de isolamento da OQ-13.
