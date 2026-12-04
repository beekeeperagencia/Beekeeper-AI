# 9Eixos Brasil: campanhas

> Origem padrão: SEED (29/10/2026) · Status padrão: histórico · Última revisão: 30/10/2026

## Estrutura
- Meta Ads, objetivo Leads com Click-to-WhatsApp, R$ 50/dia, 1 campanha → 1 conjunto → 3 anúncios.
- Ativos no BM "Beekeeper Agencia" (migração planejada: `decisoes.md`).

## Histórico consolidado
| Período | Canal | Investimento | Conversas | Orçamentos | Vendas | Fonte |
|---|---|---|---|---|---|---|
| 28/09/2026 (dia 1) | Meta Ads | R$ 74,86 | 10 | 2 | 1 | SEED |
| depois de 28/09/2026 | Meta Ads | não disponível | não disponível | não disponível | não disponível | pendente |

- Custo por conversa no dia 1 = 74,86 ÷ 10 = R$ 7,49 (n = 1 dia: confiança baixa).
- A venda veio do orçamento gerado pelo vídeo "Benefícios".
- Sem CRM: só orçamentos e vendas são repassados pela vendedora; conversas que não viraram orçamento não têm rastreio.

## Novembro/2026 (F-003, F-004, histórico)
> Origem: `Desktop/9eixos Brasil/campanha-meta-ads/` (README, COMO-USAR, planilhas) e leitura do Gerenciador na sessão 9EIXOS BRASIL (12/11/2026).

**Estrutura no ar desde 10/11/2026** (na BM nova do cliente, segundo o kit de lançamento [a validar: fecha a OQ-18?]):
| Conjunto | Por dia | Anúncios |
|---|---|---|
| WhatsApp (número terminado em 7984) | R$ 30 | V5 "Seguro caro", V2 "Benefícios" |
| LP | R$ 20 | "Amigo caminhoneiro", "Colisão", "Incêndio" |
- O número antigo de WhatsApp (terminado em 8517) está desativado.
- Público configurado à mão (Goiás, 25 a 60); Advantage+ recusado para não trazer quem não é caminhoneiro.
- Modelo de mensagem "9EX | Iniciar Conversa"; mensagens pré-preenchidas pedem modelo e ano do caminhão.

**Resultado de 10 a 12/11/2026:**
| Anúncio | Gasto | Resultado |
|---|---|---|
| V5 Seguro caro | R$ 35,74 | 2 conversas (R$ 17,87) |
| V2 Benefícios | R$ 37,58 | 0 |
| Amigo caminhoneiro (LP) | R$ 21,88 | 1 lead |
| Colisão (LP) | R$ 10,99 | 0 |
| Incêndio (LP) | R$ 7,56 | 0 (melhor retenção, pouca entrega) |
| **Total** | **R$ 113,75** | **3 contatos (cerca de R$ 38 cada)** |
- Frequência cerca de 1,3; nenhum erro de entrega.
- Decisão de 12/11: manter o V2 até 15/11/2026 antes de julgar (amostra pequena). O Jonas considera o V2 o melhor vídeo da história da conta; o dado que comprova isso não foi localizado nos arquivos [a validar].
- 3 rascunhos pendurados no Gerenciador ("9EX | CTWA | Completos | NOV26" e dois "Novo ... de Vendas"): recomendado descartar.

**Regras de teste (kit de lançamento):** 1 variável por vez, 4 dias sem editar. Arte nova em campanha própria de R$ 20/dia, pausada com R$ 100 gastos e 0 orçamento. **Julgar por custo por orçamento, nunca por custo por conversa.**

**Criativos prontos:**
- Lote 1 (Unsplash, placas desfocadas): 01 Roubo (8.570 roubos de carga em 2025, MJSP/Sinesp), 02 Guincho (simulação R$ 1.175), 03 Terceiros (até R$ 50 mil no Plano Exclusive), 04 Financiado + perda total (regra dos 75% da FIPE).
- Lote 2: 05 Madrugada, 06 Natureza, 07 Boleia (frases ilustrativas, "não são depoimentos"), 08 Sombra (foto do cliente: confirmar licença).
- Planilha de subida de nov/2026: vídeos V2 e V5, imagens I1 "Orçamento batida" (R$ 80 mil, ilustrativo) e I2 "Guincho 200 km" (até R$ 2.500, simulação).
- Arquivos: `Desktop/9eixos Brasil/campanha-meta-ads/` e `Desktop/9eixos-meta-ads/` (24 PNGs).
- LP `9eixos-landing-page.html`: não usada no CTWA; serve para Google, bio e campanha de site (parâmetro `?hv=`).

**Medição:** etiquetas no WhatsApp Business "Tem pesado", "Pediu cotação", "Curioso" e orçamento por anúncio. A lista de quem era caminhoneiro e de quem virou cotação vem do Lúcio.

**Leitura de 13/11/2026 (acumulado 10–13/11, API Meta + Pixel; status histórico):**
- WhatsApp: V5 R$ 41,99 / 3 conversas (R$ 14); V2 R$ 40,10 / 0 (CTR 0,79%, 2s médios). Conjunto: R$ 82,09 / 3 conversas.
- LP: R$ 46,61 / 30 cliques / 12 visitas medidas (40%) / 1 lead atribuído pelo Meta (Amigo). Pixel+API registraram 4 cliques no WhatsApp da LP (1 em 12/11, 3 em 13/11 de manhã; os de 13/11 só pelo servidor) [a validar com o Lúcio: mensagens com "Ref.:"].
- Seletor de veículo/calculadora: nenhum uso por visitantes reais desde 11/11 (só testes em 10/11).
- Pixel recebeu 6 PageViews de localhost (testes da agência) em 11/11.
- Origem do "V2 melhor vídeo": a venda do dia 1 (28/09) veio do vídeo "Benefícios" (n = 1).

**Histórico set–out/2026 (relatório Beekeeper "Todos os períodos", emitido 13/11/2026, fonte Meta Ads Manager + pipeline do Lúcio; status histórico):**
| Período | Leads (conversas) | Custo por lead |
|---|---|---|
| 01–30/09 | 46 | R$ 11,21 |
| 01–23/10 | 115 | R$ 9,87 |
| 01–13/11 | 3 | R$ 51,68 |
- Total: R$ 1.805,32 · 164 leads · 19 orçamentos (11,6%) · 3 vendas (15,8% dos orçamentos) · R$ 1.480/mês em mensalidades · 16 orçamentos "pendentes" (R$ 14.774,99/mês), vários desde set/out.
- Vendas: João Henrique (Vídeo 2 Benefícios), Alcenilde (Vídeo 2 Benefícios), Marcio Andre (Vídeo "Seguro com preços absurdos").
- Melhores criativos por CPL: Arte 1 Sinistro (25 leads, R$ 2,79; CTR caiu 41%), Vídeo 3 Incêndio (15, R$ 4,11), Imagem 3 Proteção de Verdade (25, R$ 6,31), Arte 4 Proteção 24h com preço (12, R$ 9,60), Vídeo 7 Tranquilidade (17, R$ 12,03), Vídeo 2 Benefícios (46, R$ 12,37, 2 das 3 vendas).
- Confirma: o V2 "Benefícios" é o criativo que mais vendeu (resolve o [a validar] de 12/11).

**Leitura de 16/11/2026 (10–16/11, API Meta; 16/11 parcial; status histórico):**
- Gasto R$ 303,09 (WhatsApp R$ 178,94 + LP R$ 124,15).
- WhatsApp: 9 conversas registradas pelo Meta, todas do V5 (R$ 14,58 cada). V2 R$ 47,73 e 0 conversas.
- LP: 3 leads (Amigo 2, Incêndio 1), cerca de R$ 41 cada. 64% dos cliques viram visita.
- CTR do conjunto de WhatsApp 52,5% abaixo do benchmark do Meta. Fadiga baixa (0,05).
- Jonas relata "não estão chegando leads", mas o Meta registra 9 conversas no 7984: conferir com o Lúcio [a validar].
- 9 vídeos novos em `Desktop/9eixos Brasil/Criativos` (16/11). Roteiros novos: Cavalo mecânico (furto, encenação, 40s), Remoção (200 km de guincho "pode custar R$ 2.500"), Eu não preciso do guincho e Você roda perto de casa (mesmo corpo), Colisão 2 e Atrapalhar o seu dia (mesmo roteiro). Amigo caminhoneiro, Colisão e Incêndio parecem ser os que já rodam.

**16/11/2026 (aplicado):** conjunto WhatsApp 7984 a R$ 50/dia com V5, Incêndio, Remoção, Eu não preciso do guincho e Cavalo mecânico (os 3 novos em análise no Meta). V2 e campanha LP pausados. Vídeos hospedados em cotacao.9eixosbrasil.com.br/midia/ (1080p, ~9 MB, mesmo padrão dos anteriores). Revisão: 20/11 por custo por orçamento.

**16/11/2026 (noite):** Incêndio refeito a pedido do Lúcio (corte no meio da fala e cabeça sobre a divisão): título "PEGOU FOGO NO CAMINHÃO SEM BATER?" no topo e fechamento com logo, regra do incêndio (sem colisão = opcional) e "Chame no WhatsApp", sem o aviso jurídico no vídeo. Anúncio "9EX | V Incêndio v4 | WPP 7984" publicado (em análise); Incêndio antigo pausado.

**Leitura de 18/11/2026 (relatório do mês + API Meta; status histórico):**
- Mês até 18/11: R$ 428,97 · 16 leads · 4 orçamentos (25% dos leads, contra 11,6% em set–out) · 0 vendas · R$ 107 por orçamento (out: R$ 95). Pendentes do mês: Sandro (10/11), Edivaldo (12/11), Ednaldo (14/11), "Caminhão" (15/11), somando R$ 2.670/mês.
- Desde a troca de 16/11 (16–18/11): R$ 135,77 · 4 conversas. Cavalo mecânico CTR 3,12% e 2 conversas (R$ 17,68); Incêndio v4 CTR 2,37%; V5 R$ 47,55 por 1 conversa (piorou); Remoção CTR 0,19% e Eu não preciso do guincho CTR 0,31%, sem conversa.
- CTR do conjunto 21,4% ACIMA do benchmark (na semana anterior estava 52,5% abaixo). Fadiga 0,12. Nenhum erro.
- Padrão: vídeo que abre com o evento (fogo, furto encenado) prende; vídeo que abre só com o Lúcio falando não prende.

**Diagnóstico de canais (19/11/2026; status histórico):**
- Instagram orgânico: 1 a 2 posts por semana, engajamento baixo (2 a 15 curtidas). Exceção: o reel "atendimento de verdade, sem robô" (28/09), com 67 curtidas e 41 comentários. As legendas ainda usam o WhatsApp antigo (62) 98517-1000, enquanto os anúncios usam o 7984. Há posts de vagas para consultor misturados com os de venda. Só 1 post de prova real (chaveiro, 18/11).
- Reputação online: a busca não achou página no Reclame Aqui, avaliações no Google nem matérias sobre a 9Eixos. Não há prova social pública.
- Mercado (Biblioteca de Anúncios, 19/11): concorrentes de proteção para caminhão rodam "Black November" com adesão grátis ou 50% off (Aprossil: adesão R$ 450 por zero + 50% na 1ª mensalidade; ATRC: adesão 100% grátis; Auto Truck: 50% off na adesão até 27/11). A 9Eixos cobra cerca de R$ 2.000 de filiação + R$ 150 de rastreador.
- Sem Google Ads, sem públicos de remarketing, sem lista de clientes no Meta.

**Revisão de 23/11/2026 (16–22/11, API Meta; status histórico; sem a lista de orçamentos do Lúcio, então julgado só por conversa):**
| Anúncio | Gasto | Conversas | Custo/conversa | CTR (todos) |
|---|---|---|---|---|
| Incêndio v4 | R$ 46,46 | 14 | R$ 3,32 | 4,67% |
| Cavalo mecânico | R$ 104,31 | 9 | R$ 11,59 | 3,61% |
| Remoção | R$ 40,95 | 3 | R$ 13,65 | 1,12% |
| Eu não preciso do guincho | R$ 31,28 | 0 | não disponível | 0,49% |
| V5 Seguro caro | R$ 108,65 | 2 | R$ 54,33 | 1,06% |
| Incêndio antigo (pausado 16/11) | R$ 9,55 | 2 | R$ 4,78 | 3,33% |
| V2 (pausado) | R$ 0,57 | 0 | não disponível | 0,00% |
- Campanha CTWA: R$ 341,77 · 30 conversas (cerca de R$ 11,39 cada, cálculo da agência). LP pausada: R$ 5,75.
- CTR do conjunto 2,38% contra mediana de 1,30% do Meta (acima do P90 de 2,16%). Fadiga 0,11. A CTR do V5 caiu 15% (tendência do Meta).
- V5 e "Eu não preciso do guincho" gastaram R$ 139,93 (41% do gasto) para 2 conversas.
- Artes novas de 21/11 em `Desktop/9eixos Brasil/Criativos/artes-21-11/` (01 Colisão orçamento, 12 Roubo pátio vazio, 19 Mande a placa, 21 Seguro negado, feed e stories): ainda não estão na conta.
- 23/11/2026, Jonas em conversa: "muitos orçamentos foram gerados do V5" (cita um PDF que não foi localizado nesta pasta nem em Downloads) [a validar: quantos e quais]. Bate com as datas: os 4 orçamentos de novembro (10–15/11) saíram quando o V5 era o único anúncio de WhatsApp com conversa (9 de 9 em 10–16/11). Por isso o V5 continua no ar.
- 23/11/2026, print do painel "Criativos com vendas" enviado pelo Jonas (confirma o item acima): os 4 orçamentos de novembro até hoje (Edivaldo Alves Ferreira, Sandro, Ednaldo, "Caminhão") vieram do V5 Seguro caro. Fechados: 0. Cálculo da agência: V5 de 10 a 23/11 = R$ 235,09 · 11 conversas · 4 orçamentos (36% das conversas, cerca de R$ 58,77 por orçamento). Os vídeos novos (Incêndio v4, Cavalo, Remoção, Guincho) somam cerca de R$ 289 e 30 conversas de 16 a 23/11, sem nenhum orçamento.
