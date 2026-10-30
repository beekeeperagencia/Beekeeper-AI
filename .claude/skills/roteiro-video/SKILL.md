---
name: roteiro-video
description: Roteiro de vídeo para anúncio ou conteúdo orgânico de um cliente da Beekeeper, em fala completa e primeira pessoa (o cliente falando), na estrutura gancho, desenvolvimento, ponto central, pré-conclusão e fechamento. Use quando pedirem roteiro, script de vídeo, ideia de vídeo para captação, vídeo de anúncio ou série de vídeos.
---

# Roteiro de vídeo

## Entradas
- Cliente (slug), objetivo do vídeo (anúncio de conversa no WhatsApp, autoridade, prova, objeção), quem fala (dono, profissional, consultor), duração alvo.
- Do cadastro: oferta vigente, diferenciais **confirmados**, dores do público, o que o cliente não faz, seção da compliance-matrix.

## Procedimento
1. Ler `perfil.md`, `oferta.md`, `marca.md` do cliente e a seção dele na compliance-matrix.
2. Escolher **um** ângulo por roteiro (dor concreta, prova visual, objeção, bastidor). Prova concreta tende a converter melhor que promessa genérica; dor específica do público local pesa mais que dor genérica.
3. Escrever no formato:
   ```
   # Roteiro: <tema> · <cliente> · <duração alvo>
   ## Gancho
   (1 a 2 frases que param a rolagem, na voz de quem fala)
   ## Desenvolvimento
   ## Ponto central
   ## Pré-conclusão
   ## Fechamento
   (CTA: WhatsApp, salvo pedido diferente)
   ```
   - Fala corrida, como a pessoa falaria. Primeira pessoa ("eu", "a gente").
   - Sem bordão de propaganda ("Qualidade total. Preço justo."), sem travessão.
   - Ritmo: cerca de 2,5 palavras por segundo de fala. 30 s ≈ 75 palavras; 60 s ≈ 150 palavras (estimativa).
4. Abaixo do roteiro, separado: sugestões de cena/b-roll para o `editor-video` e texto de tela (curto).
5. `py -3 scripts/bk.py revisar <arquivo> --cliente <slug> --tipo roteiro`. Corrigir erros, julgar alertas.
6. Entregar ao `revisor`.

## Saída
`reports/<slug>/conteudo/AAAA-MM-DD_roteiro-<tema>.md`.

## Erros comuns
- Narrador em terceira pessoa ("A clínica oferece...").
- Prometer resultado, aprovação, cura ou cobertura sem estar no cadastro e na matriz.
- Copiar ângulo ou número que funcionou em outro cliente.
