# Relatório de auditoria: AGSMB / IGDM · Meta Ads · 01/10/2026 a 30/10/2026

> Gerado em 31/10/2026 (rascunho de `scripts/bk.py auditar-meta`, completado na análise) · Status: aguardando revisão do Jonas
> Piloto da Fase 3 (D-008). Dados reais do cliente: não circular fora da tarefa deste cliente.
> Escopo pedido: setembro e outubro. **Setembro não chegou**: este relatório cobre só outubro, sem comparação de período (decisão do Jonas, 31/10/2026).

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

## 3. Métricas

### Conta (outubro)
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
| Conversas iniciadas (Meta) | 38 | export Meta | histórico, premissa a validar |
| Conversas recebidas (etiqueta Novo Lead) | [PREENCHER] | consultor | pendente |
| Orçamento Enviado | [PREENCHER] | consultor | pendente |
| Aguardando Vistoria | [PREENCHER] | consultor | pendente |
| Fechado (vendas) | [PREENCHER] | consultor | pendente |
| Perdido | [PREENCHER] | consultor | pendente |
| Mensalidade média das vendas | [PREENCHER] | consultor | pendente |
| Separação Carro / Moto | [PREENCHER] | consultor | pendente |

Quando os totais chegarem, preencher `reports/agsmb/2026-10-31_funil-outubro_PREENCHER.json` e rodar `py -3 scripts/bk.py funil reports/agsmb/2026-10-31_funil-outubro_PREENCHER.json`. Isso calcula custo por orçamento, custo por venda e as taxas entre etapas.

**Referência para conferir os números do consultor (não é previsão):** aplicando as taxas de 12 a 26/08/2026 (histórico, lead → orçamento 45,5%, orçamento → venda 5,7% com n = 2 vendas, confiança baixa) às 38 conversas, o esperado seria algo perto de 17 orçamentos e 1 venda. Se o consultor reportar muito menos orçamentos que isso, o primeiro suspeito é o atendimento ou o registro (H3), não a mídia.

Produto de mensalidade: o valor da venda está em mensalidade × permanência (H8). A permanência dos associados é não disponível. Sem ela, custo por venda não se compara com receita.

## 5. Diagnóstico

### Com dados (export de outubro)
1. **O investimento caiu muito, e o volume de conversas caiu junto.** Outubro: R$ 16,92/dia e 38 conversas em 30 dias. Agosto (12 a 26/08, histórico): R$ 76,22/dia e 77 leads em 15 dias. O custo por conversa ficou na mesma faixa (R$ 13,36 em outubro, R$ 14,85 por lead em agosto). A queda de volume vem do investimento, não da eficiência. Ressalva: "lead" de agosto e "conversa iniciada" de outubro podem ter sido contados de formas diferentes.
2. **A conta gastou 34% do teto dos orçamentos.** Dois conjuntos de R$ 25/dia por 30 dias dariam até R$ 1.500. O gasto foi R$ 507,66.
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
  1. Totais de outubro do consultor por etiqueta (tabela da seção 4). Se possível, separados por semana: a semana de 20/10 em diante ajuda a testar a H-a.
  2. Export de setembro no mesmo formato, até 15/11/2026 (D-008).
  3. Série diária de outubro por conjunto (detalhamento por dia), para explicar o gasto de 34% do teto.
  4. Confirmar se houve outra conta ou BM rodando para a AGSMB em outubro (H-b).
  5. Nos próximos exports, incluir as colunas: Nome da campanha, Objetivo, Frequência, Cliques no link e Conversas por mensagem iniciadas. Fazer um export sem detalhamento e outro com idade, separados.
- **Corrigir (instrumentação):** para ligar venda a criativo, cada anúncio pode usar uma mensagem pré-preenchida diferente no WhatsApp (ex.: citando o vídeo). O consultor etiqueta pela mensagem. Sem isso, a pergunta "qual vídeo vende" não tem resposta.
- **Testar (após os dados do consultor e com aprovação):**
  - Se o funil confirmar que os dois conjuntos geram orçamento parecido, juntar o aprendizado num conjunto só: **duplicar** o de melhor resultado e pausar o outro, sem editar o que tem histórico (H6).
  - Dar ao Vídeo 3 entrega própria (conjunto ou teste A/B), já que no LEADS ele não rodou.
- **Pausar somente após aprovação:** Vídeo 4 no conjunto VENDAS, se o próximo período repetir CTR de link abaixo de 0,3% com mais de 1.000 impressões e nenhuma conversa.
- **Decisão de verba (sua e do IGDM):** o custo por conversa está estável. Se a meta de volume do contrato for parecida com a de agosto, o gargalo de outubro é investimento, não criativo. Antes de aumentar, vale ver o funil do consultor.

## 7. Ordem de implementação
1. Conferir no Gerenciador os totais (38 conversas, R$ 507,66) e se há outra conta. Leva minutos e valida a base inteira.
2. Pedir ao consultor os totais por etiqueta e preencher o JSON do funil.
3. Exportar setembro e a série diária de outubro e rodar a auditoria comparativa.
4. Decidir sobre verba e estrutura de conjuntos com o funil na mão.
5. Instrumentar a mensagem por anúncio na próxima subida de criativo.

## 8. Validação
- **Base de dados válida:** os totais do Gerenciador batem com 38 conversas e R$ 507,66. Se não baterem, a premissa "vazio = zero" cai e o parser precisa de ajuste.
- **Funil:** com os totais do consultor, a taxa conversa → orçamento perto dos 45% de agosto indica atendimento estável. Muito abaixo disso, auditar o atendimento antes da mídia (H3).
- **Teste de conjunto único:** sucesso = custo por orçamento menor ou igual ao atual, com pelo menos 30 conversas no período do teste. No investimento de outubro, isso leva cerca de 3 a 4 semanas. Parar se o custo por conversa passar de 1,5 vez o atual por 7 dias seguidos com verba igual.
- **Janela mínima:** proporcional ao volume. Com cerca de 1,3 conversa por dia, nenhuma conclusão por anúncio sai em menos de 3 semanas.

## 9. Compliance
- Seção "Proteção veicular" da compliance-matrix conferida. Este relatório trata o produto como proteção patrimonial mutualista e não faz alegação de benefício.
- **Atenção:** o Vídeo 1 se chama "A partir de 2,00". Se o criativo anuncia um valor, a matriz exige confirmar a vigência do preço com o cliente. O criativo não foi visto nesta auditoria: **a validar.**
- Nenhum dado pessoal de lead no export nem neste relatório. Nenhum dado de outro cliente usado.
