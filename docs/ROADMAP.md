# Roadmap

> Origem: briefing v2 (seções 9 e 12). Cada etapa começa com proposta curta (o que, ferramentas reais, riscos, testes) e só avança com aprovação do Jonas.

## Fases de implantação
| Fase | Conteúdo | Status |
|---|---|---|
| 0 | Diagnóstico e arquitetura | concluída 29/10/2026 |
| 1 | Fundação local: workspace, CLAUDE.md, estrutura, templates, cadastros do SEED, Git | Sessão 2 (30/10/2026) |
| 2 | Gestor de Conhecimento + Auditor de Performance; skills `auditoria-meta-ads`, `relatorio-performance`, `triagem-inbox`; parser de CSV + `unittest`; relatório DEMONSTRAÇÃO; testes de reconhecimento e isolamento | Sessão 3 |
| 3 | Piloto real: AGSMB se exports de set/out chegarem até 15/11/2026, senão Altiv. Validar auditoria contra decisão humana já tomada | aguardando dados |
| 4 | Integrações uma por vez. Abency em leitura já disponível; escrita só com aprovação por ação | futuro |

## Ordem de construção depois da Fase 2
1. Piloto de auditoria (Fase 3).
2. Relatório semanal (tarefa recorrente no Kanban de AGSMB, 9Eixos e Alma). Agendamento no Windows só com aprovação.
3. Rastreamento: auditoria de pixel e GTM em leitura, depois implementação com aprovação.
4. Criação: copy e roteiros, depois artes (HTML/SVG → PNG nos formatos Meta).
5. Pipeline de edição de vídeo (ffmpeg + transcrição; exige instalação aprovada).
6. Planejamento de campanhas por arquivo de importação (Gerenciador de Anúncios, Google Ads Editor).
7. CRM e Kommo.
8. Publicação e escrita via API, sempre com aprovação por ação.

## Critério de produção para Skills
- Casos reais anonimizados em `tests/evals/<skill>/` com a decisão que Jonas aprovou.
- Acertar pelo menos 3 casos reais e passar no Revisor.
- Correção do Jonas vira lição, ajuste na Skill e novo caso. Mudança que quebre caso que passava não é aplicada.

## Ideias registradas (sem compromisso)
- Prospecção automatizada multinicho (scraper de Google Maps existente + análise gratuita + CRM de Prospecção).
- Agentes 3–10 do `docs/ARCHITECTURE.md`.
