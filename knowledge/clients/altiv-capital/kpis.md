# Altiv Capital Imobiliário: KPIs

> Origem: plano de Meta Ads v4 (seções 8 e 11) e CLAUDE.md da LP (seção 1) (F-003, F-006) · Status padrão: histórico · Última revisão: 12/11/2026

| Indicador | Definição (fórmula) | Meta | Fonte do dado | Frequência |
|---|---|---|---|---|
| **Custo por lead qualificado** (principal) | investimento ÷ leads com etiqueta "Qualificado" (ou etapa "Contato inicial" em diante no Kommo) | não definida | WhatsApp (etiquetas) + `/api/leads` da LP + Kommo | semanal |
| Custo por conversa no WhatsApp | investimento ÷ conversas iniciadas | R$ 20; pausa do anúncio acima de R$ 40 | Gerenciador | diária (automação) |
| Custo por lead da LP | investimento da C3 ÷ leads aprovados no quiz | R$ 25 | Gerenciador + `/api/leads` | diária |
| Taxa de qualificação por via | qualificados ÷ conversas (ou leads) | não definida | etiquetas | dia 7 e dia 14 |
| Lead → proposta → contrato | etapas do Kommo | não definida | Kommo | mensal |

## Regras de decisão (plano v4)
- Até o dia 3: não mexer.
- Dia 7: contar qualificados por anúncio e por via. Pausar anúncio com R$ 100 ou mais gastos e nenhum qualificado.
- Dia 14: passar R$ 10/dia para a via com menor custo por lead qualificado. Subir orçamento no máximo 20% de cada vez.
- Gasto mínimo para julgar um anúncio: C1 R$ 80, C2 R$ 60, C3 R$ 50.
- Testes A/B da LP só depois de 200 visitas qualificadas por variação.

## Próximas leituras
- 18/11/2026: comparar o custo por lead qualificado dos caminhos (WhatsApp vídeos, WhatsApp imagens, LP).

## Referência antiga (não usar como meta)
- Meta antiga de conversa: até R$ 8. Superada em 09/11/2026, porque a v4 aceita custo maior em troca de filtro.
