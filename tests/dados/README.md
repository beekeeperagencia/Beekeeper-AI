# Dados de teste: SINTÉTICOS

Todos os arquivos desta pasta são **SINTÉTICOS**, criados na Sessão 3 (30/10/2026) só para validar scripts e formatos.
Não representam nenhum cliente, campanha, venda ou pessoa real. Nomes de campanha levam `[SINTETICO]`.
Nunca usar estes números em relatório de cliente.

| Arquivo | Para quê |
|---|---|
| `meta_SINTETICO_pt_anuncio.csv` | cabeçalho PT, números BR, DD/MM/AAAA, linha de total, duplicata exata, célula vazia, CTR 0% |
| `meta_SINTETICO_en_campanha.csv` | cabeçalho EN, números US, AAAA-MM-DD |
| `meta_SINTETICO_sobreposto.csv` | período que se sobrepõe ao do arquivo EN |
| `meta_SINTETICO_conflito.csv` | mesma campanha e período com valores diferentes |
| `meta_SINTETICO_dois_periodos.csv` | dois períodos do mesmo anúncio: fadiga x leilão (H1) |
| `meta_SINTETICO_idade.csv` | formato do 1º export real (31/10/2026): "Encerramento dos relatórios", "Valor gasto (BRL)", detalhamento por idade, vazios |
| `google_SINTETICO_termos.csv` | termos de pesquisa com 2 linhas de título, total, `--`, intenção errada, amostra pequena |
| `google_SINTETICO_termos_real.csv` | formato do 1º export real (02/11/2026): "Tipo de corresp.", "Adicionada/excluída", mesmo termo em 2 correspondências, termo já excluído, 3 linhas de total (inclui "Outros termos") |
| `site_SINTETICO.html` | Pixel duplicado, GTM sem noscript, GA4 direto, Google Ads sem conversão, 2 números de WhatsApp |
| `leads_SINTETICO.csv` | leads anonimizados (Lead-001...) com motivo de perda e tempo de resposta |
| `funil_SINTETICO.json` | funil de um período com mensalidade e permanência (receita recorrente) |
| `carrossel_SINTETICO.md` | carrossel no formato da skill (6 slides, título/apoio, CTA final) |
| `roteiro_SINTETICO.md` | roteiro de anúncio nas 5 partes, em primeira pessoa |
| `pagina_SINTETICO_ruim.html` / `pagina_SINTETICO_boa.html` | auditoria de SEO de página (com e sem problemas) |
| `artigo_SINTETICO.md` | artigo de blog no formato da skill (título SEO, meta, H1, FAQ) |
| `arte_SINTETICO.json` | dados de arte com as cores da agência (Favo de Ideias de teste) |
| `gmn_post_SINTETICO.txt` | post de GMN no formato da skill (AEO, endereço, site, WhatsApp) |
| `avaliacoes_SINTETICO.json` | avaliações sem nome de autor para o resumo |
