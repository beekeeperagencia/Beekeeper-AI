# Pendências e conflitos

> Aguardam validação do Jonas. Ao resolver: mover para "Resolvidas" com data e decisão (e registrar em DECISIONS se for decisão).

## Abertas

### Do SEED
- **OQ-01 · altiv-capital:** limite de saldo devedor (R$ 100 mil apareceu em roteiros).
- **OQ-02 · 9eixos-brasil:** cadastros antigos "Eixos Brasil" e "9Eixos Brasil" fora deste workspace (Kanban, Claude.ai) ainda precisam ser unificados. Aqui já está unificado.
- **OQ-03 · alma-clinic:** quem atende o WhatsApp; responsáveis técnicos atuais por procedimento; carta de serviços vigente.
- **OQ-04 · dr-sergio-almeida:** registrar formalmente com o cliente o risco CFM da seção "Áreas de Cuidado" no site.
- **OQ-05 · marrom-motors:** quais serviços são terceirizados.
- **OQ-06 · faktor:** Kaique Silva da Faktor e da Gestplan é a mesma pessoa?
- **OQ-07 · faktor:** GMN de Brasília publicado?
- **OQ-08 · agsmb:** resultados de setembro e outubro e status da campanha do novo consultor. **Prazo: 15/11/2026** (D-008).
- **OQ-09 · archive:** projetos fora do Kanban (reboques, Andressa, Meu Imóvel): manter cadastro ou arquivar? Hoje em `knowledge/archive/projetos-pontuais.md`.

### Novas (Sessão 2)
- **OQ-14 · dr-gabriel-borges:** regras de publicidade da advocacia (Código de Ética da OAB) aplicáveis aos vídeos. Incluir na compliance-matrix?
- **OQ-15 · AGSMB, marco regulatório:** confirmar vigência de LC 213/2025 e Resolução CNSP 491/2026 com fonte oficial antes de citar em peça.

- **OQ-18 · 9eixos-brasil, migração de BM:** executar o plano de `knowledge/clients/9eixos-brasil/decisoes.md` (validar regras atuais da Meta, combinar com o cliente, definir data).

### Novas (Sessão 3, construção dos agentes)
- **OQ-19 · pontos de corte e listas propostos pelo Claude:** validar ou ajustar. Todos estão em `scripts/mapeamentos/` e são editáveis:
  - `limiares.json`: confiança baixa abaixo de n = 30 e média abaixo de 100; CTR 0% conta como rejeição a partir de 1.000 impressões; fadiga só com frequência ≥ 2,0 e piora ≥ 30% no custo por resultado; suspeita de atendimento a partir de 30 conversas sem venda; candidato a negativa no Google com R$ 30 ou 10 cliques sem conversão.
  - `revisao.json`: frases com "cara de IA" e palavras de promessa que geram alerta.
  - `google_ads.json`: termos de intenção errada (curso, emprego, grátis...).
  - `motivos_perda.json`: palavras que classificam perda em mídia, oferta, atendimento, lead que sumiu e CRM.
- **OQ-20 · instalar ffmpeg (e transcrição, ex.: Whisper)?** Sem isso, o Editor de Vídeo só gera os comandos e a legenda fica com tempo estimado. Instalar exige aprovação (CLAUDE.md).
- **OQ-21 · limites de plataforma marcados "a validar":** post de GMN 1.500 caracteres, descrição de produto 1.000, resposta a avaliação 4.096, imagem no Meta até 30 MB, legenda de vídeo com 2 linhas de 42 caracteres e até 17 caracteres/s, áudio em -14 LUFS. Conferir na interface vigente e com o Breno (padrão de legenda e áudio).
- **OQ-22 · exports reais:** um CSV real do Meta e um do Google Ads (qualquer cliente, só para conferir os cabeçalhos) validam os mapeamentos. Hoje os parsers só foram testados com dados sintéticos.
  - 31/10/2026: **Meta validado** com o export da AGSMB (gasto, data final, veiculação e detalhamento por idade ajustados, ver CHANGELOG). **Google pendente:** fica para a sessão da Marrom Motors (isolamento, decisão do Jonas em 31/10/2026).
- **OQ-23 · agentes do plano que não foram construídos:** o Estrategista de Tráfego (planejamento de campanha por arquivo de importação) e o Analista de CRM (Kommo) ficaram de fora da lista desta sessão. Rastreamento entrou no Gestor de Tráfego e qualidade de leads no Analista. Construir os dois depois ou manter fora?
- **OQ-24 · Aprova Brasil no Revisor:** o Revisor acusa menção a outro cliente pelos nomes do `memory/INDEX.md`. A Aprova Brasil não tem cadastro (D-014), então uma menção a ela numa peça da AGSMB, Maxcar ou 9Eixos passa sem alerta. Vale ter uma lista curta de "nomes sensíveis sem cadastro", ou isso contraria a D-014?

### Novas (Sessão 4, piloto AGSMB, 31/10/2026)
- **OQ-25 · agsmb, premissa do parser:** o Meta deixou "Resultados" e CTR vazios nas faixas de idade sem evento, e a consolidação tratou vazio como zero. Conferir no Gerenciador se outubro (01 a 30/10) fecha em **38 conversas e R$ 507,66**. Se não fechar, a premissa cai.
  - 01/11/2026, **conflito:** Jonas conta **61 conversas em outubro**, contra 38 no export (01 a 30/10). A origem da contagem do Jonas (Gerenciador, coluna, período ou etiquetas do WhatsApp) ainda não foi informada. A reconciliação pelo Abency não foi possível: conta bloqueada, `trial_expired` (D-022).
  - 01/11/2026: o 61 vem da visão geral da conta no Gerenciador, outubro inteiro (Jonas). O export novo (F-004, 01 a 31/10) trouxe só o conjunto VENDAS: 18 conversas. Somado ao LEADS de 01 a 30/10 (23), dá 41. Ficam cerca de 20 conversas sem origem. Hipótese principal (H-f, seção 10 do relatório): outras campanhas ou conjuntos nesta conta, fora dos exports. Falta export por campanha e conjunto, sem filtro de veiculação e por dia, mais o gasto da visão geral.
- **OQ-26 · agsmb, gasto de outubro:** R$ 507,66 contra o teto de R$ 1.500 (2 conjuntos × R$ 25 × 30). Houve outra conta ou BM (novo consultor) rodando para a AGSMB? O conjunto LEADS começou ou mudou em 20/10? Pede série diária por conjunto.
  - 01/11/2026: Jonas informa que as campanhas rodaram todos os dias de outubro. Se isso se confirmar na série diária, cai a hipótese de pausa, e ficam: orçamento menor antes do valor visto no export, subentrega ou verba em outra conta. Série diária ainda não disponível (Abency bloqueado).
- **OQ-28 · padrão de nome do inbox:** `<slug>_<tipo>_<AAAA-MM-DD>` não comporta um export em vários arquivos (14 do mesmo cliente, tipo e data). Proposta: aceitar sufixo opcional `<slug>_<tipo>_<AAAA-MM-DD>_<parte>.<ext>` (ex.: `_campanhas`, `_termos`). Aprovar antes de mudar o `triagem`.
- **OQ-29 · ferramenta, divergências do piloto:** no rascunho do `auditar-meta`, (a) o total de resultados fica "não disponível" quando algum anúncio não tem resultado, mesmo com soma possível; (b) a CTR de link informada pela plataforma não aparece quando falta "Cliques no link"; (c) a janela de atribuição é fixa como "não disponível" mesmo com a coluna no export. O relatório final foi completado à mão. Corrigir no código?
- **OQ-30 · agsmb, vigência de preço:** o Vídeo 1 se chama "A partir de 2,00". Se o criativo anuncia valor, confirmar a vigência com o cliente (compliance-matrix). O criativo não foi visto.

## Resolvidas
- **31/10/2026 · OQ-27:** os 14 CSVs do Google Ads no inbox são todos da Marrom Motors (Jonas). O "arquivo da AGSMB" era o export do Meta, lido pelo Claude como se fosse um dos do Google. A AGSMB não roda Google Ads. Pelos cabeçalhos, os arquivos são downloads dos cartões da "Visão geral", não os relatórios de termos, palavras-chave e campanhas que o parser espera: conferir na sessão da Marrom.
- **30/10/2026 · OQ-12:** D-011 (LESSONS fora de tarefas de cliente) e D-012 (compliance em fonte única) aprovadas por Jonas.
- **30/10/2026 · OQ-10:** escopo da 9Eixos = Kanban (D-019).
- **30/10/2026 · OQ-11:** risco do BM aceito; migração planejada (D-020, OQ-18).
- **30/10/2026 · OQ-13 e OQ-16:** hooks de isolamento e de shell aprovados para a Sessão 3 (D-017).
- **30/10/2026 · OQ-17:** nada sensível no Beekeeper-Privado; barreira real reavaliada quando necessário (D-018).
- **29/10/2026 (SEED):** identidade da Beekeeper (amarelo, preto e branco); regra da Altiv (imóvel a partir de R$ 300 mil); 9Eixos x Maxcar (empresas diferentes); usuário do workspace (só Jonas); contrato AGSMB (3 meses desde 01/10/2026); clientes ativos (Kanban); escopo da Alma (cartão de novembro); Faktor com tráfego só em 2027; Alma Pilates encerrada; My Broker Alameda e Madeireira Tobias removidas.
