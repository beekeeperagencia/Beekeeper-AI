---
name: briefing-criativo
description: Briefing criativo para arte, carrossel ou captação de vídeo de um cliente da Beekeeper (objetivo, público, oferta, mensagem, restrições de marca e compliance, formatos, checklist de entrega). Use quando a peça for feita por outra pessoa (Breno, Canva, cliente) ou antes de uma diária de gravação.
---

# Briefing criativo

## Entradas
- Cliente (slug), objetivo da peça (conversa no WhatsApp, autoridade, prova, oferta), canal e formato.
- Cadastro: `perfil.md`, `oferta.md`, `marca.md`, seção da compliance-matrix.

## Estrutura do briefing
```
# Briefing: <peça> · <cliente> · <data>
## Objetivo de negócio
(o que a peça precisa provocar: conversa, agendamento, orçamento)
## Público
(quem, onde, dor principal, objeção principal)
## Mensagem
(uma frase; o que a pessoa precisa entender)
## Oferta e fatos permitidos
(só o que está no cadastro e vigente; status de cada fato)
## Restrições
(compliance-matrix do cliente, termos proibidos, políticas da Meta/Google, o que o cliente não faz)
## Formatos e especificações
(Feed 1080×1350 · Horizontal 1080×566 · Stories 1080×1920; vídeo 9:16 e 4:5; duração)
## Referências
(da própria marca do cliente; nunca peça de outro cliente)
## Captação (se vídeo)
(lista de cenas, quem fala, roteiro anexo, b-roll, locação, horário de luz)
## Checklist de entrega
- [ ] dimensões e peso conferidos
- [ ] nome do arquivo SEO (hífen, sem acento, sufixo de cidade)
- [ ] texto revisado (bk.py revisar)
- [ ] assinatura obrigatória, se houver
- [ ] passou no revisor
```

## Procedimento
1. Preencher com dados do cadastro; o que faltar vira pergunta para Jonas (não inventar público ou oferta).
2. Rodar `py -3 scripts/bk.py revisar <briefing.md> --cliente <slug> --tipo geral`.
3. Salvar em `reports/<slug>/conteudo/AAAA-MM-DD_briefing-<peça>.md`.
