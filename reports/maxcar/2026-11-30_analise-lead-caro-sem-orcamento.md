# Maxcar · Análise: lead caro e nenhum orçamento (30/11/2026)

> Fonte: conector Meta Ads (conta 1438096694959943), lido em 30/11/2026, período de 17 a 30/11/2026 (30/11 parcial). Números do conector com cálculo do Claude, ainda não conferidos pelo Jonas no Gerenciador. Planilha do Wellington "Tráfego pago" (foto enviada pelo Jonas em 30/11/2026), anonimizada aqui como Lead-001 a Lead-005. Histórico de 06/10 a 02/11 em `knowledge/clients/maxcar/campanhas.md`.
> Amostra muito pequena (9 conversas, 5 leads registrados): todas as taxas abaixo têm **confiança baixa**.
> Dados de outro cliente do segmento não foram abertos (regra de isolamento). A comparação usa só o playbook anonimizado do segmento, que ainda está com status "a validar".

## 1. Resumo
- **O lead dobrou de preço por dois motivos de mídia:** cada mil exibições custa o dobro de outubro, e menos gente clica. A taxa de quem clica e conversa subiu, mas com amostra pequena.
- **O orçamento não chega por causa do que acontece depois da conversa:** 4 dos 5 leads da planilha estão "sem resposta". Mesmo com lead barato, isso não vende.
- **As imagens pararam de trazer conversa:** R$ 72,59 de 28 a 30/11 e nenhuma conversa (nenhuma desde 27/11). O anúncio que puxava a verba das imagens (IMG2) teve o CTR caindo de 0,79% para 0,12%, com frequência de 3,6 numa base de só 753 pessoas.
- **A campanha nunca saiu do aprendizado:** foi criada 3 vezes em 8 dias (Vendas em 18/11; Leads e Leads 8h às 21h em 25/11). VÍDEOS faz cerca de 7 conversas por semana e IMAGENS cerca de 3, longe do que a Meta precisa para estabilizar.

## 2. Números (cálculo do Claude a partir do conector)

### 2.1 Campanhas atuais, 25 a 30/11/2026
| | Gasto | Impressões | Conversas | Custo por conversa | CPM | CTR de link | Custo por clique | Clique → conversa |
|---|---|---|---|---|---|---|---|---|
| VÍDEOS (8h às 21h) | R$ 170,64 | 3.179 | 5 | R$ 34,13 | R$ 53,68 | 0,47% | R$ 11,38 | 33% (5 de 15) |
| IMAGENS (8h às 21h) | R$ 122,04 | 3.596 | 2 | R$ 61,02 | R$ 33,94 | 0,36% | R$ 9,39 | 15% (2 de 13) |
| **Total** | **R$ 292,68** | **6.775** | **7** | **R$ 41,81** | **R$ 43,20** | **0,41%** | **R$ 10,45** | **25% (7 de 28)** |
| Histórico, 06/10 a 02/11 | R$ 520,98 | cerca de 23.500 | 24 | R$ 21,71 | R$ 22,18 | 0,72% | R$ 3,10 | 14% (24 de 168) |

- Campanhas de Vendas (18 a 25/11): R$ 79,96 e 2 conversas, as duas na IMG4. A MX-004 citou "cerca de R$ 16": era o gasto só de 25/11.
- Campanhas de Leads com orçamento diário (25/11): R$ 0,00.
- **Desde 17/11: R$ 372,64 e 9 conversas (R$ 41,40 cada).**

**Por que dobrou (decomposição):** custo por conversa = (CPM ÷ 1.000) ÷ (CTR × clique → conversa).

| Fator | Variação | Efeito |
|---|---|---|
| CPM | × 1,95 | pior |
| CTR de link | × 0,58 | pior |
| Clique → conversa | × 1,75 | melhor |

1,95 ÷ (0,58 × 1,75) = 1,92, que bate com R$ 21,71 indo para R$ 41,81.

### 2.2 Por anúncio (25 a 30/11)
| Anúncio | Gasto | Conversas | Custo por conversa | Observação |
|---|---|---|---|---|
| V3 Burocracia | R$ 91,00 | 4 | R$ 22,75 | Melhor da conta; CTR subindo, alcance 1.432, frequência 1,5 |
| IMG2 Terceiros | R$ 90,56 | 2 | R$ 45,28 | Frequência 3,6 em 753 pessoas; CTR de 0,79% para 0,12% (fadiga) |
| V2 Sem SPC | R$ 60,61 | 1 | R$ 60,61 | CPM de R$ 78,41, o mais caro |
| V1 Prejuízo | R$ 19,03 | 0 | não calculável | A Meta quase não entrega |
| IMG3 Não pague sozinho | R$ 17,90 | 0 | não calculável | Nenhum clique |
| IMG1 Batida | R$ 6,95 | 0 | não calculável | |
| IMG4 Sem SPC | R$ 6,63 | 0 | não calculável | Na campanha de Vendas (18 a 25/11) fez 2 conversas a R$ 16,55, com CTR de 1,09% (n = 2, confiança baixa) |

### 2.3 Por dia
| Dia | Gasto VÍDEOS | Conversas VÍDEOS | CPM VÍDEOS | Gasto IMAGENS | Conversas IMAGENS |
|---|---|---|---|---|---|
| 25/11 (publicação) | R$ 0,05 | 0 | | R$ 0,00 | 0 |
| 26/11 | R$ 24,82 | 0 | R$ 36,55 | R$ 25,66 | 2 |
| 27/11 (Black Friday) | R$ 27,35 | 2 | R$ 56,86 | R$ 23,79 | 0 |
| 28/11 | R$ 37,13 | 2 | R$ 62,19 | R$ 27,52 | 0 |
| 29/11 | R$ 35,08 | 0 | R$ 45,21 | R$ 15,81 | 0 |
| 30/11 (parcial) | R$ 46,21 | 1 | R$ 71,64 | R$ 29,26 | 0 |
| **Total** | **R$ 170,64** | **5** | | **R$ 122,04** | **2** |

- O gasto médio está em **R$ 58,50 por dia** (26 a 30/11), acima dos R$ 50. Com orçamento total, a Meta adianta gasto em alguns dias. O total até 25/12 continua R$ 1.500.
- O CPM dos vídeos oscila num patamar mais alto desde a Black Friday. Dezembro tende a seguir caro (hipótese, sazonalidade de fim de ano).

### 2.4 Por posicionamento (25 a 30/11, as 2 campanhas)
- **Feed do Instagram levou R$ 147,97 (51% da verba)** com CPM de cerca de R$ 57.
- Status do WhatsApp: R$ 14,69, 3 cliques e nenhuma conversa. Entre 06/10 e 02/11 ele já tinha a pior taxa clique → conversa (9%).
- Audience Network: R$ 3,70, CPM de até R$ 167.
- Os demais posicionamentos têm poucas conversas para comparar.

### 2.5 Comparação com anunciantes parecidos (ferramenta de benchmark da Meta, lida em 30/11/2026)
A métrica aqui é o **CTR de todos os cliques** (inclui clique no perfil, na imagem e "ver mais"), diferente do CTR de link da tabela 2.1. O grupo de comparação são anunciantes com a mesma otimização (conversas) e público novo.

| Conjunto | CTR de todos os cliques | Mediana do grupo | Diferença |
|---|---|---|---|
| IMAGENS | 0,47% | 1,40% | 66% abaixo |
| VÍDEOS | 0,83% | 1,47% | 43% abaixo |

Os criativos chamam menos clique que os de anunciantes parecidos. É sinal de prioridade, não prova de causa.

## 3. Funil real (17 a 30/11)
| Etapa | Quantidade | Fonte |
|---|---|---|
| Conversas (Meta) | 9 | conector |
| Leads na planilha do Wellington | 5 | planilha |
| Lead respondeu ao Wellington | 1 (Lead-003) | planilha |
| Orçamento enviado | 0 | Jonas |
| Venda | 0 | Jonas |

| Lead | Veículo | Situação |
|---|---|---|
| Lead-001 | não informado | sem resposta |
| Lead-002 | Palio | sem resposta |
| Lead-003 | Corolla | comparando outras propostas, quer preço |
| Lead-004 | não informado | sem resposta |
| Lead-005 | Fox | sem resposta |

- 4 conversas da Meta não aparecem na planilha (9 contra 5). Pode ser conversa sem registro ou contagem diferente da Meta: a confirmar com o Wellington.
- A planilha não tem hora de chegada, hora da primeira resposta, anúncio de origem nem se a placa veio. Sem isso não dá para separar falha de mídia de falha de atendimento (heurísticas 3 e 5 do playbook de auditoria).

## 4. Diagnóstico e hipóteses

**Com dados**
1. **Mídia:** o custo dobrou por CPM e CTR. A etapa clique → conversa subiu de 14% para 25% (n = 7 de 28, confiança baixa).
2. **Imagens em fadiga:** frequência 3,6 com o CTR da IMG2 caindo a um sétimo, nos mesmos dias em que as imagens não trouxeram conversa.
3. **Aprendizado:** 2 conjuntos com poucas conversas por semana, criados 3 vezes em 8 dias. A verba dividida em 2 deixa os dois com pouco sinal.
4. **Depois da conversa:** 4 de 5 leads sem resposta e nenhum orçamento.

**Hipóteses (a confirmar)**
- **H0, por que o clique → conversa subiu:** pode ser a tarja e a mensagem pronta dos vídeos v2. Também pode ser a troca de posicionamento (antes o Status do WhatsApp levava 51% da verba com 9%; agora o Feed do Instagram leva 51%) ou a troca de objetivo para Leads. Não dá para separar com 7 conversas.
- **H1, tempo de resposta:** se a primeira resposta sai depois de 30 minutos, a pessoa já esfriou ou falou com outra associação. Lead-003 está "escutando outras propostas": mandar o preço antes dos outros aumenta a chance.
- **H2, a primeira resposta pede antes de dar:** o anúncio promete "veja quanto fica"; a resposta pede a placa e a pessoa não manda. Quem está pesquisando quer um número.
- **H3, carro mais antigo:** as cotações de outubro foram de R$ 181 a R$ 209 por mês para carros com FIPE perto de R$ 60 mil. Palio e Fox não têm cotação no cadastro. Se a Maxcar tem plano específico para carro mais antigo ou de FIPE baixa, ele precisa aparecer na primeira resposta (a confirmar com o Wellington).
- **H4, clique por curiosidade:** a mensagem pronta sai com um toque. Parte dos "sem resposta" nunca quis cotar.

**Sobre a comparação com o outro cliente:** não abri os números dele. O playbook do segmento (a validar) diz que o que vende tem uma campanha principal estável, que ninguém edita, e um conjunto de teste separado. A Maxcar ainda não teve uma semana inteira sem campanha nova. Comparar custo por lead entre contas com histórico, verba e atendimento diferentes não mostra a causa; o que dá para comparar é o funil depois da conversa.

## 5. Mudanças pontuais propostas

### 5.1 Na conta (com o seu ok)
1. **Juntar a verba no conjunto de VÍDEOS e pausar IMAGENS.**
   - Pausar a campanha "MAXCAR - CTWA - LEADS - IMAGENS - R$600 ate 25dez - 8h21h" (120252990984110594).
   - Subir o orçamento total de VÍDEOS (120252990983740594) de R$ 900 para R$ 1.378. Assim o total até 25/12 fica nos R$ 1.500 (R$ 122,04 já gastos em IMAGENS), cerca de R$ 47 por dia (cálculo do Claude).
   - Levar a IMG4 (Sem SPC) para dentro do conjunto de VÍDEOS como anúncio novo.
   - **Por quê:** a verba deixa de alimentar uma imagem em fadiga, e o conjunto que traz conversa passa de cerca de R$ 30 para cerca de R$ 47 por dia (uns 60% a mais de sinal).
   - **Efeito:** o conjunto de vídeos volta ao aprendizado por causa do anúncio novo e do orçamento. Nada é recriado, e o histórico de 5 dias fica.
   - **Ponto contra (decisão sua):** o playbook de auditoria manda duplicar em vez de editar, e o do segmento pede um conjunto de teste separado. Aqui o conjunto tem só 5 dias e o problema foi justamente recriar campanha. O conjunto de teste separado volta no item 5.3, quando houver criativo novo.
   - **Como confirmar:** custo por conversa até R$ 30 em 7 dias.
2. **Pausar o V2 (Sem SPC em vídeo).** Ele gastou R$ 60,61 para 1 conversa, com o CPM mais alto da conta. O ângulo "sem SPC" segue na IMG4, que se saiu melhor na campanha de Vendas. Confiança baixa nos dois (n = 1 e n = 2).
3. **Tirar o Status do WhatsApp e a Audience Network** do conjunto de VÍDEOS, na mesma edição do item 1, para o aprendizado reiniciar uma vez só. Este ajuste de posicionamento está pendente do seu ok desde 17/11.
4. **Depois disso, 7 dias sem mexer.** Nada de campanha nova.

### 5.2 No atendimento (o Wellington faz; é a maior alavanca)
1. **Hoje:** ligar para os 4 "sem resposta". Eles chamaram no WhatsApp, então a ligação não é fria: "Oi, aqui é o Wellington, da MAXCAR. Você chamou a gente pelo anúncio, posso te passar o valor agora?"
2. **Lead-003 (Corolla, comparando):** mandar hoje o valor da tabela vigente, com o que está incluso e a participação, e uma linha sobre o prejuízo de ficar sem proteção. Sem esperar ele perguntar de novo.
3. **Tempo de resposta até 5 minutos** das 8h às 21h, que é quando os anúncios rodam. Se não der, o horário dos anúncios precisa acompanhar o horário em que ele consegue responder.
4. **Primeira resposta dá antes de pedir.** Um áudio de 15 segundos com a voz dele e a pergunta "Qual o modelo e o ano do seu carro? Te mando o valor em 5 minutos." Modelo e ano é mais fácil de mandar que a placa; a placa vem no orçamento.
5. **Sequência para quem some:**
   - Depois de 30 minutos, mensagem com o valor da tabela vigente, sempre "a partir de".
   - Depois de 2 horas, ligação.
   - No dia seguinte, mensagem às 9h.
6. **Planilha com 5 colunas novas:**
   - data e hora da chegada;
   - hora da primeira resposta;
   - anúncio de origem (pela mensagem pronta);
   - se a pessoa mandou o carro;
   - se o orçamento foi enviado.

   O nome e o telefone ficam só com ele; para nós, basta o número da linha.

### 5.3 Teste novo (depois de 7 dias do item 5.1, com o seu ok)
1. **Formulário da Meta de maior intenção em vez de conversa.**
   - Usar R$ 15 dos R$ 50 por dia, num conjunto de teste separado.
   - O formulário pergunta modelo e ano, cidade e o WhatsApp da pessoa. O Wellington manda o orçamento pelo WhatsApp, com o lead já chegando com o carro informado.
   - **Depende de:** página de política de privacidade no site, notificação do lead no celular do Wellington e ligação em até 5 minutos.
   - **Como medir:** pelo custo por orçamento enviado, não pelo custo por lead. Formulário costuma trazer mais lead fraco (hipótese).
2. **Mensagem pronta que pede o carro:** "Oi! Quero saber quanto fica a proteção. Meu carro é:". Vêm menos conversas, mas cada uma já traz o modelo para o orçamento. Isso exige anúncio novo, porque criativo publicado não se edita.
3. **Criativo novo com o Wellington na câmera, 15 segundos.**
   - Quem aparece no anúncio é quem responde no WhatsApp.
   - Fala: "Me manda o modelo do seu carro que eu te mando o valor em 5 minutos."
   - Preço só com a tabela vigente da Maxcar.

## 6. O que falta para decidir melhor
- Print da primeira resposta do Wellington e do tempo até ela, sem nome nem número do lead.
- Tabela de preços vigente e se existe plano para carro mais antigo (Palio, Fox).
- Se o site maxcar.org.br tem política de privacidade, para o teste de formulário.
- O seu ok para os itens 5.1 (1 a 3), que mexem na conta.

## 7. Critério de validação (7 dias depois do item 5.1)
- Custo por conversa até R$ 30.
- Metade das conversas com resposta do lead.
- 30% das conversas com orçamento enviado.
- Pelo menos 1 vistoria.
- Se o custo cair e o orçamento continuar zero, o problema é atendimento ou oferta, não mídia. Aí o próximo dinheiro vai para o teste de formulário, não para mais verba.

## 8. O que o cliente do segmento com orçamento diário faz diferente (padrões, 30/11/2026)
> Origem: leitura da base de um cliente do segmento, feita por agente separado, a pedido do Jonas (30/11/2026, decisão MX-001). Só padrão: nenhum nome, número, oferta específica, texto ou criativo veio para cá. Não houve leitura ao vivo da conta dele. · Status: a validar

| Padrão que gera orçamento todo dia | Maxcar hoje |
|---|---|
| Anúncio leva direto ao WhatsApp, com mensagem pronta por anúncio que já pede cotação | Tem |
| Produto cotável só com o veículo, sem análise de perfil; primeira resposta pede um dado só | Tem (sem SPC, boas-vindas pede a placa) |
| Consultor responde em poucos minutos e manda o valor para todo mundo que mandou o carro; "orçamento enviado" etiquetado na hora | **Não tem.** Tempo de resposta não disponível, 4 de 5 sem resposta, sem etiquetas |
| Uma campanha principal estável, nunca recriada, gastando a verba cheia todo dia; criativo novo só num conjunto de teste separado | **Não tem.** Criada 3 vezes em 8 dias, verba dividida |
| Vídeo com porta-voz desde o primeiro frame, tarja de WhatsApp o tempo todo, prova de prejuízo ou um benefício por vídeo | Parcial: tarja e gancho sim; benefício por vídeo e porta-voz consultor não |
| Arte estática quase não gera conversa | Confirmado aqui: imagens sem conversa desde 27/11 |
| Entrada barata para pedir cotação (adesão baixa ou zero, condição com prazo, "a partir de" alinhado à tabela real) | Filiação de R$ 250 a R$ 600 nas cotações de outubro; sem condição com prazo |

**Conclusão:** a diferença está em 2 itens que não são mídia (resposta em minutos com valor enviado e entrada barata) e em 1 de gestão (parar de recriar campanha). Copiar a mídia sem os 2 primeiros não traz orçamento diário.

**Cuidado:** no cliente do segmento, orçamento diário não virou venda diária; a etapa orçamento → venda caiu enquanto os orçamentos subiam, e preço anunciado abaixo do real inflou orçamento sem venda. Medir a Maxcar até a venda, não até o orçamento.
