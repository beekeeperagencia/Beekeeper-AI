# AGSMB / IGDM: mensagens pré-preenchidas de WhatsApp por vídeo

> Gerado em 01/11/2026 · Status: rascunho, aguardando aprovação do Jonas · Origem: recomendação 2 de `reports/agsmb/2026-10-31_auditoria-meta.md`
> Canal: Meta Ads, anúncios de conversa no WhatsApp do consultor. Nada foi alterado na conta.

## 1. Para que serve
Hoje o custo por conversa não separa os vídeos (R$ 10,96 a R$ 14,32 no mês, n de 12 a 16 cada) e a venda não é medida por vídeo. Com uma mensagem diferente em cada anúncio, o consultor sabe de qual vídeo veio a conversa e etiqueta na hora. Assim o funil semanal (conversa, orçamento, venda) passa a sair por vídeo.

## 2. As mensagens
O texto é enviado pelo lead ao tocar no anúncio, por isso está na voz dele.

| Anúncio | Mensagem pré-preenchida | Caracteres | Palavra-chave para o consultor | Etiqueta |
|---|---|---|---|---|
| Vídeo 1 - A partir de 2,00 | Oi! Vi o anúncio da proteção veicular e quero fazer uma simulação. | 66 | simulação | Origem V1 |
| Vídeo 3 - Prova Visual Prejuízo | Olá! Vi o vídeo sobre prejuízo em batida e quero saber como funciona. | 69 | prejuízo | Origem V3 |
| Vídeo 4 - Prova Visual Prejuízo V2 | Oi, tudo bem? Vi o vídeo do acidente e quero entender a proteção veicular. | 74 | acidente | Origem V4 |

Por que assim:
- Cada palavra-chave aparece em uma única mensagem. "Prejuízo" e "batida" ficam só na do Vídeo 3, e "acidente" só na do Vídeo 4. Os dois vídeos têm o mesmo conceito, mas as palavras são diferentes, e as duas soam naturais para quem viu um vídeo sobre colisão.
- As aberturas também são diferentes ("Oi!", "Olá!", "Oi, tudo bem?"). Elas servem de segundo sinal, mas a etiqueta segue a palavra-chave.
- A mensagem do Vídeo 1 não cita o valor do vídeo nem fala em preço. A vigência do preço ainda não foi confirmada (OQ-30). "Simulação" é um pedido do lead e não afirma nada sobre o produto.
- Nenhuma mensagem fala em benefício, cobertura, valor ou garantia, e nenhuma usa os termos que a compliance-matrix veta para descrever o produto.
- Nenhuma cita carro ou moto, porque o lead pode ter qualquer um dos dois. A etiqueta Carro/Moto continua com o consultor.

## 3. Instrução para o consultor
Texto para o Jonas enviar ao consultor:

> A partir de agora, cada vídeo do anúncio manda uma mensagem diferente. Quando chegar conversa nova, coloque a etiqueta Novo Lead e também a etiqueta de origem, pela palavra da mensagem:
> "simulação": Origem V1
> "prejuízo": Origem V3
> "acidente": Origem V4
> Se a pessoa apagou o texto, escreveu outra coisa ou veio por indicação, use Origem ? e não tente adivinhar.
> Não tire a etiqueta de origem quando a conversa avançar. Ela fica junto com Orçamento Enviado, Aguardando Vistoria, Fechado ou Perdido. No fim da semana, mande os totais de cada etapa separados por origem.

Etiquetas novas no WhatsApp do consultor: Origem V1, Origem V3, Origem V4 e Origem ?.

## 4. Configuração na conta (ação do Jonas)
- **Cada anúncio precisa ter a sua própria mensagem** (modelo de mensagem do anúncio ou texto do link do WhatsApp). Se dois anúncios usarem o mesmo modelo, a etiqueta perde o sentido. Depois de publicar, conferir anúncio por anúncio qual texto ficou em cada um.
- Se o modelo de mensagem for salvo e reaproveitado na conta, criar 3 modelos com nomes distintos (por exemplo "Origem V1", "Origem V3", "Origem V4") para não editar um e mudar os três.
- Configurar na cópia do conjunto da ação 1 do relatório, que é quando os anúncios sobem de novo. Assim os anúncios com histórico não precisam ser editados.
- Testar antes de liberar: tocar em cada anúncio pela pré-visualização e conferir se a mensagem certa abre no WhatsApp do consultor.
- A configuração é externa e depende da sua aprovação. Este agente não altera nada na conta.

## 5. Validação
- **Primeira semana:** comparar o total de cada etiqueta de origem com as conversas iniciadas de cada anúncio no Gerenciador. Os números não vão bater exatamente (a Meta conta conversa iniciada, e o consultor conta conversa recebida), mas a ordem deve ser parecida.
- **Origem ?:** se uma parte grande das conversas chegar sem origem, rever o texto ou a configuração. Proposta: rever se passar de 20% na primeira semana (limiar a validar com o Jonas, sem histórico para comparar).
- **Leitura por vídeo:** só com cerca de 30 conversas por vídeo (3 a 4 semanas no ritmo atual, ver seção 8 do relatório). Venda por vídeo antes de 31/12/2026 terá confiança baixa.

## 6. Compliance
- Seção "Proteção veicular" da compliance-matrix conferida: o produto aparece só como proteção veicular, sem os termos vetados pela matriz e sem valor, benefício ou cobertura.
- Diferenciais do cadastro marcados "a validar vigência" não foram usados.
- As mensagens descrevem o vídeo pelo tema (prejuízo, batida, acidente). Os criativos não foram vistos nesta tarefa: o Jonas precisa confirmar que os Vídeos 3 e 4 mostram de fato colisão ou acidente.
- O Vídeo 1 continua dependendo da OQ-30 para voltar ao ar, mesmo com a mensagem sem preço.
- Nenhum dado pessoal de lead. Nenhum dado de outro cliente.
