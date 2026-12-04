# Histórico das conversas: Vanessa Machado
Origem: conversas do Claude Code do Jonas, de 28/11/2026 a 01/12/2026. Status padrão: histórico (nada aqui vira confirmado sem o Jonas). Gerado em 03/12/2026.

## Em uma frase
Nova cliente (corretora da AEVO) entrou em 28/11: o site de alto padrão foi feito e publicado no mesmo dia, e o Perfil no Google (GMN) ficou parado esperando a extensão do Chrome e a conta Google dela.

## Linha do tempo
- 28/11: Jonas pede estudo completo da Vanessa e da AEVO, para fazer o GMN e o site. Foi levantado o estoque público da AEVO, o Instagram dela e o Google. Cadastro criado (ver `perfil.md`, `oferta.md`, `marca.md`, `fontes.md`) e plano do GMN em `reports/vanessa-machado/2026-11-28_plano-gmn.md`.
- 28/11: Jonas passa o WhatsApp e manda usar o endereço da AEVO Jardim Goiás, depois confirma "12º andar". Ambos já estão no `perfil.md`.
- 28/11: Jonas libera tudo ("taca o pau"), pede luxo e manda o logo. O site foi refeito com base na Bossa Nova Sotheby's: uma página por imóvel, galeria, coleções por estilo de vida, 7 páginas de região.
- 28/11: Jonas pede para subir no Cloudflare. Publicado como Worker `vanessa-machado-imoveis`; corrigido um erro de largura no celular (barra de busca empurrava menu e WhatsApp).
- 28/11: Jonas pede trocar o bloco "Patrimônio se constrói com estratégia" por uma seção "Quem é a Vanessa", com cartão estilo Instagram e os 6 reels mais recentes. Feito e publicado.
- 28/11: Jonas decide que o GMN fica na conta Google da Vanessa, com a Beekeeper como administradora. A extensão do Chrome seguia desconectada, então o GMN não começou.
- 01/12: só um aviso de tarefa em segundo plano interrompida (nada de trabalho novo).

## Decisões e preferências do Jonas
- Foco no site e visual de alto padrão, luxo, usando a paleta verde dela.
- "Tudo que está na AEVO ela pode vender": o site mostra todo o estoque, com página própria, sem mandar o cliente para o site da AEVO.
- Endereço do GMN é o da AEVO Jardim Goiás, 12º andar. O Perfil fica na conta da própria Vanessa, com a Beekeeper como administradora.
- Regras de anúncio de imóveis propostas (CRECI em toda peça, sem rentabilidade garantida, preço sempre com data) foram tratadas como aprovadas ("tudo liberado"). Ver `perfil.md` e a compliance-matrix.
- Antes de aceitar termos ou confirmar a criação do Perfil, mostrar tudo ao Jonas. Senha e código de verificação ficam com a Vanessa ou o Jonas.

## Entregas e onde estão os arquivos
- Site no ar (Cloudflare): endereço em `perfil.md`. Atualização dos imóveis: `node atualizar.mjs` na pasta `site`, depois `npx wrangler deploy`.
- Plano do GMN (nome, categorias, descrição, 7 serviços, 8 produtos, 3 posts, avaliações, verificação): `reports/vanessa-machado/2026-11-28_plano-gmn.md`.
- Pasta de trabalho do site, base de imóveis, logo e LEIA-ME: `C:\Users\Jonas\Desktop\Vanessa Machado Imoveis` (fica só no notebook do Jonas, a Letícia não tem acesso pelo iPad).
- Regras de anúncio de imóveis: compliance-matrix, seção `vanessa-machado`.

## Pendências em aberto
- Foto profissional da Vanessa (hoje o site mostra o monograma "VM"). Salvar em `site/assets/vanessa.jpg` e publicar de novo.
- Domínio próprio, a registrar; depois ligar no Cloudflare e trocar o endereço do site.
- OK formal da AEVO para usar o estoque e as fotos dos anúncios (foi dito que "tudo liberado", mas sem confirmação da AEVO registrada).
- GMN: conectar a extensão do Chrome, entrar na conta Google da Vanessa, preencher pelo plano, mostrar ao Jonas antes de confirmar e fazer a verificação (provavelmente vídeo, com a Vanessa na unidade).
- Divergência de 20 x 30 anos de trajetória (OQ-69) e etapas do serviço a confirmar com ela (OQ-70).
- Imóveis são cópia de 28/11: precisam de atualização periódica, e o feed tem preços errados (ver `oferta.md`).

## Para começar uma conversa nova
Leia `perfil.md` e o plano do GMN. O site já está publicado; o próximo passo é o GMN, que depende do Chrome conectado e da conta da Vanessa. Nunca cite "anos de experiência no mercado imobiliário" (credenciada desde 08/2026) nem preço de imóvel sem data. Confirme com o Jonas antes de qualquer ação externa.
