---
name: auditoria-google-ads
description: Auditoria de Google Ads (rede de pesquisa) de um cliente da Beekeeper a partir de export CSV ou leitura via Abency. Use para termos de pesquisa, palavras-chave, negativas, tipos de correspondência, conversões, anúncios, orçamento, localização e programação. Levanta candidatos a negativa com evidência e marca amostras pequenas.
---

# Auditoria de Google Ads

## Entradas
- Cliente (slug) definido.
- Export do relatório de **termos de pesquisa** (preferido) ou de palavras-chave/campanhas, no `inbox/` (`<slug>_export-google_<data>.csv`). O parser aceita CSV com linhas de título e UTF-16 com tabulação.
- Alternativa: Abency `ads_overview`, `ads_campaigns`, `ads_ad_groups`, `ads_search_terms`, `ads_ads` com o `brand_id` do cliente.
- Do cadastro: área atendida (cidades/bairros), serviços que o cliente **não** faz, programação desejada.

## Procedimento
1. Contexto: `knowledge/clients/<slug>/perfil.md`, `campanhas.md`, seção da compliance-matrix.
2. Rascunho: `py -3 scripts/bk.py auditar-google <csv> --cliente "<Nome>" --extracao DD/MM/AAAA --saida reports/<slug>/AAAA-MM-DD_auditoria-google.md`.
3. Conferir os achados:
   - **Intenção errada** (lista editável em `scripts/mapeamentos/google_ads.json`): confirmar no contexto. "curso" é negativa para oficina, mas não para escola.
   - **Custo sem conversão:** antes de negativar, confirmar que a conversão está medida (skill `auditoria-rastreamento`). Sem medição, o problema é rastreamento, não termo.
   - **Amostra pequena:** "2 cliques → 1 lead" não é taxa. Manter e acumular.
   - Termos de serviço que o cliente não faz e de cidade fora da área: negativa candidata.
4. Checar manualmente (o script não cobre): conversões configuradas e primárias, estratégia de lance x volume de conversão, localização (presença x interesse), programação, anúncios (títulos com serviço e cidade), extensões.
5. Completar os [COMPLETAR] e separar dado, hipótese e sugestão.
6. Negativas e mudanças são **propostas**: lista pronta para Jonas aplicar (termo, tipo de correspondência, nível conta/campanha, motivo).
7. Revisão com `revisao-entrega`.

## Saída
`reports/<slug>/AAAA-MM-DD_auditoria-google.md` + lista de negativas propostas + aprovações necessárias.

## Erros comuns
- Negativar termo com conversão "porque é caro" sem olhar o valor da venda.
- Concluir com poucos cliques.
- Ignorar que o termo pode ter convertido fora da janela do export.
