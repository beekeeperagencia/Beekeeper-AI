# Arquitetura

> Aprovada por Jonas em 29/10/2026 (Sessão 1), com os ajustes da Sessão 2. Agentes e ferramentas atualizados na Sessão 3 (30/10/2026, D-021). Decisões em `memory/DECISIONS.md`.

## Princípios
- **Agent = papel. Skill = procedimento reutilizável. Tool = capacidade real verificada** (CLI, script, MCP). Nada citado vira ferramenta antes de teste.
- Markdown, CSV/JSON e Python com biblioteca padrão. Sem serviço, extensão ou automação permanente sem autorização.
- Fonte de verdade em arquivos versionados. Memória automática do Claude Code só para preferências.
- Isolamento por cliente acima de conveniência.

## Árvore
```text
Beekeeper-AI/
├── CLAUDE.md                 # comportamento, isolamento, autonomia, ponteiros (< 200 linhas)
├── README.md                 # iniciar, operar, manter
├── .gitignore / .gitattributes
├── .claude/
│   ├── settings.json         # deny de escrita externa e destrutiva; ask para cota; env PYTHONUTF8
│   ├── agents/               # 9 agentes (beta, D-021): ver tabela abaixo
│   └── skills/               # 19 Skills, uma pasta com SKILL.md cada
├── knowledge/
│   ├── agency/               # serviços, equipe, ferramentas, identidade, compliance-matrix, glossário
│   ├── clients/_TEMPLATE/    # README + perfil, marca, oferta, campanhas, kpis, decisoes, fontes
│   ├── clients/<slug>/       # perfil, fontes (+ campanhas/marca/oferta/kpis/decisoes se houver)
│   ├── archive/              # ex-clientes e projetos pontuais
│   └── playbooks/            # estilo-conteudo, heuristicas-auditoria
├── memory/                   # INDEX, STATE, DECISIONS, LESSONS, OPEN_QUESTIONS
├── inbox/                    # bruto, não versionado (só o README)
├── reports/<slug>/AAAA-MM-DD_<tipo>.md   # + conteudo/, artes/, gmn/, video/ por cliente; demo/ = fictício
├── templates/                # briefing, oferta, campanha, decisao, relatorio, registro-fonte; arte/ (modelos HTML)
├── scripts/
│   ├── bk.py                 # linha de comando única (py -3 scripts/bk.py -h)
│   ├── beekeeper/            # biblioteca: parsers, heurísticas, funil, relatório, revisor, arte, vídeo, SEO, GMN
│   ├── mapeamentos/          # JSON editáveis: colunas Meta/Google, limiares, listas do revisor, motivos de perda
│   ├── hooks/                # guarda_shell.py (P-01), registro_isolamento.py
│   └── verificar_higiene.py
├── tests/                    # unittest (164 testes); dados/ = arquivos SINTÉTICOS
├── logs/                     # registros dos hooks (não versionado)
└── docs/                     # ENVIRONMENT, ARCHITECTURE, SECURITY, INTEGRATIONS, CHANGELOG, ROADMAP, briefing/
```
Fora do workspace: `C:\Users\Jonas\Documents\Beekeeper-Privado` (contratos e financeiro; bloqueado para o Claude).

## Memória
| Camada | Onde | Para quê |
|---|---|---|
| Instruções | `CLAUDE.md` | comportamento e ponteiros; nunca dados de cliente |
| Conhecimento | `knowledge/` | fatos com origem, data, status |
| Estado e governança | `memory/` | handoff entre sessões, decisões, lições, pendências |
| Memória automática do Claude Code | `~/.claude/projects/.../memory/` | só preferências de trabalho; não versionada |
| Obsidian | não usado | só se agregar valor real |

## Isolamento
- Regra no CLAUDE.md: uma tarefa = um cliente; leitura restrita a `clients/<slug>`, `reports/<slug>`, playbooks e agency.
- Grupo de concorrentes: `agsmb`, `maxcar`, `9eixos-brasil` (+ `dr-gabriel-borges` com o mesmo cuidado).
- `memory/LESSONS.md` não é lido em tarefa de cliente (D-011).
- Limite honesto: o Claude Code não restringe leitura por pasta dinamicamente. A regra depende de instrução; o teste da Fase 2 verifica com o hook de registro de leituras (aprovado, D-017).

## Agentes (construídos em 30/10/2026, D-021; todos em beta)
| Agente | Papel | Skills | Escreve fora do workspace? |
|---|---|---|---|
| `gestor-conhecimento` | inbox, cadastros, fontes, INDEX/DECISIONS/OPEN_QUESTIONS, isolamento | triagem-inbox, cadastro-cliente, checagem-isolamento | não |
| `gestor-trafego` | auditoria Meta e Google, rastreamento (Pixel, CAPI, GA4, GTM, WhatsApp) | auditoria-meta-ads, auditoria-google-ads, auditoria-rastreamento | não (Abency só leitura) |
| `analista` | relatório semanal/mensal, funil real, qualidade de leads | relatorio-performance, qualidade-de-leads | não |
| `revisor` | compliance, estilo, isolamento, LGPD, formato antes da entrega | revisao-entrega | não |
| `social-media` | Leticia: calendário (feed, stories, Reels, YouTube), agendamento; legendas vêm da Chiara; com aprovação post a post (27/11/2026) | legenda-post | agendamento no Business Suite e YouTube Studio, só com ok do Jonas |
| `copy` | Chiara: todos os textos das ideias aprovadas (roteiro de vídeo, texto de arte, slides de carrossel, legendas, anúncios Meta e Google); grava no painel em `copys` (27/11/2026) | roteiro-video, carrossel, ad-creative (plugin) | não |
| `tendencias` | Rossi: pauta semanal com 4 ideias de cada item (vídeo, arte, carrossel, GMN, blog, anúncio), 2 temas, ideia da semana e lista do que filmar; tarefa agendada `rossi-pauta-marrom` grava no painel a partir de Google Trends (Brasil, 12 meses), busca por sintoma no YouTube e no TikTok, perguntas do Google e calendário; termos em `knowledge/clients/<slug>/termos-tendencias.md`, histórico em `reports/<slug>/tendencias/historico.md` (27/11/2026) | nenhuma | não |
| `analista-busca` | Dandara: busca local e IA (SEO, AEO, GEO, Bing, GMN, blog, medição nas IAs); une `seo-site` e `gmn`; grava no painel em `busca` e `medicoes` (27/11/2026) | auditoria-gmn, post-gmn, auditoria-seo-site, artigo-blog | não (publicação bloqueada) |
| `designer` | Nami, designer sênior: arte e carrossel no padrão travado do cliente (`knowledge/clients/<slug>/identidade-visual.md`), checklist sênior e comparação com referências aprovadas; sai do padrão só com ordem do Jonas (27/11/2026) | arte-estatica, briefing-criativo | não |
| `editor-video` | plano de edição, SRT, comandos ffmpeg (ffmpeg instalado em 12/11/2026; executa com ok do Jonas) | edicao-video | não |
| `seo-site` | auditoria factual de página, Search Console, artigo, schema | auditoria-seo-site, artigo-blog | não (WordPress bloqueado) |
| `gmn` | posts AEO, produtos, avaliações, auditoria do perfil | post-gmn, auditoria-gmn | não (publicação bloqueada) |

- Fluxo padrão de entrega: agente de origem → `bk.py revisar` → `revisor` → Jonas aprova a ação externa.
- Mudanças em relação ao plano anterior: Auditor de Performance virou `gestor-trafego` (com rastreamento); Diretor de Criação virou `social-media` + `designer`; Relatórios + parte de CRM viraram `analista`. **Não construídos:** Estrategista de Tráfego (arquivos de importação) e Analista de CRM/Kommo (OQ-23).
- Orquestrador dispensado: a sessão principal faz esse papel.
- Formato confirmado na 2.1.308 (teste 6): agente `.claude/agents/<nome>.md` com `name`, `description`, `tools`; Skill `.claude/skills/<nome>/SKILL.md` com `name`, `description`. MCP no `tools` pelo nome completo; Skill só visível ao agente com `Skill` em `tools`.

## Ferramentas reais dos agentes
- `scripts/bk.py`: 24 comandos locais, sem rede. Leitura de export, heurísticas, rascunho de relatório, revisão, arte, vídeo, SEO, GMN, triagem, cadastro, isolamento.
- Microsoft Edge headless (já instalado) para HTML → PNG. ffmpeg 9.0.2 instalado em 12/11/2026; transcrição local: não instalada.
- Pontos de corte e listas que o Claude propôs ficam em `scripts/mapeamentos/` (a validar, OQ-19). Regras de compliance **não** são copiadas: o revisor lê a `compliance-matrix.md`.

## Permissões (resumo)
- deny: escrita de MCP (Abency, CarrosseiA `criar_carrossel`, Claude Docs `create/update/delete/batch`); Read/Edit e shell no Beekeeper-Privado; `git push`; comandos de exclusão.
- ask: pesquisa de keywords, geogrid, `canva_export_design`.
- allow: `py -3 scripts/*` (e `scripts\*`), `py -3 -m unittest*`, `git status/add/commit/log/diff`. Python com `-c` ou fora de `scripts/` pede aprovação.
- Limite: deny de shell é camada de conveniência; caminho montado escapa (SECURITY R-01).
- Hooks PreToolUse (D-017, implementados na Sessão 3): P-01 (shell: exclusão, push, Beekeeper-Privado, ofuscação) e registro de leituras para isolamento.
- Detalhes e resultado dos testes: `docs/INTEGRATIONS.md` e `docs/SECURITY.md`.
