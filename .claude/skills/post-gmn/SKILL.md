---
name: post-gmn
description: Posts de Google Perfil da Empresa (GMN) para cliente da Beekeeper com estrutura AEO/GEO - resposta direta na abertura, perguntas e respostas, sinais de localização, CTA WhatsApp, endereço completo e site, sem hashtag. Também produtos/serviços do perfil (título até 58 caracteres). Use quando pedirem post de GMN, lote mensal de posts do Google, ou produto para o perfil.
---

# Post de GMN

## Entradas
- Cliente (slug), quantidade (escopo do Kanban no `perfil.md`: ex. 8 posts/mês), temas ou serviços.
- Do cadastro: endereço completo, bairro, cidade, WhatsApp, site, serviços que faz e não faz, oferta vigente.

## Formato de cada post
```
<resposta direta: o que é / quanto tempo / onde, com bairro e cidade>

<pergunta real do cliente?>
<resposta curta>

<pergunta real do cliente?>
<resposta curta e CTA para WhatsApp>

<Nome do negócio>: <endereço completo do cadastro>.
<site>
```
- Sem hashtag, sem travessão, sem emoji em excesso. Até 1.500 caracteres (limite a validar na interface).
- Variar a abertura entre posts; o padrão AEO não é texto repetido.

## Procedimento
1. Ler cadastro e compliance-matrix. Sem endereço completo ou site no cadastro: perguntar, não inventar.
2. Temas: serviços do perfil, dúvidas frequentes, sazonalidade local. Um serviço por post.
3. Salvar cada post em arquivo e validar:
   `py -3 scripts/bk.py gmn-post <post.txt> --cliente <slug> --endereco "<...>" --site <...> --cidade "<...>" --bairro "<...>"`
4. Produtos: `py -3 scripts/bk.py gmn-produto "<título>" --descricao "<...>"`.
5. Imagem do post: pedir ao `designer` (nome SEO com sufixo de cidade).
6. Lote no arquivo do mês e entrega ao `revisor`. Publicação é do Jonas.

## Saída
`reports/<slug>/gmn/AAAA-MM_posts.md`.
