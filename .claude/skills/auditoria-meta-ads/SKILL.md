---
name: auditoria-meta-ads
description: Auditoria de Meta Ads (Facebook/Instagram) de um cliente da Beekeeper a partir de export CSV do Gerenciador de Anúncios ou de leitura via Abency. Use quando pedirem auditoria, diagnóstico, "por que piorou", fadiga de criativo, custo por conversa, análise de campanha/conjunto/anúncio do Meta. Segue qualidade dos dados → métricas → gargalos → hipóteses → recomendações em ordem segura → validação.
---

# Auditoria de Meta Ads

## Entradas
- Cliente (slug) definido. Se não estiver claro, perguntar antes de abrir qualquer arquivo.
- Export CSV no `inbox/` (`<slug>_export-meta_<data>.csv`), de preferência no **nível de anúncio**, com: período, **Início** (data de início da campanha ou do conjunto), valor usado, resultados e indicador, impressões, alcance, frequência, cliques no link, CTR de link. Para fadiga: dois períodos sem sobreposição.
- Alternativa: Abency (`meta_ads_overview`, `meta_ads_campaigns`, `meta_ads_timeseries`) com o `brand_id` do cliente.
- Funil do período, se houver (conversas, respostas, qualificados, orçamentos, vendas, mensalidade, permanência) em JSON: ver `bk.py funil`.

## Procedimento
1. **Contexto do cliente:** ler `knowledge/clients/<slug>/perfil.md` e `campanhas.md` (objetivo, destino do lead, quem atende, funil, se é mensalidade recorrente) e a seção do cliente na compliance-matrix. Nada de outro cliente.
2. **Qualidade dos dados:** `py -3 scripts/bk.py meta <csv...>`.
   - Erro (conflito, período sobreposto, níveis diferentes, cabeçalho desconhecido): parar e registrar em "dados que faltam". Não somar.
   - Alerta de decimal ambíguo: conferir um valor na plataforma antes de usar.
   - Coluna não reconhecida que importa: ajustar `scripts/mapeamentos/meta_ads.json` (arquivo editável) e registrar no CHANGELOG.
3. **Rascunho:** `py -3 scripts/bk.py auditar-meta <csv...> --cliente "<Nome>" [--funil f.json] --extracao DD/MM/AAAA --saida reports/<slug>/AAAA-MM-DD_auditoria-meta.md`.
4. **Conferir cada achado** das heurísticas (`knowledge/playbooks/heuristicas-auditoria.md`) no contexto:
   - H1 fadiga: só com frequência. Frequência baixa + piora = leilão/CPC.
   - H2 CTR de link 0% com entrega = rejeição do criativo.
   - H3 muitas conversas e zero venda = auditar atendimento antes da mídia.
   - H4 hipótese geográfica do cliente x origem real das vendas.
   - H5 sem CRM/registro = instrumentação é o primeiro item.
   - H7 volume não é qualidade · H9 amostra pequena · H10 marca intermediária no criativo.
   - H11 dias com veiculação: antes de concluir subentrega, calcular gasto ou conversas por dia ou comparar com o teto do orçamento, confirmar a data de início e os dias com veiculação de cada campanha ou conjunto. O período do relatório não é o período de veiculação. Sem a coluna "Início" no export (o `bk.py meta` avisa), **perguntar ao Jonas** e não seguir com a conta até ele responder.
   - O script levanta candidatos; descarte o que o contexto explica e diga por quê.
5. **Completar os [COMPLETAR]:** impacto potencial, ordem de implementação, critério de sucesso e parada (janela proporcional ao volume), compliance.
6. **Separar** diagnóstico com dados, hipótese, sugestão e resultado testado. Sem número inventado: o que não está no dado é "não disponível".
7. **Revisão:** rodar a skill `revisao-entrega` no relatório antes de entregar.

## Saída
`reports/<slug>/AAAA-MM-DD_auditoria-meta.md` + resumo no chat (achados principais, aprovações necessárias, dados que faltam).

## Erros comuns
- Concluir "fadiga" sem olhar frequência.
- Dividir o gasto pelos dias do período do relatório e concluir "subentrega" sem saber quando a campanha começou (H11).
- Somar alcance entre anúncios (pessoas se repetem) ou somar resultados de tipos diferentes.
- Tratar CTR (todos) como CTR de link.
- Recomendar editar conjunto com histórico em vez de duplicar.
- Recomendar pausar sem marcar "somente após aprovação".
- Taxa com n pequeno sem dizer o n.
