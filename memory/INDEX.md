# Mapa do conhecimento

> Última revisão: 03/12/2026 (`historico-conversas.md` em cada cliente, `preferencias-jonas.md`, guia do iPad). Antes: 28/11/2026 (cadastro novo: `vanessa-machado`). Atualizar sempre que criar, mover ou arquivar arquivo de conhecimento.

## Clientes ativos (fonte: Kanban, snapshot 29/10/2026)
| Slug | Cliente | Segmento | Arquivos | Pasta de trabalho (fora do workspace) |
|---|---|---|---|---|
| `agsmb` | AGSMB / IGDM | proteção veicular ⚠ concorrente | perfil, marca, oferta, campanhas, decisoes, fontes | `Desktop/AGSMB` |
| `maxcar` | Maxcar | proteção veicular ⚠ concorrente | perfil, marca, oferta, campanhas, decisoes, fontes | `Desktop/MAXCAR` |
| `9eixos-brasil` | 9Eixos Brasil | proteção veicular (pesados) ⚠ concorrente | perfil, oferta, campanhas, decisoes, fontes | `Desktop/9eixos Brasil`, `Desktop/9eixos-meta-ads` |
| `dr-gabriel-borges` | Dr. Gabriel Borges | advocacia para associações do segmento ⚠ | perfil, fontes | `Desktop/Gabriel Advogado` |
| `altiv-capital` | Altiv Capital Imobiliário | crédito com garantia de imóvel | perfil, marca, oferta, campanhas, kpis, decisoes, fontes | `Desktop/altiv-lp`, `Desktop/ALTIV IMOB` |
| `alpha-solucoes` | Alpha Soluções Ltda | consórcio / planos | perfil, fontes | `Desktop/ALPHA SOLUÇÕES` |
| `alma-clinic` | Alma Clinic Aesthetic | estética facial | perfil, campanhas, fontes | não localizada em 12/11/2026 |
| `dr-sergio-almeida` | Dr. Sérgio Almeida | saúde mental (médico, sem RQE) | perfil, marca, oferta, campanhas, decisoes, fontes | `Desktop/Sérgio Almeida` |
| `faktor` | Faktor Contabilidade | contabilidade | perfil, marca, oferta, fontes | `Desktop/Faktor Contabilidade` (código da LP em pasta temporária, OQ-44) |
| `marrom-motors` | Marrom Motors | oficina mecânica | perfil, marca, oferta, campanhas, decisoes, fontes | `Desktop/Marrom Motors` |
| `center-pet-feliz` | Center Pet Feliz | pet shop / clínica | perfil, marca, oferta, decisoes, fontes | `Desktop/Center Pet Feliz` |
| `aprova-brasil` | Aprova Brasil | proteção veicular ⚠ concorrente | perfil, marca, oferta, decisoes, fontes, guia-interno-2026-11 (fonte oficial do cliente) | `Desktop/Aprova Brasil` |
| `vanessa-machado` | Vanessa Machado (corretora, AEVO Imobiliária) | imóveis / corretora autônoma (nova em 28/11/2026, fora do snapshot do Kanban) | perfil, marca, oferta, fontes | `Desktop/Vanessa Machado Imoveis` |

⚠ = grupo de isolamento reforçado (CLAUDE.md).

Todo cliente com conversa no Claude Code tem `historico-conversas.md` (resumo das conversas do Jonas até 03/12/2026: linha do tempo, decisões, reprovações, pendências). Projetos sem cadastro (Qualité, Livraria João Paulo II, Empresa Meta, SESMT-GO, H Auto Peças): `knowledge/clients/beekeeper/projetos-avulsos.md`.

## Prospects
| Slug | Cliente | Segmento | Arquivos | Pasta de trabalho |
|---|---|---|---|---|
| `confidence-imports` | Confidence Imports | loja de celulares e eletrônicos ("quase um cliente", 12/11/2026) | perfil, marca, oferta, fontes | `Desktop/confidence-imports-lp`, `Desktop/confidence-imports-lp-DOCS` |

Cada pasta de trabalho tem um `CLAUDE.md` curto que aponta para o cadastro do cliente aqui (criado em 12/11/2026).

## Arquivo (somente referência)
- `knowledge/archive/quadros-goiania.md`: ex-cliente, fonte de lições.
- `knowledge/archive/inativos-kanban.md`: Alma Pilates, Kings Barber, Qualité, Hooper do Brasil, Gestplan, FOCO, IGDM (site).
- `knowledge/archive/projetos-pontuais.md`: reboques, Andressa, Meu Imóvel Online, K Layer 3D (a validar, OQ-09).

## Agência
- `knowledge/agency/servicos.md`, `equipe.md`, `ferramentas.md`, `identidade.md`, `glossario.md`.
- `knowledge/agency/marketing-proprio.md`: campanhas da própria Beekeeper (gestão de tráfego, LP R$ 497). Pasta: `Desktop/Beekeeper LP Meta Ads`.
- `knowledge/agency/compliance-matrix.md`: consultar antes de qualquer copy ou criativo.
- `knowledge/agency/preferencias-jonas.md`: o que o Jonas aprova e reprova (vale para todos os clientes).
- `GUIA-IPAD.md` e `docs/prompts-por-cliente.md`: trabalhar fora do notebook (iPad, nuvem) e prompt de abertura por cliente.

## Playbooks
- `knowledge/playbooks/estilo-conteudo.md`: regras de escrita, GMN, roteiros, carrossel, formatos.
- `knowledge/playbooks/heuristicas-auditoria.md`: heurísticas de auditoria de mídia.
- `knowledge/playbooks/roteiro-protecao-veicular.md`: formato de roteiro de vídeo que vende proteção veicular (anonimizado, a validar: OQ-58).

## Memória
- `memory/STATE.md`: estado da implantação e próximo passo.
- `memory/DECISIONS.md`, `memory/LESSONS.md` (não usar em tarefa de cliente), `memory/OPEN_QUESTIONS.md`.

## Templates
- `templates/`: briefing, oferta, campanha, decisao, relatorio, registro-fonte.
- `templates/arte/post-texto.html`: modelo de arte (designer, `bk.py arte-montar`).
- `knowledge/clients/_TEMPLATE/`: cadastro de cliente novo.

## Agentes, Skills e ferramenta
- `.claude/agents/` (9) e `.claude/skills/` (19): tabela em `docs/ARCHITECTURE.md`.
- `scripts/bk.py` (comandos), `scripts/mapeamentos/` (colunas, limiares e listas editáveis, a validar: OQ-19).

## Relatórios
- `reports/<slug>/`: relatórios e entregas por cliente.
- `reports/demo/`: cliente fictício, dados SINTÉTICOS (relatório DEMONSTRAÇÃO). Não é cliente.
