# Relatório de auditoria: AGSMB / IGDM · Meta Ads · outubro/2026 (veiculação a partir de cerca de 20/10)

> Gerado em 31/10/2026 (rascunho de `scripts/bk.py auditar-meta`, completado na análise) · Revisto em 01/11/2026 · Status: aguardando revisão do Jonas
> Piloto da Fase 3 (D-008). Dados reais do cliente: não circular fora da tarefa deste cliente.
> Escopo pedido: setembro e outubro. **Setembro não chegou**: este relatório cobre só outubro, sem comparação de período (decisão do Jonas, 31/10/2026).
> **Base do mês:** 41 conversas e R$ 548,65, confirmados pelo Jonas no Gerenciador em 01/11/2026.
> **Período de veiculação:** as campanhas começaram por volta de 20/10, e não em 01/10 (correção do Jonas, 01/11/2026). Isso dá cerca de **11 dias de veiculação**. A data exata ainda precisa ser confirmada na coluna "Início" do Gerenciador: **a validar**. Todas as taxas por dia deste relatório usam 11 dias.

## 1. Escopo
- Cliente: AGSMB / IGDM · Canal: Meta Ads · Nível: anúncio (detalhe por idade só no F-003)
- Período do relatório: 01 a 31/10/2026 · Veiculação: cerca de 20 a 31/10 (11 dias, a validar)
- Conta: "CONTA-AGSMB-01" (nome original do arquivo). Se esta conta é a única que rodou para a AGSMB em outubro: **a validar** (o cadastro prevê o novo consultor num BM próprio da AGSMB).

## 2. Fonte e limitações
- **Base da conta:** visão geral do Gerenciador, 01 a 31/10, confirmada pelo Jonas em 01/11/2026.
- **F-003:** `agsmb_export-meta_2026-10-31.csv`, 01 a 30/10, nível anúncio por faixa de idade. São 6 combinações anúncio × conjunto: R$ 507,66, 21.063 impressões e 38 conversas.
- **F-004 e F-005:** `agsmb_export-meta_2026-11-01.csv`, 01 a 31/10, nível anúncio, sem detalhamento. **Só o conjunto VENDAS.** O F-005 chegou descrito como "7 anúncios", mas o conteúdo é igual ao do F-004 (OQ-31).
- **LEADS em 31/10:** não exportado. Derivado da base: **R$ 15,19 e 0 conversas**. Não há como dividir esse valor por anúncio.
- **Início da veiculação:** nenhum export traz a data de início das campanhas ou dos conjuntos. "Início dos relatórios" é o início do período pedido no export, não da campanha. O dado veio do Jonas.
  - Os números são compatíveis com a correção: cada conjunto gastou o equivalente a 10,8 e 11,1 dias de R$ 25.
  - O LEADS teve edição significativa em 20/10 às 20h24.
- **Resultado:** `messaging_conversation_started_7d` (conversa iniciada). Atribuição: clique de 7 dias ou visualização de 1 dia.
- **Colunas ausentes:** Nome da campanha, Início, Objetivo, Frequência, Cliques no link e Conversas por mensagem iniciadas. CTR de link aparece como informado pela plataforma e só existe no F-003.
- **Amostra pequena:** 41 conversas, e nenhum anúncio chegou a 30. **Toda comparação entre anúncios, conjuntos e idades tem confiança baixa.**

## 3. Métricas

### Conta (base confirmada, 11 dias de veiculação)
| Métrica | Valor | Fórmula |
|---|---|---|
| Investimento | R$ 548,65 | Gerenciador (Jonas) |
| Conversas iniciadas | 41 | Gerenciador (Jonas) |
| Custo por conversa | R$ 13,38 | 548,65 ÷ 41 |
| Gasto por dia de veiculação | R$ 49,88 | 548,65 ÷ 11 (orçamento somado: R$ 50) |
| Conversas por dia de veiculação | 3,7 | 41 ÷ 11 |
| Conversas por semana (ritmo) | 26 | 3,73 × 7 |

**Não houve subentrega:** a conta gastou praticamente o orçamento cheio nos dias em que rodou.

### Por conjunto (01 a 31/10)
| Conjunto | Investimento | Gasto por dia | Conversas | Conversas por dia | Conversas por semana | Custo por conversa | Fonte |
|---|---|---|---|---|---|---|---|
| AGSMB - GO/DF- 25-64 - VENDAS | R$ 270,58 | R$ 24,60 | 18 | 1,6 | 11,5 | R$ 15,03 | F-004 |
| AGSMB - GO/DF- 25-64 - LEADS | R$ 278,07 | R$ 25,28 | 23 | 2,1 | 14,6 | R$ 12,09 | derivado: base − VENDAS |

Os dois conjuntos têm o mesmo público no nome (GO/DF, 25-64), os mesmos 3 vídeos, o mesmo resultado (conversa), lance de menor custo e R$ 25/dia.

### Por anúncio, 01 a 30/10 (F-003)
| Conjunto / anúncio | Investimento | % da verba do conjunto | Impressões | Frequência | CTR de link (informado) | Conversas | Custo por conversa |
|---|---|---|---|---|---|---|---|
| VENDAS / Vídeo 3 - Prova Visual Prejuízo | R$ 123,06 | 50% | 5.050 | 1,19 | 1,01% | 11 | R$ 11,19 |
| VENDAS / Vídeo 1 - A partir de 2,00 | R$ 100,02 | 41% | 3.751 | 1,21 | 0,99% | 4 | R$ 25,01 |
| VENDAS / Vídeo 4 - Prova Visual Prejuízo V2 | R$ 21,70 | 9% | 1.120 | 1,02 | 0,18% | 0 | não calculável |
| LEADS / Vídeo 4 - Prova Visual Prejuízo V2 | R$ 200,57 | 76% | 8.378 | 1,32 | 0,54% | 15 | R$ 13,37 |
| LEADS / Vídeo 1 - A partir de 2,00 | R$ 61,42 | 23% | 2.735 | 1,20 | 0,80% | 8 | R$ 7,68 |
| LEADS / Vídeo 3 - Prova Visual Prejuízo | R$ 0,89 | 0,3% | 29 | 1,12 | sem amostra | 0 | sem entrega |

### VENDAS, 01 a 31/10 (F-004)
| Anúncio | Investimento | % da verba | Impressões | Frequência | Conversas | Custo por conversa |
|---|---|---|---|---|---|---|
| Vídeo 3 - Prova Visual Prejuízo | R$ 141,59 | 52% | 5.978 | 1,18 | 13 | R$ 10,89 |
| Vídeo 1 - A partir de 2,00 | R$ 100,52 | 37% | 3.756 | 1,21 | 4 | R$ 25,13 |
| Vídeo 4 - Prova Visual Prejuízo V2 | R$ 28,47 | 11% | 1.448 | 1,01 | 1 | R$ 28,47 |

### Por vídeo (VENDAS de 01 a 31/10 + LEADS de 01 a 30/10; os R$ 15,19 do LEADS em 31/10 não entram)
| Vídeo | Investimento | Conversas | Custo por conversa | Variação entre conjuntos |
|---|---|---|---|---|
| Vídeo 3 - Prova Visual Prejuízo | R$ 142,48 | 13 | R$ 10,96 | só rodou no VENDAS |
| Vídeo 1 - A partir de 2,00 | R$ 161,94 | 12 | R$ 13,50 | R$ 7,68 (LEADS, n = 8) a R$ 25,13 (VENDAS, n = 4) |
| Vídeo 4 - Prova Visual Prejuízo V2 | R$ 229,04 | 16 | R$ 14,32 | R$ 13,37 (LEADS, n = 15) a R$ 28,47 (VENDAS, n = 1) |
| Conceito "prova visual de prejuízo" (Vídeos 3 e 4) | R$ 371,52 | 29 | R$ 12,81 | 71% das conversas |

### Por idade, 01 a 30/10 (todos os anúncios, F-003)
| Faixa | Investimento | % do investimento | CPM | Conversas | Custo por conversa |
|---|---|---|---|---|---|
| 25–34 | R$ 113,70 | 22,4% | R$ 17,77 | 9 | R$ 12,63 |
| 35–44 | R$ 130,26 | 25,7% | R$ 22,59 | 9 | R$ 14,47 |
| 45–54 | R$ 129,47 | 25,5% | R$ 26,48 | 6 | R$ 21,58 |
| 55–64 | R$ 91,80 | 18,1% | R$ 32,38 | 8 | R$ 11,48 |
| 65+ | R$ 42,43 | 8,4% | R$ 36,17 | 6 | R$ 7,07 |

Nenhuma entrega para 18–24. Houve entrega para 65+, faixa fora do "25-64" do nome dos conjuntos.

## 4. Funil real (conversa → orçamento → venda)

**Principal limitação deste relatório:** a AGSMB não usa CRM. Orçamentos e vendas saem das etiquetas do WhatsApp do consultor e **ainda não foram enviados**. Sem eles, não há como dizer se a mídia de outubro vendeu.

| Etapa | Outubro (cerca de 20 a 31/10) | Fonte | Status |
|---|---|---|---|
| Investimento | R$ 548,65 | Gerenciador | confirmado (Jonas, 01/11/2026) |
| Conversas iniciadas (Meta) | 41 | Gerenciador | confirmado (Jonas, 01/11/2026) |
| Conversas recebidas (etiqueta Novo Lead) | [PREENCHER] | consultor | pendente |
| Orçamento Enviado | [PREENCHER] | consultor | pendente |
| Aguardando Vistoria | [PREENCHER] | consultor | pendente |
| Fechado (vendas) | [PREENCHER] | consultor | pendente |
| Perdido | [PREENCHER] | consultor | pendente |
| Mensalidade média das vendas | [PREENCHER] | consultor | pendente |
| Separação Carro / Moto | [PREENCHER] | consultor | pendente |

Quando os totais chegarem, preencher `reports/agsmb/2026-10-31_funil-outubro_PREENCHER.json` e rodar `py -3 scripts/bk.py funil reports/agsmb/2026-10-31_funil-outubro_PREENCHER.json`.

**Referência para conferir os números do consultor (não é previsão):** as taxas de 12 a 26/08/2026 são histórico, com confiança baixa (lead → orçamento 45,5%; orçamento → venda 5,7%, com n = 2 vendas). Aplicadas às 41 conversas, dão algo perto de 19 orçamentos e 1 venda. Se o consultor reportar muito menos orçamentos que isso, o primeiro suspeito é o atendimento ou o registro (H3), não a mídia.

Produto de mensalidade: o valor da venda está em mensalidade × permanência (H8). A permanência dos associados é não disponível. Sem ela, custo por venda não se compara com receita.

## 5. Diagnóstico

### Com dados
1. **O volume baixo de outubro vem dos dias de veiculação, não da eficiência.** Foram 41 conversas em cerca de 11 dias, ou 3,7 por dia, a R$ 13,38. Agosto (12 a 26/08, histórico) teve 5,1 leads por dia, a R$ 14,85, com R$ 76,22/dia. Comparando por dia de veiculação, outubro gastou 35% menos por dia, e o custo por conversa ficou na mesma faixa. Ressalva: o "lead" de agosto e a "conversa iniciada" de outubro podem ter sido contados de formas diferentes.
2. **Diagnóstico principal: estrutura.** Dois conjuntos idênticos dividem um orçamento pequeno e o aprendizado.
   - Mesmo público no nome, mesmos 3 vídeos, mesmo resultado e mesmo lance. O nome "VENDAS" x "LEADS" não corresponde a nenhuma diferença.
   - Cada conjunto recebe 1,6 (VENDAS) e 2,1 (LEADS) conversas por dia, ou 11 a 15 por semana. A referência da Meta para sair da fase de aprendizado é de cerca de 50 eventos de otimização por conjunto em 7 dias (a confirmar na documentação vigente). Os dois conjuntos ficam muito abaixo disso, e ainda disputam o mesmo leilão (H-c).
3. **O algoritmo escolheu uma versão da prova visual por conjunto e quase zerou a outra.**
   - No VENDAS (01 a 31/10), o Vídeo 3 levou 52% da verba e o Vídeo 4, 11%.
   - No LEADS (01 a 30/10), o Vídeo 4 levou 76% e o Vídeo 3, 0,3% (R$ 0,89).
   - O Vídeo 1 rodou nos dois conjuntos, com 37% e 23% da verba.
4. **Os vídeos ficam próximos em custo no total do mês:** R$ 10,96 (Vídeo 3), R$ 13,50 (Vídeo 1) e R$ 14,32 (Vídeo 4), com n de 12 a 16 cada.
   - Dentro de cada conjunto a variação é grande e com n muito baixo. O Vídeo 1 custou R$ 7,68 no LEADS (n = 8) e R$ 25,13 no VENDAS (n = 4), justamente onde recebeu mais verba.
   - O custo por conversa não separa os vídeos. A diferença que importa (venda) não está medida.
5. **A "prova visual de prejuízo" (Vídeos 3 e 4) gerou 71% das conversas** (29 de 41), com 70% da verba atribuível.
6. **Frequência entre 1,0 e 1,3** em todos os anúncios. Não há sinal de fadiga (H1), como esperado em 11 dias.
7. **Idade (01 a 30/10):** o CPM sobe com a idade, mas o custo por conversa não acompanha. Cada faixa tem 6 a 9 conversas: **confiança baixa, não justifica mudar a segmentação.** A entrega para 65+ (8,4% da verba) não bate com o "25-64" do nome.

### Hipóteses (a confirmar)
- **H-b · outra conta:** parte da operação pode ter rodado em outra conta (novo consultor no BM da AGSMB). A base de 41 conversas vale para esta conta.
- **H-c · sobreposição:** os dois conjuntos competem no mesmo leilão pelo mesmo público, o que fragmenta o aprendizado e pode encarecer a entrega. A consolidação (ação 1) testa isso.
- **H-d · segmentação de idade:** a entrega para 65+ indica que a idade foi ampliada (público Advantage+ ou alteração), ou que o nome do conjunto está desatualizado.
- **H-e · Vídeo 3 x Vídeo 4:** as 2 vendas de agosto vieram do Vídeo 3 (histórico, n = 2). Em outubro, o algoritmo tratou os dois como intercambiáveis. Se eles diferem em venda, só a instrumentação (ação 2) mostra.
- Hipóteses retiradas em 01/11/2026: **H-a** (gasto abaixo do teto e subentrega), porque as campanhas rodaram cerca de 11 dias com orçamento cheio; **H-f** (campanhas fora dos exports), porque a contagem de 61 conversas foi descartada.

### Resultado testado
- Nenhum. Este relatório não testou nada na conta.

## 6. Ações (nada foi alterado na conta; tudo depende da sua aprovação)
1. **Consolidar em 1 conjunto de R$ 50/dia com os 3 vídeos.**
   - **Duplicar** um dos conjuntos atuais, sem editar o original (H6). Como os dois são iguais, a escolha pesa pouco; o LEADS teve mais conversas (23 contra 18).
   - Na cópia: orçamento de R$ 50/dia e os 3 vídeos ativos.
   - **Pausar os dois originais ao mesmo tempo.** Se um ficar ativo, a cópia volta a disputar o mesmo leilão.
   - O que esperar: cerca de 26 conversas por semana no ritmo atual, ainda abaixo da referência de saída do aprendizado. A consolidação dobra o sinal por conjunto, mas não garante sair da fase de aprendizado com este orçamento. A cópia começa o aprendizado do zero: avaliar só depois de 7 dias.
   - O algoritmo provavelmente vai concentrar de novo numa das duas versões da prova visual. Isso é aceitável, porque é o mesmo conceito.
   - **Antes de subir:**
     - Confirmar a vigência do preço do Vídeo 1 ("A partir de 2,00"), que volta ao ar na cópia. A compliance-matrix exige isso (OQ-30).
     - Decidir se a idade da cópia fica como está, com entrega em 65+ (H-d). Os dados não pedem mudança.
2. **Mensagem pré-preenchida diferente por vídeo**, configurada já na cópia, que é o momento natural de subir anúncios novos. O consultor etiqueta a conversa pela mensagem. Sem isso, a pergunta "qual vídeo vende" não tem resposta, e o custo por conversa já mostrou que não separa os vídeos.
3. **Funil semanal do consultor até 31/12/2026 (fim do contrato).**
   - Toda semana, os totais por etiqueta: Novo Lead, Orçamento Enviado, Aguardando Vistoria, Fechado, Perdido, Carro/Moto e mensalidade média das vendas. Depois da ação 2, também por vídeo.
   - A primeira entrega são os totais de outubro (seção 4). Cada semana vira um JSON e passa pelo `bk.py funil`.
   - Até 31/12 são cerca de 8 semanas. Com 26 conversas por semana e a taxa de agosto (5,7%, n = 2), o esperado é perto de 0,7 venda por semana, ou cerca de 5 até 31/12 (estimativa, confiança baixa). É pouco para concluir por vídeo antes do fim do contrato, mas o bastante para medir conversa → orçamento.

Seguem valendo:
- **Pausar somente após aprovação:** Vídeo 4 no VENDAS, se repetir CTR de link abaixo de 0,3% com mais de 1.000 impressões e nenhuma conversa. Em outubro o critério não se aplicou (1 conversa). Com a consolidação, a regra passa para o conjunto novo.
- **Dados que faltam:** export de setembro até 15/11/2026 (D-008), se houve veiculação em setembro; confirmar outra conta ou BM (H-b); nos próximos exports, as colunas Nome da campanha, **Início**, Frequência, Cliques no link e Conversas por mensagem iniciadas, com todos os conjuntos.
- **Decisão de verba (sua e do IGDM):** o custo por conversa está estável. Rever a verba com 2 ou 3 semanas de funil.

## 7. Ordem de implementação
1. Confirmar no Gerenciador a data de início (coluna "Início") dos 2 conjuntos.
2. Confirmar a vigência do preço do Vídeo 1 (OQ-30).
3. Duplicar, configurar a cópia com R$ 50/dia, 3 vídeos e mensagens diferentes por vídeo, e pausar os 2 originais (aprovação do Jonas; execução na conta é externa).
4. Pedir ao consultor os totais de outubro e combinar a entrega semanal até 31/12.
5. Avaliar a cópia depois de 7 dias e de novo com 30 conversas.

## 8. Validação
- **Base de dados:** validada. A base do Gerenciador fecha com F-003 + F-004 + LEADS em 31/10 (seção 10).
- **Período de veiculação:** a coluna "Início" mostra cerca de 20/10 nos 2 conjuntos. Se mostrar outra data, refazer as taxas por dia.
- **Consolidação:** sucesso = custo por conversa até R$ 13,38 e, com o funil, custo por orçamento menor ou igual ao de outubro, com pelo menos 30 conversas. No ritmo de 3,7 por dia, isso leva cerca de 8 dias, mais os 7 de aprendizado. Parar e voltar a discutir se o custo por conversa passar de R$ 20 (1,5 vez o atual) por 7 dias seguidos depois do aprendizado, com verba igual.
- **Funil:** uma taxa conversa → orçamento perto dos 45% de agosto indica atendimento estável. Muito abaixo disso, auditar o atendimento antes da mídia (H3).
- **Janela mínima por vídeo:** cerca de 30 conversas por vídeo. Com 3 vídeos e 26 conversas por semana, leva 3 a 4 semanas.

## 9. Compliance
- Seção "Proteção veicular" da compliance-matrix conferida. Este relatório trata o produto como proteção patrimonial mutualista e não faz alegação de benefício.
- **Atenção:** o Vídeo 1 se chama "A partir de 2,00". Se o criativo anuncia um valor, a matriz exige confirmar a vigência do preço com o cliente antes de voltar a veicular (ação 1). O criativo não foi visto nesta auditoria: **a validar** (OQ-30).
- Nenhum dado pessoal de lead nos exports nem neste relatório. Nenhum dado de outro cliente usado.

## 10. Reconciliação da base e correções (01/11/2026)
| Item | Investimento | Conversas | Fonte |
|---|---|---|---|
| VENDAS, 01 a 31/10 | R$ 270,58 | 18 | F-004/F-005 |
| LEADS, 01 a 30/10 | R$ 262,88 | 23 | F-003 |
| LEADS, 31/10 | R$ 15,19 | 0 | derivado (base − linhas acima) |
| **Conta, outubro** | **R$ 548,65** | **41** | Gerenciador, confirmado pelo Jonas |

Correções de premissa ao longo de 01/11/2026:
- Uma contagem de 61 conversas levou à H-f (campanhas fora dos exports). A contagem foi descartada pelo Jonas, e a H-f também.
- A premissa "rodou todos os dias de outubro" levou à H-a (gasto em 35% do teto, possível subentrega). O Jonas corrigiu: a veiculação começou por volta de 20/10. A H-a e a recomendação de investigar o histórico de orçamento foram retiradas, e as taxas foram refeitas com 11 dias.
- Lição promovida a playbook (H11 em `knowledge/playbooks/heuristicas-auditoria.md`): antes de concluir subentrega ou calcular gasto por dia, confirmar a data de início e os dias com veiculação.
