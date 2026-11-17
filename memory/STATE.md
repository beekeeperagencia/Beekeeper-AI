# Estado da implantação

> Última atualização: 02/11/2026, Sessão 5 (Marrom Motors, Google Ads de outubro).

## Onde estamos
- **Fase 0 (diagnóstico):** concluída 29/10/2026.
- **Fase 1 (fundação local):** concluída 30/10/2026.
- **Fase 2 (primeiro fluxo funcional):** concluída 30/10/2026, ampliada pela D-021 para os 9 agentes do roadmap, todos em **beta** (testados só com dados sintéticos).
- **Fase 3, piloto real: em andamento** com a AGSMB (D-008). Outubro auditado em 31/10/2026 (`reports/agsmb/2026-10-31_auditoria-meta.md`). Faltam setembro (prazo 15/11/2026) e os totais do consultor.

## O que existe
- **9 agentes** em `.claude/agents/`: gestor-conhecimento, gestor-trafego, analista, revisor, social-media, designer, editor-video, seo-site, gmn.
- **19 Skills** em `.claude/skills/`: triagem-inbox, cadastro-cliente, checagem-isolamento, auditoria-meta-ads, auditoria-google-ads, auditoria-rastreamento, relatorio-performance, qualidade-de-leads, revisao-entrega, roteiro-video, carrossel, legenda-post, arte-estatica, briefing-criativo, edicao-video, auditoria-seo-site, artigo-blog, post-gmn, auditoria-gmn.
- **Ferramenta local:** `py -3 scripts/bk.py <comando>` (biblioteca em `scripts/beekeeper/`, mapeamentos editáveis em `scripts/mapeamentos/`). Lista: `py -3 scripts/bk.py -h`.
- **Testes:** 177 `unittest` passando (conferido em 02/11/2026), com dados sintéticos em `tests/dados/`.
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
- Skills com dado real: `triagem-inbox` (2 casos), `revisao-entrega` (2), `auditoria-meta-ads` (1) e `auditoria-google-ads` (1). Critério de produção: 3 casos reais por Skill.
- Parser do Google: termos, campanha e grupo validados com export real em 02/11/2026. Relatório de anúncios e cartões da Visão geral fora do parser (OQ-35).
- Leituras do Abency (Meta, Google, GSC, GBP, GTM): o formato de retorno não foi testado. Em 01/11/2026 a conta estava bloqueada (`trial_expired`, ver INTEGRATIONS). A D-022 prefere o Abency ao CSV, mas isso só vale depois que o plano for reativado.
- ffmpeg 9.0.2 instalado em 12/11/2026 e testado com vídeo sintético; falta caso real e transcrição local (OQ-20).

## Sessão 3 encerrada
Documentação de fechamento concluída: ARCHITECTURE, ROADMAP, INDEX, README (roteiro mínimo de uso), ENVIRONMENT e ponteiro no CLAUDE.md. Nada pendente do lado do Claude antes do piloto.

## 12/11/2026: cérebro dos clientes
- Todos os cadastros ativos foram completados com o trabalho que estava no Desktop e nas sessões de cada cliente (ver CHANGELOG). Cliente novo `confidence-imports` (a validar).
- Cada pasta de trabalho do Desktop tem agora um `CLAUDE.md` que aponta para o cadastro aqui. Sessões abertas nessas pastas leem o cliente sem precisar explicar de novo.
- Fatos novos entraram como "histórico" ou "a validar". Para virarem `confirmado`, o Jonas responde OQ-37 a OQ-46.
- Antes do próximo commit: rodar `py -3 scripts/verificar_higiene.py`. Os arquivos da Marrom de 02/11 e os de 12/11 estão sem commit.

## 16/11/2026: Aprova Brasil
- 17/11: roteiros da gravação de quarta 18/11 refeitos no gancho de prova real de prejuízo (AB-003): `reports/aprova-brasil/conteudo/2026-11-17_roteiros-gravacao-v2-prova-de-prejuizo.md` e `.docx` em `Desktop/Aprova Brasil/Roteiros`. A v1 (benefícios) ficou de reserva. Antes de gravar, a Aprova confirma os itens da tabela do roteiro. Playbook novo aguardando aprovação (OQ-58).
- Cliente novo `aprova-brasil` com cadastro (D-023). LP institucional pronta e não publicada, em `Desktop/Aprova Brasil/LP` (pasta com `CLAUDE.md` apontando para o cadastro). Mensagem de onboarding para o Edson em rascunho: `reports/aprova-brasil/2026-11-16_mensagem-onboarding.md`.
- Grupo de concorrentes e compliance-matrix atualizados (OQ-51, 16/11/2026). Aguarda Jonas: OQ-52 a OQ-56 (razão social, Susep, slogan, números, WhatsApp).
- Pacote de início em `reports/aprova-brasil/` (rascunhos): auditoria do site, plano de 90 dias (medição antes de mídia), estrutura e textos de Meta Ads, 3 roteiros, 1 carrossel e 4 posts de GMN. Aguarda Jonas: aprovar o plano, verba e cidades (OQ-57), enviar a mensagem ao Edson.
- Trabalho da Aprova de 16/11 commitado à parte. Os arquivos de 02/11, 12/11 e 13/11 de outros clientes seguem sem commit.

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
4. **Marrom Motors (02/11/2026):** triagem, parser e auditoria feitos (`reports/marrom-motors/2026-11-02_auditoria-google.md`). Aguarda Jonas: texto dos anúncios (compliance), OQ-32 (conversão), OQ-33 (programação), OQ-34 (avaliações), OQ-36 (nome de outra empresa), OQ-05 (terceirizados, diesel, domicílio) e as negativas do grupo 1. Próximo: `auditoria-rastreamento` das conversões quando houver print ou acesso.

## Pendências com Jonas (prioridade)
1. **Export Meta Ads de setembro da AGSMB até 15/11/2026** (D-008, OQ-08) e totais de outubro do consultor.
2. OQ-25 a OQ-30 (piloto) e OQ-19 a OQ-23 (limiares, ffmpeg, limites de plataforma, exports reais, agentes fora da lista).
3. Aplicar canal `stable` do Claude Code (D-007).
4. Migração do BM da 9Eixos (OQ-18).
5. Demais OPEN_QUESTIONS (OQ-01 a OQ-09, OQ-14, OQ-15).

## Avisos
- Regras do projeto só valem com o Claude Code aberto dentro de `Beekeeper-AI`.
- Hook P-01: comando de shell cujo texto cite "git push" ou junte `Documents` com `+` é bloqueado, mesmo dentro de texto. Para gravar documentação, usar Edit/Write.
- Script novo em `scripts/` ou `tests/` pede aprovação até o commit (P-01). Em modo autônomo a aprovação foi automática.
- Nunca `py -3 -c`: lógica Python vai num arquivo em `scripts/` (pedido do Jonas, 30/10/2026).
