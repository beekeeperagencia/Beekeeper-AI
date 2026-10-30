---
name: qualidade-de-leads
description: Diagnóstico de qualidade de leads de um cliente da Beekeeper: separa falha de mídia (lead fora do perfil), oferta (preço, condição), atendimento (demora, sem retorno), lead que sumiu e CRM (sem registro). Use quando o cliente disser que "os leads são ruins", quando houver muitas conversas e pouca venda, ou ao receber planilha de leads/orçamentos/vendas.
---

# Qualidade de leads

## Entradas
- Planilha **anonimizada**, uma linha por lead: `lead` (Lead-001), `origem` (anúncio/campanha), `respondeu`, `tempo_resposta_min`, `qualificado`, `orcamento`, `venda` (sim/não), `motivo_perda` (texto livre). Nomes de coluna aceitos em `scripts/mapeamentos/motivos_perda.json`.
- Se a planilha vier com nome ou telefone: anonimizar antes (substituir por Lead-001...). O script recusa a análise com coluna pessoal.
- Do cadastro: quem atende, tempo de resposta declarado, CRM/etiquetas, área atendida.

## Procedimento
1. `py -3 scripts/bk.py leads <arquivo.csv>`.
2. Ler os números na ordem do funil:
   - **Ninguém registra motivo** (maioria "sem motivo"): o problema é CRM. Primeira ação: registro (heurística 5).
   - **Resposta lenta** (mediana alta, perdas por demora): atendimento antes de mídia (heurística 3).
   - **Lead fora do perfil** (outra cidade, intenção errada): mídia (segmentação, criativo, termo). Conferir a hipótese geográfica do cliente com a origem real das vendas (heurística 4).
   - **Preço, condição, concorrente:** oferta. Não é problema de mídia; vai para conversa com o cliente.
   - **Lead some depois do primeiro contato:** roteiro de atendimento e follow-up.
3. Por origem: comparar avanço (orçamento, venda) por anúncio, não só volume (heurística 7).
4. Motivos "não classificados": ler, e se forem recorrentes, propor inclusão no mapeamento (registrar no CHANGELOG).
5. Amostra pequena: dizer o n. Com menos de 30 perdas, o motivo dominante é indício, não conclusão.
6. Recomendações separadas por responsável: Beekeeper (mídia, criativo), cliente (atendimento, oferta), ambos (CRM).

## Saída
Seção "Qualidade dos leads" no relatório do período ou arquivo `reports/<slug>/AAAA-MM-DD_qualidade-leads.md`.

## Nunca
- Gravar nome, telefone ou conteúdo de conversa de lead no workspace.
- Culpar o atendimento sem dado (tempo, motivo). Sem registro, a conclusão é "não medido".
