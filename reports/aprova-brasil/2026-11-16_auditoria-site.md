# Aprova Brasil: auditoria do site atual (SEO e rastreamento)

> Data: 2026-11-16 · Página: https://aprovabrasil.org.br/ (home) · Fonte: HTML baixado em 16/11/2026, `bk.py seo-pagina`, `bk.py rastreamento`, robots.txt, sitemap e leitura da página no navegador (F-002)
> Limite: HTML salvo não mostra o que o GTM injeta nem o que o Google renderiza. Search Console, Gerenciador de Eventos e contêiner do GTM: sem acesso (não disponível).

## Resumo
O site está indexável e redireciona certo (http e www vão para https sem www), mas tem três problemas que pesam mais que qualquer ajuste técnico: depoimentos com texto de modelo ("Lorem ipsum" assinado por "Jane Adams", "Vincent Mark" e "Amanda Smith"), números de associados que se contradizem na mesma página (3.112 e 4.300) e nenhum texto que diga ao Google o que a página é (sem H1 e sem meta description). No rastreamento, há indício de duas contas do Google Ads disparando e de Pixel duplicado (direto no código e possivelmente no GTM). A LP nova (`Desktop/Aprova Brasil/LP`) já corrige os itens de SEO e de conteúdo.

## SEO: home (`bk.py seo-pagina`)
| Item | Situação | Evidência | Impacto |
|---|---|---|---|
| Meta description | **erro: ausente** | não há `<meta name="description">` | o Google monta o resumo sozinho, em geral com "0800 200 2035 Faça a sua cotação" |
| H1 | **erro: ausente** | títulos começam em H2 | a página não declara o assunto principal |
| Title | alerta: 95 caracteres | "Aprova Brasil" seguido da razão social inteira em caixa alta ("ASSOCIAÇÃO DE PECÚLIO E SOCORRO MÚTUO AOS PROPRIETÁRIOS DE VEÍCULOS AUTOMOTORES") | aparece cortado e não tem "proteção veicular" nem "Goiânia" |
| Schema | alerta: nenhum | sem JSON-LD | sem LocalBusiness para reforçar endereço, telefone e horário |
| Imagens sem alt | alerta: 14 de 42 | logos de marcas e parceiros | baixo |
| Conteúdo | raso | página única, 1 artigo de blog ("Por que a Proteção Veicular é Essencial para Você?") | pouca chance de aparecer em buscas além do nome |
| robots.txt e sitemap | ok | bloqueia só `/wp-admin/`, aponta `wp-sitemap.xml` | |
| Redirecionamentos | ok | http e www com 301 para `https://aprovabrasil.org.br/` | |

## Conteúdo e confiança (leitura da página)
| Item | Evidência | Impacto |
|---|---|---|
| Depoimentos falsos de modelo | seção "O que os nossos associados dizem" com "Lorem ipsum" | **alto**: quem pesquisa a associação antes de fechar vê isso |
| Números conflitantes | contadores: 3.112 e 4.300 associados; 2.712 e 4.000 reparados | alto: descredibiliza os dois números (OQ-55) |
| Tempo de mercado divergente | texto "mais de 11 anos", contador "14", Instagram "15 anos" | médio |
| Razão social divergente | título x rodapé (OQ-52) | médio |
| Copyright | "© 2025" | baixo |

## Rastreamento (`bk.py rastreamento` + navegador)
| Item | Evidência | Risco |
|---|---|---|
| Meta Pixel direto no código + GTM | Pixel `…3215` com PageView no HTML; GTM-PG8JMV6K também instalado | se o GTM também tiver o Pixel, PageView conta em dobro |
| Nenhum evento de conversão no código | só PageView; clique no WhatsApp e cotação sem evento | campanha de conversão otimiza no escuro, a menos que o GTM tenha o evento |
| Duas contas do Google Ads | `AW-…4074` direto no HTML; `AW-…6777` aparece só no navegador (injetado pelo GTM) | conversões divididas entre contas ou contadas na conta errada |
| Google Ads sem conversão no código | 0 eventos de conversão | idem |
| GA4 | não encontrado | sem análise de comportamento no site |
| WhatsApp | 4 links sem mensagem pronta (`text=`) | não dá para saber de onde veio a conversa |

## Plano em ordem de impacto
| # | Ação | Quem executa | Depende de |
|---|---|---|---|
| 1 | Publicar a LP nova no lugar da home (resolve H1, description, title, schema, depoimentos falsos e números) | Jonas | validações do README da LP e acesso ao WordPress/hospedagem |
| 2 | Enquanto a LP não sobe: apagar a seção de depoimentos "Lorem ipsum" e um dos contadores conflitantes do site atual | Jonas no Elementor | acesso ao WordPress |
| 3 | Auditar o contêiner GTM-PG8JMV6K: tags do Pixel e das duas contas Google Ads, acionadores e duplicidade | Claude (leitura) | acesso ao GTM ou Abency com plano ativo |
| 4 | Definir a conta Google Ads oficial e remover a outra | Jonas com o cliente | resposta do Edson (mensagem de onboarding) |
| 5 | Criar no GTM o evento `clique_whatsapp` (a LP já envia ao dataLayer) como Lead no Pixel e conversão no Google Ads; tirar o Pixel direto do código | Jonas | itens 3 e 4 |
| 6 | Instalar GA4 pelo GTM | Jonas | acesso ao GTM |
| 7 | Search Console: verificar o domínio e enviar o sitemap | Jonas | acesso ao domínio |
| 8 | Conteúdo: artigos locais no blog (pauta no plano estratégico) | Claude escreve, Jonas publica | LP no ar |

## Critério de validação
- Rich Results Test sem erro no LocalBusiness e no FAQPage da LP publicada.
- Pixel Helper e Tag Assistant: 1 PageView por carregamento e 1 Lead por clique no WhatsApp, numa conta só do Google Ads.
- Search Console com a home indexada e o sitemap lido.
