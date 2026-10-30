# Relatório de auditoria: Cliente Demonstração (fictício) · Meta Ads · 01/10/2026 a 14/10/2026 · DEMONSTRAÇÃO

> Gerado em: 2026-10-30 por `scripts/bk.py` · Status: rascunho, não revisado por Jonas
> **DEMONSTRAÇÃO: DADOS SINTÉTICOS**

## 1. Escopo
**DEMONSTRAÇÃO: DADOS SINTÉTICOS**

- Cliente: Cliente Demonstração (fictício) · Canal: Meta Ads · Nível: anúncio
- Período: 01/10/2026 a 14/10/2026 · Data de extração: 30/10/2026

## 2. Fonte e limitações
**DEMONSTRAÇÃO: DADOS SINTÉTICOS**

- Origem: meta_SINTETICO_dois_periodos.csv (export manual) · Moeda: BRL · Separador decimal lido: ','
- Colunas usadas: inicio, fim, campanha, conjunto, anuncio, indicador_resultado, resultados, valor_usado, impressoes, alcance, frequencia, cliques_link
- Janela de atribuição: não disponível no export.
- Zero é diferente de ausente: célula vazia aparece como 'não disponível'.
- Sem avisos de qualidade do export.

## 3. Métricas
**DEMONSTRAÇÃO: DADOS SINTÉTICOS**

| Entidade | Valor usado | Impressões | Alcance | Frequência | Cliques no link | CTR de link | CPC de link | CPM | Resultados | Custo/resultado |
|---|---|---|---|---|---|---|---|---|---|---|
| [SINTETICO] Leads / [SINTETICO] Publico A / Video prova | R$ 300,00 | 12.000 | 10.000 | 1,20 | 180 | 1,50% | R$ 1,67 | R$ 25,00 | 30 | R$ 10,00 |
| [SINTETICO] Leads / [SINTETICO] Publico A / Video prova | R$ 300,00 | 8.000 | 6.150 | 1,30 | 90 | 1,12% | R$ 3,33 | R$ 37,50 | 15 | R$ 20,00 |
| [SINTETICO] Leads / [SINTETICO] Publico A / Arte X | R$ 200,00 | 9.000 | 3.000 | 3,00 | 120 | 1,33% | R$ 1,67 | R$ 22,22 | 20 | R$ 10,00 |
| [SINTETICO] Leads / [SINTETICO] Publico A / Arte X | R$ 200,00 | 9.600 | 3.000 | 3,20 | 70 | 0,73% | R$ 2,86 | R$ 20,83 | 10 | R$ 20,00 |
| [SINTETICO] Leads / [SINTETICO] Publico A / Arte nova | R$ 60,00 | 3.000 | 2.800 | 1,07 | 40 | 1,33% | R$ 1,50 | R$ 20,00 | 12 | R$ 5,00 |
| **Total** | R$ 1.060,00 | 41.600 | não disponível | não disponível | 500 | 1,20% | R$ 2,12 | R$ 25,48 | 87 | R$ 12,18 |

Fórmulas:
- CTR de link = cliques no link ÷ impressões × 100 (não é o CTR (todos))
- CPC de link = valor usado ÷ cliques no link
- CPM = valor usado ÷ impressões × 1.000
- Custo por resultado = valor usado ÷ resultados (tipo de resultado na fonte)
- Frequência = impressões ÷ alcance. No total, alcance não é somável: frequência do total não disponível

### Funil
| Etapa | Quantidade | Taxa | Base | Custo por etapa | Confiança |
|---|---|---|---|---|---|
| Conversas/leads | 37 | - | - | R$ 15,14 | - |
| Responderam | 29 | 78,4% | ÷ conversas/leads | R$ 19,31 | confiança média (n = 37) |
| Qualificados | 18 | 62,1% | ÷ responderam | R$ 31,11 | confiança baixa (n = 29) |
| Orçamentos/propostas | 11 | 61,1% | ÷ qualificados | R$ 50,91 | confiança baixa (n = 18) |
| Vendas | 2 | 18,2% | ÷ orçamentos/propostas | R$ 280,00 | confiança baixa (n = 11) |

- Maior perda: Orçamentos/propostas → Vendas: 18,2% avançam (confiança baixa (n = 11))
- Receita recorrente estimada: R$ 2.640,00 (vendas × mensalidade média × permanência média). Estimativa: depende da permanência real.
- Receita informada: não disponível
- Custo por venda: R$ 280,00 (investimento ÷ vendas)
- Retorno sobre investimento em mídia: 4,71x

## 4. Diagnóstico
**DEMONSTRAÇÃO: DADOS SINTÉTICOS**

Achados levantados pelas heurísticas do playbook. Conferir cada um no contexto antes de concluir.

- **H1 Fadiga x leilão · [SINTETICO] Leads / [SINTETICO] Publico A / Video prova**
  - Evidência: custo por resultado R$ 10,00 → R$ 20,00 (+100%); frequência 1,30; CPC de link R$ 1,67 → R$ 3,33; CPM R$ 25,00 → R$ 37,50
  - Hipótese: frequência baixa (< 2,0): a piora aponta para leilão/CPC mais caro, não fadiga de criativo
  - Confiança: confiança baixa (n = 15) resultados no período mais recente
  - Ação (testar): investigar leilão (CPM, concorrência, público, posicionamento) antes de trocar criativo; não pausar o criativo por 'fadiga'
- **H1 Fadiga x leilão · [SINTETICO] Leads / [SINTETICO] Publico A / Arte X**
  - Evidência: custo por resultado R$ 10,00 → R$ 20,00 (+100%); frequência 3,20; CPC de link R$ 1,67 → R$ 2,86; CPM R$ 22,22 → R$ 20,83
  - Hipótese: frequência 3,20 compatível com fadiga de criativo
  - Confiança: confiança baixa (n = 10) resultados no período mais recente
  - Ação (testar): subir variação de criativo em conjunto duplicado; manter o atual até a variação provar resultado
- **H7 Volume não é qualidade · [SINTETICO] Leads / [SINTETICO] Publico A / Video prova x [SINTETICO] Leads / [SINTETICO] Publico A / Arte nova**
  - Evidência: '[SINTETICO] Leads / [SINTETICO] Publico A / Video prova' tem mais resultados (15, custo R$ 20,00, CTR de link 1,12%); '[SINTETICO] Leads / [SINTETICO] Publico A / Arte nova' tem o menor custo por resultado (R$ 5,00, CTR de link 1,33%)
  - Hipótese: o volume maior pode vir de mais verba/alcance, não de criativo melhor
  - Confiança: confiança baixa (n = 12) resultados no menor dos dois
  - Ação (testar): comparar avanço no funil (orçamento, venda) por anúncio antes de concentrar verba

**Impacto potencial (hipótese, não resultado testado):**
- Video prova e Arte X consumiram R$ 500,00 dos R$ 560,00 do período recente e dobraram o custo por conversa. Se o custo voltasse ao do período anterior, os mesmos R$ 500,00 gerariam cerca de 50 conversas em vez de 25. Confiança baixa (n = 25 conversas no período recente).
- Arte nova custou R$ 5,00 por conversa com R$ 60,00 de verba. Pode ser o melhor criativo ou efeito de amostra pequena (n = 12). Sem dado de venda por anúncio no export, não dá para afirmar que ela vende mais.
- Funil: a maior perda é orçamento → venda (2 de 11, confiança baixa). Mesmo com mídia mais barata, essa etapa limita a receita. Antes de culpar a mídia, vale olhar proposta e follow-up.

## 5. Ações
**DEMONSTRAÇÃO: DADOS SINTÉTICOS**

- **Manter:** campanha e conjunto atuais (histórico de aprendizado); Arte nova rodando como está até acumular volume.
- **Testar:** [SINTETICO] Leads / [SINTETICO] Publico A / Video prova: investigar leilão (CPM, concorrência, público, posicionamento) antes de trocar criativo; não pausar o criativo por 'fadiga'; [SINTETICO] Leads / [SINTETICO] Publico A / Arte X: subir variação de criativo em conjunto duplicado; manter o atual até a variação provar resultado; [SINTETICO] Leads / [SINTETICO] Publico A / Video prova x [SINTETICO] Leads / [SINTETICO] Publico A / Arte nova: comparar avanço no funil (orçamento, venda) por anúncio antes de concentrar verba
- **Corrigir:** pedir ao atendimento o motivo de perda dos 9 orçamentos sem venda (gargalo orçamento → venda).
- **Pausar somente após aprovação:** Arte X, se a variação de criativo superar o custo por conversa dela na janela de validação. Nada é pausado sem Jonas aprovar.
- **Dados que faltam:** vendas por anúncio (origem de cada venda); permanência real dos associados (a receita recorrente usa 12 meses como estimativa); janela de atribuição do export.

## 6. Ordem de implementação
**DEMONSTRAÇÃO: DADOS SINTÉTICOS**

Regra: duplicar conjunto (e pausar o antigo só com aprovação) em vez de editar o que tem histórico.
1. Registrar origem (anúncio) e motivo de perda de cada lead a partir de agora (sem isso, as próximas decisões continuam cegas).
2. Video prova: olhar CPM por posicionamento e público no período recente. A hipótese é leilão, não criativo (frequência 1,30): não trocar o vídeo antes de checar isso.
3. Arte X: duplicar o conjunto com uma variação de criativo e manter o original rodando até a comparação.
4. Arte nova: manter e reavaliar com mais volume antes de mover verba.
5. Decidir pausa ou realocação só depois da janela de validação, com aprovação de Jonas.

## 7. Validação
**DEMONSTRAÇÃO: DADOS SINTÉTICOS**

- **Sucesso:** custo por conversa do conjunto duplicado abaixo do da Arte X no mesmo período, e pelo menos um orçamento vindo da variação.
- **Parada:** a variação gastar o equivalente ao custo de 2 conversas da Arte X sem nenhuma conversa.
- **Janela:** proporcional ao volume. Com cerca de 37 conversas por semana nesta conta fictícia, a comparação precisa de pelo menos 30 conversas por variação para sair da confiança baixa, o que dá cerca de 2 semanas. Não é prazo universal.

## 8. Compliance
**DEMONSTRAÇÃO: DADOS SINTÉTICOS**

Cliente fictício: não há seção na compliance-matrix. Em cliente real, a variação de criativo passaria pela skill `revisao-entrega` (termos proibidos e regras do cliente) antes de subir. Nenhuma recomendação aqui envolve alegação financeira, médica, jurídica ou garantia.
