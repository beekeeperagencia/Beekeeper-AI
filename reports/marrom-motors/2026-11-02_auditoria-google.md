# Relatório de auditoria: Marrom Motors · Google Ads (Pesquisa) · 01/10/2026 a 31/10/2026

> Arquivo: `reports/marrom-motors/2026-11-02_auditoria-google.md` · Gerado em: 2026-11-02 · Status: rascunho, aguardando revisão do Jonas
> Base: rascunho de `py -3 scripts/bk.py auditar-google` (termos de pesquisa) completado à mão com os demais exports. Dados reais do cliente: não circular fora da tarefa deste cliente.
> Nada foi alterado na conta. Toda ação abaixo é proposta e depende de aprovação.

## Resumo
1. **Não dá para saber se a campanha gera cliente.** A conta registra 67 conversões em 238 cliques (28,15%), mas o export não diz o que é "conversão". O valor de conversão é igual ao número de conversões e há conversão fracionada em alguns dias. Também não existe registro de contatos, orçamentos e vendas vindos do Google. Antes de mexer em lance ou orçamento, é preciso definir o que está sendo contado e registrar os contatos (H5).
2. **Os anúncios têm 3 frases com risco de compliance:** "resolva hoje", "+80 avaliações 5 estrelas" (o cadastro diz 70+) e "Reparo de Câmbio Automático... Fale com Especialistas", serviço que pode ser terceirizado. A correção é barata e deve vir primeiro.
3. **42% do gasto visível em termos foi para busca pelo nome de outra empresa.** São R$ 60,28 de R$ 142,39 em 22 termos, que levaram 26 dos 52 cliques. Ressalva: o Google só lista os termos de 22% dos cliques.
4. **A programação do cadastro não bate com a entrega.** Pelo cadastro, os anúncios rodam das 6h às 13h de segunda a sexta e das 6h às 12h no sábado. No export, 42,5% das impressões caíram fora dessa faixa, inclusive aos domingos.
5. **A campanha está limitada pelo orçamento** (R$ 20/dia, gasto médio de R$ 19,85/dia até 30/10). Não recomendo aumentar a verba antes dos itens 1 a 4.

## 1. Escopo
- Cliente: Marrom Motors · Canal: Google Ads, rede de Pesquisa · Período: 01/10/2026 a 31/10/2026.
- Campanha ativa: `[SEARCH] [SERVIÇOS] [GOIÂNIA] - Marrom Motors`, com os grupos "Serviços" e "Diagnóstico e Revisão". Há também uma campanha pausada (`[Search] Centro Automotivo`, R$ 10/dia, CPA desejado R$ 49), sem gasto no período.
- Extração: 31/10/2026, em dois momentos (ver seção 2).

## 2. Fonte e limitações
| Fonte | Arquivos | Extração | Totais |
|---|---|---|---|
| Relatórios do Google Ads (F-004 a F-007) | termos de pesquisa, campanha, grupo de anúncios, anúncios | 31/10/2026, ~09h13 | R$ 607,61 · 238 cliques · 2.297 impr. · 67 conv. |
| Cartões da "Visão geral" (F-003) | 14 CSVs: campanhas, palavras-chave, pesquisas, série diária, dia e hora, dispositivos, demografia, maiores alterações, pontuação | 31/10/2026, ~08h19 | R$ 595,58 · 233 cliques |

- **31/10 está incompleto nos dois conjuntos.** Na série diária, o dia 31/10 aparece com 0 clique. A diferença entre os dois conjuntos (R$ 12,03 e 5 cliques) é compatível com a manhã de 31/10. O mês não está fechado.
- **Termos ocultos:** o relatório de termos lista só 52 dos 238 cliques e R$ 142,39 de R$ 607,61. Os outros 186 cliques e R$ 465,23 estão em "Outros termos de pesquisa", que o Google não detalha. Os achados de termo valem para 22% dos cliques.
- **Conversão:** a ação de conversão, a contagem ("uma" ou "todas"), a janela e o modelo de atribuição não estão no export. O valor de conversão (67,00) é igual ao número de conversões, o que indica valor padrão de 1. Há dias com conversão fracionada (3,75 em 08/10 e 2,25 em 09/10), compatível com atribuição baseada em dados. Isso é hipótese.
- **Divergência entre relatórios:** o cartão "Pesquisas" mostra 0 conversão para termos que, no relatório de termos, têm 1 ou 2 conversões (ex.: o termo com nome de uma retífica). A causa não foi identificada. É mais um motivo para auditar a medição antes de usar conversão por termo.
- Sem relatório de localização (onde o usuário estava), de extensões, de configurações (programação, ajustes de lance, local) nem de parcela de impressões.
- O cartão de palavras-chave não tem coluna de grupo nem de conversões, então não dá para ver conversão por palavra-chave.
- Zero é diferente de ausente: dado que não veio no export aparece como "não disponível".

## 3. Métricas

### Conta e grupos (relatórios, 01/10 a ~09h de 31/10)
| Entidade | Custo | Impr. | Cliques | CTR | CPC méd. | Conversões | Taxa de conv. | Custo/conv. |
|---|---|---|---|---|---|---|---|---|
| Serviços | R$ 532,66 | 1.965 | 204 | 10,38% | R$ 2,61 | 59 | 28,92% | R$ 9,03 |
| Diagnóstico e Revisão | R$ 74,95 | 332 | 34 | 10,24% | R$ 2,20 | 8 | 23,53% | R$ 9,37 |
| **Total** | **R$ 607,61** | **2.297** | **238** | **10,36%** | **R$ 2,55** | **67** | **28,15%** | **R$ 9,07** |

Fórmulas: CTR = cliques ÷ impressões; CPC = custo ÷ cliques; taxa de conv. = conversões ÷ cliques; custo/conv. = custo ÷ conversões. "Conversão" é o que estiver configurado na conta (desconhecido).

- **Orçamento:** R$ 20/dia, status "Qualificado (limitado): limitado pelo orçamento". O gasto até 30/10 foi de R$ 595,58 em 30 dias (R$ 19,85/dia). O limite mensal do Google é de 30,4 × R$ 20 = R$ 608, e o gasto já estava em R$ 607,61 na manhã de 31/10. Ou seja, o mês praticamente fechou no teto.
- **Pontuação de otimização:** 41,8%. É uma métrica de recomendações do Google, não de resultado.
- **Setembro x outubro** (cartão "Maiores alterações"; setembro = 31/08 a 30/09): custo de R$ 576,48 para R$ 595,58 (+3,3%), cliques de 175 para 233 (+33,1%), CPC de R$ 3,29 para R$ 2,56 (−22%). As conversões de setembro não vieram no export.
- **Dispositivo:** 100% do custo em smartphone. Computador teve 0 impressão no mês, o que sugere ajuste de −100% (a confirmar).

### Anúncios (3 anúncios responsivos)
| Grupo | URL final | Qualidade | Cliques | Custo | Conv. |
|---|---|---|---|---|---|
| Serviços | /servicos-automotivos-em-goiania/ | Boa | 204 | R$ 532,66 | 59 |
| Diagnóstico e Revisão (A) | página inicial | Excelente | 25 | R$ 55,94 | 5 |
| Diagnóstico e Revisão (B) | página inicial | Excelente | 9 | R$ 19,01 | 3 |

O grupo "Serviços" concentra 87,7% do gasto em **um único anúncio**.

### Palavras-chave (cartão, até 08h de 31/10, R$ 595,58)
| Bloco (agrupamento do Claude) | Palavras-chave | Custo | % | Cliques |
|---|---|---|---|---|
| "serviços automotivos" | 1 | R$ 293,09 | 49,2% | 113 |
| Oficina, mecânica e centro automotivo genéricos | 4 | R$ 109,60 | 18,4% | 48 |
| Retífica de motores | 3 | R$ 90,00 | 15,1% | 33 |
| Serviços (embreagem, freio, amortecedores, alinhamento) | 4 | R$ 72,38 | 12,2% | 25 |
| Oficina especializada em motor e câmbio | 4 | R$ 30,51 | 5,1% | 14 |
| Sem gasto no mês | 20 | R$ 0,00 | 0% | 0 |

- Todas as 36 palavras-chave estão em correspondência de frase.
- Há variações quase iguais competindo entre si, como "amortecedor Goiânia", "amortecedor em Goiânia" e "amortecedores Goiânia".
- "alinhamento e balanceamento Goiânia" existe nos dois grupos.
- A palavra-chave "mecânica diesel Goiânia" está ativa (ver compliance).

### Termos de pesquisa visíveis (52 cliques, R$ 142,39)
| Categoria (classificação do Claude, a conferir) | Termos | Custo | % do visível | Cliques | Conv. |
|---|---|---|---|---|---|
| Nome de outra empresa (oficina, retífica, loja) | 22 | R$ 60,28 | 42,3% | 26 | 8 |
| Aderente (oficina/mecânica perto, freios, direção, óleo de câmbio, marca "marrone") | 11 | R$ 45,62 | 32,0% | 14 | 6 |
| Serviço possivelmente fora do escopo (a domicílio, reparo de rodas, restauração de antigos) | 3 | R$ 18,75 | 13,2% | 4 | 1 |
| Retífica de motores (genérico) | 3 | R$ 12,06 | 8,5% | 5 | 2 |
| Câmbio automático (genérico) | 3 | R$ 5,68 | 4,0% | 3 | 0 |

- **Correspondência:** 82,6% do custo visível veio de "frase (variação aproximada)".
- **Termos que a conta já tinha excluído:** 18 linhas, das quais 4 tiveram gasto antes da exclusão. Há também 6 termos marcados como "Adicionado".
- **Termos com impressão e sem clique:** elétrica (10, dos quais 2 sobre carro elétrico), vidro automotivo (7), diesel (7) e funilaria (1).

### Programação (cartão "Dia e hora", impressões)
| Dia | Impr. | Fora da faixa do cadastro | % fora |
|---|---|---|---|
| Seg a sex (faixa 6h–13h) | 1.869 | 736 | 39,4% |
| Sábado (faixa 6h–12h) | 255 | 75 | 29,4% |
| Domingo (sem veiculação no cadastro) | 161 | 161 | 100% |
| **Total** | **2.285** | **972** | **42,5%** |

- No domingo houve R$ 28,72 de gasto, 8 cliques e 2 conversões (dias 04, 11, 18 e 25/10).
- Das 14h às 17h foram 582 impressões, cerca de 25% do total.
- O fuso horário da conta não veio no export.

## 4. Diagnóstico

**D1. Medição de conversão desconhecida (prioridade alta)**
- Evidência: 67 conversões com valor 67,00, conversão fracionada em alguns dias e divergência entre o cartão "Pesquisas" e o relatório de termos. A taxa de 28,15% é alta para uma rede de Pesquisa.
- Hipóteses:
  - (a) a ação contada é o clique no botão do WhatsApp ou de ligação, e não a conversa iniciada;
  - (b) mais de uma ação primária somando na mesma coluna;
  - (c) atribuição baseada em dados distribuindo crédito.
- Não há como distinguir sem ver a configuração.
- Impacto: o lance "Maximizar conversões" otimiza para o que está sendo contado. Se for clique em botão, o algoritmo aprende a buscar quem clica, não quem pede orçamento. Também invalida o custo/conv. de R$ 9,07 como custo por lead.
- Confiança: o fato de a definição ser desconhecida é dado. A causa é hipótese.

**D2. Sem funil (prioridade alta, H5)**
- Evidência: não existe registro de contatos, orçamentos e vendas vindos do Google. O cadastro já alertava para amostra minúscula ("2 cliques → 1 lead").
- Impacto: é impossível dizer se R$ 600/mês dão retorno. Um número de referência da oficina (quantos contatos do Google em outubro) já permitiria comparar com as 67 conversões.

**D3. Compliance nos anúncios (prioridade alta, ver seção 8)**
- Evidência: o texto dos 3 anúncios.
- Impacto: a promessa "resolva hoje" e o número de avaliações acima do cadastrado expõem o cliente a reclamação e a reprovação de anúncio. Apresentar câmbio automático como serviço próprio contraria a compliance-matrix, se esse serviço for terceirizado.

**D4. Gasto em busca pelo nome de outra empresa (prioridade média)**
- Evidência: 42,3% do gasto visível em 22 termos. A conta já excluiu alguns ao longo do mês (4 com gasto antes da exclusão), então a limpeza tem sido manual e reativa.
- Hipóteses:
  - quem busca o nome de outra oficina quer aquela oficina;
  - as 8 conversões desses termos podem ser clique em botão (D1), e não contato real.
- Impacto: até R$ 60 no visível. Supondo o mesmo padrão nos termos ocultos (hipótese, não verificável), seria algo como 40% da verba.
- Confiança: baixa. São n = 26 cliques e a classificação dos nomes é do Claude.
- Decisão de estratégia (do Jonas): anunciar ou não para quem busca outra oficina pelo nome. É permitido no Google, desde que o anúncio não use a marca do outro.

**D5. Programação diferente do cadastro (prioridade média)**
- Evidência: 42,5% das impressões fora da faixa do cadastro, além de gasto no domingo.
- Hipóteses:
  - (a) a programação não foi recriada na migração de conta;
  - (b) foi mudada de propósito e o cadastro está desatualizado.
- Impacto: depende do horário em que a oficina atende o WhatsApp. Contato no domingo ou às 17h sem resposta rápida tende a se perder.
- Confiança: o dado é forte (2.285 impressões). A causa é desconhecida.

**D6. Concentração em "serviços automotivos" e retífica (prioridade média)**
- Evidência: uma palavra-chave genérica leva 49,2% da verba. Retífica leva 15,1%, e no cadastro ela consta como terceirizada (a validar).
- Impacto: pouco controle sobre a intenção. A palavra-chave "serviços automotivos" em frase aceita qualquer busca que contenha a expressão.
- Confiança: média no dado. O efeito sobre a venda é desconhecido (D1, D2).

**D7. Limitada pelo orçamento (informativo)**
- Evidência: status do Google e gasto de R$ 19,85/dia contra teto de R$ 20.
- Leitura: não é subentrega. A campanha gasta tudo e o Google sinaliza que haveria mais volume.
- Recomendação: aumentar a verba só depois de D1 a D5, porque hoje parte do dinheiro vai para tráfego de baixa intenção.

## 5. Ações
- **Manter:**
  - campanha, lance e orçamento como estão até resolver D1;
  - as 3 versões de anúncio, com o texto corrigido (abaixo);
  - a palavra-chave "serviços automotivos" (o cadastro registra conversão confirmada nela no passado).
- **Corrigir (aprovação do Jonas, aplicação na conta pelo Jonas):**
  1. Anúncio "Serviços", descrição 3: trocar "Agende pelo WhatsApp e resolva hoje" por algo sem promessa de prazo, como "Agende pelo WhatsApp hoje".
  2. Mesma descrição: "+80 avaliações 5 estrelas no Google" só com o número atual conferido no perfil. O cadastro diz 70+ (histórico, 29/10). Conferir também se é "80 avaliações com média 5,0" ou "80 avaliações de 5 estrelas".
  3. Anúncio "Serviços", descrição 4 e títulos "Reparo de Câmbio em Goiânia", "Serviços de Câmbio Auto" e "Reparos de Motor em Goiânia": manter só se a Marrom executar o serviço. Se for terceirizado, usar a linha da descrição 1 ("atendimento e gestão pela Marrom Motors") ou retirar.
  4. Programação: definir com o Jonas a faixa real de atendimento (OQ-33) e aplicar.
- **Negativas candidatas** (lista no Anexo A; nível campanha, correspondência de frase):
  - Grupo 1, serviço que a oficina não faz (elétrica, vidro, funilaria): pode subir após aprovação.
  - Grupo 2, a confirmar com o cliente (a domicílio, diesel, rodas, carros antigos): depende de resposta.
  - Grupo 3, nomes de outras empresas: depende da decisão de estratégia (D4).
- **Testar (depois de D1):** separar "serviços automotivos" em grupo próprio, ou trocar por palavras de serviço específicas, e comparar com contatos registrados. Não testar antes de existir a medição.
- **Pausar somente após aprovação:** nada por enquanto. As palavras-chave de retífica (R$ 90/mês) e de câmbio especializado (R$ 30,51) entram aqui se o cliente confirmar que não quer anunciar serviço terceirizado.
- **Dados que faltam:**
  - lista de ações de conversão (nome, origem, primária ou secundária, contagem, janela e modelo de atribuição);
  - relatório de locais (onde o usuário estava) e configuração de local (presença ou interesse);
  - programação e ajustes de lance aplicados;
  - extensões;
  - parcela de impressões perdida por orçamento;
  - número de contatos do Google em outubro, segundo a oficina;
  - serviços terceirizados e se a oficina atende diesel e a domicílio.

## 6. Ordem de implementação
1. Corrigir o texto dos anúncios (D3). É uma edição de recurso, não perde histórico da campanha.
2. Auditar a medição de conversão (skill `auditoria-rastreamento`, por print ou leitura da tela "Metas > Conversões"). Combinar com a oficina um registro simples de contato: Lead-001, Lead-002, data, origem Google, serviço pedido, orçamento sim/não, fechou sim/não.
3. Ajustar a programação para a faixa confirmada.
4. Subir as negativas do grupo 1. Grupos 2 e 3 conforme as respostas.
5. Depois de 4 semanas com registro, decidir sobre "serviços automotivos", retífica e orçamento.

Regra: mudar a ação de conversão primária reinicia o aprendizado do lance. Fazer uma vez, com a definição certa, e não mexer em lance no mesmo período.

## 7. Validação
- **Medição:** a definição da conversão fica documentada em `campanhas.md`. Comparar a coluna de conversões com os contatos registrados pela oficina; a razão contatos ÷ conversões indica se a métrica serve para otimização.
- **Negativas e programação:** em 4 semanas (cerca de 200 cliques no ritmo atual), o termo com nome de outra empresa deve cair abaixo de 10% do custo visível, e as impressões fora da faixa definida devem ficar perto de zero.
- **Condição de parada:** se os contatos registrados caírem mais de 30% em relação às 4 semanas anteriores à mudança, rever a programação primeiro.
- Com ~60 conversões/mês, qualquer taxa por termo ou palavra-chave continua com confiança baixa. Avaliar no nível do grupo.

## 8. Compliance
Seção `marrom-motors` da compliance-matrix e políticas de anúncio:

| Trecho do anúncio | Regra | Situação |
|---|---|---|
| "Agende pelo WhatsApp e resolva hoje" | sem garantia comercial não autorizada | **risco**: promessa de prazo. Trocar |
| "+80 avaliações 5 estrelas no Google" | alegação verificável | **a validar**: o cadastro diz 70+ (29/10) |
| "Reparo de Câmbio Automático e Manual em Goiânia. Fale com Especialistas" | não apresentar terceirizado como interno | **a validar**: reparo de câmbio automático consta como terceirizado no briefing original |
| "Reparos de Motor em Goiânia" e palavras-chave de retífica | idem | **a validar**: retífica consta como terceirizada |
| "Reparos de Motor e Câmbio em Goiânia. Atendimento e gestão pela Marrom Motors." | idem | adequado, se a gestão for real |
| "Orçamento transparente e sua aprovação antes do reparo" / "Nacionais e importados" | alegação sobre processo | a validar com o cliente (baixo risco) |
| Elétrica e ar-condicionado | não oferecer o que não faz | ok nos anúncios. Termos de elétrica tiveram impressão sem clique (negativa no grupo 1) |
| "mecânica diesel Goiânia" (palavra-chave ativa) | não oferecer o que não faz | a validar se a oficina atende diesel |

## Anexo A: negativas candidatas (nível campanha, frase)
**Grupo 1, serviço que a oficina não faz** (base: cadastro e compliance-matrix; vidro e funilaria a confirmar, sem indício de que a oficina faça):
`auto elétrico` · `eletricista` · `elétrica de carro` · `oficina elétrica` · `parte elétrica` · `ar condicionado` · `vidraçaria` · `vidraceiro` · `autoglass` · `auto glass` · `carglass` · `funilaria`
Negativa não cobre variação: incluir também a forma sem acento (ex.: `oficina eletrica`, `auto eletrico`, `eletrica de carro`).

**Grupo 2, a confirmar com o cliente:**
`domicílio` · `diesel` (conflita com a palavra-chave ativa "mecânica diesel Goiânia") · `reparo de rodas` · `recuperação de roda` · `carros antigos` · `carros elétricos`

**Grupo 3, nomes de outras empresas** (18 com gasto, ainda não excluídos; classificação do Claude):
`motor mil` · `tonelli` · `paulin` · `centro oeste troca de óleo` · `cerrado auto center` · `wolcar` · `garagem 96` · `so cambio` · `tyres` · `retífica fortaleza` · `só embreagem` · `retifica hp` · `fenix cabeçotes` · `nr embreagem` · `totô` · `catedral turbos` · `autoglass` (já no grupo 1)
A lista cresce a cada mês. Se a decisão for não anunciar para nome de outra empresa, vale revisar os termos toda semana, porque a exclusão é sempre posterior ao gasto.

**Não negativar:**
- "oficina marrone": provável busca pela própria marca;
- "troca de óleo do câmbio preço": serviço interno;
- "oficina honda carros": marca de carro, não de concorrente.

## Aprovações necessárias (Jonas)
1. Texto dos anúncios (seção 5, itens 1 a 3).
2. Faixa de programação (OQ-33).
3. Negativas do grupo 1. Grupos 2 e 3 após as respostas.
4. Estratégia para busca pelo nome de outra empresa (D4).
