# SEED DE CONHECIMENTO — BEEKEEPER

> Origem: memória do Claude.ai de Jonas, consolidada em 29/10/2026.
> Status padrão de todo fato aqui: **histórico**. Nada vira `confirmado` sem validação de Jonas.
> Exceção: itens marcados **[confirmado 29/10/2026]** foram validados por Jonas nesta data.
> Status de clientes: snapshot do Kanban interno da Beekeeper (beekeeper_kanban_SALVO.html, salvo em 29/10/2026).
> Excluídos de propósito: nomes de leads e associados, documentos pessoais, IDs de contas de anúncio, chaves, senhas, e-mails pessoais.

---

## 1. Agência

- Beekeeper Agência de Marketing, Goiânia-GO. Foco exclusivo em negócios locais. Fundador: Jonas (também face da marca no Instagram @jonashenriqueod).
- Framework padrão em todo cliente: SEO + AEO + GEO.
- Antes da agência, Jonas foi consultor de vendas e vendia mais pelo site do que via Meta Ads.
- Oferta pública: gestão de Meta Ads a partir de R$ 1.000/mês, incluindo criativos, sistemas e acompanhamento.
- Produto de vídeo com Breno: 1 diária de gravação + 8 vídeos editados/mês, R$ 2.500. Breno faz produção; Jonas faz comercial e tráfego. Venda para fora da carteira atual.
- Contratos padrão: cláusulas LGPD, mínimo de 90 dias, multa de 20% sobre parcelas restantes em rescisão antecipada.
- Restrição: limite de portfólios (BM) da Meta atingido; novos clientes ficam no BM do próprio cliente com a Beekeeper como parceira.
- Nicho com melhor conversão segundo dados do próprio Jonas: estética (à frente de contabilidade e advocacia).
- Ideia em andamento: prospecção automatizada multinicho (achar negócios com presença digital fraca, oferecer análise gratuita, alimentar CRM de Prospecção). Já existe scraper de Google Maps (Playwright/Python) para oficinas.

### Equipe
- **Usuário único do workspace Beekeeper-AI: Jonas** [confirmado 29/10/2026].
- Jonas: fundador, estratégia, comercial, execução.
- Letícia Araújo: sócia/parceira operacional; contratos e pagamentos no dia a dia; usa Autentique.
- Wilson: tráfego pago (criou a campanha original de Google Ads da Marrom Motors).
- Breno: produção audiovisual.

### Ferramentas e sistemas existentes
- MCP Abency (leitura e escrita: Meta Ads, Google Ads, GA4, GSC, GBP, GTM, WordPress, Brevo, Canva, posts sociais, keywords).
- MCP CarrosseiA (pago), ferramenta padrão de carrossel: listar modelos e templates antes de escrever, 6 a 8 slides (capa + CTA final), sem travessão.
- Kommo CRM (Alma Clinic, Altiv Capital), WhatsApp Business, ExeChat (AGSMB).
- Dashboards HTML internos (GitHub Pages, organização beekeeperagencia): Finanças Pessoais, Kanban, Fluxo de Caixa, CRM de Prospecção, Relatório de Performance, Onboarding, calendário de conteúdo. Tema grafite escuro, persistência local.
- Sistema multi-cliente de performance em HTML: seletor de cliente, import de CSV do Meta Ads com detecção de duplicata, import de orçamentos por planilha colada e por PDF, pipeline com status, filtros por período com sobreposição, exportação em PDF.
- Beekeeper Rank Pro (réplica de georanking) e Dashboard de GMN (pendente de cota da API Google).
- Sistema de Contratos + Fluxo de Caixa (HTML + Supabase, Netlify), com agenda automática de vencimentos, renovações e reajustes; usado por Jonas e Letícia.
- Imagens geradas com Python/Pillow: símbolos Unicode viram quadrados vazios, usar formas desenhadas.

### Identidade Beekeeper
- Cores oficiais: amarelo #f6b119, preto #000000, branco #ffffff. Fontes: Montserrat Bold (títulos), Montserrat Medium (subtítulos).
- Logo: abelha em formato de "B" com wordmark "BEEKEEPER" slab e "AGÊNCIA" espaçado.
- Tagline: "Estruturando o digital de empresas que querem ser levadas a sério 🐝".
- Identidade oficial: amarelo, preto e branco [confirmado 29/10/2026]. O registro antigo de "cinza-escuro e laranja" está descartado.

### Marca pessoal (@jonashenriqueod)
- Estratégia 80/20 (marketing/lifestyle), fundador como cara da agência; objetivo é autoridade técnica que venda a Beekeeper.
- Carrosséis pessoais: estilo tweet (fundo branco, texto preto, Montserrat, foto circular com @ e selo verificado). CTA final só "Siga @jonashenriqueod".
- Série "Favo de Ideias": card preto, gancho em branco como elemento dominante, "FAVO DE IDEIAS" em amarelo, "↓ LEIA A LEGENDA". Sem anedotas inventadas, sem CTA vendendo serviço. Último episódio registrado: EP. 04.
- Vídeos respondendo dúvidas frequentes de clientes (Google x Instagram, avaliações, orgânico, Turbinar, seguidores). Postagem recomendada ter/qui 18h–19h.

---

## 2. Regras de estilo de conteúdo (playbook)

- Sem travessão como separador; usar quebra de linha.
- Sem hashtags em post de GMN; usar blocos de pergunta e resposta (AEO).
- Nada com cara de IA; escrever como especialista humano em SEO.
- Legendas sem bullets ou traços, parágrafos separados. Legenda complementa o roteiro, não repete.
- Descrição de YouTube em texto puro, sem markdown.
- CTA padrão: WhatsApp, salvo indicação contrária.
- Post de GMN: abertura com resposta direta, sinais de localização, CTA WhatsApp, endereço completo e site. Estruturas de definição de entidade, FAQ schema, LocalBusiness schema, NAP consistente.
- Produtos de GMN: título até 58 caracteres.
- Nomes de arquivo SEO: hífen, sem acento, sufixo de cidade.
- Roteiro de vídeo para anúncio: fala completa em primeira pessoa (o cliente falando): gancho → desenvolvimento → ponto central → pré-conclusão → fechamento. Não usar frases curtas de propaganda.
- Números em peças: "500 mil" com espaço.

---

## 3. Clientes

Legenda de relacionamento: **ativo** · **prospect** · **ex-cliente** · **a validar** (sem atualização recente).

### AGSMB / IGDM — ativo
- Contrato atual: 3 meses a partir de 01/10/2026 (término previsto em 31/12/2026) [confirmado 29/10/2026].
- Escopo no Kanban: tráfego pago, relatório semanal, solicitar vendas ao consultor (4/mês), captação de vídeos (4) e criação de artes (4).
- IGDM (Instituto de Governança e Desenvolvimento do Mutualismo) contratou tráfego para consultor de proteção veicular da AGSMB (Benjamim Neto). Site institucional do IGDM entregue (igdm.org.br).
- Verba do primeiro ciclo (agosto): R$ 500/semana. Leads direto no WhatsApp do consultor, que responde em menos de 10 minutos e etiqueta conversas (Novo Lead, Orçamento Enviado, Aguardando Vistoria, Fechado, Perdido, Moto, Carro).
- Portfólio Meta do próprio consultor, Beekeeper como parceira. Out/2026: novo consultor vai rodar no BM próprio da AGSMB, com chip ligado ao ExeChat. Cliente passou a exigir nota fiscal (CNPJ nas informações de pagamento).
- Público: base concentrada em GO/DF, maioria homens, 25–54 anos, veículos populares. Vistoria presencial em Goiânia/Aparecida, remota no resto do país.
- Diferenciais declarados (validar vigência): sem consulta SPC/Serasa, sem análise de perfil, sem renovação anual, guincho 1.000 km, carro reserva 30 dias, terceiros até R$ 100 mil, clube de benefícios, ressarcimento por perda total pela FIPE, referência a SUSEP sob LC 213/25.
- Dor principal nos roteiros: colisão (não roubo), pelo perfil de risco de Goiânia.
- Resultado consolidado 12–26/08/2026: R$ 1.143,37, 77 leads, 35 orçamentos, 2 vendas (ambas do Vídeo 3 "Prova visual de prejuízo"; mensalidades na faixa de R$ 100–120; taxa de adesão zerada). Ciclo lead → venda de cerca de 2 dias.
- Comissão do consultor por venda: R$ 100 a R$ 300.
- **Piloto sugerido para a Fase 3.**

### Maxcar (consultor Wellington) — ativo
- Proteção veicular, concorrente da AGSMB. Atuação nacional, forte em GO/DF. Verba R$ 20/dia.
- Estrutura no BM do próprio consultor, Jonas como admin.
- Escopo no Kanban (desde out/2026): tráfego pago, 6 artes, 4 vídeos (captação e edição), visita semanal.
- Maxcar e 9Eixos são empresas diferentes, sem relação [confirmado 29/10/2026].
- Jonas replicou aprendizados da AGSMB. **Regra de isolamento:** somente aprendizados genéricos/anonimizados; nenhum criativo, número ou roteiro da AGSMB.

### 9Eixos Brasil — ativo
- Proteção patrimonial mutualista para veículos pesados (caminhões, carretas, cavalos mecânicos, implementos). Goiânia e Brasil. Site 9eixosbrasil.com.br; área do associado via Hinova.
- Escopo: 10 vídeos, 10 artes, Meta Ads e Google Ads, GMN, redes sociais, YouTube. R$ 3.500/mês; verba mínima de mídia R$ 50/dia paga pelo cliente; contrato mínimo 90 dias.
- Meta Ads: ativos dentro do BM "Beekeeper Agencia"; objetivo Leads com Click-to-WhatsApp; R$ 50/dia; 1 campanha → 1 conjunto → 3 anúncios.
- Dia 1 (28/09): R$ 74,86, 10 conversas, 2 orçamentos; o do vídeo "Benefícios" virou venda.
- Sem CRM: a vendedora só repassa leads que viraram orçamento e as vendas.
- Jonas também desenhou plano de remuneração dos consultores (cerca de 10 ativos): adesão média R$ 2.500 por conjunto, mensalidade média R$ 800, permanência 12–18 meses; comissão 10% nos 5 primeiros boletos e depois R$ 30/mês fixo por associado retido; premiação só com 1º boleto pago; plano de liderança por produção de equipe.
- Identidade (do briefing original): verde-limão #E1FF00, preto e branco, fotos reais de caminhões, tipografia forte.
- Contato/sócio: Lúcio Greick Oliveira.
- Escopo no Kanban (desde set/2026): tráfego pago, relatório semanal, 8 posts de GMN, 6 artes, 4 vídeos, visitas mensais.
- **Duplicidade:** existem dois cadastros antigos ("Eixos Brasil" e "9Eixos Brasil") para o mesmo cliente. Unificar em `9eixos-brasil`.

### Aprova Brasil (contato Edson) — prospect
- Associação de proteção veicular em Goiânia e região, apresentada como a segunda do estado. 150–200 placas/mês, mas muito é reversão e troca; base estagnada.
- Projeto: leads para o comercial interno (hoje só indicação). Tráfego anterior trouxe leads de fora da região.
- Proposta de Jonas: começar só com Meta Ads, com apoio em rebranding, prova social e retenção.

### Altiv Capital Imobiliário — ativo
- Crédito com garantia de imóvel (Home Equity) e complementares. Mais de 20 bancos parceiros. Prioridade Goiânia e região metropolitana. Site altivcapitalgo.com.
- Histórico: gestor anterior quase 3 meses sem venda; mais de R$ 1.000 investidos sem venda; 144 leads sem rastreio de contato; criativos só em vídeo, considerados fracos.
- Verba R$ 50/dia. 2 vendedores (Matheus e Andressa). Sem ticket médio fixo.
- Decisões: WhatsApp único com triagem de 3 perguntas antes do vendedor; bot SDR no Kommo; campanha atual em Lead Ads com formulário instantâneo integrado ao Kommo; objetivo de enviar à Meta os avanços do lead (qualificado, análise bancária, proposta, contrato).
- **Regra vigente: imóveis a partir de R$ 300 mil** [confirmado 29/10/2026]. Versões de roteiro com R$ 400 mil / crédito R$ 200 mil estão superadas. Saldo devedor até R$ 100 mil: a validar.
- Escopo no Kanban: tráfego pago, 8 posts de GMN, 6 artes, 4 posts de YouTube, 4 vídeos, visitas.

### Alpha Soluções Ltda — ativo
- Escopo no Kanban: tráfego pago, 4 vídeos (captação e edição), 8 artes, 4 posts de GMN, 4 posts de Instagram, visita semanal.
- Contatos: Johnathan (principal) e Wesley. Produtos independentes, campanhas separadas: Plano Belcar (prioritário, maior lucro; carro e moto em campanhas separadas; retirada ao atingir 50% pago), Consórcio CNP imobiliário (Alpha é master/conveniada em Goiânia; frentes B2C e recrutamento B2B de parceiros com MEI/CNPJ) e cartas contempladas.
- Verba R$ 50/dia. Leads direto no WhatsApp (ninguém acompanha formulário).
- Regras: marca "Alpha Soluções" (não "ALPHA Consórcios"); não citar "Belcar" nos criativos porque leads vão direto à Belcar; leads às vezes confundem com garagem ou suspeitam de golpe.
- Reposicionamento pedido: público C-B com menor crédito (R$ 69 mil). Ideia de influenciador local. Jonas avaliando Google Ads.
- Pendente: retestar vídeos V3 e V4, pausados sem entrega real.

### Alma Clinic Aesthetic — ativo
- Escopo vigente (cartão de novembro/2026 do Kanban) [confirmado 29/10/2026]: tráfego pago, 8 posts de GMN, 1 post de YouTube, 4 artes, 4 posts de Instagram, visita semanal. O outro cartão da Alma no Kanban deve ser desconsiderado.
- Clínica de estética facial em Goiânia. Out/2026: novo endereço (Business Center 110, sala 801, St. Oeste). Endereço antigo no Setor Leste Vila Nova.
- Sociedade: Dra. Letícia Rodrigues saiu (out/2026). Fernanda é cofundadora e aparece nos vídeos. Despigmentação e protocolo de crescimento: Fernanda e outra profissional chamada Letícia. Botox: Giovanna Rezende, cirurgiã-dentista.
- Rinomodelação não é mais vendida. Termos proibidos históricos nesse procedimento: "sem bisturi", "sem cirurgia", "não é cirurgia", "sem anestesia geral", "sem internação", "resultado imediato".
- Nova fase: campanhas do zero, criativos novos, ads genéricos que funcionem para botox e outros serviços, R$ 1.000/semana de mídia; só vídeos por enquanto. Lista de preços atual é a nova carta de serviços.
- Atendimento: secretária anterior saiu; Kommo com agente de IA e mensagem de boas-vindas configurados por Jonas; responsável humano pelo WhatsApp indefinido.
- Histórico ago/2026: 61 conversas, R$ 397,95, 0 agendamentos; causa atribuída ao atendimento (objeções de preço/localização sem resposta, resposta lenta).
- Usada como case para prospecção de estética.

### Dr. Sérgio Almeida — ativo
- Escopo no Kanban: tráfego pago, 4 posts de GMN, 6 artes, 4 vídeos, 4 fotos no GMN, 4 posts de YouTube, visita semanal.
- Médico, CRM-GO 22160, foco em saúde mental, **sem RQE em Psiquiatria**.
- Regra fixa (CFM 2.336/23): nunca "psiquiatria/psiquiatra/especialista/especializado" junto ao nome; nunca termos disfarçados de especialidade; nunca superioridade ou promessa de cura; condições específicas não como serviço oferecido. Permitido: "saúde mental", "cuidado emocional", "bem-estar emocional", conteúdo educativo geral.
- **Risco registrado:** o cliente decidiu listar áreas de cuidado como serviços no site, contra a orientação do CFM.
- Assinatura obrigatória: Nome + "Médico" + CRM-GO 22160. Bio aprovada: "Dr. Sérgio Almeida Médico | CRM-GO 22160 Cuidado em saúde mental Presencial e online Agende sua consulta".
- Consultório: não identificar pelo nome do espaço onde está; usar "Consultório". Particular, presencial e online.
- Cores: #0A0A0A, #F5F2EC, #223A4C, dourado #B6945E só como detalhe. Instagram atual @drsergio.almeida.
- GMN com 7 grupos de áreas de cuidado. Próximo passo: gestão de tráfego (Google e/ou Meta).

### Faktor Contabilidade — ativo
- Escopo no Kanban: 8 posts de GMN, 6 artes, 4 posts de YouTube, 4 vídeos editados, visita semanal.
- Tráfego pago (Google Ads com a LP) começa em 2027 [confirmado 29/10/2026]. Até lá, sem campanha ativa.
- Boutique de contabilidade, finanças e gestão (sócios Fagner Arruda e Kaique Silva). Unidades com atendimento em Goiânia (Setor Bueno) e Brasília (Taguatinga).
- Site WordPress + Elementor + Yoast (HostGator). LP separada no Railway, para Google Ads.
- GMN Goiânia publicado (principal "Consultoria empresarial", secundária "Contador"); GMN Brasília em andamento, mesma ordem de categorias. Roteiro de lançamento em 10 etapas.
- Identidade: preto, off-white, verde-petróleo #0B3B36, Anton + Work Sans, monograma FK.

### Marrom Motors — ativo
- Escopo no Kanban: tráfego pago, 4 vídeos, 8 artes, 4 posts de YouTube, 4 posts e 4 fotos no GMN, 4 notícias no blog, visita semanal.
- Oficina em Goiânia (Jardim Novo Mundo), 70+ avaliações 5 estrelas. Serviços: troca de óleo, alinhamento 3D, balanceamento, suspensão, freios, embreagem, injeção, câmbio. **Não faz** elétrica nem ar-condicionado.
- Do briefing original (a validar): retífica de motor e reparo de câmbio automático são terceirizados; troca de óleo do câmbio é interna.
- Site WordPress + Rank Math, LocalBusiness schema, 14+ posts com FAQ schema.
- Google Ads: Search, R$ 600/mês 100% no Google (sem Meta por ora), Maximizar Conversões, programação 6h–13h seg–sex e 6h–12h sáb, grupos "Diagnóstico e Revisão" e "Serviços". Única palavra com conversão confirmada: "serviços automotivos". Campanha migrada de conta após suspensão.
- Sócios: Thiago e Marron; mecânico chefe Maycon.

### Quadros em Goiânia — ex-cliente (encerrado out/2026)
- Encerrado após o dono impulsionar posts cobrando na conta de anúncios da Beekeeper. Página e Instagram retirados do BM da agência.
- Mover para `archive/`. Manter só como fonte de lições.

### Center Pet Feliz — ativo
- Pet shop, banho e tosa, clínica (Setor Morais, Goiânia); GMN e SEO. Auditoria apontou falta de schema, sem blog e loja "em construção". Posts de GMN abrem com keyword geo e citam "Setor Morais".
- Escopo no Kanban: 4 vídeos, 8 artes, 4 posts de YouTube, 4 posts e 4 fotos no GMN, visita mensal.

### Dr. Gabriel Borges — ativo
- Advogado de associações de proteção veicular; nunca "seguro" ou "apólice".
- Escopo no Kanban: 4 vídeos (captação e edição), visita mensal.

### Inativos no Kanban (mover para `archive/`, manter só como referência)
- **Quadros em Goiânia:** ex-cliente, encerrado out/2026.
- **Alma Pilates e Fisioterapia:** ex-cliente, contrato encerrado [confirmado 29/10/2026]. Referência: ganchos afirmativos, não testemunhais.
- **Kings Barber:** barbearia no Jardim Europa; clube de assinatura; Meta Ads R$ 20/dia para WhatsApp.
- **Qualité Consultoria Gastronômica:** franquia de segurança alimentar; tom "autoridade calma e educativa".
- **Hooper do Brasil:** nutrição vegetal; assinatura "Hooper do Brasil. Especialistas em nutrição vegetal para produtividade agrícola."
- **Gestplan:** consultoria de gestão financeira; frase âncora "Crescer é fácil. Difícil é crescer mantendo o controle."
- **FOCO (Fernando Pereira):** segurança do trabalho NR01, Minaçu-GO.
- **IGDM (site institucional):** projeto concluído; o tráfego da AGSMB segue no cadastro AGSMB.

### Fora do Kanban (projetos pontuais, a validar se entram)
- **Ágil Reboque** e **Auto Socorro Souza:** reboque em Itumbiara-GO; configuração de GMN.
- **Andressa (arquiteta):** configuração de GMN.
- **Meu Imóvel Online:** imobiliária; projeto de logotipo.
- **K Layer 3D:** marca de parente de Jonas; não é cliente comercial.
- **Aprova Brasil:** prospect (ver cadastro acima).

### Tarefa interna
- O Kanban tem um cartão "Beekeeper Agência de Marketing" (conteúdo próprio: GMN, artes, YouTube, LinkedIn, Instagram), inativo desde agosto.

---

## 4. Lições (LESSONS) — histórico, amostras pequenas

1. **Conversa barata não é venda.** Alma, ago/2026: 61 conversas e zero agendamentos; gargalo no atendimento. Antes de mexer em mídia, auditar resposta, objeções e roteiro. Confiança: média.
2. **Atendimento rápido elimina uma hipótese.** AGSMB: consultor respondendo em menos de 10 minutos e etiquetando permitiu isolar a análise em criativo/oferta. Confiança: média.
3. **Frequência antes de "fadiga".** AGSMB: frequência entre 1,0 e 1,6; queda de um vídeo era CPC 2–5x mais caro, não fadiga. Confiança: média.
4. **CTR 0% é rejeição.** AGSMB: ativos com entrega e CTR de link 0% eram rejeitados pelo público. Confiança: média.
5. **Volume não é qualidade de criativo.** AGSMB: arte com mais conversas venceu por alcance/frequência; outra tinha o melhor CTR e menor custo por lead. Confiança: média.
6. **Prova concreta converteu.** AGSMB: as 2 vendas vieram do vídeo de prova visual de prejuízo com valores; colisão funciona melhor que roubo em Goiânia. 9Eixos: vídeo de benefícios gerou a primeira venda. Confiança: baixa (n pequeno).
7. **Hipótese geográfica do cliente precisa ser testada.** Quadros: vendas reais não vieram dos bairros nobres apontados pelo dono. Meta Ads não mostrou breakdown abaixo de estado nessa conta. Confiança: média.
8. **Preservar aprendizado.** Duplicar conjunto (e pausar o antigo) em vez de editar o que tem histórico.
9. **Marca intermediária desvia lead.** Alpha: citar o parceiro (Belcar) fez leads irem direto ao parceiro.
10. **Formulário sem dono vira lead perdido.** Alpha: sem ninguém acompanhando formulários, leads vão direto ao WhatsApp. Altiv: 144 leads sem rastreio impediram qualquer diagnóstico; CRM e triagem vêm antes de escalar.
11. **Ativos do cliente no BM da agência são risco financeiro.** Quadros: cliente impulsionou cobrando na conta da Beekeeper.
12. **Google Ads com amostra minúscula.** Marrom: "2 cliques → 1 lead" não é taxa de conversão confiável. Confiança: baixa.
13. **Receita recorrente muda a conta.** Proteção veicular com adesão zerada: o valor da venda está na mensalidade × permanência, não na venda inicial.

---

## 5. Conflitos e pendências (OPEN_QUESTIONS)

Resolvidos em 29/10/2026: identidade da Beekeeper (amarelo, preto e branco), regra da Altiv (imóvel a partir de R$ 300 mil), relação 9Eixos x Maxcar (empresas diferentes), usuário do workspace (só Jonas), contrato AGSMB (3 meses desde 01/10/2026), lista de clientes ativos (Kanban), escopo da Alma (cartão de novembro), Faktor com tráfego só em 2027, Alma Pilates encerrada, My Broker Alameda e Madeireira Tobias removidas.

Pendentes:
1. Altiv: limite de saldo devedor (R$ 100 mil apareceu em roteiros).
2. 9Eixos: unificar os cadastros antigos "Eixos Brasil" e "9Eixos Brasil".
3. Alma: quem atende o WhatsApp; responsáveis técnicos atuais por procedimento; carta de serviços vigente.
4. Dr. Sérgio: registrar formalmente o risco CFM da seção "Áreas de Cuidado" no site.
5. Marrom Motors: confirmar quais serviços são terceirizados.
6. Kaique Silva da Faktor e da Gestplan: mesma pessoa?
7. Faktor: GMN de Brasília publicado?
8. AGSMB: resultados de setembro e outubro e status da campanha do novo consultor.
9. Projetos fora do Kanban (reboques, Andressa, Meu Imóvel): manter cadastro ou arquivar?

---

## 6. Dívidas de segurança conhecidas (não copiar chaves)

- Supabase do sistema de contratos com RLS "Allow all" e chave pública embutida no HTML.
- Rank Pro chamando a API da Anthropic direto do navegador.
- Credenciais OAuth do projeto Google Cloud do dashboard de GMN.
- Senhas do sistema de contratos: verificar se estão em código.
