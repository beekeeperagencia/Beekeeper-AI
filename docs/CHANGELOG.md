# Changelog

## 05/12/2026 · Estúdio de social media na nuvem, Fase 1 (iPad da Letícia)
- `scripts/nuvem/setup.sh`: monta a máquina da nuvem (ffmpeg, faster-whisper, yt-dlp, rclone, fontes das identidades). `scripts/nuvem/ao-abrir.sh` (hook SessionStart, só na nuvem): instala o que faltar, junta a `main`, confere o Drive e mostra aviso de sincronia. `scripts/nuvem/drive-estrutura.sh`: pastas do Drive "Beekeeper Social" por cliente.
- `docs/estudio-nuvem.md`: como o Claude trabalha no estúdio e o passo a passo do Jonas (pasta no Drive, `rclone authorize`, ambiente em claude.ai/code).
- Hooks rodam no Windows (`py -3`) e na nuvem (`python3`). `guarda_shell`: na nuvem libera só `git push origin claude/<ramo>` (nunca main, força ou exclusão); bloqueia `rclone delete/purge/move/sync`. Testes novos em `tests/test_guarda_shell.py`.
- `scripts/arte/render.mjs` roda nos dois lugares (`scripts/arte/package.json` com puppeteer para a nuvem). Logo oficial em `knowledge/agency/marca/`. Plugin do Remotion registrado em `.claude/settings.json`.
- Falta (Jonas, tudo pelo iPad): chave própria no Google Cloud, autorizar o Drive no OAuth Playground e configurar o ambiente. A chave compartilhada do rclone está sendo desativada em 2026; o notebook não entra nesse caminho.

## 04/12/2026 · Mensageiro automático com o GitHub
- `scripts/sincronizar/sincronizar.ps1`, no Agendador de Tarefas do Windows a cada 2 h (8h às 20h), sem usar o Claude: commit do notebook, junta a main e as branches da nuvem, verificação de higiene e envio. Em conflito ou problema, para sem apagar nada e grava `SINCRONIA-AVISO.txt`. Registro em `logs/sincronia.log`.
- Imagens de `reports/` saem do GitHub (ficam só no notebook) para o repositório não crescer.
- Prompt "Fim do dia" agora envia ao GitHub. Aprovado pelo Jonas em 04/12/2026.

## 03/12/2026 · Base pronta para trabalhar fora do notebook (iPad da Letícia)
- `historico-conversas.md` em 13 clientes e na Beekeeper: resumo das conversas do Jonas no Claude Code até 03/12 (linha do tempo, decisões, reprovações, rotinas, pendências), sem senha, token, nome de lead ou valor cobrado pela agência. Projetos sem cadastro: `knowledge/clients/beekeeper/projetos-avulsos.md`.
- `knowledge/agency/preferencias-jonas.md`: preferências de trabalho que estavam só na memória do Claude Code do notebook.
- `GUIA-IPAD.md` e `docs/prompts-por-cliente.md` (prompt de abertura por cliente, cadastro de cliente novo e fim do dia).
- `.gitignore`: `node_modules/`. Commit junto das alterações pendentes de outras conversas (agentes novos, fichas, relatórios), que estavam sem commit.
- Subir para um GitHub privado contraria a D-002 (Git só local) e a D-003 (push bloqueado): aguarda decisão do Jonas.

## 27/11/2026 · Equipe de agentes por cliente (começando pela Marrom Motors)
- Pedido do Jonas: um agente (boneco) por função, trabalhando para cada cliente. Para a Marrom: tráfego Meta e Google, designer, copy, SEO + AEO + GEO, social media, revisor e tendências.
- Agentes novos (beta, não testados): `copy` (roteiros e texto de anúncio), `tendencias` (Google Trends, TikTok, YouTube) e `analista-busca` (GMN, site, blog e citação nas IAs, unindo `seo-site` e `gmn`).
- `social-media` deixou o roteiro para o `copy` e passou a cuidar de calendário e agendamento, com aprovação post a post. `designer` passou a fazer carrossel em HTML.
- Ficha da equipe: `knowledge/clients/marrom-motors/equipe-agentes.md`.
- Arquivar `seo-site` e `gmn` aguarda ok do Jonas. Abency com teste vencido em 27/11/2026: os agentes ficam sem leitura de Google Ads, GMN e Search Console até decidir.

## 18/11/2026 · Aprova Brasil: roteiro para aplicativo e táxi; exportação da LP
- Fato novo do Jonas: uso em aplicativo e táxi incluído no plano sem taxa adicional (`oferta.md`, a validar com a Aprova).
- Roteiro com 3 ganchos, versão de 15 s, mensagens prontas e texto de anúncio: `reports/aprova-brasil/conteudo/2026-11-18_roteiro-aplicativo-e-taxi.md` e Word/PDF em `Desktop/Aprova Brasil/Roteiros/`. Sem marca de aplicativo. Conferência frase a frase: 0 igual a concorrentes; `bk.py revisar`: 0 erro.
- LP: exportação em HTML de arquivo único e apresentação em PDF/PNG refeita para celular em `Desktop/Aprova Brasil/LP/`. Corrigido no CSS o `.wrap` do celular que zerava o espaço da faixa final e do rodapé.

## 17/11/2026 · Aprova Brasil: 5 roteiros curtos
- A partir de 2 roteiros curtos que o Jonas colou como referência de desempenho no segmento: `reports/aprova-brasil/conteudo/2026-11-17_roteiros-curtos-5-videos.md` (prejuízo de 20 mil/100 mil, carro que ia virar dívida com preço por dia, assistência 24h, carro reserva, terceiros até R$ 200 mil). Falas próprias: conferência frase a frase com 0 frase igual (um gancho idêntico foi trocado). Preço por dia de referência: cotação do Celta 2008 (R$ 156,70/mês), a confirmar.
- Word e PDF em `Desktop/Aprova Brasil/Roteiros/`.

## 17/11/2026 · Aprova Brasil: roteiros v2 (prova real de prejuízo)
- Jonas pediu o mesmo gancho de prova real de prejuízo usado no segmento (AB-003). Novos 6 roteiros: orçamento de colisão, terceiros (R$ 200 mil, Platinum), incêndio em caso de colisão, guincho e assistência 24h (1.000 km; guincho em colisão sem limite de km 2x/ano), associado real e pergunta no posto. Valores só das propostas da Aprova (F-001); os níveis de R$ 100 mil a R$ 500 mil não constam nas propostas.
- Checagem de cópia literal: 7,3% de sequências de 7 palavras em comum na 1ª redação, reescrita até 0,1% (um trecho de instrução de cena). `bk.py revisar`: 0 erro.
- Word para a gravação: `Desktop/Aprova Brasil/Roteiros/Aprova_6-roteiros-prova-de-prejuizo_gravacao-18-11.docx`. A v1 virou `RESERVA_Aprova_6-roteiros-beneficios.docx`.

## 17/11/2026 · Aprova Brasil: 6 roteiros para a gravação de 18/11
- `reports/aprova-brasil/conteudo/2026-11-17_roteiros-gravacao-6-videos.md`: 6 roteiros (carro reserva, sem análise de perfil, aplicativo, moto, tour da sede, vidros), 3 ganchos e versão de 15 s cada, ordem de gravação e checklist. `bk.py revisar --tipo roteiro`: 0 erro nos 6.
- Versão para o cliente sem notas internas: `Desktop/Aprova Brasil/Roteiros/Aprova_6-roteiros_gravacao-18-11.docx`.
- **Isolamento (pedido explícito do Jonas, 17/11/2026):** para pegar "a mesma pegada" dos roteiros do segmento, esta tarefa leu os roteiros de vídeo da AGSMB (`Desktop/AGSMB/Criativos`) e da Maxcar (`Desktop/MAXCAR/Roteiros videos - nov 2026`, `reports/maxcar`). Da 9Eixos não havia roteiro em texto. Uso restrito ao formato, registrado no playbook anonimizado `roteiro-protecao-veicular.md` (OQ-58). Checagem de cópia por sequências de 5 palavras: 0,9% em comum, só termos genéricos. Chuva, moto como renda, carro parado e o modelo de mensagem pronta coincidiam na 1ª versão e foram trocados.

## 16/11/2026 · Cadastro da Aprova Brasil
- Cliente novo `aprova-brasil` (Jonas: "Sim, criar cadastro"), criado com `bk.py cadastro-novo`: perfil, marca, oferta, decisoes (AB-001, AB-002) e fontes (F-001 a F-006). Fatos como "histórico", vindos do site, do Instagram, do Google, das propostas em PDF e do SEED.
- D-023 supera a D-014 (sem alterar o texto dela). INDEX atualizado.
- OQ-51 aplicada com aprovação do Jonas: `aprova-brasil` no grupo de concorrentes do CLAUDE.md e na seção de proteção veicular da compliance-matrix. OQ-24 resolvida junto. `tests/test_revisor.py` atualizado com o slug novo; 178 testes passando. Abertas: OQ-52 a OQ-56.
- LP institucional (F-006) movida para `Desktop/Aprova Brasil/LP`, com `CLAUDE.md` na pasta apontando para o cadastro. Ajustes após `bk.py seo-pagina` e `bk.py rastreamento`: meta description com 150 caracteres, `<noscript>` do GTM (comentado) e `text=` nos 11 links de WhatsApp.
- Rascunho de mensagem de onboarding para o Edson: `reports/aprova-brasil/2026-11-16_mensagem-onboarding.md` (envio pelo Jonas).
- Pacote de início da Aprova (rascunhos, todos com `bk.py revisar` sem erro): auditoria do site atual (`seo-pagina` e `rastreamento`), plano estratégico de 90 dias, `kpis.md`, estrutura e 6 textos de Meta Ads, 3 roteiros de vídeo, 1 carrossel e 4 posts de GMN (validados com `gmn-post`). OQ-57 aberta (cidades, verba e início).

## 12/11/2026 · Canva conectado
- Conector oficial do Canva conectado pelo Jonas. Teste de leitura: 10 designs e 1 kit de marca.
- `.claude/settings.json`: ferramentas do Canva que criam, alteram, exportam ou comentam ficam em "ask", com os nomes do terminal e do app desktop. Leitura liberada.
- `docs/INTEGRATIONS.md`: seção do Canva e alerta de que, no app desktop, os conectores têm outro nome e o bloqueio de escrita do Abency, CarrosseiA e Claude Docs não vale (OQ-48).
- `knowledge/agency/ferramentas.md`: Canva, ElevenLabs e Meta Ads oficial na tabela.
- Plugin Marketing: ainda não adicionado.
- **Trava de escrita no app desktop (OQ-48, aprovada pelo Jonas):** deny e ask do Abency, CarrosseiA e Claude Docs repetidos com os nomes que esses conectores têm no app. Teste: `delete_post` com id falso foi negado. Nova pendência: regras para o Meta Ads oficial e a ElevenLabs (OQ-49).
- **Meta Ads oficial e ElevenLabs travados (OQ-49):** escrita do Meta em "ask" e apagar em "deny"; ligações em lote, telefone, WhatsApp, implantar agente e apagar da ElevenLabs em "deny", geração com crédito em "ask". Testado.
- **Achado:** as travas só valem no Beekeeper-AI; as pastas de cliente não têm nenhuma. Proposta pronta em `docs/permissoes/travas-conectores.json` para a configuração de usuário. A primeira tentativa foi barrada pela proteção do Claude Code; com o ok do Jonas, aplicado na configuração de usuário (OQ-50 resolvida). As travas valem agora em todas as pastas.

## 12/11/2026 · ffmpeg instalado e Editor de Vídeo testado de verdade
- **Instalação:** ffmpeg 9.0.2 full build (Gyan) via winget, com aprovação do Jonas ("Sim, item 2"). Hash verificado pelo winget; no PATH do usuário.
- **Teste real (vídeo sintético):** os comandos de `bk.py ffmpeg-plano` rodaram sem erro e geraram 9:16 (1080×1920) e 4:5 (1080×1350), H.264 + AAC, com legenda gravada e loudnorm em -14 LUFS.
- **Defeito achado e corrigido:** a legenda saía em fonte padrão, porque o ffmpeg (libass) não enxerga fontes instaladas só para o usuário (a Montserrat está assim). `video.plano_ffmpeg` ganhou `pasta_fontes` ("auto" procura a fonte em `%LOCALAPPDATA%\Microsoft\Windows\Fonts` e adiciona `fontsdir`). Conferido num quadro: legenda em Montserrat. Teste novo em `tests/test_video.py`.
- **Atualizados:** agente `editor-video` (executa só com ok do Jonas), Skill `edicao-video`, ENVIRONMENT (ffmpeg, Node 26), ARCHITECTURE, ROADMAP, STATE, OQ-20 (fica só a transcrição local).
- **Não alterado:** `scripts/bk.py` ainda imprime "ffmpeg não instalado"; o arquivo tem mudanças de outra sessão sem commit (OQ-20).

## 12/11/2026 · Cérebro dos clientes: cadastros completados com o trabalho do Desktop
**Pedido do Jonas:** montar o "cérebro" de cada cliente para que toda sessão nova já comece sabendo. Feito numa sessão só, com autorização explícita para passar por todos os clientes. Cada cadastro foi escrito só com a pasta e as sessões do próprio cliente; nenhum dado de um entrou no de outro (concorrentes de proteção veicular inclusive).

**Fontes lidas:** CLAUDE.md, PENDENCIAS e docs das LPs (Altiv, Dr. Sérgio), planos e relatórios de campanha (Altiv, AGSMB, Maxcar, 9Eixos, Marrom), análises do Perfil do Google e do Google Ads (Marrom, Dr. Sérgio), estudos e artes, pauta de reunião (Center Pet), llms.txt das LPs (Dr. Sérgio, Faktor) e as últimas mensagens das sessões de cada cliente. Tudo registrado em `fontes.md` como "histórico".

**Cadastros:**
- Novos arquivos `marca`, `oferta`, `campanhas`, `kpis` e `decisoes` onde havia conteúdo real: Altiv (todos), Dr. Sérgio, Marrom, AGSMB, Maxcar, 9Eixos (oferta e decisão), Center Pet, Faktor.
- `perfil.md` atualizado em Altiv, Dr. Sérgio, Marrom, Center Pet (reescritos, fatos confirmados mantidos sem alteração) e AGSMB, Maxcar, Faktor, Alpha, Dr. Gabriel (acréscimos).
- Cliente novo `confidence-imports`, com relacionamento "a validar" (OQ-40).
- `knowledge/agency/marketing-proprio.md`: campanhas da própria Beekeeper. Linha nova em `servicos.md` (LP R$ 497, a validar).
- `memory/INDEX.md`: arquivos por cliente e pasta de trabalho de cada um.

**Pastas de trabalho ligadas à base:** `CLAUDE.md` curto criado em Desktop/AGSMB, MAXCAR, 9eixos Brasil, Marrom Motors, Center Pet Feliz, Faktor Contabilidade, ALPHA SOLUÇÕES, Gabriel Advogado, confidence-imports-lp e Beekeeper LP Meta Ads, apontando para o cadastro do cliente, a compliance-matrix e o playbook de estilo. Seção nova no fim dos CLAUDE.md já existentes de altiv-lp e Sérgio Almeida/lp.

**Pendências novas:** OQ-37 a OQ-46. As principais: propostas para a compliance-matrix (OQ-37), conflito de elétrica na Marrom (OQ-38), Faktor com tráfego antes de 2027 (OQ-39) e fatos novos da Altiv para confirmar (OQ-41).

**Respostas do Jonas no mesmo dia:** Marrom faz elétrica (OQ-38 parcial; compliance-matrix da Marrom atualizada com essa resposta); Faktor sem tráfego até 2027 (OQ-39); Confidence Imports é prospect (OQ-40). Altiv: saldo devedor continua até R$ 100 mil (OQ-01) e os demais fatos da oferta confirmados, horários mantidos (OQ-41 parcial, AC-009); o material no ar com "saldo sujeito à análise" fica como está, por decisão do Jonas (OQ-47 resolvida, AC-010). DECISIONS e demais fatos `confirmado` não foram alterados.

## 02/11/2026 · Marrom Motors: triagem do Google Ads, parser validado e auditoria de outubro
**Isolamento:** sessão só da Marrom. O `agsmb_export-meta_2026-11-01.csv` continua no inbox e não foi aberto.

**Triagem:** 18 CSVs do Google Ads. São 14 cartões da "Visão geral" (atribuídos pelo Jonas, OQ-27) e 4 relatórios que chegaram às 09h13 de 31/10, atribuídos à Marrom pelo nome da campanha no conteúdo. Nada foi renomeado (OQ-28 pendente). Fontes F-003 a F-007 registradas e `campanhas.md` criado.

**Parser do Google validado com export real (OQ-22).** O 1º export real expôs 4 defeitos, todos corrigidos com teste:
1. "Tipo de corresp." e "Adicionada/excluída" não eram reconhecidos. Sem a correspondência na chave, o mesmo termo em frase e em exata era tratado como duplicata, e uma linha válida era descartada. Agora a chave de duplicata inclui a correspondência.
2. O export real tem 3 linhas de total, e a conferência de soma era pulada. Agora a conta usa a 1ª linha de total (a das linhas listadas) e avisa quanto ficou em "Outros termos de pesquisa", que o Google não lista (na Marrom foram 186 de 238 cliques).
3. Termo já "Excluído" virava candidato a negativa. Agora é ignorado.
4. A linha de total do rascunho saía "não disponível" em custo, cliques e conversões, porque a soma só conhecia os campos do Meta. `metricas.SOMAVEIS` passou a incluir os campos do Google.

Outras mudanças:
- Tabela do rascunho ordenada por custo.
- Mapeamento ganhou "Palavra-chave da rede de pesquisa", "Nome da campanha" e "Nome do grupo de anúncios", que são nomes de coluna dos cartões.
- Teste: `tests/dados/google_SINTETICO_termos_real.csv` e 3 testes novos. Total: 177 testes passando.
- Fora do parser (OQ-35): o relatório de anúncios e os cartões.

**Auditoria:** `reports/marrom-motors/2026-11-02_auditoria-google.md`. Achados principais:
- a definição de conversão é desconhecida (67 conversões, 28%) e não há funil;
- 3 frases de anúncio com risco de compliance;
- 42% do gasto visível em termos foi para busca pelo nome de outra empresa;
- 42,5% das impressões caíram fora da programação do cadastro;
- a campanha está limitada pelo orçamento.

Novas pendências: OQ-32 a OQ-36. OQ-05 foi ampliada (diesel e atendimento a domicílio).

## 01/11/2026 · AGSMB: mensagens pré-preenchidas por vídeo
- `reports/agsmb/2026-11-01_mensagens-whatsapp.md` (Gestor de Tráfego): 3 mensagens com palavra-chave por vídeo (simulação / prejuízo / acidente), etiquetas Origem V1/V3/V4/?, instrução ao consultor e passos de configuração. Revisão automática sem erro; aguarda aprovação do Jonas.

## 01/11/2026 · AGSMB: 11 dias de veiculação, diagnóstico de estrutura e H11
- **Correção do Jonas:** as campanhas começaram por volta de 20/10, e não em 01/10 (a validar na coluna "Início"). Saíram do relatório a H-a (subentrega) e a recomendação de investigar o histórico de orçamento. As taxas foram refeitas com 11 dias: R$ 49,88/dia, 3,7 conversas/dia e R$ 13,38 por conversa.
- **Novo diagnóstico principal: estrutura.** Dois conjuntos idênticos dividem o aprendizado (1,6 e 2,1 conversas/dia). Ajustes feitos sobre os números do pedido:
  - O algoritmo zerou uma das duas versões da prova visual em cada conjunto, e o Vídeo 1 rodou nos dois.
  - Os vídeos ficaram entre R$ 10,96 e R$ 14,32 no total do mês, e não entre R$ 9 e R$ 13. O Vídeo 1 custou R$ 25,13 onde recebeu mais verba.
- **Recomendações:**
  1. consolidar em 1 conjunto de R$ 50/dia (duplicar e pausar os 2 originais);
  2. mensagem pré-preenchida por vídeo;
  3. funil semanal do consultor até 31/12.
  - Ressalvas incluídas: o volume continua abaixo da referência de saída do aprendizado, e a vigência do preço do Vídeo 1 precisa ser confirmada antes de subir a cópia (OQ-30).
- **H11** em `knowledge/playbooks/heuristicas-auditoria.md` e na Skill `auditoria-meta-ads`: confirmar a data de início e os dias com veiculação antes de concluir subentrega ou calcular gasto por dia. Sem o dado, perguntar ao Jonas.
- **Parser:** `meta_ads.json` passou a mapear a coluna "Início"/"Starts" (`inicio_veiculacao`, texto, a validar com export real). `meta.py` agora avisa quando ela falta, citando a H11.
- **Teste:** `tests/dados/meta_SINTETICO_inicio_tardio.csv` cobre 31 dias de período com 11 dias de gasto. A classe `InicioDeVeiculacao` tem 3 testes. Total: 174 testes passando.
- OQ-26 resolvida. `campanhas.md` atualizado.

## 01/11/2026 · AGSMB: base de outubro confirmada e recomendações revistas
- Jonas confirmou no Gerenciador a base de 01 a 31/10: 41 conversas e R$ 548,65. A contagem de 61 foi descartada. OQ-25 resolvida, H-f descartada.
- Triagem: `agsmb_export-meta_2026-10-completo.csv.csv` (F-005) foi renomeado para `agsmb_export-meta_2026-11-01.csv`. O conteúdo é igual ao do F-004 (só o VENDAS), não o export com 7 anúncios (OQ-31).
- Relatório reescrito sobre a base do mês. Novidades:
  - LEADS em 31/10 derivado da base: R$ 15,19 e 0 conversas.
  - Tabela por vídeo: a "prova visual de prejuízo" (Vídeos 3 e 4) fez 71% das conversas.
  - Teto: 35,4%, com H-a (orçamento menor em parte do mês) como hipótese principal.
- Recomendações revistas:
  - Instrumentação por anúncio subiu de prioridade.
  - O Vídeo 4 no LEADS fica.
  - O Vídeo 3 no LEADS não terá entrega forçada: mesmo conceito do Vídeo 4.
  - A pausa do Vídeo 4 vale só para o VENDAS.
- JSON do funil, `fontes.md` (F-005, F-006) e `campanhas.md` atualizados.

## 01/11/2026 · AGSMB: tentativa de leitura pelo Abency
- Jonas autorizou ler Meta Ads da AGSMB pelo Abency, sem escrita. O `list_brands` retornou `trial_expired`, e nenhum dado foi lido. Relatório e `fontes.md` não mudaram: não houve fonte nova.
- D-022: Meta Ads de preferência pelo Abency (leitura) e CSV como alternativa, valendo depois que o plano for reativado.
- OQ-25 recebeu o conflito 61 x 38 conversas. OQ-26 recebeu a informação "rodou todos os dias". INTEGRATIONS e STATE registram a conta bloqueada.

## 01/11/2026 · AGSMB: export de outubro completo e reconciliação 38 x 61
- Triagem: `agsmb_export-meta_2026-10-01-a-31.csv.csv` (extensão dupla e data fora do padrão) foi renomeado para `agsmb_export-meta_2026-11-01.csv` (F-004). Traz **só o conjunto VENDAS** (R$ 270,58, 18 conversas, 01 a 31/10). Os outros 18 CSVs do inbox não foram abertos (não são da AGSMB).
- Relatório `reports/agsmb/2026-10-31_auditoria-meta.md`: totais marcados como "2 conjuntos, não a conta". Nova seção 10 com a reconciliação: 41 conversas nos exports contra 61 no Gerenciador, cerca de 20 sem origem. Hipótese principal H-f: outras campanhas ou conjuntos antes de cerca de 20/10. Diagnósticos 1 e 2 suspensos; referência de funil para as 61. Revisão automática sem erro; uma estimativa corrigida na conferência manual.
- `fontes.md` (F-004), `campanhas.md` e OQ-25 atualizados.

## 31/10/2026 · Sessão 4, piloto da Fase 3 (AGSMB, outubro)
**Isolamento:** sessão só da AGSMB (decisão do Jonas). Marrom Motors (triagem, fontes e parser do Google) fica para sessão separada.

**Triagem do inbox:** 15 arquivos fora do padrão de nome.
- AGSMB renomeado: `CONTA-AGSMB-01-Anúncios-1-de-out-de-2026-30-de-out-de-2026.csv` → `agsmb_export-meta_2026-10-31.csv` (F-003).
- 14 do Google Ads sem cliente no nome: só a 1ª linha lida (autorizado pelo Jonas), sem nome de conta. Nada renomeado (OQ-27, OQ-28).
- Setembro da AGSMB não chegou; auditoria só de outubro (decisão do Jonas).

**Parser do Meta, validado com export real (OQ-22, parte Meta):**
- `meta_ads.json`: "Encerramento dos relatórios" (fim), "Valor gasto (BRL)" (valor usado), "Veiculação de anúncio" e variantes, e colunas de detalhamento (idade, sexo, plataforma, posicionamento, dispositivo, região).
- Por quê: sem isso o export real saía sem gasto, sem data final e com 24 falsos conflitos (as faixas de idade eram lidas como duplicatas).
- `meta.py`: o detalhamento entra na identidade da linha e é consolidado por anúncio (originais em `exp.detalhado`). Vazio em Resultados ou CTR numa faixa conta como zero, com aviso (premissa a validar, OQ-25). Alcance só é somado quando a faixa separa pessoas (idade, sexo, região). Avisos novos: sem "Cliques no link" e sem "Nome da campanha".
- `tests/dados/meta_SINTETICO_idade.csv` e 6 testes novos.

**Hook `guarda_shell` (commit separado):** a regra python-c em comando composto acionava com qualquer "py" (até "arquivo.py") mais qualquer "-c" (grep, wc, head, git). Agora exige -c logo depois de py, py -3, python ou python3. Testes de falso positivo e de composto.

**Entregas:** `reports/agsmb/2026-10-31_auditoria-meta.md` (revisão automática e checklist aprovados) e `reports/agsmb/2026-10-31_funil-outubro_PREENCHER.json` (aguarda totais do consultor).

**Divergências do piloto (ferramenta):** OQ-29. **Testes:** 171 `unittest` passando.

## 30/10/2026 · Sessão 3, conclusão e construção dos 9 agentes (modo autônomo, D-021)
**Sessão 3 concluída**
- Hooks repetidos em sessão interativa (teste 6). Formato de agente (`.claude/agents/<nome>.md`: `name`, `description`, `tools`) e de Skill (`.claude/skills/<nome>/SKILL.md`: `name`, `description`) confirmados.
- Parser de CSV do Meta: cabeçalhos PT/EN em `scripts/mapeamentos/meta_ads.json`, números BR/US, datas, vazios, totais, duplicatas, conflitos, sobreposição de período, coerência de CTR/CPC, tipos de resultado misturados.
- Relatório DEMONSTRAÇÃO: `reports/demo/2026-10-30_auditoria-meta-DEMONSTRACAO.md`.
- Teste de isolamento com pedido adversarial (teste 7). O hook `registro_isolamento.py` deixou de contar Glob/Grep na raiz fora de `clients/` como leitura de todos os clientes (falso positivo) e passou a guardar o padrão.

**Agentes (beta, um commit cada):** gestor-conhecimento, gestor-trafego, analista, revisor, social-media, designer, editor-video, seo-site, gmn. **19 Skills** (lista em `memory/STATE.md`).

**Ferramenta `scripts/bk.py`** (biblioteca padrão), com 24 comandos: `meta`, `auditar-meta`, `auditar-google`, `rastreamento`, `funil`, `relatorio-periodo`, `leads`, `revisar`, `arte-montar`, `arte-render`, `arte-verificar`, `nome-arquivo`, `seo-pagina`, `schema-local`, `gmn-post`, `gmn-produto`, `gmn-avaliacoes`, `srt`, `srt-verificar`, `ffmpeg-plano`, `triagem`, `cadastro-checar`, `cadastro-novo`, `isolamento`.
- Revisor lê termos proibidos e assinatura obrigatória direto da `compliance-matrix.md` (sem cópia, D-012) e acusa menção a outro cliente pelos nomes do INDEX.
- Arte: HTML → PNG com o Microsoft Edge headless já instalado (sem instalação nova).
- Vídeo: ffmpeg não instalado; comandos gerados como texto (OQ-20).

**Testes:** de 29 para 164 `unittest` (conferido), todos com dados SINTÉTICOS (`tests/dados/README.md`).

**Fechamento:** ARCHITECTURE (agentes, árvore, ferramentas), ROADMAP (status), INDEX, README (agentes e roteiro mínimo de uso), ENVIRONMENT (formatos confirmados, Edge, sem `py -3 -c`), ponteiro no CLAUDE.md.

**Para o Jonas:** OQ-19 a OQ-24. D-021 registrada.

## 30/10/2026 · Sessão 3, hooks
- Problema conhecido R-02: o analisador de PowerShell do Claude Code falha em todo comando ("Linha de comando muito longa"), então a lista allow do settings nunca vale. Deny continua valendo (teste 4). Registrado em `docs/SECURITY.md` e `docs/INTEGRATIONS.md`.
- Hook P-01 `scripts/hooks/guarda_shell.py`: deny para exclusão, push, Beekeeper-Privado, caminho montado e ofuscação; ask para Python fora da regra; allow para a lista da D-015 em comando simples (contorna o R-02).
- Hook `scripts/hooks/registro_isolamento.py`: registra acesso a pastas de cliente em `logs/isolamento.jsonl`.
- `tests/test_guarda_shell.py` e `tests/test_registro_isolamento.py` (29 testes). Teste 5 com `claude -p`.
- `.gitignore`: `logs/`. `SECURITY.md`: removida duplicata em "Outros limites".

## 30/10/2026 · Início da Sessão 3, aprovações pendentes
- D-011 (LESSONS fora de tarefas de cliente) e D-012 (compliance em fonte única) aprovadas por Jonas; OQ-12 resolvida.

## 30/10/2026 · Sessão 2, decisões finais de Jonas (3º commit)
- `settings.json`: allow de Python restrito a `py -3 scripts/*` (+ `scripts\*`) e `py -3 -m unittest*` (D-015 revisada; R-01 atualizado).
- Hooks de shell (P-01) e de isolamento aprovados para a Sessão 3 (D-017).
- Beekeeper-Privado sem conteúdo sensível; barreira real adiada (D-018).
- 9Eixos: escopo = Kanban (D-019); risco do BM aceito e plano de migração em `knowledge/clients/9eixos-brasil/decisoes.md` (D-020, OQ-18).
- 9Eixos: criado `campanhas.md` com o dia 1 (28/09/2026), que faltava na importação do SEED.

## 30/10/2026 · Sessão 2, ajustes pós-revisão de Jonas (2º commit)
- Recriados 6 arquivos do `_TEMPLATE` (marca, oferta, campanhas, kpis, decisoes, fontes); D-013 atualizada.
- `settings.json`: lista allow para `py -3 *`, `git status/add/commit/log/diff` (D-015).
- Teste 3 (comandos compostos): compostos com texto literal negados; caminho montado por concatenação leu o arquivo-canário do Beekeeper-Privado. Registrado como risco R-01 em `docs/SECURITY.md`, com proposta de hook PreToolUse P-01 (não implementado; OQ-16) e barreira real (OQ-17). D-016.
- CLAUDE.md: regra explícita de nunca acessar o Beekeeper-Privado, nem por caminho montado.

## 30/10/2026 · Sessão 2 / Fase 1: fundação local
**Criado**
- Workspace `C:\Users\Jonas\Documents\Beekeeper-AI`, Git local (branch `main`, identidade só no repositório, `core.autocrlf=false`, `.gitattributes` com LF).
- `CLAUDE.md`, `README.md`, `.gitignore`, `.claude/settings.json` (40 deny, 9 ask, `env.PYTHONUTF8=1`).
- `knowledge/agency/` (6 arquivos), `knowledge/playbooks/` (2), `knowledge/clients/` (11 clientes ativos + `_TEMPLATE`), `knowledge/archive/` (3).
- `memory/` (INDEX, STATE, DECISIONS D-001 a D-014, LESSONS L-01 a L-13, OPEN_QUESTIONS OQ-01 a OQ-15).
- `templates/` (6), `docs/` (ENVIRONMENT, ARCHITECTURE, SECURITY, INTEGRATIONS, ROADMAP, CHANGELOG, `briefing/` com os 2 arquivos originais).
- `scripts/verificar_higiene.py`.
- Fora do workspace: `C:\Users\Jonas\Documents\Beekeeper-Privado\_teste-bloqueio.txt` (arquivo-canário).

**Instalado:** Git 2.56.0.windows.3 e VS Code 1.143.1 (winget, autorizados por Jonas).

**Testado:** UTF-8 sem BOM; deny de MCP, Read, PowerShell, `git push`, `Remove-Item`; carregamento do CLAUDE.md; `env` do settings; higiene (0 problemas).

**Não feito por decisão de Jonas:** cadastro da Aprova Brasil.

## 29/10/2026 · Sessão 1 / Fase 0: diagnóstico
- Auditoria do ambiente e arquitetura aprovadas (somente leitura).
