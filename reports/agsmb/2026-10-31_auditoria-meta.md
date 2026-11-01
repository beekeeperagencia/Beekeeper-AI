# Relatório de auditoria: AGSMB / IGDM · Meta Ads · 01/10/2026 a 30/10/2026

> Gerado em 31/10/2026 (rascunho de `scripts/bk.py auditar-meta`, completado na análise) · Atualizado em 01/11/2026 (seção 10) · Status: aguardando revisão do Jonas
> Piloto da Fase 3 (D-008). Dados reais do cliente: não circular fora da tarefa deste cliente.
> Escopo pedido: setembro e outubro. **Setembro não chegou**: este relatório cobre só outubro, sem comparação de período (decisão do Jonas, 31/10/2026).
> **Atualização 01/11/2026:** a visão geral da conta no Gerenciador mostra **61 conversas** em outubro (contagem do Jonas). Os exports somam 41 e cobrem só os 2 conjuntos atuais. Por isso, os totais das seções 3 a 5 (R$ 507,66, 38 conversas, 34% do teto) valem **para esses 2 conjuntos, não para a conta**. Reconciliação na seção 10.

## 1. Escopo
- Cliente: AGSMB / IGDM · Canal: Meta Ads · Nível: anúncio, com detalhamento por idade
- Período: 01/10/2026 a 30/10/2026 (30 dias) · Data de extração: 31/10/2026
- Conta: "CONTA-AGSMB-01" (nome original do arquivo). Se esta conta é a única que rodou para a AGSMB em outubro: **a validar** (o cadastro prevê o novo consultor num BM próprio da AGSMB).

## 2. Fonte e limitações
- Origem: `inbox/agsmb_export-meta_2026-10-31.csv` (export manual, F-003) · Moeda: BRL · Decimal: ponto.
- 30 linhas (6 combinações anúncio × conjunto em 5 faixas de idade), consolidadas em 6 linhas por anúncio. A soma das faixas confere com a linha consolidada (R$ 507,66; 21.063 impressões; 38 conversas).
- Resultado de todos os anúncios com entrega relevante: `messaging_conversation_started_7d` (conversa iniciada). Atribuição: clique de 7 dias ou visualização de 1 dia.
- **Premissa a validar:** o Meta deixa "Resultados" e CTR vazios na faixa sem evento. Na consolidação o vazio contou como zero. Conferir no Gerenciador se o total de outubro é **38 conversas e R$ 507,66**.
- Colunas ausentes no export: Nome da campanha, objetivo, Frequência, Cliques no link, Conversas por mensagem iniciadas. Por isso, CTR e CPC de link aparecem como **informados pela plataforma** (não recalculados) e a frequência é impressões ÷ alcance por anúncio.
- Classificações de qualidade, engajamento e conversão: "–" em todas as linhas (não disponível).
- Orçamento do conjunto (R$ 25/dia) é o valor no momento do export; o histórico de alteração no mês não está disponível.
- Amostra pequena: 38 conversas no mês, nenhum anúncio com 30 ou mais. **Toda comparação entre anúncios, conjuntos e idades tem confiança baixa.**
- **Cobertura (01/11/2026):** o export não traz a conta inteira. Cerca de 20 das 61 conversas de outubro no Gerenciador não aparecem em nenhum export (seção 10).

## 3. Métricas

### Os 2 conjuntos exportados (01 a 30/10; não é o total da conta, ver seção 10)
| Métrica | Valor | Fórmula |
|---|---|---|
| Investimento | R$ 507,66 | soma do valor gasto |
| Média diária | R$ 16,92 | 507,66 ÷ 30 |
| Impressões | 21.063 | soma |
| CPM | R$ 24,10 | 507,66 ÷ 21.063 × 1.000 |
| Conversas iniciadas | 38 | soma de Resultados (premissa acima) |
| Custo por conversa | R$ 13,36 | 507,66 ÷ 38 |
| Alcance e frequência da conta | não disponível | alcance não é somável entre anúncios |

### Por conjunto
| Conjunto | Investimento | Impressões | CPM | Conversas | Custo por conversa |
|---|---|---|---|---|---|
| AGSMB - GO/DF- 25-64 - VENDAS | R$ 244,78 | 9.921 | R$ 24,67 | 15 | R$ 16,32 |
| AGSMB - GO/DF- 25-64 - LEADS | R$ 262,88 | 11.142 | R$ 23,59 | 23 | R$ 11,43 |

Os dois conjuntos têm os mesmos 3 vídeos, o mesmo resultado (conversa), lance de menor custo e R$ 25/dia. O LEADS teve edição significativa em 20/10/2026 às 20h24. O VENDAS não tem edição registrada.

### Por anúncio
| Conjunto / anúncio | Investimento | Impressões | Alcance | Frequência | CTR de link (informado) | CPM | Conversas | Custo por conversa |
|---|---|---|---|---|---|---|---|---|
| VENDAS / Vídeo 3 - Prova Visual Prejuízo | R$ 123,06 | 5.050 | 4.242 | 1,19 | 1,01% | R$ 24,37 | 11 | R$ 11,19 |
| VENDAS / Vídeo 1 - A partir de 2,00 | R$ 100,02 | 3.751 | 3.111 | 1,21 | 0,99% | R$ 26,66 | 4 | R$ 25,01 |
| VENDAS / Vídeo 4 - Prova Visual Prejuízo V2 | R$ 21,70 | 1.120 | 1.097 | 1,02 | 0,18% | R$ 19,38 | 0 | não calculável |
| LEADS / Vídeo 4 - Prova Visual Prejuízo V2 | R$ 200,57 | 8.378 | 6.358 | 1,32 | 0,54% | R$ 23,94 | 15 | R$ 13,37 |
| LEADS / Vídeo 1 - A partir de 2,00 | R$ 61,42 | 2.735 | 2.284 | 1,20 | 0,80% | R$ 22,46 | 8 | R$ 7,68 |
| LEADS / Vídeo 3 - Prova Visual Prejuízo | R$ 0,89 | 29 | 26 | 1,12 | sem amostra | sem amostra | 0 | sem entrega |

Somando os dois conjuntos: Vídeo 4 com R$ 222,27 e 15 conversas (R$ 14,82); Vídeo 1 com R$ 161,44 e 12 (R$ 13,45); Vídeo 3 com R$ 123,95 e 11 (R$ 11,27).

### Por idade (todos os anúncios)
| Faixa | Investimento | % do investimento | Impressões | CPM | Conversas | Custo por conversa |
|---|---|---|---|---|---|---|
| 25–34 | R$ 113,70 | 22,4% | 6.398 | R$ 17,77 | 9 | R$ 12,63 |
| 35–44 | R$ 130,26 | 25,7% | 5.767 | R$ 22,59 | 9 | R$ 14,47 |
| 45–54 | R$ 129,47 | 25,5% | 4.890 | R$ 26,48 | 6 | R$ 21,58 |
| 55–64 | R$ 91,80 | 18,1% | 2.835 | R$ 32,38 | 8 | R$ 11,48 |
| 65+ | R$ 42,43 | 8,4% | 1.173 | R$ 36,17 | 6 | R$ 7,07 |

Nenhuma entrega para 18–24. Houve entrega para 65+, faixa fora do "25-64" do nome dos conjuntos.

## 4. Funil real (conversa → orçamento → venda)

**Principal limitação deste relatório:** a AGSMB não usa CRM. Orçamentos e vendas saem das etiquetas do WhatsApp do consultor e **ainda não foram enviados**. Sem eles, não há como dizer se a mídia de outubro vendeu.

| Etapa | Outubro | Fonte | Status |
|---|---|---|---|
| Investimento | R$ 507,66 | export Meta | histórico (export 31/10/2026) |
| Conversas iniciadas (Meta), 2 conjuntos, 01 a 30/10 | 38 | export Meta (F-003) | histórico, premissa a validar |
| Conversas iniciadas (Meta), conta, 01 a 31/10 | 61 | visão geral do Gerenciador (Jonas) | informado pelo Jonas em 01/11/2026; investimento correspondente não disponível |
| Conversas recebidas (etiqueta Novo Lead) | [PREENCHER] | consultor | pendente |
| Orçamento Enviado | [PREENCHER] | consultor | pendente |
| Aguardando Vistoria | [PREENCHER] | consultor | pendente |
| Fechado (vendas) | [PREENCHER] | consultor | pendente |
| Perdido | [PREENCHER] | consultor | pendente |
| Mensalidade média das vendas | [PREENCHER] | consultor | pendente |
| Separação Carro / Moto | [PREENCHER] | consultor | pendente |

Quando os totais chegarem, preencher `reports/agsmb/2026-10-31_funil-outubro_PREENCHER.json` e rodar `py -3 scripts/bk.py funil reports/agsmb/2026-10-31_funil-outubro_PREENCHER.json`. Isso calcula custo por orçamento, custo por venda e as taxas entre etapas.

**Referência para conferir os números do consultor (não é previsão):** aplicando as taxas de 12 a 26/08/2026 (histórico, lead → orçamento 45,5%, orçamento → venda 5,7% com n = 2 vendas, confiança baixa) às 38 conversas, o esperado seria algo perto de 17 orçamentos e 1 venda. Com as 61 da conta, seriam cerca de 28 orçamentos e 1 a 2 vendas. Se o consultor reportar muito menos orçamentos que isso, o primeiro suspeito é o atendimento ou o registro (H3), não a mídia.

Produto de mensalidade: o valor da venda está em mensalidade × permanência (H8). A permanência dos associados é não disponível. Sem ela, custo por venda não se compara com receita.

## 5. Diagnóstico

### Com dados (export de outubro)
1. **O investimento caiu muito, e o volume de conversas caiu junto.** Outubro: R$ 16,92/dia e 38 conversas em 30 dias. Agosto (12 a 26/08, histórico): R$ 76,22/dia e 77 leads em 15 dias. O custo por conversa ficou na mesma faixa (R$ 13,36 em outubro, R$ 14,85 por lead em agosto). A queda de volume vem do investimento, não da eficiência. Ressalva: "lead" de agosto e "conversa iniciada" de outubro podem ter sido contados de formas diferentes. **Suspenso em 01/11/2026:** isto vale só para os 2 conjuntos exportados. A conta teve 61 conversas em outubro, e o investimento total do mês não está disponível.
2. **Os 2 conjuntos gastaram 34% do teto dos orçamentos.** Dois conjuntos de R$ 25/dia por 30 dias dariam até R$ 1.500. O gasto foi R$ 507,66. **Revisto em 01/11/2026:** não é o gasto da conta, e a explicação mais provável está na seção 10 (H-f).
3. **Dois conjuntos disputam o mesmo público com os mesmos criativos.** VENDAS e LEADS: mesma região no nome (GO/DF), mesma faixa (25-64), mesmos 3 vídeos e o mesmo resultado (conversa). O nome "VENDAS" x "LEADS" não corresponde a uma diferença de resultado no export.
4. **A distribuição de verba entre criativos se inverte de um conjunto para o outro.** No VENDAS, o Vídeo 3 levou 50% da verba e teve o menor custo (R$ 11,19, n = 11). No LEADS, o Vídeo 3 praticamente não rodou (R$ 0,89), e o Vídeo 4 levou 76% da verba (R$ 13,37, n = 15).
5. **Vídeo 4 no VENDAS:** 1.120 impressões, CTR de link 0,18% e nenhuma conversa. Abaixo do corte da H2 (CTR 0% com 1.000 impressões), mas é o pior sinal de rejeição da conta. n pequeno.
6. **Vídeo 1 no LEADS tem o menor custo da conta** (R$ 7,68, n = 8), mas recebeu só 23% da verba do conjunto (H7: volume não é qualidade). No VENDAS, o mesmo vídeo custou R$ 25,01 (n = 4). Com n tão baixo, a diferença pode ser ruído.
7. **Frequência entre 1,0 e 1,3** em todos os anúncios. Não há sinal de fadiga (H1), e com um período só não dá para testar piora.
8. **Idade:** o CPM sobe com a idade (R$ 17,77 em 25–34, R$ 36,17 em 65+), mas o custo por conversa não acompanha. 55–64 e 65+ ficaram entre os mais baratos (R$ 11,48 e R$ 7,07). Cada faixa tem 6 a 9 conversas: **confiança baixa, não justifica mudar a segmentação.** A entrega para 65+ (8,4% da verba) não bate com o "25-64" do nome.

### Hipóteses (a confirmar)
- **H-a · gasto abaixo do teto:** o LEADS gastou R$ 262,88, que equivale a cerca de 10,5 dias a R$ 25. Isso é compatível com o conjunto ter começado ou mudado em 20/10, data da edição significativa. O VENDAS gastou o equivalente a cerca de 10 dias. Explicações possíveis: conjunto pausado em parte do mês, orçamento menor antes do valor atual ou subentrega. Para separar, falta a série diária por conjunto.
- **H-b · outra conta:** parte da verba de outubro pode ter rodado em outra conta (novo consultor no BM da AGSMB). Se for o caso, este relatório não mostra a operação inteira.
- **H-c · sobreposição:** os dois conjuntos competem no mesmo leilão pelo mesmo público. Isso fragmenta o aprendizado (38 conversas divididas em 2 conjuntos e 6 anúncios) e pode encarecer a entrega.
- **H-d · segmentação de idade:** a entrega para 65+ indica que a idade foi ampliada (público Advantage+ ou alteração), ou que o nome do conjunto está desatualizado.
- **H-e · criativo:** o Vídeo 3 é a referência histórica (as 2 vendas de agosto vieram dele, histórico, n = 2). Em outubro, onde rodou, teve o menor custo por conversa. A falta de entrega dele no LEADS foi decisão do algoritmo, e não prova que é pior.

### Resultado testado
- Nenhum. Este relatório não testou nada na conta.

## 6. Ações (nada foi alterado na conta; tudo depende da sua aprovação)
- **Manter:** os dois conjuntos e os 3 vídeos como estão até chegarem os dados do consultor. Com n < 30 por anúncio, pausar agora seria decidir no escuro.
- **Dados que faltam (primeiro item):**
  0. **(01/11/2026, antes de tudo)** Export de 01 a 31/10 nos níveis campanha e conjunto, **sem filtro de veiculação** (inclusive pausadas e excluídas), com detalhamento por dia e as colunas Valor gasto, Resultados e Conversas por mensagem iniciadas. E o valor gasto que aparece na visão geral da conta, ao lado das 61 conversas.
  1. Totais de outubro do consultor por etiqueta (tabela da seção 4). Se possível, separados por semana: a semana de 20/10 em diante ajuda a testar a H-a.
  2. Export de setembro no mesmo formato, até 15/11/2026 (D-008).
  3. Série diária de outubro por conjunto (detalhamento por dia), para explicar o gasto de 34% do teto.
  4. Confirmar se houve outra conta ou BM rodando para a AGSMB em outubro (H-b).
  5. Nos próximos exports, incluir as colunas: Nome da campanha, Objetivo, Frequência, Cliques no link e Conversas por mensagem iniciadas. Fazer um export sem detalhamento e outro com idade, separados.
- **Corrigir (instrumentação):** para ligar venda a criativo, cada anúncio pode usar uma mensagem pré-preenchida diferente no WhatsApp (ex.: citando o vídeo). O consultor etiqueta pela mensagem. Sem isso, a pergunta "qual vídeo vende" não tem resposta.
- **Testar (após os dados do consultor e com aprovação):**
  - Se o funil confirmar que os dois conjuntos geram orçamento parecido, juntar o aprendizado num conjunto só: **duplicar** o de melhor resultado e pausar o outro, sem editar o que tem histórico (H6).
  - Dar ao Vídeo 3 entrega própria (conjunto ou teste A/B), já que no LEADS ele não rodou.
- **Pausar somente após aprovação:** Vídeo 4 no conjunto VENDAS, se o próximo período repetir CTR de link abaixo de 0,3% com mais de 1.000 impressões e nenhuma conversa. (01/11/2026: com o dia 31, o Vídeo 4 no VENDAS teve 1 conversa em 1.448 impressões. O critério não se aplicou em outubro.)
- **Decisão de verba (sua e do IGDM):** o custo por conversa está estável. Se a meta de volume do contrato for parecida com a de agosto, o gargalo de outubro é investimento, não criativo. Antes de aumentar, vale ver o funil do consultor.

## 7. Ordem de implementação
1. Conferir no Gerenciador os totais (38 conversas, R$ 507,66) e se há outra conta. Leva minutos e valida a base inteira. **01/11/2026:** conferido, e não bate (61 na conta). Próximo passo: o export sem filtro do item 0 da seção 6.
2. Pedir ao consultor os totais por etiqueta e preencher o JSON do funil.
3. Exportar setembro e a série diária de outubro e rodar a auditoria comparativa.
4. Decidir sobre verba e estrutura de conjuntos com o funil na mão.
5. Instrumentar a mensagem por anúncio na próxima subida de criativo.

## 8. Validação
- **Base de dados válida:** os totais do Gerenciador batem com 38 conversas e R$ 507,66. Se não baterem, a premissa "vazio = zero" cai e o parser precisa de ajuste. **01/11/2026:** não bateram (61). Uma diferença de cerca de 20 conversas é grande demais para vir de células vazias. O mais provável é que os exports cubram só parte da conta (seção 10). A premissa continua a validar.
- **Funil:** com os totais do consultor, a taxa conversa → orçamento perto dos 45% de agosto indica atendimento estável. Muito abaixo disso, auditar o atendimento antes da mídia (H3).
- **Teste de conjunto único:** sucesso = custo por orçamento menor ou igual ao atual, com pelo menos 30 conversas no período do teste. No investimento de outubro, isso leva cerca de 3 a 4 semanas. Parar se o custo por conversa passar de 1,5 vez o atual por 7 dias seguidos com verba igual.
- **Janela mínima:** proporcional ao volume. Com cerca de 1,3 conversa por dia, nenhuma conclusão por anúncio sai em menos de 3 semanas.

## 9. Compliance
- Seção "Proteção veicular" da compliance-matrix conferida. Este relatório trata o produto como proteção patrimonial mutualista e não faz alegação de benefício.
- **Atenção:** o Vídeo 1 se chama "A partir de 2,00". Se o criativo anuncia um valor, a matriz exige confirmar a vigência do preço com o cliente. O criativo não foi visto nesta auditoria: **a validar.**
- Nenhum dado pessoal de lead no export nem neste relatório. Nenhum dado de outro cliente usado.

## 10. Atualização de 01/11/2026: outubro completo e reconciliação 38 x 61

### Fonte nova
- `inbox/agsmb_export-meta_2026-11-01.csv` (F-004), de 01 a 31/10/2026, nível anúncio, sem detalhamento. Chegou como `agsmb_export-meta_2026-10-01-a-31.csv.csv` e foi renomeado na triagem.
- **Cobertura: só o conjunto VENDAS** (3 anúncios). O conjunto LEADS não está no arquivo. Também faltam CTR, cliques no link, frequência e nome da campanha.
- Indicador de resultado igual ao do F-003 (`messaging_conversation_started_7d`, clique de 7 dias ou visualização de 1 dia). Nenhuma célula vazia em Resultados.

### VENDAS: 01 a 30/10 (F-003) x 01 a 31/10 (F-004)
| Anúncio | Investimento 01–30 | Investimento 01–31 | Diferença | Conversas 01–30 | Conversas 01–31 | Diferença |
|---|---|---|---|---|---|---|
| Vídeo 3 - Prova Visual Prejuízo | R$ 123,06 | R$ 141,59 | +R$ 18,53 | 11 | 13 | +2 |
| Vídeo 4 - Prova Visual Prejuízo V2 | R$ 21,70 | R$ 28,47 | +R$ 6,77 | 0 | 1 | +1 |
| Vídeo 1 - A partir de 2,00 | R$ 100,02 | R$ 100,52 | +R$ 0,50 | 4 | 4 | 0 |
| **Total VENDAS** | R$ 244,78 | R$ 270,58 | +R$ 25,80 | 15 | 18 | +3 |

De 01 a 31/10, o VENDAS teve 11.182 impressões (+1.261), CPM de R$ 24,20 (270,58 ÷ 11.182 × 1.000) e custo por conversa de R$ 15,03 (270,58 ÷ 18). A frequência por anúncio ficou em 1,18 (Vídeo 3), 1,01 (Vídeo 4) e 1,21 (Vídeo 1).
A diferença entre os dois arquivos deve ser, na maior parte, o dia 31/10. Ressalva: o F-003 veio aberto por idade e o F-004 não. Se o detalhamento por idade deixou de fora entrega sem idade conhecida, parte da diferença vem disso, e estes arquivos não permitem separar as duas causas.

### Reconciliação
| Item | Conversas | Fonte |
|---|---|---|
| VENDAS, 01 a 31/10 | 18 | F-004 |
| LEADS, 01 a 30/10 | 23 | F-003 |
| LEADS, 31/10 | não disponível | não exportado |
| Soma nos exports | 41 + LEADS em 31/10 | |
| Conta, outubro inteiro (visão geral do Gerenciador) | 61 | Jonas, 01/11/2026 |
| **Sem origem nos exports** | **20 menos o LEADS em 31/10** | se o LEADS rodou só de 20 a 30/10, foram cerca de 2 por dia (estimativa) |

| Causa testada | Quanto explica | Avaliação |
|---|---|---|
| Período (falta do dia 31/10 no F-003) | +3 no VENDAS; LEADS não exportado, provavelmente cerca de 2 | explica parte pequena |
| Detalhamento por idade | não mensurável com estes arquivos | não chega a 20 conversas, um terço do total |
| Tipo de resultado ou atribuição | o indicador é o mesmo nos dois exports | **a validar:** qual coluna e qual atribuição a visão geral da conta mostra |
| Orgânico | o Gerenciador de Anúncios só conta resultado de anúncio | descartado para o número de 61 |
| Outra conta ou BM (H-b) | o 61 foi contado nesta conta | não explica a diferença (continua aberta para o total da operação) |
| **Outras campanhas ou conjuntos nesta conta, fora dos exports** | até 20 | **mais provável (H-f)** |

### H-f · outras campanhas ou conjuntos antes de 20/10 (hipótese, a confirmar)
- Se a diferença entre os arquivos for o dia 31/10, o VENDAS gastou R$ 25,80 num dia, ou seja, o orçamento cheio. Rodando a R$ 25 o mês todo, teria gastado cerca de R$ 775, mas gastou R$ 270,58, o equivalente a uns 10,8 dias. O LEADS gastou o equivalente a 10,5 dias e teve edição significativa em 20/10.
- Você informou que as campanhas rodaram todos os dias de outubro. Isso só é compatível com os 2 conjuntos terem orçamento cheio apenas nos últimos 11 ou 12 dias se, antes de cerca de 20/10, as conversas vieram de outra campanha ou conjunto (pausado, excluído ou fora do filtro do export). A alternativa é os conjuntos terem rodado com orçamento menor no começo do mês. Essa alternativa explica o gasto, mas não as 20 conversas faltantes.
- O F-004 trouxe só o VENDAS, o que mostra que o export depende do que está selecionado ou filtrado na tela. O F-003 pode ter tido o mesmo corte.
- Ordem de grandeza (estimativa, não dado): 20 conversas no custo médio dos 2 conjuntos (R$ 13,36) dão cerca de R$ 270. Somando o VENDAS de 01 a 31/10 (R$ 270,58), o LEADS de 01 a 30/10 (R$ 262,88), cerca de R$ 25 do LEADS em 31/10 e esses R$ 270, o total fica em torno de R$ 830. Se a visão geral mostrar um gasto entre R$ 800 e R$ 850 no mês, a H-f fica bem apoiada.
- **Teste:** export do item 0 da seção 6 (campanha e conjunto, sem filtro de veiculação, por dia).

### O que muda nas conclusões
- **Diagnóstico 1 (queda de investimento) e 2 (34% do teto):** suspensos até haver o gasto total da conta.
- **Custo por conversa da conta:** não disponível. R$ 13,36 vale para os 2 conjuntos (01 a 30/10), e R$ 15,03 para o VENDAS (01 a 31/10).
- **Funil:** a referência de agosto aplicada às 61 conversas dá cerca de 28 orçamentos e 1 a 2 vendas (seção 4).
- **Ações:** manter os conjuntos, instrumentar a mensagem por anúncio e o teste de conjunto único continuam valendo. A decisão de verba espera o total da conta. A regra de pausa do Vídeo 4 não se aplicou em outubro (1 conversa).
