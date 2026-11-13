---
name: edicao-video
description: Plano de edição técnica de vídeo de cliente da Beekeeper - decupagem por parte do roteiro, legenda SRT, reenquadramento 9:16 e 4:5, normalização de áudio, logo, nome SEO e checklist de entrega. Use quando chegar material bruto de gravação, quando pedirem legenda, cortes, versão vertical/feed ou "deixar o vídeo pronto para postar".
---

# Edição de vídeo (técnica)

## Entradas
- Cliente (slug), roteiro aprovado (`reports/<slug>/conteudo/..._roteiro-*.md`), material bruto em `inbox/<slug>_video_<data>.<ext>`.
- Marca do cliente (logo, cores, fonte da legenda) em `marca.md`.

## Procedimento
1. **Decupagem (humana, com apoio):** para cada parte do roteiro (gancho, desenvolvimento, ponto central, pré-conclusão, fechamento), anotar o arquivo e o tempo aproximado do melhor take. Sem transcrição automática, isso vem do Jonas/Breno ou de assistir o material.
2. **Plano de edição** em Markdown: ordem dos cortes, duração alvo por parte, texto de tela, b-roll sugerido, CTA final (WhatsApp).
3. **Legenda:** `py -3 scripts/bk.py srt <roteiro.md> --saida <pasta>/<nome>.srt`. Os tempos são estimados (2,5 palavras/s). Depois de ajustar no editor com o vídeo, conferir: `py -3 scripts/bk.py srt-verificar <arquivo.srt>`.
4. **Revisão do texto:** a legenda é o roteiro; o roteiro já passou no `revisor`. Texto de tela novo passa em `bk.py revisar`.
5. **Comandos:** `py -3 scripts/bk.py ffmpeg-plano <bruto> --saida-base <pasta>/<nome-seo-cidade> --formatos 9:16 4:5 --legenda <srt> --logo <logo.png>`.
   - ffmpeg 9.0.2 instalado (12/11/2026). Mostrar os comandos ao Jonas e executar só com o ok dele; saída fora do Git. A legenda usa a fonte do usuário via `fontsdir` automático.
6. **Checklist de entrega:**
   - [ ] 1080×1920 (9:16) e 1080×1350 (4:5), rosto dentro do quadro
   - [ ] legenda sem erro, sincronizada, sem travessão
   - [ ] áudio normalizado, sem clipping
   - [ ] logo/assinatura conforme marca e compliance
   - [ ] CTA final
   - [ ] nome SEO com sufixo de cidade e formato
   - [ ] passou no `revisor`

## Saída
`reports/<slug>/video/<data>-<tema>/` com plano, SRT, comandos e checklist. Arquivos de vídeo fora do Git.

## Limites honestos
- Não há transcrição automática: legenda sincronizada exige ajuste manual.
- Reenquadramento central não segue o rosto; plano aberto em 16:9 pode cortar a pessoa.
- Ritmo, escolha de take e motion são do Breno.
