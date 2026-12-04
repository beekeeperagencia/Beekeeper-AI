# Pendências e conflitos

> Aguardam validação do Jonas. Ao resolver: mover para "Resolvidas" com data e decisão (e registrar em DECISIONS se for decisão).

## Abertas

### Do SEED
- **OQ-01 · altiv-capital:** limite de saldo devedor (R$ 100 mil apareceu em roteiros).
- **OQ-02 · 9eixos-brasil:** cadastros antigos "Eixos Brasil" e "9Eixos Brasil" fora deste workspace (Kanban, Claude.ai) ainda precisam ser unificados. Aqui já está unificado.
- **OQ-03 · alma-clinic:** quem atende o WhatsApp; responsáveis técnicos atuais por procedimento; carta de serviços vigente.
- **OQ-04 · dr-sergio-almeida:** registrar formalmente com o cliente o risco CFM da seção "Áreas de Cuidado" no site.
- **OQ-05 · marrom-motors:** quais serviços são terceirizados.
  - 02/11/2026: ficou mais urgente. O anúncio "Serviços" diz "Reparo de Câmbio Automático e Manual... Fale com Especialistas" e "Reparos de Motor", e retífica leva 15% da verba. Perguntar junto: a oficina atende diesel (há palavra-chave ativa "mecânica diesel Goiânia") e a domicílio? Ver `reports/marrom-motors/2026-11-02_auditoria-google.md`, seção 8.
- **OQ-06 · faktor:** Kaique Silva da Faktor e da Gestplan é a mesma pessoa?
- **OQ-07 · faktor:** GMN de Brasília publicado?
- **OQ-08 · agsmb:** resultados de setembro e outubro e status da campanha do novo consultor. **Prazo: 15/11/2026** (D-008).
- **OQ-09 · archive:** projetos fora do Kanban (reboques, Andressa, Meu Imóvel): manter cadastro ou arquivar? Hoje em `knowledge/archive/projetos-pontuais.md`.

### Novas (Sessão 2)
- **OQ-14 · dr-gabriel-borges:** regras de publicidade da advocacia (Código de Ética da OAB) aplicáveis aos vídeos. Incluir na compliance-matrix?
- **OQ-15 · AGSMB, marco regulatório:** confirmar vigência de LC 213/2025 e Resolução CNSP 491/2026 com fonte oficial antes de citar em peça.

- **OQ-18 · 9eixos-brasil, migração de BM:** executar o plano de `knowledge/clients/9eixos-brasil/decisoes.md` (validar regras atuais da Meta, combinar com o cliente, definir data).

### Novas (Sessão 3, construção dos agentes)
- **OQ-19 · pontos de corte e listas propostos pelo Claude:** validar ou ajustar. Todos estão em `scripts/mapeamentos/` e são editáveis:
  - `limiares.json`: confiança baixa abaixo de n = 30 e média abaixo de 100; CTR 0% conta como rejeição a partir de 1.000 impressões; fadiga só com frequência ≥ 2,0 e piora ≥ 30% no custo por resultado; suspeita de atendimento a partir de 30 conversas sem venda; candidato a negativa no Google com R$ 30 ou 10 cliques sem conversão.
  - `revisao.json`: frases com "cara de IA" e palavras de promessa que geram alerta.
  - `google_ads.json`: termos de intenção errada (curso, emprego, grátis...).
  - `motivos_perda.json`: palavras que classificam perda em mídia, oferta, atendimento, lead que sumiu e CRM.
- **OQ-20 · transcrição local (ex.: Whisper)?** O ffmpeg foi instalado em 12/11/2026 (ver Resolvidas). Falta a transcrição: sem ela, a legenda fica com tempo estimado pelo roteiro. Alternativa sem instalar nada: transcrição pelo conector da ElevenLabs. Instalar exige aprovação (CLAUDE.md).
  - 12/11/2026: o aviso "ffmpeg não instalado" que o `bk.py ffmpeg-plano` imprime ficou desatualizado. Não foi corrigido porque o `scripts/bk.py` tem mudanças de outra sessão ainda sem commit.
- **OQ-21 · limites de plataforma marcados "a validar":** post de GMN 1.500 caracteres, descrição de produto 1.000, resposta a avaliação 4.096, imagem no Meta até 30 MB, legenda de vídeo com 2 linhas de 42 caracteres e até 17 caracteres/s, áudio em -14 LUFS. Conferir na interface vigente e com o Breno (padrão de legenda e áudio).
- **OQ-22 · exports reais:** um CSV real do Meta e um do Google Ads (qualquer cliente, só para conferir os cabeçalhos) validam os mapeamentos. Hoje os parsers só foram testados com dados sintéticos.
  - 31/10/2026: **Meta validado** com o export da AGSMB (gasto, data final, veiculação e detalhamento por idade ajustados, ver CHANGELOG). **Google pendente:** fica para a sessão da Marrom Motors (isolamento, decisão do Jonas em 31/10/2026).
  - 02/11/2026: **Google validado** para os relatórios de termos de pesquisa, campanha e grupo de anúncios (export da Marrom). O que foi corrigido está no CHANGELOG. Continuam fora do parser: o relatório de anúncios (sem identificador de anúncio, gera conflito falso) e os cartões da "Visão geral" (período só no nome do arquivo; o de palavras-chave não tem grupo nem conversões). Ver OQ-35.
- **OQ-23 · agentes do plano que não foram construídos:** o Estrategista de Tráfego (planejamento de campanha por arquivo de importação) e o Analista de CRM (Kommo) ficaram de fora da lista desta sessão. Rastreamento entrou no Gestor de Tráfego e qualidade de leads no Analista. Construir os dois depois ou manter fora?

### Novas (Sessão 4, piloto AGSMB, 31/10/2026)
- **OQ-31 · agsmb, export "com 7 anúncios":** o arquivo `agsmb_export-meta_2026-10-completo.csv` (F-005) chegou com o mesmo conteúdo do F-004: 3 anúncios, só o VENDAS. Os exports conhecidos têm 6 combinações (3 vídeos × 2 conjuntos). Qual é o 7º anúncio? O export completo foi salvo com outro nome?
- **OQ-28 · padrão de nome do inbox:** `<slug>_<tipo>_<AAAA-MM-DD>` não comporta um export em vários arquivos (14 do mesmo cliente, tipo e data). Proposta: aceitar sufixo opcional `<slug>_<tipo>_<AAAA-MM-DD>_<parte>.<ext>` (ex.: `_campanhas`, `_termos`). Aprovar antes de mudar o `triagem`.
  - 02/11/2026: agora são 18 arquivos da Marrom (14 cartões + 4 relatórios). Os 4 relatórios chegaram às 09h13 de 31/10, depois da conta dos 14, e foram atribuídos à Marrom pelo nome da campanha no conteúdo. Nada foi renomeado; a triagem foi feita com os nomes originais do Google.
- **OQ-29 · ferramenta, divergências do piloto:** no rascunho do `auditar-meta`, (a) o total de resultados fica "não disponível" quando algum anúncio não tem resultado, mesmo com soma possível; (b) a CTR de link informada pela plataforma não aparece quando falta "Cliques no link"; (c) a janela de atribuição é fixa como "não disponível" mesmo com a coluna no export. O relatório final foi completado à mão. Corrigir no código?
- **OQ-30 · agsmb, vigência de preço:** o Vídeo 1 se chama "A partir de 2,00". Se o criativo anuncia valor, confirmar a vigência com o cliente (compliance-matrix). O criativo não foi visto.
- **OQ-30 (resolvida em parte em 30/11/2026):** o Jonas definiu usar "a partir de R$ 79,90". Falta decidir se o Vídeo 1 (R$ 2,00 por dia) continua no ar. Histórico: os Reels da própria AGSMB no Instagram (@associacaogoiana, 06/11 e 27/11/2026) dizem "planos a partir de R$ 79,90", "sem adesão" e "#PagueEm2027", por tempo limitado. Isso conflita com o "a partir de R$ 2,00 por dia" do Vídeo 1, que segue no ar na LEADS. Os orçamentos reais de novembro ficaram entre R$ 115 e R$ 321. Confirmar com a AGSMB qual preço pode ir para anúncio.

### Novas (Sessão 5, Marrom Motors, 02/11/2026)
- **OQ-32 · marrom-motors, o que é "conversão":** a conta registrou 67 conversões em 238 cliques (28%) em outubro, com valor igual à contagem e conversão fracionada em alguns dias. Quais ações de conversão existem, quais são primárias, qual é a contagem (uma ou todas), a janela e o modelo de atribuição? Quantos contatos do Google a oficina recebeu em outubro?
- **OQ-33 · marrom-motors, programação:** o cadastro diz 6h–13h de segunda a sexta e 6h–12h no sábado. Em outubro, 42,5% das impressões caíram fora dessa faixa, inclusive aos domingos. A programação foi tirada na migração de conta ou mudou de propósito? Qual faixa a oficina atende no WhatsApp?
- **OQ-34 · marrom-motors, avaliações:** o anúncio diz "+80 avaliações 5 estrelas no Google" e o cadastro diz 70+ (29/10/2026). Qual é o número atual, e a frase está literalmente correta?
- **OQ-35 · ferramenta, Google além de termos:** suportar o relatório de anúncios (chave por URL/títulos) e os cartões da "Visão geral" (período tirado do nome do arquivo)? Hoje a auditoria usa esses arquivos à mão.
- **OQ-36 · marrom-motors, busca pelo nome de outra empresa:** 42% do gasto visível em termos foi para quem buscava outra oficina ou retífica pelo nome. Anunciar para essas buscas (é permitido) ou negativar? A decisão muda o grupo 3 de negativas do relatório.

### Novas (12/11/2026, cérebro dos clientes)
> Levantadas ao completar os cadastros com os arquivos de trabalho do Desktop e as sessões de cada cliente. Cada uma foi lida só na pasta do próprio cliente.

- **OQ-37 · compliance-matrix, propostas de inclusão (exige aprovação do Jonas):** os projetos já aplicam regras que a matriz não tem. Incluir?
  - `altiv-capital`: lista completa de pode / não pode / obrigatório (hoje em `knowledge/clients/altiv-capital/oferta.md`), inclusive não se dizer correspondente bancário, sem honorários, sem parcelas, "garantir" proibido nos anúncios, "sujeito à análise de crédito" obrigatório.
  - `dr-sergio-almeida`: "laudo", "atestado", "perícia", "aposentadoria", "afastamento" proibidos; nenhum nome de condição em URL, evento, UTM ou código de origem; sem remarketing nem lista de clientes; e registrar as exceções que o cliente assumiu (texto "Quem é", "especializado" no Perfil do Google, blog com tema no título).
  - `marrom-motors`: sem "resolva hoje"; retífica e câmbio automático sempre "com parceiro"; número de avaliações só o atual.
  - `9eixos-brasil`: rodapé com rastreador obrigatório e assistência de 1 atendimento a cada 45 dias; nunca prometer pagamento de parcelas, quitação de financiamento ou lucro cessante.
  - `maxcar`: preço só com a data da cotação; nunca "a partir de" abaixo do cotado.
  - `confidence-imports` (seção nova): nada de nota fiscal, garantia, parcelamento, prazo ou menor preço sem confirmação escrita.
- **OQ-38 · marrom-motors, ar-condicionado e diesel:** elétrica resolvida em 12/11/2026 (faz). Continua aberto: a oficina faz ar-condicionado (o cadastro de 29/10 diz que não)? Atende diesel (há buscas "mecânica diesel goiânia")?
- **OQ-41 · altiv-capital, outros serviços:** fatos da oferta e horários resolvidos em 12/11/2026 (ver Resolvidas). Continua aberto: a Altiv faz financiamento para compra de imóvel, Pronampe ou crédito com garantia de veículo (aparecem em avaliações do Google e no site antigo)?
- **OQ-42 · alpha-solucoes, parceiro:** as tabelas da pasta são "Investcar" (04/09/2026) e o SEED fala em "Belcar". Mesmo parceiro, produto do parceiro ou troca?
- **OQ-43 · agsmb, novo consultor e valores dos roteiros:** o Paulo é o consultor que recebe os leads? Confirmar antes de gravar: terceiros de R$ 100 mil a R$ 500 mil, guincho 1.000 km, sem SPC/Serasa, mensalidade "a partir de" (R$ 108? R$ 57,40? R$ 2/dia?) e como funciona a participação. Liga com a OQ-30.
- **OQ-44 · arquivos em pastas temporárias:** o código da LP da Faktor (reforma tributária) e o trabalho das sessões BEEKEEPER 2 - TRÁFEGO e CONFIDENCE IMPORTS estão em pastas temporárias do app, apagadas junto com a sessão. Mover cada uma para uma pasta própria?
- **OQ-45 · center-pet-feliz, estado atual:** a única fonte nova é a pauta da reunião de 07/04/2026. O site saiu? WhatsApp Business configurado? Quantas avaliações no Google hoje? Quais 3 rações impulsionar? Qual o papel do Ricardo?
- **OQ-46 · alma-clinic, pasta de trabalho:** nenhuma pasta da Alma foi encontrada no Desktop em 12/11/2026 (sessões antigas citavam "Alma Clinic", "botox" e "despigmentação"). Onde estão os arquivos? A Alma continua ativa?

### aprova-brasil (16/11/2026)
- **OQ-52 · aprova-brasil, razão social:** o título do site diz "Associação de Pecúlio e Socorro Mútuo aos Proprietários de Veículos Automotores"; o rodapé diz "Associação de Proteção Patrimonial aos Proprietários de Veículos Automotores". Qual é a atual no CNPJ 14.146.449/0001-77?
- **OQ-53 · aprova-brasil, Susep:** o blog afirma que a associação é cadastrada na Susep. A LP repete isso na seção Legalidade e no FAQ. Pedir número ou comprovante antes de publicar.
- **OQ-54 · aprova-brasil, "pioneira" x "segunda do estado":** o PDF diz "A pioneira do Estado de Goiás"; no SEED a empresa foi apresentada como "a segunda do estado". A LP usa o slogan do cliente no título de "Quem somos". Manter?
- **OQ-55 · aprova-brasil, números:** o site traz 3.112 e 4.300 associados, 2.712 e 4.000 veículos reparados, 175 indenizados e 717 trocas de periféricos. Quais valem? A LP não usa nenhum até confirmar.
- **OQ-57 · aprova-brasil, área de atendimento:** quais cidades entram na segmentação do Meta Ads (Goiânia e quais da região metropolitana)? O tráfego anterior trouxe lead de fora da região (SEED). Também falta verba e data de início (plano estratégico de 16/11/2026).
- **OQ-58 · playbook de roteiro de proteção veicular:** `knowledge/playbooks/roteiro-protecao-veicular.md` foi criado em 17/11/2026 a partir do formato dos roteiros do segmento, anonimizado. Pela regra do CLAUDE.md, playbook vindo de cliente precisa de aprovação do Jonas. Aprovar como está, ajustar ou apagar?
- **OQ-56 · aprova-brasil, WhatsApp e funil:** a LP usa o (62) 3295-9069 (site e Google); a bio e as propostas usam o (62) 98176-5938. Qual recebe os leads e quem atende? Contrato, escopo, verba e acessos (BM, Pixel, qual das duas contas Google Ads está ativa): não disponível.
  - 23/11/2026: o botão de chat do Google Perfil aponta para o (62) 98176-5938. Jonas está escolhendo a Umbler Talk (2 atendentes, fila): o número que entrar lá deve ser unificado em GMN, site, LP, Instagram e anúncios.
  - 25/11/2026: plano Essencial da Umbler Talk aprovado pela Aprova (AB-005). Recomendação da Beekeeper: conectar o (62) 3295-9069 (número do guia e do site). Falta a Aprova escolher o número e confirmar quem administra o Business Manager. Antes de pagar o anual, confirmar com a Umbler a regra de upgrade, o preço do trimestral e o custo das mensagens. Passo a passo em `Desktop/Aprova Brasil/Atendimento/2026-11-25_implantacao-umbler-talk.md`.
  - 25/11/2026 (mais tarde): o Jonas escolheu o **(62) 98176-5938** (comercial) para a Umbler. A conta de teste já está configurada: etiquetas, funil, respostas rápidas e robô de entrada. Falta ler o QR code, cadastrar os 2 atendentes e testar. Depois disso, trocar o (62) 3295-9069 do site (6 botões e o formulário) e dos posts do Google pelo 98176-5938. Continua aberto: o guia interno ainda cita o 3295-9069 como WhatsApp de vendas, e é preciso confirmar com a Aprova o que fazer com esse número.
  - 30/11/2026: o plano pago tem 3 lugares. O número da Umbler passou a ser o **(62) 99177-1084**, definido pelo Jonas, e substitui o 98176-5938. Na prévia do site, os botões de WhatsApp já usam o 99177-1084; o fixo 3295-9069 continua como telefone. Dois atendentes foram convidados. Falta: ler o QR code, testar e trocar o número nos posts, nos produtos e no chat do Google e na bio do Instagram. Detalhes no guia de implantação (`Desktop/Aprova Brasil/Atendimento/`).
  - 30/11/2026, correção do Jonas: o **99177-1084 é só para as campanhas do Meta Ads**. Não trocar o Google (posts, produtos, chat) nem a bio do Instagram. O canal foi conectado e testado (saudação, etiqueta e setor ok). Falta decidir se a prévia do site volta para o 3295-9069. O celular do 99177-1084 tem resposta automática antiga que manda para o (62) 99291-1116; ela não disparou no teste.
- **OQ-62 · aprova-brasil, NAP no Facebook:** a página do Facebook mostra "Av. Venerando de Freitas Borges, 212 - Qd 25 LT 07"; o certo é 178 (guia interno e Google). Pedir à Aprova para corrigir (afeta SEO local).
- **OQ-61 · aprova-brasil, terceiros do plano Master:** o guia interno (F-008) dá ao Master terceiros de até R$ 500 mil, acima do Premium (R$ 100 mil) e do Platinum (R$ 200 mil), embora o Master tenha menos assistência (500 km). Erro de digitação ou valor certo? Até confirmar, peças usam "de R$ 30 mil a R$ 500 mil, conforme o plano" (frase do próprio guia) e não citam o Master.
- **OQ-63 · aprova-brasil, "a partir de R$ 2,90 por dia" (24/11/2026):** a cliente fala esse valor no vídeo 2 (clipe IMG_5975) e ele saiu na legenda e num selo. Não está na `oferta.md`: a menor cotação registrada é a moto, por R$ 101,70/mês (~R$ 3,39/dia). Confirmar o valor, o plano e a vigência antes de subir o anúncio.
- **OQ-53 (complemento 24/11/2026):** o guia interno não fala em Susep. O selo "Associação cadastrada na Susep" da LP continua dependendo de comprovante.

### faktor (19/11/2026)
- **OQ-59 · faktor, prazo de opção de regime:** `knowledge/clients/faktor/oferta.md` ainda diz que a opção de regime para 2027 é feita em janeiro de 2027. A decisão FK-003 (13/11/2026, Resolução CGSN nº 194/2026) diz que a opção pelo Simples para 2027 terminou em 15/10/2026 e a do híbrido em 30/10/2026, com nova janela do híbrido de 1º a 31/03/2027. Não sobrescrevi a oferta. Confirmar com o Fagner ou o Kaique e corrigir oferta.md.
- **OQ-60 · faktor, endereço e e-mail da apresentação comercial:** a apresentação comercial 2026 (`Desktop/Faktor Contabilidade/Apresentação Comercial`, página Fale conosco) traz o endereço R. Prof. Henrique Peclat, 110, Vila Megale, Goiânia (74660-387) e o e-mail faktorcontabilidade@gmail.com. O site e o Perfil do Google usam Rua T-55, nº 930, Sala 911, Setor Bueno, e contato@faktorcontabilidade.com.br. Confirmar se a apresentação está desatualizada. Não alterei nada.

### vanessa-machado (28/11/2026, cliente nova)
- 28/11/2026: Jonas enviou o logo e disse "tudo liberado". OQ-65 aprovada e levada para a compliance-matrix; OQ-66 (uso do estoque e das fotos da AEVO), OQ-69 e OQ-70 (texto do Sobre e etapas) liberadas. Seguem abertas: foto profissional (OQ-68) e domínio.
- ~~**OQ-65 · compliance imobiliário (proposta para a compliance-matrix, precisa da aprovação do Jonas):**~~ (1) toda peça, site e GMN mostra "CRECI-GO 48.023", e o site mostra também a AEVO (CJ-42.535); conferir na norma do COFECI/CRECI-GO qual é a exigência exata antes de fechar; (2) nada de rentabilidade, valorização ou retorno garantido em peça de investimento; (3) condição de financiamento de incorporadora (ex.: FGR 6,99% a.a. + IPCA, 360/480 meses) só com data e "sujeito a alteração"; (4) preço só do feed ao vivo ou com data; (5) nada de "anos de experiência no mercado imobiliário" (credenciada em ago/2026).
- **OQ-66 · uso do feed e das fotos da AEVO no site da Vanessa:** o site lê o feed público da AEVO e mostra as fotos hospedadas lá. Confirmar com a AEVO (gestor da Vanessa) que ela pode publicar o estoque e as fotos no site próprio e se o contato vai para ela ou para a AEVO.
- ~~**OQ-67 · telefone/WhatsApp da Vanessa**~~ resolvida em 28/11/2026: Jonas informou (62) 99902-1882. Aplicado no site e no plano do GMN.
- **OQ-68 · logo e fotos:** endereço resolvido em 28/11/2026 (Jonas: mesmo da AEVO, Unidade 1 Jardim Goiás). Falta o logo (monograma) em vetor e fotos profissionais.
- ~~**OQ-71 · complemento do endereço da AEVO Jardim Goiás**~~ resolvida em 28/11/2026: Jonas confirmou "12º andar". Aplicado no site, no plano do GMN e no cadastro.
- **OQ-69 · trajetória:** Instagram (12/08/2026) diz "30 anos atuando em outra área"; LinkedIn diz "20 anos em área comercial no transporte de cargas". Qual vale para o "Sobre" do site?
- **OQ-70 · método de atendimento:** o site descreve 4 etapas (escuta, curadoria, visita, negociação até a escritura), inferidas dos posts. Ela confirma?


## Resolvidas

- **24/11/2026 · OQ-60:** lote 07. O guia interno da Aprova (F-008) traz "Qd. 25, Lt. 07". `perfil.md`, LP e conteúdo do GMN atualizados; o site atual da Aprova ainda diz Lt. 05 (corrigir quando o site novo entrar).
- **16/11/2026 · OQ-51:** `aprova-brasil` entrou na lista de concorrentes diretos do CLAUDE.md (a frase "não tem cadastro" saiu) e no título da seção de proteção veicular da compliance-matrix (Jonas: "Sim, aplicar OQ-51"). O `grupo_concorrentes()` lê os slugs dessa linha do CLAUDE.md, então a checagem de isolamento já trata a Aprova como concorrente.
- **16/11/2026 · OQ-24:** resolvida pela D-023 e pela OQ-51. A Aprova Brasil tem cadastro e está no INDEX, então o Revisor passa a acusar menção a ela em peça de outro cliente.
- **12/11/2026 · OQ-50:** travas dos conectores aplicadas na configuração de usuário (`C:\Users\Jonas\.claude\settings.json`), com o ok do Jonas ("continua", depois da recomendação). Valem agora em todas as pastas, inclusive nas de cliente. 110 regras de bloqueio e 344 de confirmação; as outras configurações do usuário foram mantidas. A fonte é `docs/permissoes/travas-conectores.json`: ao mudar uma trava, mudar lá e reaplicar nos dois lugares.
- **12/11/2026 · OQ-49:** travas do Meta Ads oficial e da ElevenLabs aplicadas no `.claude/settings.json` do Beekeeper-AI (Jonas: "faz o melhor que tem que ser feito p agência"). Testadas. Detalhes em `docs/INTEGRATIONS.md`. Valer fora do Beekeeper-AI: OQ-50.
- **12/11/2026 · OQ-48:** trava de escrita estendida ao app desktop (Jonas: "Sim, aplique a trava"). Deny e ask do Abency, CarrosseiA e Claude Docs repetidos com os nomes de id; teste com `delete_post` falso negado pela permissão. Detalhes em `docs/INTEGRATIONS.md`.
- **12/11/2026 · OQ-20 (parte do ffmpeg):** ffmpeg 9.0.2 instalado via winget com aprovação do Jonas ("Sim, item 2"). Teste real com vídeo sintético: os comandos do `bk.py ffmpeg-plano` geraram 9:16 (1080×1920) e 4:5 (1080×1350) com legenda e loudnorm. Achado: a legenda saía em fonte padrão porque o ffmpeg não enxerga fontes instaladas por usuário; o gerador passou a incluir `fontsdir` automático (teste novo em `tests/test_video.py`). Transcrição local continua aberta.
- **12/11/2026 · OQ-47:** o material da Altiv no ar ("quitado ou com saldo devedor sujeito à análise" nos vídeos, artes, anúncios, mensagem pronta e quiz) fica como está (Jonas: "não corrija, mantém"). O limite de R$ 100 mil é aplicado no atendimento. AC-010.
- **12/11/2026 · OQ-01:** o limite de saldo devedor da Altiv é R$ 100 mil (Jonas: "continua sendo até 100 mil"). O material no ar está diferente: OQ-47.
- **12/11/2026 · OQ-41 (fatos da oferta e horários):** Jonas confirmou crédito a partir de R$ 100 mil líquidos com LTV 60%, só cidades com 50 mil habitantes ou mais, mais de 25 instituições, taxa "a partir de 1% a.m." só na conta dos juros, 15 a 20 dias após a documentação, cartório e avaliação não pagos adiantado e anúncios só para homens de 30 a 64 anos. Horários do site e do Google mantidos como estão. AC-009 em `knowledge/clients/altiv-capital/decisoes.md`. Fica aberto só o tema "outros serviços".
- **12/11/2026 · OQ-38 (parte elétrica):** a Marrom faz elétrica (Jonas: "Marrom olha parte elétrica"). Cadastro, oferta, marca, campanhas e compliance-matrix atualizados; MM-005 em `knowledge/clients/marrom-motors/decisoes.md`. Ar-condicionado e diesel seguem abertos na OQ-38.
- **12/11/2026 · OQ-39:** Faktor continua sem tráfego pago até 2027 (Jonas). A LP da reforma fica no ar sem campanha. FK-001 em `knowledge/clients/faktor/decisoes.md`.
- **12/11/2026 · OQ-40:** Confidence Imports é prospect, "quase um cliente" (Jonas). Cadastro mantido como prospect; INDEX atualizado.
- **01/11/2026 · OQ-26:** o gasto em 35% do teto vem de cerca de 11 dias de veiculação (início por volta de 20/10, Jonas), com orçamento cheio. Não houve subentrega. Falta só conferir a coluna "Início" no Gerenciador. A lição virou a H11 do playbook de heurísticas.
- **01/11/2026 · OQ-25:** a base de outubro (01 a 31/10) é 41 conversas e R$ 548,65, conferida pelo Jonas no Gerenciador. A contagem de 61 foi um erro (Jonas). A base fecha com F-003 + F-004, considerando que o LEADS fez R$ 15,19 e 0 conversas em 31/10 (derivado). A premissa "vazio = zero" é compatível. A H-f (campanhas fora dos exports) foi descartada.
- **31/10/2026 · OQ-27:** os 14 CSVs do Google Ads no inbox são todos da Marrom Motors (Jonas). O "arquivo da AGSMB" era o export do Meta, lido pelo Claude como se fosse um dos do Google. A AGSMB não roda Google Ads. Pelos cabeçalhos, os arquivos são downloads dos cartões da "Visão geral", não os relatórios de termos, palavras-chave e campanhas que o parser espera: conferir na sessão da Marrom.
- **30/10/2026 · OQ-12:** D-011 (LESSONS fora de tarefas de cliente) e D-012 (compliance em fonte única) aprovadas por Jonas.
- **30/10/2026 · OQ-10:** escopo da 9Eixos = Kanban (D-019).
- **30/10/2026 · OQ-11:** risco do BM aceito; migração planejada (D-020, OQ-18).
- **30/10/2026 · OQ-13 e OQ-16:** hooks de isolamento e de shell aprovados para a Sessão 3 (D-017).
- **30/10/2026 · OQ-17:** nada sensível no Beekeeper-Privado; barreira real reavaliada quando necessário (D-018).
- **29/10/2026 (SEED):** identidade da Beekeeper (amarelo, preto e branco); regra da Altiv (imóvel a partir de R$ 300 mil); 9Eixos x Maxcar (empresas diferentes); usuário do workspace (só Jonas); contrato AGSMB (3 meses desde 01/10/2026); clientes ativos (Kanban); escopo da Alma (cartão de novembro); Faktor com tráfego só em 2027; Alma Pilates encerrada; My Broker Alameda e Madeireira Tobias removidas.

## center-pet-feliz (13/11/2026)
- Preço do banho e tosa: arte de outubro diz R$ 44,99 (pelo porte e pelagem); Facebook diz "a partir de R$ 44,90 com hidratação grátis". Qual vale e se pode ir para o site e o Perfil. Origem: F-008.
- Veterinário: nome, CRMV e agenda. Raio X e ultrassom são feitos na loja ou em parceiro? Origem: F-005 e site antigo.
- ~~Nome do Perfil do Google~~ respondido em 13/11/2026: manter (CP-004).
- Serviço "Ultrassom veterinário" foi acrescentado ao Perfil em 13/11/2026. Se o ultrassom for feito em parceiro, ajustar a descrição do serviço no Perfil. OQ-45 parcial: o site novo saiu em 13/11/2026.

- **OQ-AGSMB-preco (19/11/2026):** três preços no ar: Vídeo 1 "a partir de R$ 2,00/dia"; Instagram da AGSMB "a partir de R$ 79,90/mês ou R$ 4,90/dia"; orçamentos reais de R$ 115 a R$ 188/mês. Qual é o "a partir de" correto? A oferta "sem adesão e pagamento no mês seguinte" (anúncios da própria AGSMB) vale para os leads do Paulo? Pendente: Jonas com a AGSMB.

- **OQ-64 · faktor (27/11/2026):** perfil do LinkedIn do Kaique diverge do cadastro e do site. LinkedIn: nome "Kaique Regis", formação "Universidade Federal de Goiás, Accounting, 2015 a 2020", cargo atual "Gerente de contabilidade, Finance Gestao, desde jan/2020". Site (`site/src/config/site.ts`): "Kaique Silva", "Graduado em Gestão Financeira e Técnico em Contabilidade", Sócio-Diretor da Faktor. Qual nome e qual formação valem, e o que é a Finance Gestao em relação à Faktor. Origem: perfil do LinkedIn aberto pelo Jonas na sessão FAKTOR.

- **marrom-motors, 30/11/2026: "com parceiro" em textos públicos.**
  - **Cadastro e compliance:** retífica e câmbio automático sempre "com parceiro"; não apresentar serviço terceirizado como interno.
  - **Jonas, 30/11:** tirar "(com parceiro)" do Perfil do Google ("o cliente fica sabendo lá, não no google").
  - **Aplicado:** nomes sem "parceiro"; descrições com "gestão completa pela Marrom Motors", sem dizer que a execução é interna.
  - **A confirmar:** atualizar `compliance-matrix.md` e `oferta.md`.

- **OQ-72 · faktor (30/11/2026):** prazo do Senado para fixar a alíquota da CBS de 2027. As fontes divergem.
  - **22 de dezembro de 2026:** Agência Senado, 28/10/2026.
  - **15 de dezembro de 2026:** ConJur, 28/10/2026. É também o prazo que o Kaique fala nos vídeos 4 e 5 ("Ele tem até 15 de dezembro para votar"), que já está na legenda do vídeo 4.
  - **Site e posts:** usam "até dezembro de 2026", sem dia, e citam a Agência Senado.
  - **Pendente:** confirmar a data na resolução ou no ato oficial e avisar o Kaique se a fala precisar de ajuste.
