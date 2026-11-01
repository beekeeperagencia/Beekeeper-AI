# Relatório de auditoria: AGSMB / IGDM · Meta Ads · outubro/2026

> Gerado em 31/10/2026 (rascunho de `scripts/bk.py auditar-meta`, completado na análise) · Revisto em 01/11/2026 · Status: aguardando revisão do Jonas
> Piloto da Fase 3 (D-008). Dados reais do cliente: não circular fora da tarefa deste cliente.
> Escopo pedido: setembro e outubro. **Setembro não chegou**: este relatório cobre só outubro, sem comparação de período (decisão do Jonas, 31/10/2026).
> **Base do mês (01 a 31/10):** 41 conversas e R$ 548,65, **confirmados pelo Jonas no Gerenciador em 01/11/2026**. A contagem de 61 conversas foi descartada (erro, Jonas). O detalhe por anúncio e por idade é de 01 a 30/10 (F-003). Para 01 a 31/10, só o conjunto VENDAS veio em export (F-004/F-005).

## 1. Escopo
- Cliente: AGSMB / IGDM · Canal: Meta Ads · Nível: anúncio (detalhe por idade só em 01 a 30/10)
- Período: 01/10/2026 a 31/10/2026 (base da conta) · detalhe por anúncio e idade: 01 a 30/10
- Conta: "CONTA-AGSMB-01" (nome original do arquivo). Se esta conta é a única que rodou para a AGSMB em outubro: **a validar** (o cadastro prevê o novo consultor num BM próprio da AGSMB).

## 2. Fonte e limitações
- **Base da conta:** visão geral do Gerenciador, 01 a 31/10, informada e confirmada pelo Jonas em 01/11/2026.
- **F-003:** `agsmb_export-meta_2026-10-31.csv`, 01 a 30/10, nível anúncio por faixa de idade. Tem 30 linhas (6 combinações anúncio × conjunto, em 5 faixas), consolidadas em 6 linhas por anúncio: R$ 507,66, 21.063 impressões e 38 conversas.
- **F-004 e F-005:** `agsmb_export-meta_2026-11-01.csv`, 01 a 31/10, nível anúncio, sem detalhamento. **Só o conjunto VENDAS** (3 anúncios). O F-005 chegou como "completo, 7 anúncios", mas o conteúdo é igual ao do F-004, com as mesmas 3 linhas.
- **LEADS em 31/10:** não exportado. Derivado da base: R$ 548,65 − R$ 270,58 (VENDAS) − R$ 262,88 (LEADS de 01 a 30/10) = **R$ 15,19 e 0 conversas**. Não há como dividir esse valor por anúncio.
- **Reconciliação:** as 3 fontes fecham entre si (seção 10). Isso apoia a premissa "vazio = zero" usada no F-003.
- Resultado: `messaging_conversation_started_7d` (conversa iniciada). Atribuição: clique de 7 dias ou visualização de 1 dia. Moeda BRL, decimal com ponto.
- **Colunas ausentes:** Nome da campanha, Objetivo, Frequência, Cliques no link e Conversas por mensagem iniciadas. CTR e CPC de link aparecem como **informados pela plataforma** e só existem no F-003. A frequência é impressões ÷ alcance por anúncio.
- **Classificações** de qualidade, engajamento e conversão: "–" em todas as linhas (não disponível).
- **Orçamento:** os R$ 25/dia de cada conjunto são o valor no momento do export. O histórico de alterações não está disponível.
- **Amostra pequena:** 41 conversas no mês, e nenhum anúncio chegou a 30. **Toda comparação entre anúncios, conjuntos e idades tem confiança baixa.**

## 3. Métricas

### Conta (01 a 31/10, base confirmada)
| Métrica | Valor | Fórmula |
|---|---|---|
| Investimento | R$ 548,65 | Gerenciador (Jonas) |
| Média diária | R$ 17,70 | 548,65 ÷ 31 |
| Conversas iniciadas | 41 | Gerenciador (Jonas) |
| Custo por conversa | R$ 13,38 | 548,65 ÷ 41 |
| Uso do teto dos orçamentos | 35,4% | 548,65 ÷ (2 × 25 × 31) |
| Impressões, CPM, alcance e frequência de 01 a 31/10 | não disponível | falta o LEADS em 31/10; de 01 a 30/10 foram 21.063 impressões e CPM de R$ 24,10 |

### Por conjunto (01 a 31/10)
| Conjunto | Investimento | Conversas | Custo por conversa | Equivale a | Fonte |
|---|---|---|---|---|---|
| AGSMB - GO/DF- 25-64 - VENDAS | R$ 270,58 | 18 | R$ 15,03 | 10,8 dias a R$ 25 | F-004 |
| AGSMB - GO/DF- 25-64 - LEADS | R$ 278,07 | 23 | R$ 12,09 | 11,1 dias a R$ 25 | derivado: base − VENDAS |

Os dois conjuntos têm os mesmos 3 vídeos, o mesmo resultado (conversa), lance de menor custo e R$ 25/dia. O LEADS teve edição significativa em 20/10/2026 às 20h24. O VENDAS não tem edição registrada.

### Por anúncio, 01 a 30/10 (F-003)
| Conjunto / anúncio | Investimento | Impressões | Alcance | Frequência | CTR de link (informado) | CPM | Conversas | Custo por conversa |
|---|---|---|---|---|---|---|---|---|
| VENDAS / Vídeo 3 - Prova Visual Prejuízo | R$ 123,06 | 5.050 | 4.242 | 1,19 | 1,01% | R$ 24,37 | 11 | R$ 11,19 |
| VENDAS / Vídeo 1 - A partir de 2,00 | R$ 100,02 | 3.751 | 3.111 | 1,21 | 0,99% | R$ 26,66 | 4 | R$ 25,01 |
| VENDAS / Vídeo 4 - Prova Visual Prejuízo V2 | R$ 21,70 | 1.120 | 1.097 | 1,02 | 0,18% | R$ 19,38 | 0 | não calculável |
| LEADS / Vídeo 4 - Prova Visual Prejuízo V2 | R$ 200,57 | 8.378 | 6.358 | 1,32 | 0,54% | R$ 23,94 | 15 | R$ 13,37 |
| LEADS / Vídeo 1 - A partir de 2,00 | R$ 61,42 | 2.735 | 2.284 | 1,20 | 0,80% | R$ 22,46 | 8 | R$ 7,68 |
| LEADS / Vídeo 3 - Prova Visual Prejuízo | R$ 0,89 | 29 | 26 | 1,12 | sem amostra | sem amostra | 0 | sem entrega |

O Vídeo 4 no LEADS fez 15 conversas a R$ 13,37 entre 01 e 30/10. O valor informado pelo Jonas, R$ 13,42, equivale a R$ 201,30 em 15 conversas. Isso é compatível com cerca de R$ 0,73 gastos em 31/10 sem conversa, dentro dos R$ 15,19 derivados do LEADS nesse dia. Não está em nenhum export.

### VENDAS, 01 a 31/10 (F-004)
| Anúncio | Investimento | Impressões | Alcance | Frequência | Conversas | Custo por conversa |
|---|---|---|---|---|---|---|
| Vídeo 3 - Prova Visual Prejuízo | R$ 141,59 | 5.978 | 5.064 | 1,18 | 13 | R$ 10,89 |
| Vídeo 1 - A partir de 2,00 | R$ 100,52 | 3.756 | 3.102 | 1,21 | 4 | R$ 25,13 |
| Vídeo 4 - Prova Visual Prejuízo V2 | R$ 28,47 | 1.448 | 1.430 | 1,01 | 1 | R$ 28,47 |
| **Total** | R$ 270,58 | 11.182 | não somável | | 18 | R$ 15,03 |

### Por vídeo (VENDAS de 01 a 31/10 + LEADS de 01 a 30/10; os R$ 15,19 do LEADS em 31/10 não entram, porque não dá para dividir por anúncio)
| Vídeo | Investimento | Conversas | Custo por conversa | % das conversas |
|---|---|---|---|---|
| Vídeo 4 - Prova Visual Prejuízo V2 | R$ 229,04 | 16 | R$ 14,32 | 39% |
| Vídeo 3 - Prova Visual Prejuízo | R$ 142,48 | 13 | R$ 10,96 | 32% |
| Vídeo 1 - A partir de 2,00 | R$ 161,94 | 12 | R$ 13,50 | 29% |
| **Conceito "prova visual de prejuízo" (Vídeos 3 e 4)** | R$ 371,52 | 29 | R$ 12,81 | 71% |

### Por idade, 01 a 30/10 (todos os anúncios, F-003)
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

| Etapa | Outubro (01 a 31/10) | Fonte | Status |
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

Quando os totais chegarem, preencher `reports/agsmb/2026-10-31_funil-outubro_PREENCHER.json` (já com a base de 01 a 31/10) e rodar `py -3 scripts/bk.py funil reports/agsmb/2026-10-31_funil-outubro_PREENCHER.json`. Isso calcula custo por orçamento, custo por venda e as taxas entre etapas.

**Referência para conferir os números do consultor (não é previsão):** as taxas de 12 a 26/08/2026 são histórico, com confiança baixa (lead → orçamento 45,5%; orçamento → venda 5,7%, com n = 2 vendas). Aplicadas às 41 conversas, dão algo perto de 19 orçamentos e 1 venda. Se o consultor reportar muito menos orçamentos que isso, o primeiro suspeito é o atendimento ou o registro (H3), não a mídia.

Produto de mensalidade: o valor da venda está em mensalidade × permanência (H8). A permanência dos associados é não disponível. Sem ela, custo por venda não se compara com receita.

## 5. Diagnóstico

### Com dados
1. **O investimento caiu muito, e o volume de conversas caiu junto.** Outubro teve R$ 17,70/dia e 41 conversas em 31 dias. Agosto (12 a 26/08, histórico) teve R$ 76,22/dia e 77 leads em 15 dias. O custo ficou na mesma faixa: R$ 13,38 por conversa em outubro e R$ 14,85 por lead em agosto. A queda de volume vem do investimento, não da eficiência. Ressalva: o "lead" de agosto e a "conversa iniciada" de outubro podem ter sido contados de formas diferentes.
2. **A conta usou 35,4% do teto dos orçamentos.** Dois conjuntos de R$ 25/dia por 31 dias dariam até R$ 1.550. O gasto foi R$ 548,65, e cada conjunto gastou o equivalente a cerca de 11 dias de orçamento cheio. A base fecha sem campanha extra, então a diferença não está em outra campanha desta conta.
3. **Dois conjuntos disputam o mesmo público com os mesmos criativos.** VENDAS e LEADS têm a mesma região no nome (GO/DF), a mesma faixa (25-64), os mesmos 3 vídeos e o mesmo resultado (conversa). O nome "VENDAS" x "LEADS" não corresponde a uma diferença de resultado.
4. **O algoritmo escolheu uma versão diferente do mesmo conceito em cada conjunto.** No VENDAS, o Vídeo 3 levou 52% da verba (R$ 10,89 por conversa, n = 13) e o Vídeo 4 quase não rodou. No LEADS foi o contrário: o Vídeo 4 levou 76% da verba de 01 a 30/10 (R$ 13,37, n = 15) e o Vídeo 3 gastou R$ 0,89. Os dois são versões da "prova visual de prejuízo".
5. **O conceito "prova visual de prejuízo" sustenta a conta.** Os Vídeos 3 e 4 somam 29 das 41 conversas (71%) com 70% da verba atribuível, a R$ 12,81 por conversa. O Vídeo 1 ("A partir de 2,00") fez 12 conversas a R$ 13,50. Por custo, os conceitos estão próximos; a diferença está no volume que o algoritmo dá a cada um.
6. **O Vídeo 4 no LEADS foi o anúncio com mais conversas** (15). O custo dele, R$ 13,37, está na média da conta (R$ 13,38), não abaixo dela. O mesmo vídeo no VENDAS fez 1 conversa a R$ 28,47. Como o criativo é o mesmo, a diferença vem de entrega e de ruído, não do vídeo.
7. **Vídeo 1:** custou R$ 7,68 no LEADS (n = 8) e R$ 25,13 no VENDAS (n = 4). Com n tão baixo, a diferença pode ser ruído (H7: volume não é qualidade).
8. **Frequência entre 1,0 e 1,3** em todos os anúncios. Não há sinal de fadiga (H1).
9. **Idade (01 a 30/10):** o CPM sobe com a idade (R$ 17,77 em 25–34, R$ 36,17 em 65+), mas o custo por conversa não acompanha. Cada faixa tem 6 a 9 conversas: **confiança baixa, não justifica mudar a segmentação.** A entrega para 65+ (8,4% da verba) não bate com o "25-64" do nome.

### Hipóteses (a confirmar)
- **H-a · gasto em 35% do teto (principal: orçamento menor antes do fim do mês).** Jonas informa que as campanhas rodaram todos os dias. Mesmo assim, os dois conjuntos gastaram o equivalente a uns 11 dias de orçamento cheio.
  - Se a diferença entre F-003 e F-004 for o dia 31/10, o VENDAS gastou R$ 25,80 nesse dia, o orçamento cheio. Isso pesa contra subentrega crônica.
  - O LEADS teve edição significativa em 20/10.
  - Explicação mais provável: orçamento menor que R$ 25 em boa parte do mês, aumentado perto do fim.
  - Menos prováveis: subentrega por leilão ou público. O lance é de menor custo, sem limite, e o público GO/DF 25-64 é grande.
  - Aprendizado limitado piora a eficiência, mas não costuma cortar dois terços do gasto.
  - Teste: histórico de alterações dos dois conjuntos e série diária por conjunto.
- **H-b · outra conta:** parte da operação pode ter rodado em outra conta (novo consultor no BM da AGSMB). A base de 41 conversas vale para esta conta.
- **H-c · sobreposição:** os dois conjuntos competem no mesmo leilão pelo mesmo público. Isso fragmenta o aprendizado (41 conversas divididas em 2 conjuntos e 6 anúncios) e pode encarecer a entrega.
- **H-d · segmentação de idade:** a entrega para 65+ indica que a idade foi ampliada (público Advantage+ ou alteração), ou que o nome do conjunto está desatualizado.
- **H-e · Vídeo 3 x Vídeo 4:** as 2 vendas de agosto vieram do Vídeo 3 (histórico, n = 2). Em outubro, o algoritmo tratou os dois como intercambiáveis: um ou outro roda em cada conjunto. Se eles diferem em **venda**, não em conversa, só a instrumentação da seção 6 mostra.
- **H-f · outras campanhas fora dos exports:** **descartada em 01/11/2026.** Tinha sido levantada para explicar as 61 conversas, número que foi descartado.

### Resultado testado
- Nenhum. Este relatório não testou nada na conta.

## 6. Ações (nada foi alterado na conta; tudo depende da sua aprovação)
Em ordem de prioridade:
1. **Dados que faltam:**
   1. Histórico de alterações dos 2 conjuntos e série diária de outubro por conjunto. Explicam os 35% do teto (H-a) e levam minutos no Gerenciador.
   2. Totais de outubro do consultor por etiqueta (tabela da seção 4), de preferência por semana.
   3. Export de setembro, até 15/11/2026 (D-008).
   4. Confirmar se houve outra conta ou BM rodando para a AGSMB em outubro (H-b).
   5. Nos próximos exports: todos os conjuntos (o F-004/F-005 veio só com o VENDAS), as colunas Nome da campanha, Objetivo, Frequência, Cliques no link e Conversas por mensagem iniciadas, e um arquivo sem detalhamento mais outro com idade.
2. **Instrumentar (subiu de prioridade):** usar uma mensagem pré-preenchida diferente por anúncio no WhatsApp (ex.: citando o vídeo), e o consultor etiqueta pela mensagem. A pergunta que sobrou de outubro (Vídeo 3, Vídeo 4 ou Vídeo 1) é sobre **venda**, e o custo por conversa já mostrou que não separa os três. Sem a instrumentação, não há resposta.
3. **Manter:** os dois conjuntos e os 3 vídeos, **inclusive o Vídeo 4 no LEADS**, que é o motor de volume do conjunto (15 conversas, custo na média da conta). Com n < 30 por anúncio, pausar seria decidir no escuro.
4. **Vídeo 3 no LEADS: não forçar entrega agora.** O conceito dele rodou no LEADS pelo Vídeo 4. Forçar o Vídeo 3 (conjunto próprio ou teste A/B) numa conta de R$ 17,70/dia divide verba e aprendizado (H-c) para comparar duas versões do mesmo conceito. O teste A/B do Vídeo 3 contra o Vídeo 4 só vale se o funil ou a instrumentação mostrarem diferença de venda entre eles.
5. **Estrutura (após os dados do consultor e com aprovação):** se o funil confirmar que os dois conjuntos geram orçamento parecido, juntar o aprendizado num conjunto só. A forma é **duplicar** o de melhor resultado e pausar o outro, sem editar o que tem histórico (H6).
6. **Pausar somente após aprovação:** Vídeo 4 no conjunto VENDAS, se o próximo período repetir CTR de link abaixo de 0,3% com mais de 1.000 impressões e nenhuma conversa. Em outubro o critério não se aplicou: 1 conversa em 1.448 impressões (R$ 28,47). O mesmo vídeo vai bem no LEADS, então a pausa vale só para o VENDAS.
7. **Decisão de verba (sua e do IGDM):** o custo por conversa está estável (R$ 13,38), e a conta usou 35% do teto. Se a meta de volume do contrato for parecida com a de agosto, o gargalo é investimento, não criativo. Antes de aumentar, vale ver o histórico de orçamento (H-a) e o funil do consultor. Custo por conversa costuma subir com verba: não projetar o volume de forma linear.

## 7. Ordem de implementação
1. ~~Conferir no Gerenciador os totais~~ **Feito em 01/11/2026:** 41 conversas e R$ 548,65 (Jonas).
2. Ver o histórico de alterações e a série diária dos 2 conjuntos (H-a).
3. Pedir ao consultor os totais por etiqueta e preencher o JSON do funil.
4. Exportar setembro e rodar a auditoria comparativa.
5. Instrumentar a mensagem por anúncio na próxima subida de criativo.
6. Decidir sobre verba e estrutura de conjuntos com o funil na mão.

## 8. Validação
- **Base de dados:** validada. A base do Gerenciador (41 conversas, R$ 548,65) fecha com F-003 + F-004 + LEADS em 31/10 (R$ 15,19, 0 conversas). A premissa "vazio = zero" é compatível.
- **H-a:** o histórico mostra orçamento abaixo de R$ 25 antes de cerca de 20/10, ou a série diária mostra gasto perto do orçamento vigente em cada dia. Se a série mostrar gasto bem abaixo do orçamento vigente, a causa é subentrega e a investigação muda.
- **Funil:** com os totais do consultor, uma taxa conversa → orçamento perto dos 45% de agosto indica atendimento estável. Muito abaixo disso, auditar o atendimento antes da mídia (H3).
- **Teste de conjunto único:** sucesso = custo por orçamento menor ou igual ao atual, com pelo menos 30 conversas no período do teste. No investimento de outubro, isso leva cerca de 3 a 4 semanas. Parar se o custo por conversa passar de 1,5 vez o atual por 7 dias seguidos com verba igual.
- **Janela mínima:** proporcional ao volume. Com cerca de 1,3 conversa por dia, nenhuma conclusão por anúncio sai em menos de 3 semanas.

## 9. Compliance
- Seção "Proteção veicular" da compliance-matrix conferida. Este relatório trata o produto como proteção patrimonial mutualista e não faz alegação de benefício.
- **Atenção:** o Vídeo 1 se chama "A partir de 2,00". Se o criativo anuncia um valor, a matriz exige confirmar a vigência do preço com o cliente. O criativo não foi visto nesta auditoria: **a validar** (OQ-30).
- Nenhum dado pessoal de lead nos exports nem neste relatório. Nenhum dado de outro cliente usado.

## 10. Reconciliação da base (01/11/2026)
| Item | Investimento | Conversas | Fonte |
|---|---|---|---|
| VENDAS, 01 a 31/10 | R$ 270,58 | 18 | F-004/F-005 |
| LEADS, 01 a 30/10 | R$ 262,88 | 23 | F-003 |
| LEADS, 31/10 | R$ 15,19 | 0 | derivado (base − linhas acima) |
| **Conta, 01 a 31/10** | **R$ 548,65** | **41** | Gerenciador, confirmado pelo Jonas |

- Do F-003 para o F-004, o VENDAS ganhou R$ 25,80 e 3 conversas, e a base ganhou R$ 40,99 e 3 conversas (548,65 − 507,66; 41 − 38). Os números são compatíveis com essa diferença ser o dia 31/10.
- **Histórico desta seção:** em 01/11/2026, uma contagem de 61 conversas levou à hipótese H-f, de campanhas fora dos exports. Jonas corrigiu a contagem no mesmo dia, e a H-f foi descartada.
