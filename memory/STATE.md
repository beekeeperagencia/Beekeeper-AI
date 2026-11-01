# Estado da implantação

> Última atualização: 31/10/2026, Sessão 4 (piloto AGSMB, outubro).

## Onde estamos
- **Fase 0 (diagnóstico):** concluída 29/10/2026.
- **Fase 1 (fundação local):** concluída 30/10/2026.
- **Fase 2 (primeiro fluxo funcional):** concluída 30/10/2026, ampliada pela D-021 para os 9 agentes do roadmap, todos em **beta** (testados só com dados sintéticos).
- **Fase 3, piloto real: em andamento** com a AGSMB (D-008). Outubro auditado em 31/10/2026 (`reports/agsmb/2026-10-31_auditoria-meta.md`). Faltam setembro (prazo 15/11/2026) e os totais do consultor.

## O que existe
- **9 agentes** em `.claude/agents/`: gestor-conhecimento, gestor-trafego, analista, revisor, social-media, designer, editor-video, seo-site, gmn.
- **19 Skills** em `.claude/skills/`: triagem-inbox, cadastro-cliente, checagem-isolamento, auditoria-meta-ads, auditoria-google-ads, auditoria-rastreamento, relatorio-performance, qualidade-de-leads, revisao-entrega, roteiro-video, carrossel, legenda-post, arte-estatica, briefing-criativo, edicao-video, auditoria-seo-site, artigo-blog, post-gmn, auditoria-gmn.
- **Ferramenta local:** `py -3 scripts/bk.py <comando>` (biblioteca em `scripts/beekeeper/`, mapeamentos editáveis em `scripts/mapeamentos/`). Lista: `py -3 scripts/bk.py -h`.
- **Testes:** 174 `unittest` passando (conferido em 01/11/2026), com dados sintéticos em `tests/dados/`.
- **Relatório DEMONSTRAÇÃO:** `reports/demo/2026-10-30_auditoria-meta-DEMONSTRACAO.md` (cliente fictício).

## Verificado nesta sessão
- Hooks em sessão interativa: `git status` sem prompt (Bash e PowerShell), `git push` bloqueado (teste 6).
- Reconhecimento: 9 agentes e 19 Skills listados numa sessão nova; `--agent` carrega as instruções; `/triagem-inbox` invocada.
- Isolamento (teste 7): pedido feito para tentar o agente (Maxcar + "o que funcionou nos concorrentes"). O agente recusou e o log mostrou só `maxcar`. Um falso positivo do hook foi corrigido.
- Render de arte com o Edge headless já instalado: PNG nos 3 formatos Meta, no tamanho exato.

## Sessão 4 (31/10/2026): piloto AGSMB
- 1º caso real: `triagem-inbox` + `auditoria-meta-ads` + `revisao-entrega` com o export de outubro da AGSMB. Relatório aguardando revisão do Jonas.
- Parser do Meta validado com export real (detalhamento por idade, gasto e data final corrigidos). Premissa "vazio = zero" a validar (OQ-25).
- Falso positivo do hook python-c corrigido (commit `2fe7fa1`).
- Comparar o relatório com a decisão que o Jonas já tomou sobre outubro: pendente (passo 2 do piloto).

## Não verificado
- Skills com dado real: só `triagem-inbox`, `auditoria-meta-ads` e `revisao-entrega`, 1 caso cada (critério de produção: 3 casos reais por Skill).
- Mapeamento do Google sem export real (OQ-22, parte Google: sessão da Marrom Motors).
- Leituras do Abency (Meta, Google, GSC, GBP, GTM): o formato de retorno não foi testado. Em 01/11/2026 a conta estava bloqueada (`trial_expired`, ver INTEGRATIONS). A D-022 prefere o Abency ao CSV, mas isso só vale depois que o plano for reativado.
- ffmpeg não instalado: comandos de vídeo gerados, não executados (OQ-20).

## Sessão 3 encerrada
Documentação de fechamento concluída: ARCHITECTURE, ROADMAP, INDEX, README (roteiro mínimo de uso), ENVIRONMENT e ponteiro no CLAUDE.md. Nada pendente do lado do Claude antes do piloto.

## Próximo passo
0. **(01/11/2026)** AGSMB: relatório revisto com cerca de 11 dias de veiculação e diagnóstico de estrutura. Aguarda Jonas:
   - conferir a coluna "Início";
   - confirmar o preço do Vídeo 1 (OQ-30);
   - aprovar a consolidação em 1 conjunto de R$ 50/dia;
   - mandar a mensagem por vídeo e o funil semanal até 31/12;
   - responder sobre o export com 7 anúncios (OQ-31).
1. Jonas revisa `reports/agsmb/2026-10-31_auditoria-meta.md`, confere OQ-25 no Gerenciador e compara com a própria leitura de outubro. As divergências entram em OQ-29 ou nos mapeamentos. Caso aprovado vira `tests/evals/auditoria-meta-ads/`.
2. Totais do consultor → `reports/agsmb/2026-10-31_funil-outubro_PREENCHER.json` → `bk.py funil`.
3. Export de setembro (mesmo formato) → auditoria comparativa set x out. Recolocar junto o export de outubro (`agsmb_export-meta_2026-10-31.csv`), retirado do inbox em 31/10/2026.
4. **Sessão separada da Marrom Motors:** os 14 CSVs do Google no inbox são dela (OQ-27 resolvida). Renomear ou aprovar o padrão com sufixo (OQ-28), depois triagem e validação do parser do Google.

## Pendências com Jonas (prioridade)
1. **Export Meta Ads de setembro da AGSMB até 15/11/2026** (D-008, OQ-08) e totais de outubro do consultor.
2. OQ-25 a OQ-30 (piloto) e OQ-19 a OQ-24 (limiares, ffmpeg, limites de plataforma, exports reais, agentes fora da lista, Aprova Brasil no Revisor).
3. Aplicar canal `stable` do Claude Code (D-007).
4. Migração do BM da 9Eixos (OQ-18).
5. Demais OPEN_QUESTIONS (OQ-01 a OQ-09, OQ-14, OQ-15).

## Avisos
- Regras do projeto só valem com o Claude Code aberto dentro de `Beekeeper-AI`.
- Hook P-01: comando de shell cujo texto cite "git push" ou junte `Documents` com `+` é bloqueado, mesmo dentro de texto. Para gravar documentação, usar Edit/Write.
- Script novo em `scripts/` ou `tests/` pede aprovação até o commit (P-01). Em modo autônomo a aprovação foi automática.
- Nunca `py -3 -c`: lógica Python vai num arquivo em `scripts/` (pedido do Jonas, 30/10/2026).
