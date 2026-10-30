---
name: revisao-entrega
description: Revisão final de qualquer peça ou relatório de cliente da Beekeeper antes da entrega - compliance-matrix do cliente, termos proibidos, assinatura obrigatória, promessas, estilo (travessão, cara de IA, CTA, hashtag em GMN, bullets em legenda), menção a outro cliente, dado pessoal, fatos e formato. Use sempre que algo estiver "pronto para enviar", ao revisar copy, roteiro, carrossel, post, anúncio, artigo ou relatório.
---

# Revisão de entrega

## Entradas
- Arquivo da peça (Markdown ou texto) e o slug do cliente. Peça sem cliente definido não é revisada: perguntar.
- Tipo: `legenda`, `gmn`, `roteiro`, `carrossel`, `anuncio`, `youtube`, `artigo`, `relatorio` ou `geral`.

## Procedimento
1. **Automático:** `py -3 scripts/bk.py revisar <arquivo> --cliente <slug> --tipo <tipo> --checklist`.
   - Erros: bloqueiam. Listar com linha e correção.
   - Alertas: julgar um a um. Ex.: "seguro" como adjetivo ("pagamento seguro") pode ficar; "seguro" descrevendo o produto de proteção veicular não pode.
2. **Checklist manual:** para cada regra da matriz impressa, confirmar na peça. Atenção ao que o script não pega:
   - promessa implícita ("você sai aprovado", "contemplação rápida");
   - condição específica apresentada como serviço (saúde);
   - serviço que o cliente não faz ou que é terceirizado;
   - responsável técnico correto por procedimento.
3. **Fatos:** abrir o cadastro do cliente e conferir preço, benefício, endereço, telefone/WhatsApp, site, serviços. Fato `a validar` ou sem vigência confirmada: tirar da peça ou marcar para Jonas confirmar.
4. **Isolamento:** o script acusa nome de outro cliente; também verificar roteiro, número ou ângulo que seja claramente de outro cliente (principalmente no grupo de proteção veicular).
5. **Relatório:** números batem com a fonte (refazer 2 ou 3 contas por amostragem), taxas com n, nenhuma seção `[COMPLETAR]`.
6. **Veredito** no formato do agente `revisor`.

## Saída
Veredito + lista de correções. Se APROVADO, a peça segue para Jonas, que aprova a publicação ou o envio (ação externa).

## Erros comuns
- Aprovar porque o script não deu erro: o script não lê sentido.
- Corrigir a peça inteira em vez de apontar: o revisor aponta; quem cria corrige.
- Esquecer as políticas da Meta/Google (antes/depois em saúde, atributos pessoais em segunda pessoa: "você está com dívidas?").
