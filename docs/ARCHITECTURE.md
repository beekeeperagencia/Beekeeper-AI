# Arquitetura

> Aprovada por Jonas em 29/10/2026 (Sessão 1), com os ajustes da Sessão 2. Decisões em `memory/DECISIONS.md`.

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
│   ├── agents/               # Fase 2: gestor-conhecimento, auditor-performance
│   └── skills/               # Fase 2: auditoria-meta-ads, relatorio-performance, triagem-inbox
├── knowledge/
│   ├── agency/               # serviços, equipe, ferramentas, identidade, compliance-matrix, glossário
│   ├── clients/_TEMPLATE/    # README + perfil, marca, oferta, campanhas, kpis, decisoes, fontes
│   ├── clients/<slug>/       # perfil, fontes (+ campanhas/marca/oferta/kpis/decisoes se houver)
│   ├── archive/              # ex-clientes e projetos pontuais
│   └── playbooks/            # estilo-conteudo, heuristicas-auditoria
├── memory/                   # INDEX, STATE, DECISIONS, LESSONS, OPEN_QUESTIONS
├── inbox/                    # bruto, não versionado (só o README)
├── reports/<slug>/AAAA-MM-DD_<tipo>.md
├── templates/                # briefing, oferta, campanha, decisao, relatorio, registro-fonte
├── scripts/                  # verificar_higiene.py (+ parser na Fase 2)
├── tests/                    # unittest (Fase 2)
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

## Agentes (planejamento)
| # | Agente | Fase | Observação |
|---|---|---|---|
| 1 | Gestor de Conhecimento | 2 | triagem do inbox, cadastros, INDEX/DECISIONS/LESSONS/OPEN_QUESTIONS, checagem de isolamento |
| 2 | Auditor de Performance | 2 | somente leitura; Meta e Google a partir de exports; contrato de qualidade do briefing (seção 7) |
| 3–10 | Relatórios, Rastreamento, Estrategista de Tráfego, Diretor de Criação, Produtor de Vídeo, SEO Local/GMN, CRM, Revisor de Qualidade e Compliance | após Fase 2 | um por vez, com caso de uso real |
- Orquestrador dispensado: a sessão principal faz esse papel.

## Skills (planejamento)
- Fase 2: `auditoria-meta-ads`, `relatorio-performance`, `triagem-inbox`.
- Depois: `auditoria-google-ads`, `qualidade-de-leads`, `briefing-criativo`, `seo-local`, `onboarding-cliente`, `post-gmn`, `roteiro-video-anuncio`, `carrossel`.
- Formato e frontmatter: confirmar na versão instalada antes de criar (não usar chaves não verificadas).

## Permissões (resumo)
- deny: escrita de MCP (Abency, CarrosseiA `criar_carrossel`, Claude Docs `create/update/delete/batch`); Read/Edit e shell no Beekeeper-Privado; `git push`; comandos de exclusão.
- ask: pesquisa de keywords, geogrid, `canva_export_design`.
- allow: `py -3 scripts/*` (e `scripts\*`), `py -3 -m unittest*`, `git status/add/commit/log/diff`. Python com `-c` ou fora de `scripts/` pede aprovação.
- Limite: deny de shell é camada de conveniência; caminho montado escapa (SECURITY R-01).
- Hooks PreToolUse aprovados para a Sessão 3 (D-017): P-01 (shell: exclusão, push, Beekeeper-Privado, ofuscação) e registro de leituras para isolamento.
- Detalhes e resultado dos testes: `docs/INTEGRATIONS.md` e `docs/SECURITY.md`.
