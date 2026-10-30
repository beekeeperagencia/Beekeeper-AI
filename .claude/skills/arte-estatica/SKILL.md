---
name: arte-estatica
description: Criação de arte estática (post de feed, anúncio horizontal, stories) para um cliente da Beekeeper ou para a marca própria, em HTML renderizado em PNG no tamanho exato dos formatos Meta, com cores e fontes do cadastro de marca. Use quando pedirem arte, criativo estático, card, post com texto, peça para anúncio ou a série Favo de Ideias.
---

# Arte estática

## Entradas
- Cliente (slug) e formato(s): `feed` 1080×1350, `horizontal` 1080×566, `stories` 1080×1920.
- Texto aprovado (título curto, apoio, rodapé/CTA), vindo do roteiro ou do pedido.
- Marca: `knowledge/clients/<slug>/marca.md` (cores hex, fontes, logo). Marca própria: `knowledge/agency/identidade.md`.

## Procedimento
1. Ler `marca.md` e a seção do cliente na compliance-matrix. Sem cores no cadastro: parar e pedir ao Jonas (ou usar `get_brand` do Abency como evidência e registrar a fonte).
2. Revisar o texto antes da arte: salvar em arquivo e rodar `py -3 scripts/bk.py revisar <texto.md> --cliente <slug> --tipo anuncio`.
3. Montar os dados em JSON (campos do modelo `templates/arte/post-texto.html`): `cor_fundo`, `cor_texto`, `cor_destaque`, `fonte_titulo`, `fonte_texto`, `tamanho_titulo` (72 a 110 conforme o tamanho do título), `selo`, `titulo`, `apoio`, `rodape`.
4. Nome do arquivo: `py -3 scripts/bk.py nome-arquivo "<tema>" --cidade "<Cidade>" --ext png`.
5. `py -3 scripts/bk.py arte-montar dados.json --formato feed --saida <pasta>/<nome>.html`
6. `py -3 scripts/bk.py arte-render <pasta>/<nome>.html --formato feed --saida <pasta>/<nome>.png --cidade "<Cidade>"`
7. **Olhar a imagem** (ferramenta Read no PNG): texto cortado, fonte trocada, contraste, área segura dos stories (deixar livre ~250 px no topo e na base para a interface do Instagram). Ajustar `tamanho_titulo` ou o texto e renderizar de novo.
8. Repetir para os outros formatos. Cada formato tem seu próprio layout; não esticar.
9. Entregar ao `revisor` com a nota: formato, cores e fonte usadas, fonte das imagens.

## Modelos
- `post-texto`: título dominante, apoio e rodapé. Serve para Favo de Ideias (fundo preto, gancho branco, selo amarelo) e anúncio de texto.
- Novo modelo (com foto, logo, estilo tweet): criar em `templates/arte/<nome>.html` com campos entre chaves duplas e testar o render nos 3 formatos.

## Erros comuns
- Cor "parecida" em vez do hex do cadastro.
- Texto demais: arte não é legenda.
- Foto real do cliente versionada no Git (fica no `inbox/` ou em pasta não versionada).
