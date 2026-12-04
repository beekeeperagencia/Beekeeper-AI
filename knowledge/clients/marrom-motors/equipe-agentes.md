# Marrom Motors: equipe de agentes

> Origem: pedido do Jonas em 27/11/2026 ("Marrom precisa: 1 gestor de tráfego meta e google, 1 designer..., 1 copy..., 1 analista top de SEO AEO GEO..., 1 social media..., 1 revisor, 1 analista de google trends, tik tok trends"). Status: histórico. Última revisão: 27/11/2026.
> Cada agente é um boneco no painel. Os agentes preparam; o Jonas aprova toda ação externa.

## Os 7 bonecos da Marrom

Nomes dos bonecos escolhidos pelo Jonas em 27/11/2026. Painel: https://claude.ai/artifact/5zp7VMrXMNrQddiqfAGTsu (privado).

| Boneco | Agente | O que entrega para a Marrom |
|---|---|---|
| Brad, Gestor de Tráfego | `gestor-trafego` | Leitura semanal do Google Ads e, quando ativar, do Meta Ads; custo por contato; palavras sem impressão; propostas de ajuste para o Jonas aprovar |
| Nami, Designer sênior | `designer` | Artes e carrosséis das ideias aprovadas, com o texto da Chiara, sempre no padrão travado `identidade-visual.md` (v1); sai do padrão só com ordem do Jonas |
| Chiara, Copy | `copy` | Todos os textos das ideias que o Jonas aprovar na pauta do Rossi: roteiro completo do vídeo (ganchos, 15 s, texto na tela, cenas, legenda), texto de cada arte, slides do carrossel, legendas e anúncios Google e Meta. Toda segunda às 7h, logo depois do Rossi (tarefa `chiara-copy-marrom`), escreve todas as ideias e o Jonas aprova ideia e texto juntos |
| Dandara, Busca local e IA (SEO + AEO + GEO + Bing + GMN + blog) | `analista-busca` | Segunda: 4 posts de GMN prontos e 4 esboços de blog; terça: artigos completos dos blogs aprovados, com schema; todo mês: medição no ChatGPT e no Gemini com `perguntas-ia.md`; perfil, avaliações (meta de 8 a 12 por mês), site, Bing e NAP. Rotina agendada espera o ok do Jonas |
| Simba, Publicação | `social-media` | Calendário do mês (feed, stories, Reels, YouTube), organização dos arquivos e agendamento depois da aprovação; as legendas vêm da Chiara |
| Amora, Revisor | `revisor` | Confere tudo antes de sair: compliance, estilo, números, placa de carro e rosto em vídeo |
| Rossi, Tendências | `tendencias` | Toda segunda às 6h (tarefa agendada `rossi-pauta-marrom`), 4 ideias de cada item para o Jonas escolher: vídeos (Chiara), artes e carrosséis (Nami), GMN e blog (Dandara), anúncios (Brad), com 2 temas centrais, ideia da semana e lista do que filmar. Termos em `termos-tendencias.md` |

Escopo combinado com a Marrom (Kanban): tráfego pago, 4 vídeos, 8 artes, 4 posts de YouTube, 4 posts e 4 fotos no GMN, 4 notícias no blog e visita semanal. A visita semanal é do Jonas.

## Semana padrão
1. Segunda: 6h Rossi entrega a pauta; 7h Chiara escreve os textos; Jonas aprova ideia e texto juntos; Brad lê a semana anterior.
2. Terça: Dandara prepara posts de GMN e o artigo das ideias aprovadas.
3. Quarta: Designer faz as artes; Revisor confere tudo.
4. Quinta: Jonas aprova; Social Media agenda; Gestor de Tráfego aplica só o que foi aprovado.

## Pendências para a equipe rodar
- Dados: o Abency (leitura de Google Ads, GMN e Search Console) está com o teste vencido desde 27/11/2026. Sem ele, os dados vêm de export (CSV no `inbox/`) ou do navegador logado na conta da oficina.
- Meta Ads: proposta de R$ 10/dia ainda aguarda confirmação (MM-008).
- Revisão do Google Ads marcada para 30/11/2026 (MM-006 e MM-008).
- `seo-site` e `gmn` foram unidos no `analista-busca`. Arquivar os dois antigos depende do ok do Jonas.

## Volume do Simba (decisão do Jonas, 01/12/2026)
Publica o que o contrato prevê: 4 vídeos e 8 artes por mês (contrato). Cada vídeo vai para Reels, TikTok e YouTube Shorts. O ideal seria 2 Reels e 2 artes por semana (cerca de 8 e 8 por mês): é a proposta para a renovação.
