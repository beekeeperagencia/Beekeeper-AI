# Histórico das conversas: Aprova Brasil

Origem: conversas do Claude Code do Jonas, de 16/11/2026 a 02/12/2026. Status padrão: histórico (nada aqui vira confirmado sem o Jonas). Gerado em 03/12/2026.

Observação: a conversa rodou numa pasta temporária do app. Os arquivos de trabalho foram salvos em `C:\Users\Jonas\Desktop\Aprova Brasil\` (conferido em 03/12: a pasta existe, com Apresentacoes, Atendimento, Conteudo, Edicao, Fotos, Google Perfil, LP, Meta Ads, Planejamento, Roteiros, Vídeos). Arquivos feitos só na pasta temporária (scripts de captura, rascunhos de API) não existem mais. Fatos de cadastro, oferta e decisões já estão em `perfil.md`, `oferta.md`, `decisoes.md`, `fontes.md` e `guia-interno-2026-11.md`; aqui fica só o que aconteceu e o que falta.

## Em uma frase
Em 17 dias a Aprova Brasil virou cliente, ganhou LP nova (em prévia), Google Perfil refeito, 6 vídeos editados, atendimento na Umbler e, na noite de 02/12, uma campanha de Meta Ads para WhatsApp publicada e em análise, com início previsto para 03/12 às 08h.

## Linha do tempo
- 16/11: Jonas manda as 5 propostas em PDF, site e Instagram e pede o estudo do cliente. Primeiro passo definido por ele: LP institucional. Cadastro criado, OQ-51 (isolamento entre concorrentes) aplicado. Saem auditoria do site, plano de 90 dias, estrutura de Meta Ads, 3 roteiros, 1 carrossel e 4 posts de GMN (todos rascunho, em `reports/aprova-brasil/`).
- 17/11: Jonas pede 6 roteiros para gravar na quarta (19/11). Pede o mesmo gancho de "prova real de prejuízo" que funciona no segmento, com o que vende: colisão, incêndio, assistência 24h e terceiros. Sai a v2 dos roteiros (AB-003).
- 18/11: roteiros salvos em `Desktop\Aprova Brasil`, que passa a ser a pasta oficial de tudo. Apresentação do site (PDF/PNG), exportação mobile refeita, HTML de arquivo único. Jonas pede roteiro para motorista de aplicativo e táxi ("sem taxa adicional").
- 19/11: primeira edição de vídeo (Remotion + ffmpeg) com os 4 arquivos da pasta; vídeo 1 entregue, 1080x1920, sem trilha.
- 22/11: Jonas manda anotações manuscritas de mudanças na LP; aplicadas. LP publicada em prévia no Cloudflare Pages (conta da Beekeeper, não a da Altiv), com noindex: `aprova-brasil-dns.pages.dev`. Jonas pergunta qual sistema de WhatsApp usar (1 número, 2 atendentes).
- 23/11: Claude recomenda Umbler Talk; Jonas confere preços no navegador (teste grátis de 7 dias). Auditoria do GMN somente leitura (`reports/aprova-brasil/2026-11-23_auditoria-gmn.md`). Jonas aprova o plano de corrigir o GMN: 16 produtos, descrição, 20 posts até 29/01/2027, com artes. Sai PDF de apresentação para o cliente. Jonas manda o feedback do cliente sobre o site (3 vídeos transcritos, paleta e `site mobile referencia`); a LP é refeita (v3).
- 24/11: Aprova entrega o guia interno; Jonas manda "se alimente disso, TUDO" (AB-004). Base, LP, pacote do GMN e vídeo corrigidos. Jonas aponta site pesado; otimização de imagens e deploy. GMN publicado e programado no Chrome do Jonas. Vídeo 1 refeito sem efeito e sem filtro. Vídeo 4 (motorista de aplicativo) com várias rodadas de legenda.
- 25/11: vídeos 4, 3, 2 e 5 editados. Claude responde as 20 avaliações pendentes do GMN (Jonas aprova antes de publicar: 125 de 125 respondidas). Fotos reais da equipe sobem na LP ("lado humano"). Umbler Essencial aprovado pelo cliente via Jonas (AB-005).
- 26/11: Umbler configurado (bot só de saudação, sem botões, 2 atendentes, quem puxa primeiro leva, etiquetas, funil). GMN: produto bloqueado republicado sem a palavra "carro", logo e 1 foto subidos. Na LP entram robots.txt, sitemap, favicon, ads.txt, security.txt, llms.txt, Política de Privacidade e Termo LGPD. Jonas encerra o dia.
- 27/11: Jonas pede conferência de itens no site; sem registro de pendência.
- 30/11: Jonas define um número de WhatsApp só para campanha de Meta Ads (final 1084), conectado na Umbler por QR code e ligado à página do Facebook pelo Jonas (CNPJ e verificação feitos por ele). Jonas manda não mexer em Google, Instagram nem site por causa desse número. Claude fez 5 artes estáticas e Jonas autorizou, só nesta vez, usar padrões de criativo de outro cliente do segmento (exceção D-024, só formato e gancho; nada de arte, texto ou número de outro cliente aparece). Vídeo 6 editado.
- 02/12: manhã: apresentação de 17 slides para a TV da reunião; conferência de CAPI e pixel; Umbler passa a 3 usuários (plano acima do Essencial). Tarde: ajuste de privacidade na Umbler (cada atendente vê só as próprias conversas). Noite: Pix de R$ 1.500 pago, Claude monta o rascunho da campanha, Jonas ajusta idade para 21 a 64 e manda publicar às 23:34. Campanha ativa e em análise do Meta.
- 03/12: início previsto da veiculação, 08h (a confirmar: não há registro de aprovação do Meta).

## Decisões e preferências do Jonas
- Tudo da Aprova fica em `C:\Users\Jonas\Desktop\Aprova Brasil`. Usar sempre essa pasta (18/11).
- Gancho dos roteiros: prova real de prejuízo, mesmo estilo do segmento, com pouca mudança (AB-003).
- Vídeos: cor crua, original, sem filtro, sem trilha, só legenda animada com etiquetas nas palavras-chave, frase por linha, legenda nunca sobre o rosto, áudio tratado sem ruído, cortes precisos (24 a 30/11).
- Vídeos da campanha sobem exatamente como estão, sem cortes, mesmo com frases sem confirmação do guia (AB-006, 02/12). Vídeo antigo do pátio não usar ("colaboradora antiga"; só material nosso).
- Umbler: bot só com saudação, sem botão nem menu, quem puxar primeiro leva o lead. Cada atendente vê só as conversas dele; histórico antigo escondido (02/12).
- O número final 1084 é só para campanha de Meta Ads. Não mudar Google, Instagram nem site por causa dele (30/11 e 02/12).
- Campanha: rodar de segunda a sábado, das 8h às 21h, de 03/12 a 31/12, com R$ 1.500 no total, dividido 60/40 entre vídeos (conjunto A) e artes (B). Objetivo Cadastros (Leads) com otimização por conversas, porque o Jonas pediu Leads e o Claude concordou depois de confrontar.
- Público travado em 21 a 64 anos, Advantage+ de público desligado: o Jonas argumentou que 65+ conversa e quase não fecha (02/12).
- Jonas quer ser contrariado quando estiver errado: "não concorde comigo se eu estiver errado".
- Só um Chrome em uso (o "BEEKEEPER MAIN"); a extensão precisa ser reselecionada a cada uso.
- Publicar, responder avaliação ou mexer em conta externa só com o ok dele no chat (ele deu: "sim, pode publicar" em 25/11 e 02/12).

## O que o Jonas reprovou
- Efeito ou filtro no vídeo, cor alterada (24/11, repetido 25/11 e 02/12).
- Legenda escura ou em azul-marinho; depois também a versão em azul #1f3fff sem animação. Pediu legenda animada com etiquetas.
- Cortes imperfeitos no vídeo 4 e frase cortada ("em todo o território nacional" voltou, 24/11).
- Exportação mobile da apresentação do site quebrada (18/11).
- Cortar qualquer trecho dos vídeos da campanha (02/12).
- Orçamento de teste de R$ 9 por dia: "vai demorar demais" (02/12).
- Fechar a aba do navegador sem aviso na Umbler (23/11).
- Atendente vendo conversa de outro atendente na Umbler (02/12).
- Mandar o QR code por foto: não funciona; ele precisou escanear com o celular em mãos (30/11).
- Deixar a caixa "incluir idade desconhecida no WhatsApp" marcada (02/12).

## Entregas e onde estão os arquivos
Pasta base: `C:\Users\Jonas\Desktop\Aprova Brasil\` (existe em 03/12). Relatórios da base: `C:\Users\Jonas\Documents\Beekeeper-AI\reports\aprova-brasil\`.
- LP institucional: `LP\` (index.html, assets, README com as pendências, `publicar\` para deploy, `exportacao\` em HTML único, `_versoes\`). Prévia: `aprova-brasil-dns.pages.dev` (noindex, tirar a marca ao ir para o domínio oficial). Ainda não está no domínio da Aprova.
- Roteiros: `Roteiros\` (v2 prova de prejuízo, 5 curtos, aplicativo/táxi, reserva) e `reports/aprova-brasil/conteudo/2026-11-17_roteiros-gravacao-v2-prova-de-prejuizo.md`.
- Vídeos: `Vídeos\Vídeos editados\` (5 vídeos finais com cor finalizada usados na campanha), projetos de edição em `Vídeos\edicao-N\` e `Vídeos\edicao\projeto` (Remotion). Vídeo 1 antigo em `Vídeos\Editados`.
- Google Perfil: `Google Perfil\` (`_gerador\conteudo.py` é a fonte de todo o conteúdo; artes de 16 produtos e 20 posts; PDF de apresentação ao cliente; `2026-11-24_publicado-no-google.md`). Auditoria em `reports/aprova-brasil/2026-11-23_auditoria-gmn.md` e pacote em `reports/aprova-brasil/gmn/`.
- Atendimento: `Atendimento\2026-11-25_implantacao-umbler-talk.md` (guia da Umbler, atualizado em 02/12) e `Atendimento\umbler\` (gerador do bot).
- Meta Ads: `Meta Ads\2026-12-02_plano-campanha-whatsapp.md` (plano, seção 8 com os IDs e o que foi publicado), `Meta Ads\2026-12-02_biblioteca-de-anuncios-concorrentes.md`, `Meta Ads\Criativos\2026-11-30_estaticos\` (5 artes e `textos-dos-anuncios.md`), `Meta Ads\Criativos\2026-12-02_estrutura\` (imagens de estrutura e resumo da campanha).
- Apresentações: `Apresentacoes\` (apresentação de 17 slides de 02/12 e arquivos do site).
- Campanha publicada: `META_Leads-WhatsApp_Goiânia_Cotação_Dez26`, ID 120253163269210389, conta de anúncios 1279649720379979. Conjunto A (3 vídeos: carro dos sonhos, parcelas do carro próprio, motorista de aplicativo), R$ 790. Conjunto B (3 artes: conta do conserto, terceiros, moto), R$ 527. Goiânia + 40 km, 21 a 64 anos, WhatsApp final 1084, 03/12 a 31/12.
- Base: ver `guia-interno-2026-11.md`, `oferta.md`, `decisoes.md` (AB-001 a AB-006).

## Rotinas agendadas
- Nenhuma rotina automática foi criada na conversa.
- Compromisso assumido pelo Claude: ler a campanha em 7 dias (cerca de 09/12) e olhar custo por conversa e quanto vira cotação, sem mexer antes para não atrapalhar o aprendizado do Meta.
- Programação do Google Perfil: 19 posts agendados no próprio Google, às 9h, de 27/11 a 29/01/2027 (não é rotina do Claude; conferir o painel).

## Pendências em aberto
- (a partir de 02/12) Aprova desligar a resposta automática antiga do celular do número 1084; ela manda o lead para outro número. Prazo: antes das 08h de 03/12.
- (02/12) Horário de atendimento: o bot diz 8h às 18h de segunda a sexta, mas os anúncios rodam até 21h e aos sábados. Aprova confirmar quem atende, ou cortar a programação.
- (02/12) 25/12 e 31/12 estão na programação; decidir se ninguém atende nesses dias.
- (02/12) Confirmação escrita da Aprova sobre as 3 frases dos vídeos: "todo o território nacional", "a partir de R$ 2,90 por dia" e "mais de 6 mil associados e 5 mil veículos" (AB-006). Depende do Jonas pedir.
- (02/12) Jonas aprovar os textos dos 3 anúncios de vídeo, escritos pelo Claude.
- (02/12) Mensagem de motivação para o grupo comercial da Aprova: texto pronto, o Jonas envia (o Claude não manda WhatsApp). Revisar a frase "nem no fim do dia" conforme o horário real.
- (02/12) Confirmar se o Meta aprovou os 6 anúncios e se começaram a rodar em 03/12.
- (02/12) Atendentes na Umbler (Gustavo e Thacila) estavam como "Convidado"; precisam aceitar o convite com o mesmo e-mail (o convite vence em 5 dias).
- (02/12) Umbler e CAPI: a Aprova está num plano com API e webhooks, mas sem CAPI do Meta pronto, e o canal é Starter (QR). Sem o clique do anúncio, a atribuição de venda é fraca. Pedir por escrito à Umbler o que foi vendido como "CAPI".
- (02/12) Pixel: o site atual não registra clique no WhatsApp; a LP nova não tem pixel nem esse evento (precisa antes de ir ao domínio). Um site de terceiros (grupo-aprova-brasil.vercel.app) usou o pixel em novembro: perguntar à Aprova de quem é.
- (26/11) Endereço divergente: Facebook com nº 212 e um cadastro de CNPJ com Lote 05 (OQ-60, OQ-62). Quem corrige é a Aprova.
- (26/11) LP ainda na prévia; publicar no domínio oficial depende da Aprova e das 10 pendências do README.
- (24/11) Respostas da Aprova às perguntas do guia: Master com R$ 500 mil de terceiros (OQ-61), fim de ano, rastreador de moto, ClubGas, Susep (OQ-53), números de associados (OQ-55). Das 22 perguntas do pacote de GMN, parte segue sem resposta.
- (26/11) Avaliações novas no Google toda semana e resposta em até 48 horas; Claude se ofereceu para montar a mensagem de pedido de avaliação e pôr no fluxo da Umbler. Jonas não respondeu.
- (26/11) Um produto do GMN (aplicativo) estava em revisão do Google; conferir se ficou no ar.
- (02/12) Contrato e escopo da Beekeeper com a Aprova continuam "não disponível" no cadastro.

## Para começar uma conversa nova
- Leia `decisoes.md` e `oferta.md`; o guia interno da Aprova vale mais que site, propostas e Instagram. Não prometer "todo o Brasil", "km ilimitado" nem preço fixo.
- Não abra pasta de outro cliente de proteção veicular: a Aprova é concorrente direta deles.
- Antes de mexer na campanha, confira o estado real no Gerenciador (publicada em 02/12, aguardando análise). Nunca edite essa campanha pela tela do Gerenciador: ele troca o rascunho por valores padrão. Mudanças só pela API e com ok do Jonas.
- Vídeo da Aprova: cor original, sem filtro, sem trilha, só legenda animada. Respostas e arquivos vão em `Desktop\Aprova Brasil`.
- Primeiro assunto provável: ler os números da primeira semana (cerca de 09/12) e fechar as pendências de atendimento.
