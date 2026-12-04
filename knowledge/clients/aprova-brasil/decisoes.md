# Aprova Brasil: decisões

> Origem: conversa com o Jonas em 16/11/2026 · Status padrão: histórico · Última revisão: 2026-11-16
> Formato: `templates/decisao.md`. Mais recente no topo.

### AB-006 · 2026-12-02 · Vídeos da campanha sobem como estão, sem cortes
- **Contexto:** os 5 vídeos de `Vídeos/Vídeos editados/`, com cor finalizada, têm frases faladas pela equipe da Aprova que o guia interno não confirma. São três:
  - "assistência 24 horas em todo o território nacional", em 4 vídeos (o guia fala em guincho de 200 km no total);
  - "a partir de R$ 2,90 por dia", no vídeo do acidente (a menor mensalidade registrada é de R$ 101,70/mês);
  - "mais de 6 mil associados e mais de 5 mil veículos", no do carro dos sonhos (conflito com o site, OQ-55).
  
  O Claude propôs cortar só essas frases, e depois pedir confirmação à Aprova.
- **Decisão:** usar os vídeos **exatamente como estão**, sem cortes nem edição. Isso inclui a placa visível do carro batido no vídeo do motorista de aplicativo.
- **Riscos avisados ao Jonas:** reclamação se o guincho não atender longe, cliente cobrando o preço de R$ 2,90/dia no WhatsApp e números diferentes do site.
- **Quem decidiu:** Jonas ("não corte nada.. use como está!!!!!!!!!", 02/12/2026).
- **Pendente:** mandar a confirmação escrita da Aprova sobre os 3 pontos, para ficar registrada. A mensagem pronta foi enviada ao Jonas.
- **Critério de revisão:** se surgir reclamação sobre guincho ou preço, ou se a Aprova corrigir algum dos dados.

### AB-005 · 2026-11-25 · Umbler Talk, plano Essencial, para o atendimento dos leads
- **Contexto:** os leads do tráfego pago vão cair no WhatsApp do comercial, e a Aprova não tinha caixa de entrada compartilhada nem funil para medir conversa → cotação → adesão (OQ-56). O Gustavo (Aprova) perguntou sobre os planos "BASIC" e "PLUS"; no site da Umbler em 25/11/2026 os planos são Essencial, Impulso e Escala.
- **Decisão:** contratar a Umbler Talk no plano **Essencial, 2 atendentes, R$ 199,80/mês** (R$ 99,90 por atendente/mês, preço do anual). Começar só com o chatbot visual (textos fixos e aprovados), sem agente de IA.
- **Alternativas consideradas:** Impulso (mínimo de 3 atendentes, R$ 449,70/mês: distribuição automática de leads, campanhas e API/webhooks). Fica para quando o volume crescer.
- **Quem decidiu:** Aprova, com aprovação repassada pelo Jonas ("plano umbler 199,80 aprovado", 25/11/2026).
- **Evidência:** a.umbler.com/br/talk (25/11/2026); `Desktop/Aprova Brasil/Atendimento/2026-11-25_implantacao-umbler-talk.md`.
- **Critério de revisão:** depois de 3 meses, ou antes disso se os 2 atendentes não derem conta da fila. Antes de assinar o anual, confirmar a regra de upgrade com a Umbler.

### AB-004 · 2026-11-24 · Guia interno da Aprova vira a fonte da verdade
- **Contexto:** a Aprova mandou o "Guia interno de informações" (nov/2026) para Marketing, Comercial e Atendimento (F-008). Ele contradiz propostas e rascunhos em pontos sensíveis: lote 07, quatro planos (Plus, Master, Premium, Platinum), moto com os mesmos limites em qualquer plano, guincho em colisão com km limitado, nada de "todo o Brasil".
- **Decisão:** o guia prevalece sobre site, propostas e Instagram. Foram corrigidos em 24/11/2026: `perfil.md`, `oferta.md`, LP (planos, benefícios, endereço, FAQ), pacote do GMN (16 produtos, 20 posts, artes, PDF e perguntas, de 22 para 14), vídeo de Meta Ads (trecho "em todo o território nacional" cortado) e rascunhos antigos em `reports/aprova-brasil/`.
- **Alternativas consideradas:** manter os textos das propostas até a Aprova responder às perguntas. Descartado: o próprio guia manda não prometer o que não está confirmado.
- **Quem decidiu:** Jonas ("se alimente disso, TUDO", 24/11/2026).
- **Evidência:** `guia-interno-2026-11.md`.
- **Critério de revisão:** quando a Aprova responder às pendências do guia (fim de ano, rastreador de moto, ClubGas, calendário de posts) e à OQ-61 (Master).

### AB-003 · 2026-11-17 · Roteiros no gancho de prova real de prejuízo
- **Contexto:** a v1 dos roteiros para a gravação de 18/11 usava ângulos diferentes dos outros clientes do segmento (carro reserva, app, sede, vidros).
- **Decisão:** usar o mesmo tipo de gancho que já funciona no segmento, prova real de prejuízo, focado no que vende: colisão, incêndio em caso de colisão, assistência 24h e terceiros. Valores só dos benefícios da Aprova (F-001). As falas são próprias, sem cópia literal (0,1% de sequências de 7 palavras em comum na checagem).
- **Alternativas consideradas:** v1 com ângulos próprios (fica de reserva para a próxima gravação).
- **Quem decidiu:** Jonas ("eu quero o mesmo gancho da agsmb, prova real prejuizo.. não pode mudar muita coisa", 17/11/2026).
- **Evidência:** `reports/aprova-brasil/conteudo/2026-11-17_roteiros-gravacao-v2-prova-de-prejuizo.md`.
- **Critério de revisão:** custo por conversa e taxa conversa → cotação dos 6 vídeos depois de 7 dias de veiculação.

### AB-002 · 2026-11-16 · LP institucional como primeiro passo
- **Contexto:** o site atual é uma página única com depoimentos de modelo ("Lorem ipsum"), números conflitantes e pouco texto indexável.
- **Decisão:** o primeiro entregável é uma LP institucional, com estrutura inspirada em sites públicos do segmento indicados pelo Jonas (Solidy, Universo AGV, Maxcar, AGSMB). Foram usados só como referência de seções; nenhum texto, número ou identidade de cliente da agência foi copiado.
- **Alternativas consideradas:** começar direto pelo Meta Ads (proposta do SEED). O Jonas priorizou a LP.
- **Quem decidiu:** Jonas ("primeiro passo é criar uma LP institucional para eles").
- **Evidência:** F-002, F-006.
- **Critério de revisão:** validação das 10 pendências do README da LP com o cliente, antes de publicar.

### AB-001 · 2026-11-16 · Aprova Brasil vira cliente e ganha cadastro
- **Contexto:** a D-014 (30/10/2026) deixava a Aprova Brasil sem cadastro enquanto era prospect.
- **Decisão:** cadastro criado em `knowledge/clients/aprova-brasil/`.
- **Quem decidiu:** Jonas ("Novo cliente: APROVA BRASIL" e "Sim, criar cadastro", 16/11/2026).
- **Evidência:** conversa de 16/11/2026.
- **Critério de revisão:** contrato e escopo confirmados.
