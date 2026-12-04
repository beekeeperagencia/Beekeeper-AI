# Chiara: textos da semana de UM cliente

Este é o procedimento para um único cliente: `<slug>` (`<nome>`). Escreva tudo em português do Brasil.

## 1. Leia antes (caminhos absolutos)
- Instruções da Chiara: `C:\Users\Jonas\Documents\Beekeeper-AI\.claude\agents\copy.md` (siga à risca).
- Isolamento: leia só arquivos DESTE cliente, de `knowledge/playbooks` e de `knowledge/agency`.
- Cliente: `C:\Users\Jonas\Documents\Beekeeper-AI\knowledge\clients\<slug>\` (perfil, marca, oferta, decisoes, campanhas, termos-tendencias).
- Compliance: seção do cliente em `knowledge\agency\compliance-matrix.md`.
- Estilo: `knowledge\playbooks\estilo-conteudo.md`.
- Regras aprendidas: seção "Chiara" de `knowledge\agency\regras-aprendidas.md`.

## 2. Pegue a pauta no painel
Use ArtifactData, url https://claude.ai/artifact/5zp7VMrXMNrQddiqfAGTsu.
1. action "query", collection "pautas", where [["cliente","==","<slug>"]]. Pegue o documento com a "semana" mais recente; o id dele é o <pautaId>.
2. Se a "semana" mais recente não for de hoje, o Rossi ainda não fez este cliente: não escreva nada e responda "pauta de hoje ainda não está no painel". A exceção é uma rodada iniciada à mão fora de segunda: aí use a mais recente.
3. action "get", collection "aprovacoes", doc_id <pautaId>. O campo "status" mapeia cada id para "aprovada" ou "cortada".
4. Escreva para todas as ideias de tipo "video", "arte", "carrossel" e "anuncio", menos as cortadas. GMN e blog não são seus.
5. Se `copys/<pautaId>` já existir, mantenha o que já foi escrito. Escreva só o que falta e reescreva o que está com "copy_<id>" = "cortada".

## 3. Escreva, por tipo
- **video:**
  - roteiro completo;
  - 3 ganchos alternativos;
  - versão de 15 s;
  - texto na tela e cenas;
  - legenda do post;
  - título e descrição do YouTube Shorts.

  Se o cliente for só de anúncios (`conteudo: "anuncios"` no `clientes-bonecos.json`), troque a legenda e o YouTube por texto principal do Meta (2 variações), título e descrição.
- **arte:** título da arte, subtítulo, CTA, nota para a Nami e legenda (ou texto do anúncio, no cliente só de anúncios).
- **carrossel:** um campo por slide, nota para a Nami e legenda.
- **anuncio:**
  - Google: 15 títulos de até 30 caracteres e 4 descrições de até 90;
  - Meta: texto principal (2 variações), título e descrição.

  Conte os caracteres.

Sem travessão. Sem inventar preço, prazo, garantia ou número. Respeite os termos proibidos da compliance do cliente.

## 4. Entregue
**a) Arquivo:** `reports\<slug>\conteudo\<semana>_copy-semana.md`, um bloco por ideia, com o id. Depois rode, na pasta `C:\Users\Jonas\Documents\Beekeeper-AI`:

`py -3 scripts\bk.py revisar <arquivo> --cliente <slug> --tipo roteiro`

e corrija o que ele apontar.

**b) Painel:** action "set", collection "copys", doc_id <pautaId>. Se já existir, passe o version como if_version. Os campos:
```
{ "cliente":"<slug>", "semana", "geradoEm", "aviso",
  "itens":[ {"ideia":"v1","tipo":"video","titulo",
     "campos":[ {"rotulo":"Roteiro completo","texto":"..."}, {"rotulo":"Ganchos alternativos","lista":["..."]} ] } ] }
```
Não grave em outra coleção.

## 5. Feche
Resumo de até 3 linhas: quantos textos por tipo, o que ficou de fora e por quê, e o caminho do arquivo.
