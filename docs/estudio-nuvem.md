# Estúdio de social media na nuvem (iPad da Letícia)

> Criado em 05/12/2026. Fase 1 do plano "iPad social media": a máquina da nuvem, o Drive e a marca.
> Vale para as conversas do Claude Code na nuvem (claude.ai/code, app do iPad) com o ambiente **Beekeeper Social**.
> No notebook nada muda: este arquivo só descreve a nuvem.

## Para o Claude (ler antes de editar vídeo, arte ou áudio)

### O que a máquina tem
- `ffmpeg` (corte, junção, formatos, áudio), `faster-whisper` (legenda; modelo `small` já baixado, `medium` baixa na hora), `yt-dlp` (baixar referência viral pública), `rclone` (Drive), Chrome via `puppeteer` em `scripts/arte` (render da Nami), fontes das identidades (Montserrat, Inter, Poppins, Nunito, Archivo, Anton, Playfair, Open Sans, DM Sans, Cormorant, Barlow, Bebas Neue, Oswald).
- O hook `scripts/nuvem/ao-abrir.sh` instala o que faltar, junta a `main` e diz se o Drive está conectado.
- Limites: cerca de 4 núcleos, 16 GB de RAM e 30 GB de disco. Vídeo 4K renderiza devagar: prefira 1080x1920.

### Onde ficam os arquivos
- Drive (remoto `gdrive:`, já na pasta "Beekeeper Social"):
  - `<cliente>/1-Brutos`: o que foi gravado. `2-Prontos`: o que vai ser postado. `3-Fotos-reais`, `4-Marca` (logos do cliente), `5-Referencias-virais`.
  - `_Trilhas/<clima>` e `_Efeitos-sonoros`.
  - Slugs iguais aos de `knowledge/clients/` (mais `jonas-pessoal`).
- Trabalho temporário em `/tmp/trabalho/<cliente>/` (some quando a máquina desliga).
- Logo da Beekeeper: `knowledge/agency/marca/`. Identidade de cada cliente: `knowledge/clients/<slug>/identidade-visual.md`.

### Comandos de sempre
- Puxar o bruto: `rclone copy "gdrive:<cliente>/1-Brutos/<arquivo>" /tmp/trabalho/<cliente>/`
- Devolver o pronto: `rclone copy /tmp/trabalho/<cliente>/<arquivo-final> "gdrive:<cliente>/2-Prontos/"`
- Ver o que tem: `rclone lsf "gdrive:<cliente>/1-Brutos"`
- Arte: `node scripts/arte/render.mjs arte.html saida.png 1080 1350` (feed) ou `1080 1920` (story e capa de Reel).

### Regras
- **rclone só copia, lista e cria pasta.** Apagar, mover ou espelhar (`delete`, `purge`, `move`, `sync`...) é bloqueado pelo `guarda_shell`: isso passa pelo Jonas.
- Nunca grave senha ou token em arquivo. O acesso ao Drive vem das variáveis do ambiente.
- Uma conversa por cliente: nunca abrir a pasta do Drive de outro cliente, principalmente de concorrente.
- Nada de imagem gerada por IA: arte em código com foto real e logo oficial ([preferências do Jonas](../knowledge/agency/preferencias-jonas.md)).
- Nome do arquivo final: `<cliente>-<formato>-<tema>-<aaaa-mm-dd>.mp4` (ou `.png`), sem acento nem espaço.
- Nada é publicado ou agendado sem o ok do Jonas.
- Ao terminar uma entrega: commit e `git push -u origin <ramo claude/ desta sessão>` (o guarda libera só esse formato na nuvem; o mensageiro do notebook junta na `main`).

## Para o Jonas: montar o ambiente (uma vez)

### 1. Pasta no Drive
1. No Google Drive, crie a pasta **Beekeeper Social**.
2. Abra a pasta e copie o código do fim do endereço (depois de `folders/`). Esse é o `ROOT_FOLDER_ID`.

### 2. Autorizar o Drive (no notebook, uma vez)
1. Com o rclone instalado no notebook, rode no terminal (o Claude não roda, para não ver o código de acesso):
   `rclone authorize "drive"`
2. O navegador abre: entre na conta Google dona da pasta e autorize.
3. O terminal mostra um texto entre `--->` e `<---End paste`. Copie só o texto que começa com `{"access_token"` e termina com `}`.

### 3. Criar o ambiente em claude.ai/code
1. Em claude.ai/code (ou no app), abra as configurações de ambiente e **edite o ambiente que as conversas dos clientes já usam** (o padrão), renomeando para **Beekeeper Social**. Assim as 14 conversas já criadas ganham o estúdio sem precisar recriar.
2. **Acesso à rede:** Completo (precisa de Google Drive, fontes, modelo do Whisper, trilhas e referências).
3. **Variáveis de ambiente** (formato .env), trocando os dois valores:
   ```
   RCLONE_CONFIG_GDRIVE_TYPE=drive
   RCLONE_CONFIG_GDRIVE_SCOPE=drive
   RCLONE_CONFIG_GDRIVE_ROOT_FOLDER_ID=<código da pasta Beekeeper Social>
   RCLONE_CONFIG_GDRIVE_TOKEN='<cole aqui o texto do passo 2, entre aspas simples>'
   ```
4. **Script de configuração:** cole o conteúdo inteiro de `scripts/nuvem/setup.sh`.
5. Salve. Conversas novas de cliente: escolha o ambiente **Beekeeper Social**.

### 4. Conferir
Abra uma conversa nova no ambiente e mande: `Confira o estúdio: ferramentas, Drive e pastas.` O Claude roda `bash scripts/nuvem/drive-estrutura.sh` na primeira vez para criar as pastas dos clientes.

### Segurança
- Quem usa o ambiente consegue ler as variáveis: use só na conta da agência.
- O código de acesso dá acesso ao Drive da conta. O ideal é a pasta Beekeeper Social ficar numa conta Google só da agência.
- Para cortar o acesso: em myaccount.google.com, Segurança, "Apps de terceiros com acesso", remova o rclone.
