# Decisões

> Log cronológico. Mais recente no topo. Formato: `templates/decisao.md`. Alterar entradas existentes exige aprovação do Jonas.

### D-025 · 04/12/2026 · Remoto privado no GitHub para trabalhar fora do notebook (supera em parte a D-002 e a D-003)
- **Contexto:** o Jonas comprou um iPad para a Letícia trabalhar nos clientes pela mesma conta Claude. Sessões do Claude Code na nuvem só enxergam repositórios do GitHub; o notebook nem sempre fica ligado para o Remote Control.
- **Decisão:** a base ganha o remoto privado `github.com/beekeeperagencia/Beekeeper-AI`. A `main` é a versão oficial. O que for feito na nuvem volta como branch, e o Jonas confere antes de juntar na `main`.
  - Continua fora do GitHub, pelo `.gitignore`: `inbox/`, `logs/`, `node_modules/`, segredos e `.claude/settings.local.json`. Financeiro e contratos seguem em `Beekeeper-Privado`, fora do workspace.
  - No notebook, o hook `guarda_shell` continua bloqueando `git push` do Claude (D-003): o envio daqui segue manual ou com aprovação explícita do Jonas.
  - Na nuvem os hooks chamam `py -3`, que não existe lá, e por isso não rodam. Decisão pendente: deixar assim ou adaptar os hooks e liberar push só de branch.
  - 04/12: o Jonas aprovou o mensageiro automático (`scripts/sincronizar/sincronizar.ps1`, Agendador do Windows): ele faz o envio da `main`, não o Claude.
- **Quem decidiu:** Jonas (criou o repositório e mandou o endereço, 04/12/2026). Registro feito pelo Claude.
- **Critério de revisão:** se a Letícia ganhar conta própria (plano Team), dar acesso ao repositório pelo GitHub dela e revisar quem pode juntar na `main`.

### D-024 · 30/11/2026 · Exceção de isolamento: padrão de anúncio da AGSMB usado como referência para a Aprova
- **Contexto:** o Jonas pediu para "buscar imagens que deram certo na AGSMB e trazer de criativo para a Aprova Brasil". AGSMB e Aprova são concorrentes diretos (CLAUDE.md, regra dura). O Claude parou e perguntou. O Jonas mandou o link da conta da AGSMB, autorizando a leitura.
- **Decisão:** exceção pontual, com escopo limitado.
  - Foi lida só a conta de anúncios da AGSMB, em modo leitura: os anúncios dos últimos 90 dias e os textos de 5 criativos.
  - Para a Aprova passou só o padrão anonimizado, como regra genérica de criativo de proteção veicular: pergunta sobre a dor, conta do conserto item por item, carro reserva e imagem estática abaixo do vídeo.
  - Nenhuma arte, frase, número, nome ou resultado da AGSMB entrou nos arquivos da Aprova. As 5 artes de `Desktop/Aprova Brasil/Meta Ads/Criativos/2026-11-30_estaticos/` foram feitas do zero, com fatos só do cadastro da Aprova.
- **Quem decidiu:** Jonas (link da conta, 30/11/2026). Registro feito pelo Claude.
- **Critério de revisão:** qualquer novo uso cruzado entre concorrentes precisa de pedido explícito do Jonas, caso a caso. Esta exceção não vale como regra.

### D-023 · 16/11/2026 · Aprova Brasil vira cliente e ganha cadastro (supera a D-014)
- **Contexto:** a D-014 deixava a Aprova Brasil sem cadastro enquanto era prospect. Em 16/11/2026 o Jonas trouxe a Aprova como "Novo cliente" e pediu a LP institucional.
- **Decisão:** cadastro criado em `knowledge/clients/aprova-brasil/` e linha no INDEX. A D-014 fica superada, sem alteração do texto original.
- **Isolamento e compliance:** `aprova-brasil` incluída no grupo de concorrentes do CLAUDE.md e na seção de proteção veicular da compliance-matrix no mesmo dia (OQ-51, aprovada pelo Jonas: "Sim, aplicar OQ-51").
- **Quem decidiu:** Jonas ("Sim, criar cadastro", 16/11/2026). Registro feito pelo Claude.
- **Critério de revisão:** contrato e escopo confirmados no Kanban.

### D-022 · 01/11/2026 · Meta Ads: Abency (leitura) antes do CSV
- **Contexto:** o export CSV do Meta da AGSMB veio sem colunas importantes (campanha, frequência, cliques no link), cobrindo só até 30/10, e com a premissa "vazio = zero" (OQ-25). Jonas autorizou ler a AGSMB pelo Abency (`meta_ads_overview`, `meta_ads_campaigns`, `meta_ads_structure`, `meta_ads_timeseries`, `meta_ads_compare`), só a brand dela e sem escrita.
- **Decisão:** daqui em diante, dados de Meta Ads vêm de preferência do Abency em modo leitura. O CSV do Gerenciador vira alternativa.
- **Ressalva no registro:** em 01/11/2026 o `list_brands` retornou `account_status: trial_expired` (conta sem plano, dados e conectores bloqueados). Até o plano ser reativado, o CSV continua sendo a única fonte que funciona. Reativar envolve pagamento: decisão do Jonas.
- **Alternativas consideradas:** manter o CSV como padrão (descartada por Jonas: depende de export manual e vem com colunas faltando).
- **Quem decidiu:** Jonas (instrução de 01/11/2026). Registro feito pelo Claude.
- **Critério de revisão:** primeira leitura real do Abency. Conferir se os totais batem com o Gerenciador antes de abandonar o CSV.

### D-021 · 30/10/2026 · Construção autônoma dos 9 agentes do roadmap
- **Contexto:** o briefing limitava a Fase 2 a 2 agentes e 3 Skills e pedia proposta e aprovação antes de cada etapa seguinte.
- **Decisão:** Jonas mandou concluir a Sessão 3 e construir em sequência, sem aprovação a cada passo: Gestor de Conhecimento, Gestor de Tráfego (Meta, Google, rastreamento), Analista (relatórios e funil), Revisor (compliance e estilo), Social Media, Designer, Editor de Vídeo, SEO de Blog e Site e GMN. Cada um com agente, Skills, testes com dados sintéticos e commit. O que não bloqueia vai para OPEN_QUESTIONS.
- **Consequência:** os 9 agentes e as 19 Skills estão em **beta**. O critério de produção do ROADMAP continua valendo: 3 casos reais aprovados e passagem pelo Revisor. A lista substitui os agentes 3 a 10 do `docs/ARCHITECTURE.md` (ver OQ-23 para os que ficaram de fora).
- **Quem decidiu:** Jonas (instrução de 30/10/2026). Registro feito pelo Claude.

### D-020 · 30/10/2026 · 9Eixos: risco do BM aceito e migração planejada
- **Contexto:** ativos de Meta Ads da 9Eixos no BM "Beekeeper Agencia" (OQ-11, L-11).
- **Decisão:** risco aceito por ora; planejar migração dos ativos para o BM do cliente, com a Beekeeper como parceira. Plano em `knowledge/clients/9eixos-brasil/decisoes.md`.
- **Quem decidiu:** Jonas.

### D-019 · 30/10/2026 · 9Eixos: escopo vigente é o do Kanban
- **Decisão:** vale o escopo do Kanban desde set/2026. Escopo do briefing original fica como histórico superado (OQ-10).
- **Quem decidiu:** Jonas.

### D-018 · 30/10/2026 · Beekeeper-Privado sem conteúdo sensível
- **Decisão:** por enquanto nada sensível fica no Beekeeper-Privado; contratos continuam no Autentique e no sistema de contratos. Barreira real (volume cifrado ou conta separada) reavaliada quando houver necessidade (OQ-17).
- **Quem decidiu:** Jonas.

### D-017 · 30/10/2026 · Hooks de shell e de isolamento aprovados
- **Decisão:** implementar na Sessão 3 o hook PreToolUse P-01 (`docs/SECURITY.md`) junto com o hook de registro de leituras para isolamento (OQ-13), ambos com testes `unittest`.
- **Quem decidiu:** Jonas (OQ-16 e OQ-13).

### D-016 · 30/10/2026 · Regras deny de shell rebaixadas a camada de conveniência
- **Contexto:** teste com comando composto mostrou que caminho montado na execução escapa do deny de shell (`docs/SECURITY.md`, R-01).
- **Decisão:** registrar o risco; propor hook PreToolUse (P-01) sem implementar agora. A proteção do Beekeeper-Privado não é considerada garantida.
- **Quem decidiu:** Jonas (registro e proposta). Implementação aprovada em D-017.

### D-015 · 30/10/2026 · Lista allow de comandos (revisada)
- **Decisão:** allow sem confirmação para `py -3 scripts/*` (e a grafia `scripts\*` do Windows), `py -3 -m unittest*`, `git status`, `git add`, `git commit`, `git log`, `git diff`. Python com `-c` ou fora de `scripts/` pede aprovação do Jonas. O deny continua prevalecendo sobre o allow.
- **Histórico:** a primeira versão liberava `py -3 *`; trocada no mesmo dia por permitir Python arbitrário sem confirmação.
- **Risco residual:** o Claude pode criar arquivo novo em `scripts/` e executá-lo sem confirmação (SECURITY R-01). Coberto na Sessão 3 pelo hook P-01.
- **Quem decidiu:** Jonas.

### D-014 · 30/10/2026 · Aprova Brasil sem cadastro
- **Decisão:** a prospect Aprova Brasil não ganha cadastro em `knowledge/`. Slug retirado do CLAUDE.md e da compliance-matrix.
- **Quem decidiu:** Jonas.

### D-013 · 30/10/2026 · Template de cliente completo
- **Decisão:** `_TEMPLATE/` tem README, perfil, marca, oferta, campanhas, kpis, decisoes e fontes. No cadastro real, cria-se só o que tiver conteúdo (perfil e fontes obrigatórios).
- **Histórico:** os 6 arquivos foram recusados por engano e recriados no mesmo dia.
- **Quem decidiu:** Jonas.

### D-012 · 30/10/2026 · Compliance em fonte única
- **Decisão:** regras de compliance ficam só em `knowledge/agency/compliance-matrix.md`. Cadastros apontam para a seção do cliente; não há `compliance.md` por cliente.
- **Motivo:** evitar duas versões divergentes da mesma regra.
- **Quem decidiu:** Jonas aprovou em 30/10/2026 (OQ-12), a partir de proposta do Claude na Sessão 2.

### D-011 · 30/10/2026 · LESSONS fora das tarefas de cliente
- **Decisão:** `memory/LESSONS.md` cita clientes e números e não é lido em tarefa de cliente. Heurísticas genéricas (do briefing) ficam em `knowledge/playbooks/heuristicas-auditoria.md`.
- **Motivo:** isolamento entre concorrentes.
- **Quem decidiu:** Jonas aprovou em 30/10/2026 (OQ-12), a partir de proposta do Claude na Sessão 2.

### D-010 · 30/10/2026 · Convenção de status por cabeçalho
- **Decisão:** cada arquivo de cadastro declara origem e status padrão no cabeçalho; exceções marcadas no fato (`[confirmado ...]`, `[a validar]`, `não disponível`).
- **Quem decidiu:** proposta do Claude na Sessão 2.

### D-009 · 29/10/2026 · URL do CarrosseiA é segredo
- **Decisão:** a URL do conector CarrosseiA nunca aparece em docs, logs ou commits. `scripts/verificar_higiene.py` procura o padrão antes de cada commit.
- **Quem decidiu:** Jonas.

### D-008 · 29/10/2026 · Piloto da Fase 3 condicionado
- **Decisão:** piloto com AGSMB se Jonas entregar os exports de set/out até 15/11/2026; senão, Altiv Capital.
- **Motivo:** contrato da AGSMB termina em 31/12/2026; sem dados de set/out o piloto não cabe no prazo.
- **Critério de revisão:** 15/11/2026.
- **Quem decidiu:** Jonas, a partir de proposta do Claude.

### D-007 · 29/10/2026 · Canal de atualização stable
- **Decisão:** Claude Code no canal `stable`. Jonas aplica o comando (não alterado pelo Claude).

### D-006 · 29/10/2026 · Dados privados fora do workspace
- **Decisão:** contratos e financeiro em `C:\Users\Jonas\Documents\Beekeeper-Privado`, com deny de Read/Edit e de comandos de shell que citem a pasta.
- **Alternativa descartada:** `private/` dentro do workspace (continuaria legível pelo Claude).
- **Quem decidiu:** Jonas.

### D-005 · 29/10/2026 · Skills da Fase 2
- **Decisão:** `auditoria-meta-ads`, `relatorio-performance` e `triagem-inbox` (no lugar de `onboarding-cliente`).
- **Motivo:** o Gestor de Conhecimento precisa de procedimento de uso semanal; onboarding é raro e já está coberto por `_TEMPLATE/` e `templates/briefing.md`.
- **Quem decidiu:** Jonas, a partir de proposta do Claude.

### D-004 · 29/10/2026 · MCPs com escrita bloqueada
- **Contexto:** os conectores do Claude.ai (Abency, CarrosseiA, Claude Docs) já estavam ativos no Claude Code, com escrita disponível.
- **Decisão:** deny para toda ferramenta de escrita (Abency, `criar_carrossel`, escrita do Claude Docs); leitura liberada; pesquisa de keywords, geogrid e `canva_export_design` em `ask` (consomem cota ou geram exportação).
- **Evidência:** teste de bloqueio em `docs/INTEGRATIONS.md`.
- **Quem decidiu:** Jonas.

### D-003 · 29/10/2026 · Shell destrutivo bloqueado
- **Decisão:** deny para `git push`, `Remove-Item`, `rm`, `del`, `erase`, `rmdir`, `rd`, `ri`. Exclusões passam por Jonas.
- **Quem decidiu:** Jonas.

### D-002 · 29/10/2026 · Git e VS Code instalados
- **Decisão:** Git 2.56.0 e VS Code 1.143.1 via winget. Git só local, sem remoto.
- **Quem decidiu:** Jonas.

### D-001 · 29/10/2026 · Local do workspace e arquitetura
- **Decisão:** `C:\Users\Jonas\Documents\Beekeeper-AI` (local, sem OneDrive, sem acento). Arquitetura de `docs/ARCHITECTURE.md`. Orquestrador dispensado: a sessão principal faz esse papel.
- **Quem decidiu:** Jonas aprovou a proposta da Sessão 1.
