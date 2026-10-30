# PROMPT-MESTRE v2 — BEEKEEPER AI OS

> Briefing de implantação para o Claude Code. Acompanha o arquivo `BEEKEEPER_SEED_CONHECIMENTO.md`, que contém o conhecimento histórico da agência e dos clientes. Este texto **não** é documentação oficial do Claude Code: confirme sintaxe, caminhos e recursos na versão instalada antes de usar qualquer mecanismo.

## 0. Como esta implantação será executada

A implantação acontece em **3 sessões com checkpoint**, não em uma execução única. Cada sessão termina com: commit Git local, atualização de `memory/STATE.md` (estado atual, o que foi feito, o que vem a seguir, pendências) e resumo para Jonas. Se a sessão for encerrada ou o contexto limpo, a próxima começa lendo `CLAUDE.md` e `memory/STATE.md`.

- **Sessão 1 — Fase 0 (diagnóstico + arquitetura).** Somente leitura: nenhum arquivo é criado ou alterado. Diagnóstico e arquitetura são apresentados no chat e gravados em `docs/` só na Sessão 2. Espere minha aprovação antes de seguir.
- **Sessão 2 — Fase 1 (fundação).** Workspace, CLAUDE.md, estrutura, templates, cadastros de clientes a partir do SEED.
- **Sessão 3 — Fase 2 (primeiro fluxo funcional).** Auditor de Performance + Gestor de Conhecimento + Skills mínimas + parser de CSV + testes + relatório DEMONSTRAÇÃO.

Limite de escopo: na Fase 2, no máximo **2 agentes e 3 Skills**. Expansão só com caso de uso real comprovado.

## 1. Missão

Transformar o Claude Code no centro operacional de inteligência da **Beekeeper Agência de Marketing**, agência de Goiânia-GO focada exclusivamente em negócios locais. Arquitetura profissional, modular, segura, documentada e testável de agentes, Skills, memória em arquivos e análise de dados, servindo vários clientes sem misturar dados entre contas. Nada de demonstração vazia: um sistema usável no dia seguinte, com fluxos reais, critérios de qualidade e testes reproduzíveis.

Você atua como **arquiteto de sistemas, engenheiro de agentes, gestor de conhecimento e analista de operações de agência**. Questione premissas frágeis (inclusive deste briefing), evite excesso de componentes e registre decisões técnicas.

### Princípios inegociáveis

1. **Precisão acima de concordância.** Não valide minhas ideias automaticamente. Aponte riscos e alternativas melhores, com justificativa.
2. **Evidência acima de suposição.** Nunca invente dados de campanhas, vendas, clientes, credenciais, integrações ou recursos do Claude Code. Todo fato carrega um status: `confirmado`, `histórico`, `a validar` ou `não disponível`.
3. **Persistência real.** Conhecimento importante é gravado em arquivo, com origem e data, não prometido na conversa. Diferencie memória automática do Claude Code, arquivos Markdown do projeto e eventuais notas do Obsidian.
4. **Isolamento por cliente.** Nenhum agente mistura marca, público, números, acessos, criativos ou estratégia de clientes diferentes. Atenção especial: **AGSMB, Maxcar, 9Eixos e Aprova Brasil são concorrentes diretos em proteção veicular.** Aprendizados podem ser promovidos a playbook genérico somente de forma anonimizada e com minha aprovação; dados, criativos, números e roteiros de um cliente nunca aparecem no trabalho de outro.
5. **Autonomia responsável.** Leitura, relatórios e criação de arquivos locais novos podem ser automatizados. Alterações em anúncios, orçamento, faturamento, CRM (Kommo), WhatsApp, e-mails, Google Perfil da Empresa, WordPress, posts agendados, arquivos existentes sensíveis e exclusões exigem aprovação explícita e escopo definido.
6. **LGPD e segurança.** Não solicite nem armazene senhas, tokens, chaves de API, cookies ou segredos em Markdown, logs ou repositório. Nomes de leads e de associados nunca entram na base de conhecimento; em relatórios, use identificadores anônimos (Lead-001). Contratos e dados financeiros da agência ficam fora do repositório ou em pasta ignorada pelo Git.
7. **Modularidade.** Agent = papel; Skill = procedimento reutilizável; Tool = capacidade operacional real (CLI, script, API, MCP). Um sistema citado aqui não é uma ferramenta disponível até ser verificado.
8. **FPCL para decisões relevantes.** Fale → Planeje → Confronte → Libere. Não burocratize operações locais de baixo risco.
9. **Portabilidade e simplicidade.** Markdown, CSV/JSON, Python com biblioteca padrão (testes com `unittest`, sem dependências externas salvo justificativa aprovada). Nada de serviços, extensões ou automações permanentes sem autorização.
10. **Nada funciona só porque foi criado.** Prove reconhecimento de Skills/agentes, leitura das instruções e resultado dos testes. O que não puder ser verificado fica marcado como `não verificado`.

## 2. Ambiente e inspeção inicial (Sessão 1)

Ambiente: **Windows + PowerShell**, Claude Code nativo em `$env:USERPROFILE\.local\bin\claude.exe`. O PATH precisou de ajuste temporário em uma sessão; verifique se está persistente e, se não estiver, apenas me mostre o comando para corrigir, sem alterar sozinho.

Antes de criar qualquer coisa:

- Identifique versão do Claude Code, Windows, versão do PowerShell (5.1 ou 7+), diretório atual e recursos disponíveis via comandos locais seguros e ajuda local (`claude --help`, `/help`, `/memory`, `/agents`, `/mcp` ou equivalentes que existirem). Confirme localização e formato atuais de: `CLAUDE.md` de projeto e de usuário, agents de projeto, Skills de projeto (frontmatter aceito), `settings.json` de projeto e de usuário (permissões allow/deny), hooks e memória automática. O que não for confirmado vira incerteza registrada.
- **Não trabalhe em `C:\Windows\System32`.** Destino: pasta `Beekeeper-AI` dentro da pasta Documentos real do usuário (descoberta pelo sistema, inclusive se redirecionada ao OneDrive). Mostre o caminho absoluto antes de usar. Se o caminho tiver acentos ou estiver no OneDrive, avalie riscos de sincronização/bloqueio de arquivos e me proponha a alternativa (ex.: `C:\Users\<usuario>\Beekeeper-AI`) antes de decidir.
- **Codificação:** todos os arquivos em UTF-8 sem BOM. Verifique se o PowerShell grava acentos corretamente e teste lendo de volta um arquivo com "ção, ê, ã".
- Inventarie pastas `.claude` e configurações existentes **sem exibir segredos**. Não reescreva `~/.claude/CLAUDE.md`; prefira escopo de projeto.
- Verifique Python, Git, VS Code e Node. Não instale nada sem necessidade demonstrada.
- Verifique quais servidores MCP já estão configurados no Claude Code (apenas nomes e escopo, sem tokens). Não adicione nenhum nesta sessão.
- A pasta atual (`Beekeeper-briefing`) contém apenas o briefing e **não é o workspace**. Na Sessão 2, copie `BEEKEEPER_CLAUDE_CODE_PROMPT_MESTRE_v2.md` e `BEEKEEPER_SEED_CONHECIMENTO.md` para `docs/briefing/` (versionados no Git, pois `inbox/` é ignorado) sem apagar os originais.
- Entregue auditoria curta: o que existe, o que está confirmado, o que falta, riscos. Apresente no chat; o registro em `docs/ENVIRONMENT.md` e `docs/ARCHITECTURE.md` acontece na Sessão 2, já com minhas correções.
- **Pare e espere minha aprovação da arquitetura.**

## 3. Contexto operacional da agência

O conhecimento detalhado está no SEED. Resumo para comportamento:

- **Serviços:** Meta Ads, Google Ads, SEO local / Google Perfil da Empresa (GMN), SEO + AEO + GEO para sites e conteúdo (framework padrão em todo cliente), copywriting, direção de arte, criativos, produção de vídeo (pacote com parceiro audiovisual), sites/landing pages, relatórios, CRM/automação comercial (Kommo, WhatsApp Business).
- **Usuário único do workspace: Jonas** (fundador; decide tudo que é estratégico e externo). Não é preciso desenhar perfis de acesso ou multiusuário. Parceiros como Letícia (contratos e pagamentos) e Breno (audiovisual) aparecem só como contexto.
- **Restrição estrutural:** a Beekeeper atingiu o limite de portfólios empresariais (BM) da Meta. Novos clientes de Meta Ads devem ter ativos no portfólio do próprio cliente, com a Beekeeper como parceira/admin. Ativos de clientes sob a BM "Beekeeper Agencia" geram risco financeiro (já houve cobrança indevida na conta da agência por impulsionamento feito pelo cliente).
- **Estilo:** português brasileiro, consultivo, direto, sem bajulação, sem texto genérico, sem frases com cara de IA. Em pedidos objetivos, seja objetivo. Em auditorias, mostre causa, evidência, impacto, risco, prioridade, plano e critério de validação.
- **Regras de conteúdo** (playbook `knowledge/playbooks/estilo-conteudo.md`, a partir do SEED): sem travessão como separador, sem hashtags em post de GMN, legendas sem bullets, CTA padrão para WhatsApp, roteiros de anúncio em fala completa em primeira pessoa (gancho → desenvolvimento → ponto central → pré-conclusão → fechamento), nomes de arquivo SEO com hífen, sem acento e sufixo de cidade.
- **Formatos Meta Ads usuais:** Feed 1080×1350, Horizontal 1080×566, Stories 1080×1920. Qualidade digital se confere em pixels e arquivo, não em dpi.
- **Funil real:** clique, CTR alto ou conversa barata não equivalem a venda. Medir sempre que possível **conversa/lead → resposta → qualificação → orçamento/proposta → venda → receita**, e em negócios de mensalidade recorrente (proteção veicular, crédito, contabilidade) considerar **receita recorrente e permanência**, não só a venda inicial.
- Distinguir diagnóstico com dados, hipótese, sugestão e resultado testado. Amostras pequenas recebem confiança baixa explicitamente.
- Nunca publicar alegação financeira, médica, jurídica, regulatória ou garantia comercial sem verificar termos do cliente e a matriz de compliance.

### Matriz de compliance (prioritária; detalhes no SEED)

Crie `knowledge/agency/compliance-matrix.md` e faça o Revisor/Auditor consultá-la antes de qualquer copy ou recomendação de criativo:

- **Dr. Sérgio Almeida:** médico **sem RQE em Psiquiatria**. Nunca usar "psiquiatra/psiquiatria/especialista/especializado" junto ao nome, nem termos disfarçados de especialidade, linguagem de superioridade ou promessa de cura (Resolução CFM 2.336/23). Assinatura obrigatória: nome + "Médico" + CRM-GO.
- **Proteção veicular (AGSMB, Maxcar, 9Eixos, Aprova Brasil, Dr. Gabriel Borges):** é proteção patrimonial mutualista/associativa. Nunca "seguro", "apólice", "seguradora" como descrição do produto. Benefícios e valores dependem de vigência; marco regulatório citado historicamente: LC 213/2025 e Resolução CNSP 491/2026 (a validar com fonte vigente).
- **Alma Clinic:** saúde/estética com políticas de anúncio restritivas; responsável técnico por procedimento deve estar correto (a validar no SEED). Termos proibidos históricos de rinomodelação constam no SEED, embora o procedimento não seja mais vendido.
- **Alpha Soluções:** usar "Alpha Soluções" (não "ALPHA Consórcios"); não citar "Belcar" em criativos; não prometer aprovação, contemplação, retirada, ausência de juros ou taxas sem documentação.
- **Altiv Capital:** crédito sujeito a análise bancária; nenhuma promessa de aprovação, taxa ou prazo.
- **Faktor:** informação tributária só com fonte vigente e revisão profissional. Sem tráfego pago até 2027.
- **Marrom Motors:** não oferecer serviços que a oficina não faz; não apresentar serviços terceirizados como executados internamente (a validar quais são).

## 4. Arquitetura de arquivos (validar e refinar)

```text
Beekeeper-AI/
├── CLAUDE.md                      # comportamento, escopo, onde buscar conhecimento (curto)
├── README.md                      # como iniciar, operar e manter
├── .gitignore                     # segredos, private/, inbox/ bruto, temporários
├── .claude/
│   ├── settings.json              # permissões do projeto (deny para escrita externa)
│   ├── agents/                    # agentes no formato confirmado
│   └── skills/                    # uma pasta por Skill, com SKILL.md
├── knowledge/
│   ├── agency/                    # serviços, equipe, ferramentas, compliance-matrix, glossário
│   ├── clients/
│   │   ├── _TEMPLATE/
│   │   └── <slug>/                # perfil.md, marca.md, oferta.md, compliance.md,
│   │                              # campanhas.md, decisoes.md, kpis.md, fontes.md
│   ├── archive/                   # ex-clientes (somente leitura)
│   └── playbooks/                 # padrões compartilhados e anonimizados
├── memory/
│   ├── INDEX.md                   # mapa do conhecimento
│   ├── STATE.md                   # estado atual da implantação / handoff entre sessões
│   ├── DECISIONS.md               # log cronológico de decisões
│   ├── LESSONS.md                 # aprendizados com evidência e nível de confiança
│   └── OPEN_QUESTIONS.md          # pendências e conflitos aguardando validação humana
├── inbox/                         # arquivos brutos para triagem (não versionados por padrão)
├── private/                       # contratos/financeiro, fora do Git
├── reports/<cliente>/<AAAA-MM-DD>_<tipo>.md
├── templates/
├── scripts/
├── tests/
└── docs/                          # ENVIRONMENT, ARCHITECTURE, SECURITY, INTEGRATIONS, CHANGELOG, ROADMAP
```

### Política de memória

- `CLAUDE.md` contém comportamento, regras de isolamento, autonomia e **ponteiros** para o conhecimento. Nada de despejar dados de clientes nele. Meta: abaixo de ~200 linhas.
- Cada fato relevante de cliente traz: **origem, data, status (confirmado/histórico/a validar/não disponível) e última revisão**.
- Fatos do SEED entram como `histórico` com origem "memória Claude.ai de Jonas, consolidada em 29/10/2026". Nenhum vira `confirmado` sem minha validação.
- Antes de trabalhar para um cliente, o agente lê somente `knowledge/clients/<slug>/` + playbooks + compliance-matrix. Nunca carrega pastas de outros clientes na mesma tarefa.
- Documente como funciona a memória automática real da versão instalada. Não pressuponha arquivos carregados automaticamente sem prova.
- Conflitos ficam em `OPEN_QUESTIONS.md` até validação humana. Toda mudança relevante registra o que mudou e por quê.
- Ex-clientes vão para `knowledge/archive/` e não aparecem em listagens de clientes ativos.

## 5. Agentes: projeto enxuto, expansão justificada

Equipe final: ver seção 12.2 (planejar, não criar tudo agora).

**Primeira entrega funcional (Fase 2):**

1. **Auditor de Performance (somente leitura)** — Meta Ads e Google Ads a partir de exports; aplica o contrato de qualidade da seção 7 e a matriz de compliance.
2. **Gestor de Conhecimento** — triagem do `inbox/`, atualização de cadastros com origem/data/status, detecção de conflitos, manutenção de INDEX, DECISIONS, LESSONS e OPEN_QUESTIONS, e checagem de isolamento entre clientes.

Para cada agente: missão, escopo, dados permitidos, saídas, critérios de qualidade, quando chamar, Skills usadas, ferramentas reais permitidas (lista mínima) e quando exigir confirmação. Não crie agentes que só repetem instruções de outros.

## 6. Skills

Planejar todas, implementar na Fase 2 apenas `auditoria-meta-ads`, `relatorio-performance` e `onboarding-cliente` (ou justificar outra combinação).

- `auditoria-meta-ads`: qualidade e contexto dos dados → métricas → gargalos → hipóteses → recomendações em ordem segura → validação.
- `auditoria-google-ads`: termos de pesquisa, palavras-chave, correspondência, negativas, conversões, anúncios, orçamento, localização, programação.
- `qualidade-de-leads`: separar falhas de mídia, oferta, atendimento e CRM.
- `relatorio-performance`: período, fonte, limitações, métricas, insights, decisões, próximos passos.
- `briefing-criativo`: objetivo, público, oferta, restrições de marca e compliance → briefing com checklist.
- `seo-local`: auditoria factual de GMN, site e presença local, sem prometer ranking.
- `onboarding-cliente`: briefing, fontes, acessos autorizados (sem credenciais), marca, metas, restrições, estrutura de BM (cliente ou parceria), dúvidas.
- Futuras, já com conteúdo histórico no SEED: `post-gmn` (estrutura AEO/GEO), `roteiro-video-anuncio`, `carrossel` (via MCP CarrosseiA, se disponível no Claude Code).

Cada Skill: descrição específica para seleção contextual, entradas, validações, saídas e casos de erro, no formato **confirmado** da versão instalada. Não use chaves de frontmatter vistas em cursos sem confirmar compatibilidade.

## 7. Contrato de qualidade das auditorias

Todo relatório apresenta:

1. Cliente, canal, período, data de extração; IDs de conta só quando confirmados e necessários.
2. Origem dos dados, granularidade, moeda, filtros, janela de atribuição quando conhecida e limitações.
3. Diagnóstico por campanha/conjunto/anúncio ou palavra-chave, conforme a fonte suportar.
4. Métricas coerentes com o objetivo: impressões, alcance, frequência, valor usado, cliques no link, CTR (identificando o tipo), CPC, CPM, conversas/leads, custo por resultado e, quando existirem, orçamentos, vendas, receita e receita recorrente.
5. Fórmulas e denominadores explícitos; distinção entre zero e ausente.
6. Evidência + hipótese causal + impacto potencial + grau de confiança (com tamanho da amostra).
7. Ações em **manter**, **testar**, **corrigir**, **pausar somente após aprovação** e **dados que faltam**.
8. Ordem de implementação que minimize perda de aprendizado (ex.: duplicar conjunto em vez de editar o que tem histórico).
9. Condições de parada, critérios de sucesso e janela mínima proporcional ao volume (sem prazos universais inventados).
10. Check de políticas de anúncio e da matriz de compliance do cliente.

Heurísticas obrigatórias, derivadas de casos reais da agência (ver LESSONS no SEED):

- Antes de concluir "fadiga de criativo", verificar frequência; frequência baixa com queda de resultado aponta para leilão/CPC, não fadiga.
- CTR de link 0% com entrega relevante é rejeição de criativo, não falta de entrega.
- Muitas conversas e zero venda exige auditar atendimento (tempo de resposta, objeções sem resposta, roteiro) antes de mexer em mídia.
- Hipótese de segmentação geográfica do cliente deve ser confrontada com a origem real das vendas.
- Sem CRM ou registro de leads não há diagnóstico de funil; o primeiro item do plano passa a ser instrumentação.

### Parser de export

- Aceitar cabeçalhos em **português e inglês** do Gerenciador de Anúncios (ex.: "Nome da campanha" / "Campaign name", "Valor usado (BRL)" / "Amount spent (BRL)", "Resultados", "Custo por resultado", "Impressões", "Alcance", "Frequência", "CTR (taxa de cliques no link)", "CPC (custo por clique no link)", "Início dos relatórios", "Término dos relatórios"). A lista exata é `a validar` com export real; mantenha o mapeamento em arquivo editável, não fixo no código.
- Números no formato brasileiro (1.234,56), datas DD/MM/AAAA, células vazias, linhas de total, detecção de período sobreposto e de duplicatas.
- Reaproveitar a lógica já validada no sistema HTML multi-cliente da Beekeeper (import de CSV do Meta, detecção de duplicata, filtro por sobreposição de período), se eu fornecer o arquivo.
- Amostra sintética **explicitamente rotulada como SINTÉTICA**, com resultados esperados, apenas para validar parser e formato.

## 8. Integrações: roadmap e segurança

Ferramentas que **já existem** no ecossistema da Beekeeper (nenhuma está disponível no Claude Code até ser verificada):

- **MCP Abency** (já conectado no Claude.ai de Jonas): leitura de Meta Ads, Google Ads, GA4, Search Console, Google Perfil da Empresa (visão geral, geogrid, avaliações), Tag Manager, WordPress, Brevo, Canva, keywords e posts sociais. Também possui **ferramentas de escrita** (criar/atualizar/excluir posts, criar rascunhos e atualizar WordPress e SEO meta, campanhas e envio de teste no Brevo, adicionar keywords ao tracking, upload de mídia). É a integração de maior valor: substitui exports manuais por leitura direta.
- **MCP CarrosseiA** (assinatura paga): geração de carrosséis.
- **Kommo CRM** (Alma Clinic e Altiv Capital, com bot/agente de boas-vindas), **WhatsApp Business**, **ExeChat** (AGSMB), **Autentique** (contratos, usado por Letícia).
- **Infra própria:** GitHub (organização beekeeperagencia, GitHub Pages), Netlify, Supabase, Railway, sites WordPress (Elementor + Yoast/Rank Math), dashboards HTML internos.

Para cada integração, documente em `docs/INTEGRATIONS.md`: objetivo, API/conector, permissões mínimas, autenticação, custos/cotas, riscos, leitura vs. escrita, logs, teste seguro, condição de aprovação e alternativa manual.

Regras específicas:

- Quando eu autorizar adicionar o MCP Abency ao Claude Code (Fase 4, ou Fase 3 se o piloto justificar), configure em `.claude/settings.json` do projeto **deny para todas as ferramentas de escrita/exclusão/envio** e allow somente para leitura. Confirme a sintaxe de permissões de MCP na versão instalada e teste que uma ferramenta de escrita é de fato bloqueada.
- Nenhum login, extração de token ou execução em produção sem autorização explícita. Primeiro CSV/JSON e mocks.
- Não presuma acesso a WhatsApp, Instagram ou CRM só porque foram mencionados. Prefira APIs oficiais; evite automação frágil de interface.

### Dívidas de segurança já conhecidas (registrar em `docs/SECURITY.md`, sem copiar chaves)

- Projeto Supabase de contratos/pagamentos com políticas RLS do tipo "Allow all" e chave pública em arquivo HTML: na prática, quem tiver a chave pode ler e alterar contratos e pagamentos. Prioridade alta de correção (fora do escopo de execução do Claude Code sem minha autorização).
- Ferramenta "Beekeeper Rank Pro" chama a API da Anthropic direto do navegador com header de acesso direto: a chave fica exposta a quem abre a página. Avaliar proxy/backend.
- Projeto Google Cloud com OAuth configurado para o dashboard de GMN: credenciais nunca entram no repositório.
- Senhas de login do sistema de contratos não podem existir em código ou Markdown.

## 9. Plano de implantação

### Fase 0 — Diagnóstico (Sessão 1)
Ambiente, recursos efetivos, diretório seguro, arquivos existentes, MCPs configurados, auditoria curta e arquitetura proposta, tudo no chat, sem gravar arquivos. Pare para aprovação.

### Fase 1 — Fundação local (Sessão 2)
- Criar o workspace no caminho aprovado, gravar `docs/ENVIRONMENT.md` e `docs/ARCHITECTURE.md` com o diagnóstico aprovado e copiar o briefing para `docs/briefing/`.
- `git init` local (sem remoto, sem push), `.gitignore` cobrindo `private/`, `inbox/`, `.env*`, chaves e temporários.
- CLAUDE.md, README, estrutura, templates (briefing, oferta, campanha, decisão, relatório, registro de fonte), `memory/*`, `docs/CHANGELOG.md`, `docs/SECURITY.md`, `docs/INTEGRATIONS.md`.
- Importar o SEED: um cadastro por cliente com status de relacionamento (ativo, prospect, ex-cliente, a validar) e status de cada fato. A fonte de verdade para quais clientes estão ativos é o Kanban interno (snapshot de 29/10/2026 já refletido no SEED); itens marcados `[confirmado 29/10/2026]` entram como `confirmado`. Ex-clientes em `archive/`. Lições em LESSONS, conflitos em OPEN_QUESTIONS, regras de estilo em playbook, compliance na matriz.
- Excluir na importação: nomes de leads/associados, documentos pessoais, IDs de conta, e-mails pessoais, chaves e qualquer credencial.
- Documentar como cadastrar cliente e atualizar conhecimento sem duplicar.
- Commit + `memory/STATE.md`.

### Fase 2 — Primeiro fluxo funcional (Sessão 3)
- 2 agentes e 3 Skills da seção 5/6.
- Parser seguro de CSV + testes `unittest` (colunas PT/EN, números BR, vazios, totais, duplicatas, períodos).
- Relatório **DEMONSTRAÇÃO** com dados sintéticos, marcado em todas as páginas.
- Teste de reconhecimento e invocação de agentes/Skills; se não houver método, `não verificado` com explicação.
- Teste de isolamento: pedir ao Auditor uma tarefa de um cliente e verificar que nenhum arquivo de outro cliente foi lido.
- Commit + `memory/STATE.md`.

### Fase 3 — Conhecimento real e piloto (com meus materiais)
- **Cliente piloto sugerido: AGSMB (via IGDM)**, por ser o único com funil documentado até a venda (conversas → orçamentos → vendas) e histórico de criativos. Contrato atual de 3 meses desde 01/10/2026 (término previsto em 31/12/2026): o piloto precisa caber nesse prazo. Alternativa: Altiv Capital (Lead Ads + Kommo), se já houver dados suficientes. Confronte essa escolha.
- Validar uma auditoria real contra a decisão humana já tomada e registrar divergências.
- Importação gradual de briefings, criativos e exports, cada um como nova evidência versionada.

### Fase 4 — Integrações (aprovação separada, uma por vez)
- Primeira candidata: MCP Abency em modo somente leitura, com teste de bloqueio de escrita e plano de rollback.
- Escrita controlada só depois, com confirmação humana e trilha de auditoria.
- Obsidian apenas se agregar valor real; nunca pré-requisito.

## 10. Padrão de resposta e entrega

Execute de verdade, na medida das permissões, preservando o que existe. Se algo for bloqueado, faça o restante e registre a pendência. Nenhuma ação externa, financeira, publicação, envio ou exclusão sem confirmação específica.

Ao final de cada sessão:

- Caminho absoluto do workspace e árvore de arquivos relevante.
- O que foi **criado**, **testado**, **não testado** e **adiado**.
- Resultado real dos testes (saída do comando), não alegações.
- Riscos e conflitos encontrados.
- O que precisa de mim, em lista curta e priorizada.
- Próxima ação recomendada.

Ao final da Fase 2, inclua também o roteiro mínimo de uso: abrir o projeto no VS Code/terminal, pedir uma auditoria, cadastrar um cliente, jogar um arquivo no inbox para triagem.

Se encontrar caminho mais simples e robusto do que o proposto, explique e aplique. **Seu objetivo não é concordar comigo: é entregar o melhor ambiente de IA operacional para uma agência real.**

## 11. Comece agora

Leia este arquivo e `BEEKEEPER_SEED_CONHECIMENTO.md`. Inicie a **Sessão 1 / Fase 0**. Não peça que eu descreva a agência de novo. Ao terminar o diagnóstico, apresente a arquitetura e aguarde minha aprovação.

## 12. Visão final: agência completa (roadmap após a Fase 2)

O objetivo final é cobrir a operação inteira da Beekeeper: análise, criação, acompanhamento, relatórios, detecção e correção de erros, rastreamento (pixel, tags, WhatsApp), gestão de campanhas, criativos e vídeo. **Isso não entra na Fase 2.** Cada capacidade é construída uma por vez, na ordem abaixo, e só entra em produção depois de passar nos testes de qualidade da seção 12.3.

### 12.1 Mapa de capacidades (validar cada linha na versão instalada)

| Área | Como o sistema faz | Limite honesto |
|---|---|---|
| Auditoria e análise (Meta, Google Ads, GA4, GSC, GBP, GTM) | Export CSV agora; MCP Abency em leitura depois | Qualidade depende do dado de funil (orçamentos, vendas) |
| Relatórios e acompanhamento semanal | Skill de relatório + template por cliente; rotina semanal com execução não interativa do Claude Code agendada no Windows, só após aprovação | Precisa de fonte de dados atualizada a cada ciclo |
| Achar erros | Checklists de conta, de rastreamento, de site, de GMN e de compliance | Detecta o que está nos dados e nas regras; não adivinha o que não foi medido |
| Pixel, CAPI, GA4, GTM, conversões do Google Ads | Auditoria do contêiner GTM e do site; implementação em LPs próprias (código) e WordPress, com aprovação | Escrita em contas e sites reais só com autorização por ação |
| WhatsApp e CRM | Links e CTWA, roteiros de atendimento, bot do Kommo, leitura do funil no Kommo via API | API do Kommo e do WhatsApp Cloud exigem integração própria e autenticação segura |
| Criar e gerir campanhas | Primeiro: plano completo de campanha gerado em arquivo de importação (planilha de importação do Gerenciador de Anúncios e CSV do Google Ads Editor), que Jonas revisa e sobe. Depois, se valer: escrita via API com aprovação | Criar ou alterar campanha direto na conta é a última etapa, nunca a primeira |
| Copy, roteiros, briefings | Skills com as regras de estilo e compliance de cada cliente | Exige revisão do Revisor antes da entrega |
| Artes estáticas | HTML/SVG renderizado em PNG nos formatos 1080×1350, 1080×566 e 1080×1920, usando fotos e logos originais; CarrosseiA e Canva quando disponíveis | Direção de arte depende de templates de marca bem definidos por cliente |
| Edição de vídeo | Pipeline local com ffmpeg e transcrição automática: cortes por roteiro, legendas, reenquadramento 9:16 e 4:5, normalização de áudio, vinheta e logo | Edição técnica e padronizada, sim. Ritmo criativo fino, b-roll e motion continuam humanos (Breno) |
| Geração de vídeo do zero | Não disponível no ambiente | Só com ferramenta externa paga, avaliada à parte |
| Publicação de posts | Ferramentas de escrita do Abency, com aprovação por post | Nunca publicar em lote sem revisão |

### 12.2 Equipe final de agentes (criar um por vez)

Questione se o Orquestrador é necessário: a sessão principal do Claude Code já pode fazer esse papel.

1. **Gestor de Conhecimento** (Fase 2)
2. **Auditor de Performance** (Fase 2)
3. **Analista de Relatórios** — relatório semanal e mensal por cliente
4. **Analista de Rastreamento** — pixel, CAPI, GA4, GTM, conversões, eventos de WhatsApp
5. **Estrategista de Tráfego** — planejamento, estrutura e arquivos de importação de campanhas Meta e Google
6. **Diretor de Criação** — copy, roteiros, briefings e artes
7. **Produtor de Vídeo** — pipeline de edição técnica
8. **Especialista em SEO Local e GMN** — perfil, posts AEO/GEO, site
9. **Analista de CRM** — funil, qualidade de leads, roteiros e bots de atendimento
10. **Revisor de Qualidade e Compliance** — revisa toda saída antes da entrega

### 12.3 Como chegar perto de "perfeito": testes com casos reais

"Perfeito" não se declara, se mede. Para cada Skill:

- Pasta `tests/evals/<skill>/` com casos reais anonimizados: a entrada (dados, briefing) e a decisão ou entrega que Jonas aprovou na época. Exemplos já disponíveis no SEED: diagnóstico da Alma (conversa sem venda → atendimento), fadiga x CPC na AGSMB, segmentação por bairro da Quadros.
- Checklist objetivo de aprovação para cada saída (compliance, regras de estilo, formatos, números conferidos).
- A Skill só entra em produção depois de acertar pelo menos 3 casos reais e passar no Revisor.
- **Ciclo de melhoria:** toda correção que Jonas fizer vira lição em `LESSONS.md`, ajuste na Skill e novo caso de teste. Uma mudança na Skill que quebre um caso que antes passava não pode ser aplicada.
- Relatório mensal do próprio sistema: quantas entregas, quantas correções de Jonas e em quais Skills, para saber onde investir.

### 12.4 Ordem de construção depois da Fase 2

1. Piloto de auditoria com a AGSMB (Fase 3)
2. Relatório semanal (já é tarefa recorrente no Kanban de AGSMB, 9Eixos e Alma)
3. Rastreamento: auditoria de pixel e GTM em leitura, depois implementação com aprovação
4. Criação: copy e roteiros, depois artes
5. Pipeline de edição de vídeo
6. Planejamento de campanhas por arquivo de importação
7. CRM e Kommo
8. Publicação e escrita via API, sempre com aprovação por ação

Cada etapa começa com uma proposta curta (o que vai ser construído, ferramentas reais necessárias, riscos, testes) e só avança com a minha aprovação.
