# Rossi: pauta da semana de UM cliente

Este é o procedimento para um único cliente: `<slug>` (`<nome>`). Quem chama informa o slug, e os dados do cliente estão em `C:\Users\Jonas\Documents\Beekeeper-AI\knowledge\agency\clientes-bonecos.json`. Escreva tudo em português do Brasil.

## 1. Leia antes (caminhos absolutos)
- Instruções do Rossi: `C:\Users\Jonas\Documents\Beekeeper-AI\.claude\agents\tendencias.md` (siga à risca).
- Isolamento: leia só arquivos DESTE cliente, de `knowledge/playbooks` e de `knowledge/agency`. Nunca abra pasta de outro cliente, que pode ser concorrente.
- Cliente: `C:\Users\Jonas\Documents\Beekeeper-AI\knowledge\clients\<slug>\` (perfil, oferta, decisoes, termos-tendencias, equipe-agentes).
- Compliance: seção do cliente em `knowledge\agency\compliance-matrix.md`.
- Estilo: `knowledge\playbooks\estilo-conteudo.md`.
- Regras aprendidas: seção "Rossi" de `knowledge\agency\regras-aprendidas.md`.
- Histórico, para não repetir tema das últimas 8 semanas: `reports\<slug>\tendencias\historico.md`, se existir, e as pautas anteriores na mesma pasta.
- Perguntas reais do público, se existirem: `reports\<slug>\pesquisa\*answersocrates*.md`.

## 2. Pesquisa e placar
- **Pesquisa do segmento (feita antes, uma por segmento):** leia `reports_segmentos<pesquisa><semana>_pesquisa.md` (o campo `pesquisa` do cliente no clientes-bonecos.json). Use como base e complete só o que for específico deste cliente. Se o arquivo não existir, pesquise você mesmo como abaixo.
- **Placar de ideias:** leia no painel `placar/<slug>` (ArtifactData, collection `placar`). Ele diz quais formatos e temas deram mais alcance e mensagens nas semanas anteriores. Repita o formato vencedor em pelo menos metade das ideias e diga no `porque` que veio do placar. Sem placar, siga normalmente.

## 2b. Pesquise (só o que faltar)
- **Ferramentas:** navegador embutido (`mcp__Claude_Browser__*`: preview_start com URL abre uma aba sua; passe sempre o tabId; feche as abas no fim) e busca na web.
- **Para gastar menos:** leia com get_page_text ou javascript_tool, em vez de screenshot.
- **Fontes:**
  - Google Trends (Brasil, 12 meses, pesquisas relacionadas em ascensão);
  - busca do tema no YouTube e no TikTok;
  - "As pessoas também perguntam";
  - TikTok Creative Center (se pedir login, siga sem ele);
  - calendário do `termos-tendencias.md`.
- Se o conector Answer Socrates estiver disponível e o cliente tiver pedido sobrando no mês, use no máximo 1 pedido (`get_keywords` ou `get_tiktok_keywords`, país BR, idioma pt).
- **Proibido:** fazer login, criar conta, aceitar termos (só recusar cookies opcionais), clicar em anúncio, inventar número, fonte ou dado.

## 3. Quantas ideias
Use o campo `pauta` do cliente no `clientes-bonecos.json`: quantas ideias de cada tipo (video, arte, carrossel, gmn, blog, anuncio). Tipo com 0 não entra.
- Cliente com `conteudo: "anuncios"`: vídeo e arte são **criativos de anúncio** para o Meta, com gancho forte nos 3 primeiros segundos e oferta da ficha. Não são post orgânico.
- Escolha 2 temas centrais e desdobre-os em vários formatos. Marque a força de cada ideia (alta ou média) e escolha 1 ideia da semana.

## 4. Entregue
Semana = a data de hoje (AAAA-MM-DD).

**a) Arquivo:** `reports\<slug>\tendencias\<semana>_tendencias.md`, com temas, ideia da semana, as ideias por tipo, o que filmar, o que não usar e as próximas 4 semanas. Sem travessão. Toda ideia com fonte e data.

**b) Histórico:** acrescente em `reports\<slug>\tendencias\historico.md` uma linha por ideia: `| data | tema | canal | para |`. Crie o arquivo se faltar.

**c) Painel:** ArtifactData, url https://claude.ai/artifact/5zp7VMrXMNrQddiqfAGTsu, action "set", collection "pautas", doc_id "<slug>_<semana>". Se o documento já existir, leia com "get" e passe o version como if_version. Os campos:
```
{ "cliente":"<slug>", "nome":"<nome>", "semana":"<semana>", "geradoEm":"<ISO>",
  "resumo":"<2 ou 3 frases>", "temas":[{"tema","porque"},{"tema","porque"}],
  "destaque":{"id","porque"},
  "ideias":[ {"id","tipo","para","forca":"alta"|"media","tema","titulo","gancho","formato","porque","fonte","fonte_url","data_fonte"} ],
  "filmar":[{"video":"v1","cenas":"<o que gravar, sem placa nem rosto de terceiro>"}],
  "naoUsar":[{"tema","porque"}], "calendario":[{"data":"DD/MM","tema"}] }
```
Tipos, destinos e ids:
- "video" para "chiara": v1, v2...
- "arte" para "nami": a1...
- "carrossel" para "nami": c1...
- "gmn" para "dandara": g1...
- "blog" para "dandara": b1...
- "anuncio" para "brad": n1...

"filmar" tem uma entrada por vídeo. Não grave em nenhuma outra coleção.

## 5. Feche
Resumo de até 4 linhas: os 2 temas, a ideia da semana, as fontes que falharam e o caminho do arquivo.
