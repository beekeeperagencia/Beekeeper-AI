---
name: auditoria-seo-site
description: Auditoria factual de SEO de site ou página de cliente da Beekeeper - indexação (noindex, canonical), title, meta description, H1 e hierarquia, imagens sem alt, schema JSON-LD (LocalBusiness, FAQPage), NAP, sinais de localização e dados do Search Console. Use quando pedirem auditoria de site, "por que não aparece no Google", queda de tráfego orgânico ou checagem de página nova. Não promete ranking.
---

# Auditoria de SEO de site

## Entradas
- Cliente (slug), URLs principais (home, páginas de serviço, contato).
- HTML salvo de cada página em `inbox/<slug>_print_<data>.html` (Ctrl+S no navegador) ou leitura via WordPress no Abency.
- NAP do cadastro em JSON: `{"nome": "...", "telefone": "...", "endereco": "Rua ..., número"}`.
- Opcional: Search Console via Abency (`gsc_top_queries`, `gsc_search_analytics`) com o `brand_id` do cliente.

## Procedimento
1. Ler `perfil.md` (site, endereço, serviços, CMS e plugin de SEO) e a seção da compliance-matrix.
2. Para cada página: `py -3 scripts/bk.py seo-pagina <arquivo.html> --nap nap.json --cidade "<Cidade>"`.
   - Erros primeiro: noindex, sem viewport, JSON-LD inválido, NAP divergente, sem title/description.
3. Search Console (se houver): consultas com impressão e sem clique (title/description fracos), páginas que caíram, consultas locais ("perto de mim", bairro, cidade).
4. Conferir à mão o que o script não vê: velocidade (PageSpeed), páginas duplicadas, links internos, conteúdo raso, mapa do site e robots.txt.
5. Plano em ordem de impacto: (1) o que impede indexar; (2) NAP e schema LocalBusiness; (3) title/description das páginas que já têm impressão; (4) conteúdo novo (skill `artigo-blog`).
6. Cada item com evidência (o que o HTML/GSC mostra), ação proposta e quem executa (Jonas no WordPress). Escrita no site é ação externa.

## Saída
`reports/<slug>/AAAA-MM-DD_auditoria-seo.md`: tabela por página (erros, alertas), dados do Search Console com período, plano priorizado. Revisão pelo `revisor`.

## Limites honestos
- HTML salvo pode não refletir o que o Google renderiza (JavaScript). Para dúvida de indexação, a fonte é a inspeção de URL do Search Console.
- Limites de caracteres de title/description são referência de exibição, não penalidade.
