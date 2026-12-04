# Altiv Capital: identidade visual (v1, aprovada pelo Jonas em 02/12/2026)

> Status: v1, aprovada pelo Jonas no painel do Escritório em 02/12/2026. Padrão travado da Nami: só muda com ordem explícita do Jonas, registrada como nova versão no fim deste arquivo. Os itens de "Falta confirmar" continuam como dúvida aberta: na dúvida, a Nami pergunta antes de inventar.
> Origem (01/12/2026): leitura das artes e dos arquivos em `Desktop/ALTIV IMOB` (prévia da grade de feed de 30/11, stories de bom dia, artes G-numeradas, CSS e geradores) e do site em `Desktop/altiv-lp`; tokens também em `marca.md`. Imagens abertas: prévia dos stories de bom dia (semana 1), grade dos 9 posts de feed de 30/11 e a arte G03. As demais foram lidas pelo código e pelos nomes.

## 1. Cores (lidas do CSS, dos geradores e das artes)
| Uso | Cor |
|---|---|
| Azul-marinho profundo: fundos escuros, rodapé do post | `#030A1F` (navy-950) |
| Azul-marinho principal: painel de texto, botão no fundo claro | `#071845` (navy-800) |
| Azul do brilho do topo (só no hero e stories azuis) | `#0B2166` |
| Dourado de destaque: palavra-chave do título, traço, botão no fundo escuro | `#D6B06A` (gold-400) |
| Dourado sobre fundo claro (texto) | `#8C6A2B` (gold-700) |
| Fundo claro de leitura (papel) | `#F6F4EF`; apoio `#ECE7DC` |
| Texto sobre claro | `#0E1424` (ink); apoio `#5d6475` |
| Alerta e ok (uso interno, nas artes de anúncio) | `#FF6B6B` e `#3DDC97` |
| Gradiente do símbolo (logo) | `#CBAA64`, `#9E7B43`, `#7F5C2C` |
Linha: premium e consultiva, azul-marinho e dourado, alternando post escuro e post claro. Contraste mínimo AA.

Série social (G, S): fundo papel `#EFEBE3` (outros `#D9CFC0`, `#E9E9EB`, `#FAFAF8`), balão de conversa recebido branco e enviado verde `#DCF8C6` com fundo `#ECE5DD`, post-it `#FFE97A` com texto `#1d2a6b`. Imitam apps nativos (notas, post de texto, caixinha, calculadora, conversa, busca, POV).

## 2. Fontes
- Poppins (400, 500, 600, 700, 800): artes de marca, posts de feed, stories de bom dia, site. Título em 700, com espaçamento levemente negativo; algarismos tabulares em valores.
- Inter (400 a 800): artes de formato social (série G e S), imitando texto de app.
- Caveat (500, 700): só no post-it manuscrito.
- Arquivos das fontes: `Desktop/ALTIV IMOB/Meta Ads - Campanha nov-2026/assets/fonts/`.

## 3. Logo
- Pasta: `Desktop/ALTIV IMOB/Logo/Logotipo Altiv (1)/`: `PNG` (Horizontal, Horizontal Branca, Horizontal Preta, Vertical, Vertical Branca, Vertical Preta, Símbolo, Símbolo Branco, Símbolo Preto), `VETOR` (.ai, .cdr, .pdf) e `Id. Visual Altiv.pdf`.
- Versões no código das artes e do site: `assets/brand/logo-on-navy.svg` (fundo escuro), `logo-light.svg` (fundo claro) e `mark.svg` (símbolo), também em `Desktop/altiv-lp/public/brand/`. O SVG do site é contorno automático de imagem e o degradê dourado foi recriado: vetor original do designer não disponível (ver `marca.md`).
- Aparência: símbolo dourado de prédio (letra A) e palavra "ALTIV" com "Capital Imobiliário" pequeno. Nas artes de feed de 30/11, vai num selo escuro arredondado no canto superior esquerdo; nos stories de bom dia, centralizado no topo.
- Não recriar, esticar ou recolorir fora das versões acima. Ainda não li o PDF de identidade visual (Id. Visual Altiv.pdf): regras de área de respiro e usos proibidos, a confirmar.

## 4. Artes de referência (já feitas)
- Feed de 30/11/2026, 9 posts 1080x1350: `Desktop/ALTIV IMOB/FEED/novos-30-11/posts/` (feed-01 a feed-09), prévias `previa-grade.jpg` e `previa-carrossel.jpg`, legendas em `legendas.md`, gerador `gerar.mjs`. Alternam painel azul e painel claro.
- Stories de bom dia (30/11/2026): `Desktop/ALTIV IMOB/Stories/BOM DIA ALTIV (30-11)/20-stories/` (2 semanas, segunda a sexta, versões azul e branco), mais `opcao-A-azul` e `opcao-B-claro` (6 dias, segunda a sábado), gerador `gerar-20.mjs`.
- Série G, social, 12 peças G01 a G12 (feed e stories): `Desktop/ALTIV IMOB/Meta Ads - Campanha nov-2026/export-social/` (post de texto, notas, conversa, calculadora, lista, busca). Legendas em `LEGENDAS.md`.
- Série S, 10 peças S01 a S10 (notas, post de texto, caixinha, calculadora, post-it, lista, conversa, busca, POV do Matheus, empresário): mesma pasta `export-social-artes/` e `export-social/stories/`.
- Anúncios: séries I (foto de imóvel), M (valores), T (só texto) e O (Andressa, reserva), em `Altiv_Instagram_Feed/`, `Altiv_MetaAds_v4/` e `v5/`; faixa dos vídeos em `export-videos/faixa_*.png`.
- Mais antigas, a confirmar se ainda valem: `ALTIV IMOB/Artes/Setembro`, `FEED/postados`, `FEED/altiv arte 1 e 2 setembro`, `MODELO CAPA.png` (2 e 3).
- Imagens do Perfil do Google: `Desktop/altiv-lp/docs/posts-perfil-imagens/` (e `gmn/`).
- Banco de fotos: 20 fotos de imóvel e do escritório em `ALTIV IMOB/fotos` (HEIC); fotos de Matheus e Andressa em `altiv-lp/src/assets/team`; fotos de imóveis sem pessoas de Unsplash (licença comercial livre).

## 5. Estrutura de layout (feed 1080x1350 e stories 1080x1920)
Post de marca (feed de 30/11), de cima para baixo:
1. Foto de imóvel real ocupando cerca de 40 a 50% do topo, com selo do logo escuro à esquerda e pílula escura "Crédito com garantia de imóvel" (ícone de casa em traço fino) à direita.
2. Painel de texto arredondado no topo (azul-marinho ou papel) subindo sobre a foto.
3. Marcador pequeno em dourado com traço ("Sem vender o imóvel", "Dívidas caras"), título em Poppins 700 com uma ou duas palavras em dourado e o ponto final dourado, e texto de apoio de uma a duas frases.
4. Rodapé: site e frase legal ("Assessoria e consultoria em crédito. Sujeito à análise de crédito.") à esquerda e botão arredondado com o WhatsApp (62) 9 9118-2655 à direita: dourado no painel escuro, azul-marinho no painel claro.
Stories de bom dia: fundo azul em degradê ou papel; faixa do site no topo; logo; "Bom dia," em branco e o dia da semana em dourado; pergunta curta e uma frase de apoio; traço dourado; foto de imóvel esmaecida na base; pílula "Crédito com garantia de imóvel"; botão do WhatsApp; endereço (Av. T-8 com R. T-27, Setor Bueno) e "Sujeito à análise de crédito".
Stories e Reels: o que importa fica entre 250 e 1.250 px de altura (regra do plano v4; a interface do Instagram cobre o resto).
Série G e S: um bloco único de formato nativo no centro, fundo liso, assinatura pequena no rodapé "@altivcapitalgo · crédito com garantia de imóvel · sujeito à análise de crédito". Sem logo grande, sem cara de anúncio.
Obrigatório em toda arte: "sujeito à análise de crédito" legível. Números em peças: "500 mil" com espaço.

## 6. O que evitar
- Cara de IA (reprovado pelo Jonas em geral): brilho de fundo, pilha de cartões, ícones de enfeite, banco de imagem de mansão, casal sorrindo, dinheiro voando. Ícone de casa em traço fino é aceitável.
- Um título só por arte e um bloco liso de cor.
- Título de curiosidade com faixa de requisitos colada em cima (séries R1 a R6): não funciona.
- Valor solto que pareça valor de empréstimo (ex.: "R$ 1.500", série N).
- Tema "nome sujo" como gancho de anúncio sem validação.
- Logo ou nome de banco, taxa, parcela, emoji, ponto de exclamação, travessão.
- Foto do Matheus com os logos de instituições da parede visíveis.
- Cor do dourado sair laranja: vídeos de iPhone em HDR (HLG) precisam ser convertidos para BT.709 (ocorrido em VN1F, VN2F, VN4F, VN5F, a corrigir).

## 7. Falta confirmar
- O Jonas aprova estas cores, fontes e estrutura como v1?
- Qual conjunto é o padrão do orgânico: o feed de marca de 30/11 (foto e painel) ou a série social G e S?
- Regras do PDF "Id. Visual Altiv.pdf" (respiro, usos proibidos, cores oficiais do manual), que não li.
- Vetor original do logo (o SVG do site é aproximado).
- Valores exatos de tamanhos de fonte, margens e raios por peça (só lidos de forma visual aqui).
- Padrão para Reels (capa, legenda, faixa de requisitos) e para carrossel.
- Pasta `Stories/Nov - Dez` está vazia; o que seria?

## Versões
- v1 (02/12/2026): aprovada pelo Jonas no painel, sem correções.
