# Roadmap

> Origem: briefing v2 (seções 9 e 12). Cada etapa começa com proposta curta (o que, ferramentas reais, riscos, testes) e só avança com aprovação do Jonas.

## Fases de implantação
| Fase | Conteúdo | Status |
|---|---|---|
| 0 | Diagnóstico e arquitetura | concluída 29/10/2026 |
| 1 | Fundação local: workspace, CLAUDE.md, estrutura, templates, cadastros do SEED, Git | concluída 30/10/2026 |
| 2 | Parser de CSV + `unittest`; relatório DEMONSTRAÇÃO; testes de reconhecimento e isolamento. Ampliada pela D-021: os 9 agentes e as 19 Skills em beta | concluída 30/10/2026 |
| 3 | Piloto real: AGSMB se exports de set/out chegarem até 15/11/2026, senão Altiv. Validar auditoria contra decisão humana já tomada | aguardando dados |
| 4 | Integrações uma por vez. Abency em leitura já disponível; escrita só com aprovação por ação | futuro |

## Ordem depois da Fase 2
Os itens 2 a 5 já existem em beta (D-021). O que falta para cada um é validação com caso real.
1. Piloto de auditoria (Fase 3): `gestor-trafego` com export real, comparado com a decisão que Jonas já tomou.
2. Relatório semanal (`analista`) para AGSMB, 9Eixos e Alma, com casos reais. Agendamento no Windows só com aprovação.
3. Rastreamento (`gestor-trafego`, skill `auditoria-rastreamento`): validar em leitura no Abency (GTM) e num site real. Implementação só com aprovação.
4. Criação (`social-media`, `designer`): validar com peças aprovadas por Jonas. Falta um modelo de arte por cliente.
5. Vídeo (`editor-video`): ffmpeg instalado em 12/11/2026; falta a transcrição local (OQ-20).
6. Planejamento de campanhas por arquivo de importação (Estrategista de Tráfego): não construído (OQ-23).
7. CRM e Kommo (Analista de CRM): não construído (OQ-23).
8. Publicação e escrita via API, sempre com aprovação por ação.

## Status das Skills (30/10/2026)
Todas em **beta**: só testadas com dados sintéticos. Nenhuma tem caso real em `tests/evals/`. Promoção a produção segue o critério abaixo, Skill por Skill.

## Critério de produção para Skills
- Casos reais anonimizados em `tests/evals/<skill>/` com a decisão que Jonas aprovou.
- Acertar pelo menos 3 casos reais e passar no Revisor.
- Correção do Jonas vira lição, ajuste na Skill e novo caso. Mudança que quebre caso que passava não é aplicada.

## Ideias registradas (sem compromisso)
- Prospecção automatizada multinicho (scraper de Google Maps existente + análise gratuita + CRM de Prospecção).
- Estrategista de Tráfego e Analista de CRM (OQ-23).
