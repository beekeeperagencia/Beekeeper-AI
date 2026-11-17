# Aprova Brasil: plano estratégico de 90 dias

> Data: 2026-11-16 · Status: proposta para o Jonas aprovar · Fontes: cadastro `aprova-brasil` (F-001 a F-006), auditoria do site (`2026-11-16_auditoria-site.md`), playbook de heurísticas
> Nenhuma ação externa sai deste documento sem aprovação do Jonas. Valores de verba e metas: não disponível até o contrato.

## 1. Diagnóstico
| # | Problema | Evidência | Status |
|---|---|---|---|
| D1 | Entrada de associados depende de indicação | SEED: "hoje só indicação" | histórico |
| D2 | Base estagnada; boa parte das adesões é reversão e troca | SEED: 150 a 200 placas/mês, muito é reversão e troca | histórico |
| D3 | Tráfego pago anterior trouxe lead de fora da região | SEED | histórico |
| D4 | O site derruba a confiança de quem pesquisa antes de fechar | depoimentos "Lorem ipsum", números conflitantes, sem H1 e sem description | confirmado na leitura do site, 16/11/2026 |
| D5 | Medição frágil | 2 contas do Google Ads, Pixel direto e GTM, nenhum evento de conversão no código | confirmado no HTML, 16/11/2026 |
| D6 | Prova social subaproveitada | nota 4,1 com 123 avaliações no Google; destaque "Indenizados" no Instagram sem uso em anúncio | confirmado, 16/11/2026 |

Leitura: o gargalo não é só falta de lead. Mesmo com mídia, um site que parece abandonado e uma medição que não separa conta e evento fariam a campanha otimizar no escuro (heurística 5: sem registro de leads não há diagnóstico de funil). Por isso a ordem é **confiança e medição primeiro, mídia depois**.

## 2. Objetivo
- **Principal:** associados novos líquidos por mês (adesão nova com 1º boleto pago, sem contar troca de veículo e reversão).
- **Secundário:** permanência. Em mensalidade, o valor está em mensalidade × meses de permanência (heurística 8).
- Metas numéricas: não disponível. Definir com o cliente depois de 30 dias de medição limpa.

## 3. Funil que vamos medir
Conversa no WhatsApp → cotação enviada → vistoria feita → adesão (1º boleto pago) → associado ativo no mês 3, 6 e 12.

O consultor marca cada conversa com a origem. A mensagem pronta dos botões da LP já identifica de onde veio ("Quero uma cotação de proteção para a minha moto" etc.). Registro mínimo: planilha ou CRM com data, origem, veículo, etapa e motivo de perda. Sem nome de lead na base da agência (Lead-001...).

## 4. Fases
### Fase 0 · Semanas 1 e 2: base e medição
1. Edson responde a mensagem de onboarding (informações e acessos).
2. Validar as 12 pendências do README da LP e publicar a LP.
3. Auditoria do GTM em leitura: escolher **uma** conta Google Ads, tirar o Pixel duplicado, criar Lead no clique do WhatsApp (`clique_whatsapp`), instalar GA4.
4. Search Console verificado e sitemap enviado.
5. Combinar com o comercial o registro de leads e as etiquetas por origem.
6. Pedir avaliações no Google aos associados atendidos recentemente (QR code no balcão e mensagem depois de reparo ou indenização). A resposta a todas as avaliações é do Jonas ou do cliente.

**Critério para avançar:** LP no ar, 1 evento Lead disparando por clique (Pixel Helper e Tag Assistant), registro de leads funcionando.

### Fase 1 · Semanas 3 a 6: Meta Ads de lançamento
- **Campanha:** Mensagens para o WhatsApp, no BM do próprio cliente com a Beekeeper como parceira (restrição estrutural da agência).
- **Localização:** Goiânia e região metropolitana, só "pessoas que moram no local". Lista de cidades a confirmar com o cliente (OQ-57). Resposta direta ao D3.
- **Conjuntos:** (A) moto, (B) carro e caminhonete. Ticket, linguagem e objeção são diferentes. Sem segmentação por interesse no início (público amplo com criativo segmentando).
- **Criativos:** 3 vídeos (roteiros prontos em `conteudo/`), 1 carrossel e estáticos com foto real da sede e da equipe. Textos em `2026-11-16_estrutura-meta-ads.md`.
- **Leitura semanal:** custo por conversa, taxa conversa → cotação e cotação → adesão. Ajuste só depois de 7 dias com veiculação e com o n informado (heurísticas 9 e 11).
- **Verba:** não disponível. Definir com o Jonas.
- **Categoria especial de anúncio:** conferir na criação se a Meta exige "produtos e serviços financeiros" para proteção veicular no Brasil [a validar].

### Fase 2 · Semanas 5 a 10: prova social e busca local
- Google Perfil da Empresa: 2 posts por semana (lote inicial pronto em `gmn/2026-11_posts.md`), fotos reais e resposta a todas as avaliações.
- Depoimentos autorizados (vídeo de associado indenizado é o criativo mais forte do segmento) entram nos anúncios e na LP.
- Google Ads de pesquisa ("proteção veicular goiânia", "proteção veicular moto goiânia"): só depois da conversão limpa na conta escolhida. Volume de busca via Abency consome cota: pedir ao Jonas.
- Blog: 1 artigo por mês com foco local (pauta abaixo).

### Fase 3 · Semanas 9 a 13: retenção e indicação
- O programa de indicação já existe (R$ 50 e 10%, vigência a validar). Transformar em campanha: peça para o associado compartilhar e anúncio para público semelhante aos associados (lista enviada pelo cliente direto ao Gerenciador, nunca salva na base da agência).
- Régua de WhatsApp para a base: boas-vindas, lembrete do app, aviso de assistência antes de feriado, pesquisa de satisfação depois de evento.
- Medir cancelamento mensal com o cliente. Sem esse número, não dá para calcular a receita recorrente.

## 5. Pauta de conteúdo (Instagram e blog)
| Tema | Formato | Objetivo |
|---|---|---|
| Como funciona a proteção associativa e por que o preço é diferente | carrossel + artigo | quebrar a principal objeção (roteiro do carrossel pronto) |
| Sem análise de perfil: quem pode dirigir | vídeo | diferencial |
| O que fazer na hora de um acidente | carrossel | utilidade e salvamento |
| Assistência 24h na estrada | vídeo | feriados de fim de ano |
| Associado indenizado conta como foi | vídeo depoimento | prova social (com autorização) |
| Chuva e alagamento em Goiânia: como agir | artigo + post | sazonalidade (novembro a março) |
| Proteção para moto de trabalho | vídeo | público de moto |
| Bastidores da sede e da equipe | reels | confiança |

## 6. Riscos e compliance
- Termos proibidos da seção "Proteção veicular" da compliance-matrix nunca descrevem o produto.
- Preço só "a partir de" e com vigência confirmada. Mensalidade é "média" e varia com o rateio.
- "Cadastrada na Susep" e "100% da Tabela FIPE" só depois de confirmados (OQ-53, item 11 do README da LP).
- Isolamento: nenhum dado, criativo ou ângulo de outro cliente do grupo de proteção veicular entra aqui (CLAUDE.md).

## 7. Decisões do Jonas
1. Aprovar a ordem das fases (medição antes de mídia).
2. Verba de Meta Ads e início previsto.
3. Lista de cidades da segmentação (OQ-57).
4. Se o Google Ads entra no escopo agora ou só na Fase 2.
