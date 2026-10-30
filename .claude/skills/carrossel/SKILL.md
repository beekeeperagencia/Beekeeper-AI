---
name: carrossel
description: Roteiro de carrossel de Instagram para um cliente da Beekeeper (ou para a marca do Jonas e a série Favo de Ideias), pronto para gerar no CarrosseiA. Use quando pedirem carrossel, post de vários slides ou conteúdo educativo em sequência. A geração no CarrosseiA é feita pelo Jonas (bloqueada no Claude Code).
---

# Carrossel

## Entradas
- Cliente (slug) ou marca própria (`knowledge/agency/identidade.md`), tema, objetivo (educar, quebrar objeção, gerar conversa).
- Do cadastro: oferta e fatos vigentes, tom, seção da compliance-matrix.

## Procedimento
1. Ler cadastro e matriz. Para marca pessoal: carrossel estilo tweet com CTA final só "Siga @jonashenriqueod"; Favo de Ideias sem anedota inventada e sem CTA vendendo serviço.
2. CarrosseiA em leitura: `listar_modelos` (uma vez) e `listar_templates`. Anotar qual modelo/template combina. Se houver modelo padrão, ele define cor, fonte e @: não inventar cor.
3. Escrever 6 a 8 slides no formato:
   ```
   # Carrossel: <tema> · <cliente>
   ## Slide 1
   Título: (gancho, até ~12 palavras)
   Apoio: (opcional, uma frase)
   ...
   ## Slide N
   Título: (chamada para ação: WhatsApp, salvar, seguir)
   ```
   Uma ideia por slide. Sem travessão (o CarrosseiA troca por vírgula, mas escrevemos certo).
4. Abaixo, para o Jonas: modelo/template sugerido, se a capa é foto própria (sem custo) ou IA (10 créditos, com descrição de cena), e a legenda (skill `legenda-post`).
5. `py -3 scripts/bk.py revisar <arquivo> --cliente <slug> --tipo carrossel`.
6. Entregar ao `revisor`. A geração (1 crédito; capa IA +10) é do Jonas.

## Saída
`reports/<slug>/conteudo/AAAA-MM-DD_carrossel-<tema>.md`.

## Nunca
- Chamar `criar_carrossel` (bloqueado e consome crédito).
- Pedir fotos pelo chat: fotos sobem no app do CarrosseiA.
