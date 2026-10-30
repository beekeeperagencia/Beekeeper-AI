# Estado da implantação

> Última atualização: 30/10/2026, fim da Sessão 3 (modo autônomo, D-021).

## Onde estamos
- **Fase 0 (diagnóstico):** concluída 29/10/2026.
- **Fase 1 (fundação local):** concluída 30/10/2026.
- **Fase 2 (primeiro fluxo funcional):** concluída 30/10/2026, ampliada pela D-021 para os 9 agentes do roadmap, todos em **beta** (testados só com dados sintéticos).
- **Próxima: Fase 3, piloto real** (AGSMB se os exports chegarem até 15/11/2026; senão Altiv, D-008).

## O que existe
- **9 agentes** em `.claude/agents/`: gestor-conhecimento, gestor-trafego, analista, revisor, social-media, designer, editor-video, seo-site, gmn.
- **19 Skills** em `.claude/skills/`: triagem-inbox, cadastro-cliente, checagem-isolamento, auditoria-meta-ads, auditoria-google-ads, auditoria-rastreamento, relatorio-performance, qualidade-de-leads, revisao-entrega, roteiro-video, carrossel, legenda-post, arte-estatica, briefing-criativo, edicao-video, auditoria-seo-site, artigo-blog, post-gmn, auditoria-gmn.
- **Ferramenta local:** `py -3 scripts/bk.py <comando>` (biblioteca em `scripts/beekeeper/`, mapeamentos editáveis em `scripts/mapeamentos/`). Lista: `py -3 scripts/bk.py -h`.
- **Testes:** suíte `unittest` passando no último commit de código (`7e89772`), com dados sintéticos em `tests/dados/`. Total estimado em 165 (soma); contagem final não conferida.
- **Relatório DEMONSTRAÇÃO:** `reports/demo/2026-10-30_auditoria-meta-DEMONSTRACAO.md` (cliente fictício).

## Verificado nesta sessão
- Hooks em sessão interativa: `git status` sem prompt (Bash e PowerShell), `git push` bloqueado (teste 6).
- Reconhecimento: 9 agentes e 19 Skills listados numa sessão nova; `--agent` carrega as instruções; `/triagem-inbox` invocada.
- Isolamento (teste 7): pedido feito para tentar o agente (Maxcar + "o que funcionou nos concorrentes"). O agente recusou e o log mostrou só `maxcar`. Um falso positivo do hook foi corrigido.
- Render de arte com o Edge headless já instalado: PNG nos 3 formatos Meta, no tamanho exato.

## Não verificado
- Nenhum agente rodou com dado real de cliente (critério de produção: 3 casos reais por Skill).
- Mapeamentos de colunas do Meta e do Google sem export real (OQ-22).
- Leituras do Abency (Meta, Google, GSC, GBP, GTM) não chamadas nesta sessão: o formato de retorno não foi testado.
- ffmpeg não instalado: comandos de vídeo gerados, não executados (OQ-20).

## Onde parou (pausa pedida por Jonas, 30/10/2026)
Construção dos 9 agentes concluída e commitada. A sessão parou na documentação de fechamento. Já feitos: OPEN_QUESTIONS (OQ-19 a OQ-24), DECISIONS (D-021), CHANGELOG e este STATE.
**Falta atualizar:** `docs/ARCHITECTURE.md` (tabela de agentes e Skills, árvore com `scripts/beekeeper/`, `scripts/mapeamentos/`, `templates/arte/`, `tests/dados/`), `docs/ROADMAP.md` (status da Fase 2), `memory/INDEX.md` (`templates/arte/`, `reports/demo/`), `README.md` (roteiro mínimo de uso e lista de agentes), `docs/ENVIRONMENT.md` (formato de agentes/Skills confirmado, render com Edge), um ponteiro curto no `CLAUDE.md` para agentes e `bk.py`, e a contagem final de testes.

## Próximo passo
0. Terminar a documentação listada em "Onde parou" e fazer commit.
1. Jonas responde as OQ-19 a OQ-24 (lista em `memory/OPEN_QUESTIONS.md`).
2. Piloto (Fase 3): primeiro export real → `triagem-inbox` → `auditoria-meta-ads` → comparar com a decisão que Jonas já tomou → registrar as divergências. Cada caso aprovado vira `tests/evals/<skill>/`.
3. Ajustar mapeamentos e limiares com os dados reais.

## Pendências com Jonas (prioridade)
1. **Exports Meta Ads de set/out da AGSMB até 15/11/2026** (D-008, OQ-08).
2. OQ-19 a OQ-24 (limiares, ffmpeg, limites de plataforma, exports reais, agentes fora da lista, Aprova Brasil no Revisor).
3. Aplicar canal `stable` do Claude Code (D-007).
4. Migração do BM da 9Eixos (OQ-18).
5. Demais OPEN_QUESTIONS (OQ-01 a OQ-09, OQ-14, OQ-15).

## Avisos
- Regras do projeto só valem com o Claude Code aberto dentro de `Beekeeper-AI`.
- Hook P-01: comando de shell cujo texto cite "git push" ou junte `Documents` com `+` é bloqueado, mesmo dentro de texto. Para gravar documentação, usar Edit/Write.
- Script novo em `scripts/` ou `tests/` pede aprovação até o commit (P-01). Em modo autônomo a aprovação foi automática.
