---
name: relatorio-performance
description: Relatório de performance semanal ou mensal de um cliente da Beekeeper (Meta Ads, com funil e qualidade de leads quando houver). Use quando pedirem relatório semanal, mensal, "como foi a semana", fechamento do mês ou comparação entre períodos. Estrutura: período, fonte, limitações, métricas, funil, insights, decisões, próximos passos.
---

# Relatório de performance

## Entradas
- Cliente (slug) e período (semana ou mês).
- Export do período atual e do anterior (mesmo nível, mesma duração), ou um export com os dois períodos (o script separa). Alternativa: Abency `meta_ads_compare` / `meta_ads_timeseries` com o `brand_id` do cliente.
- Funil do período (JSON): `investimento`, `conversas`, `respostas`, `qualificados`, `orcamentos`, `vendas`, `receita`, e em recorrência `mensalidade_media`, `permanencia_meses`, `adesao_media`, `"recorrente": true`. Campo desconhecido fica `null`, nunca 0.
- Opcional: planilha de leads anonimizada (skill `qualidade-de-leads`).

## Procedimento
1. Ler `knowledge/clients/<slug>/perfil.md`, `campanhas.md` e `kpis.md`: objetivo, meta de negócio, se é mensalidade recorrente.
2. Checar o export: `py -3 scripts/bk.py meta <csv...>`. Erro de sobreposição ou conflito impede a comparação.
3. Rascunho: `py -3 scripts/bk.py relatorio-periodo <atual.csv> --anterior <anterior.csv> --cliente "<Nome>" --funil f.json [--leads leads.csv] --extracao DD/MM/AAAA --saida reports/<slug>/AAAA-MM-DD_relatorio-semanal.md`.
4. Completar:
   - **Insights:** 3 a 5, cada um com número, n e confiança. Priorizar o que mexe em venda e receita.
   - **Decisões:** o que Jonas ou o cliente decidiu no período (do `decisoes.md` ou do pedido).
   - **Próximos passos:** manter / testar / corrigir / pausar somente após aprovação / dados que faltam.
5. Se aparecer problema técnico (fadiga, CTR 0%, rastreamento), citar e encaminhar ao `gestor-trafego`. Não aprofundar aqui.
6. Revisão (`revisao-entrega`) antes de qualquer envio.

## Saída
Arquivo em `reports/<slug>/`. Para o cliente, a versão revisada por Jonas. O rascunho nunca vai direto.

## Erros comuns
- Comemorar queda de custo por conversa sem olhar orçamento e venda.
- Comparar semana de 7 dias com período de 5.
- Somar alcance ou frequência entre campanhas.
- Usar receita da venda inicial em produto de mensalidade.
