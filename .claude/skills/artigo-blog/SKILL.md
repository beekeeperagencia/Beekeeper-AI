---
name: artigo-blog
description: Artigo de blog ou página de serviço para site de cliente da Beekeeper no framework SEO + AEO + GEO - título SEO, meta descrição, abertura com resposta direta, H2 em pergunta, FAQ, sinais de localização, CTA WhatsApp e schema FAQPage/LocalBusiness. Use quando pedirem post de blog, notícia do blog, página de serviço, pauta de blog ou conteúdo para ranquear localmente.
---

# Artigo de blog

## Entradas
- Cliente (slug), tema ou consulta-alvo, cidade e bairro de atuação.
- Do cadastro: serviços que faz e **não** faz, diferenciais confirmados, endereço, WhatsApp, site.
- Opcional: consultas reais do Search Console (Abency) para o tema.

## Formato
```
Título SEO: (até ~60 caracteres, serviço + cidade quando couber)
Meta descrição: (até ~160 caracteres, resposta + CTA)

# <H1: a pergunta ou o tema, em linguagem de quem busca>

<abertura: resposta direta em até 60 palavras>

## <pergunta 1?>
## <pergunta 2?>
## <seção prática: como funciona, quanto tempo, quando procurar>
## Perguntas frequentes
### <pergunta?>
## <fechamento com localização + CTA WhatsApp + endereço>
```

## Procedimento
1. Ler cadastro e compliance-matrix. Assunto regulado (saúde, tributos, crédito, direito): só com fonte vigente citada e sem promessa.
2. Escrever como especialista humano (sem cara de IA, sem travessão). Definição de entidade clara no início ("X é..."), útil para GEO.
3. Gerar o schema: JSON com dados do cadastro + `faq` → `py -3 scripts/bk.py schema-local dados.json`. Campo que não está no cadastro não entra (o script recusa).
4. Imagens: nome com `bk.py nome-arquivo` e alt descritivo com serviço e cidade.
5. `py -3 scripts/bk.py revisar <artigo.md> --cliente <slug> --tipo artigo`.
6. Entregar ao `revisor`. Publicação no WordPress é do Jonas (escrita bloqueada).

## Pauta de blog
Lista de temas a partir de: perguntas que o atendimento recebe, consultas do Search Console com impressão e sem página dedicada, serviços sem página. Uma linha por tema: consulta-alvo, intenção, página existente que o tema reforça (link interno).

## Saída
`reports/<slug>/conteudo/AAAA-MM-DD_artigo-<tema>.md` com o bloco JSON-LD no fim.
