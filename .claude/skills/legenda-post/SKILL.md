---
name: legenda-post
description: Legenda de Instagram, descrição de YouTube e pauta mensal de conteúdo para um cliente da Beekeeper, no estilo do playbook (parágrafos sem bullets, sem travessão, CTA WhatsApp, YouTube em texto puro, legenda que complementa o roteiro). Use quando pedirem legenda, copy de post, descrição de vídeo do YouTube ou calendário/pauta de posts.
---

# Legenda, descrição e pauta

## Legenda de Instagram
1. Ler o roteiro ou o carrossel que a legenda acompanha. A legenda **complementa**: traz o contexto, o detalhe ou a pergunta que o vídeo não trouxe. Não repete frases.
2. Parágrafos curtos separados por linha em branco. Sem bullets, sem travessão.
3. Fechamento com CTA para WhatsApp (salvo pedido diferente).
4. Hashtags: poucas e locais, só se o cliente usa. Nunca em post de GMN.
5. `py -3 scripts/bk.py revisar <legenda.md> --cliente <slug> --tipo legenda --roteiro <roteiro.md>`.

## Descrição de YouTube
1. Texto puro, sem markdown (sem `**`, `#`, listas com traço).
2. Primeira linha responde a pergunta do vídeo (AEO). Depois: contexto, sinais de localização (bairro, cidade), CTA WhatsApp, site.
3. `py -3 scripts/bk.py revisar <descricao.txt> --cliente <slug> --tipo youtube`.

## Pauta mensal
1. Partir do escopo do cliente no Kanban (`perfil.md`: quantos vídeos, artes, posts de GMN, YouTube).
2. Uma linha por peça: data sugerida, canal, formato, tema, objetivo (atrair, educar, converter, prova), agente responsável.
3. Temas a partir de dúvidas reais do público e da oferta vigente. Para a marca do Jonas: postagem recomendada ter/qui 18h a 19h.
4. Pauta é proposta: Jonas aprova antes de produzir.

## Saída
`reports/<slug>/conteudo/AAAA-MM-DD_<legenda|youtube|pauta>-<tema>.md`, revisada pelo `revisor`.
