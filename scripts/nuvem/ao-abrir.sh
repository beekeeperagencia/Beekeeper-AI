#!/usr/bin/env bash
# Hook SessionStart: só age na nuvem (CLAUDE_CODE_REMOTE=true). No notebook sai na hora.
# 1. instala o estúdio se a sessão abriu sem ele; 2. puxa a main mais recente; 3. confere o Drive;
# 4. mostra aviso de sincronia. O que sai aqui entra no contexto do Claude, por isso é curto.
[ "${CLAUDE_CODE_REMOTE:-}" = "true" ] || exit 0
RAIZ="${CLAUDE_PROJECT_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"
cd "$RAIZ" || exit 0
LOG=/tmp/estudio-setup.log

if ! command -v ffmpeg >/dev/null 2>&1 || ! command -v rclone >/dev/null 2>&1; then
  bash scripts/nuvem/setup.sh >"$LOG" 2>&1
fi
if [ -f scripts/arte/package.json ] && [ ! -d scripts/arte/node_modules ]; then
  (cd scripts/arte && npm install --silent --no-audit --no-fund >>"$LOG" 2>&1)
fi

# Base atualizada: junta a main no ramo da sessão, só com a pasta limpa e sem conflito.
SYNC="base: sem mudanças da main"
if [ -z "$(git status --porcelain 2>/dev/null)" ] && git fetch -q origin main 2>/dev/null; then
  if git merge -q --no-edit origin/main >/dev/null 2>&1; then
    SYNC="base: main do GitHub juntada"
  else
    git merge --abort >/dev/null 2>&1
    SYNC="base: AVISO, conflito ao juntar a main (nada foi mudado)"
  fi
fi

if [ -n "${RCLONE_CONFIG_GDRIVE_TOKEN:-}" ] && rclone lsd gdrive: --max-depth 1 >/dev/null 2>&1; then
  DRIVE="Drive: conectado (rclone, remoto gdrive:)"
else
  DRIVE="Drive: NÃO conectado (falta configurar as variáveis do ambiente, ver docs/estudio-nuvem.md)"
fi

FERR="ffmpeg $(command -v ffmpeg >/dev/null && echo ok || echo FALTA) | whisper $(python3 -c 'import faster_whisper' 2>/dev/null && echo ok || echo FALTA) | rclone $(command -v rclone >/dev/null && echo ok || echo FALTA)"

echo "Estúdio de social media na nuvem (iPad). $FERR. $DRIVE. $SYNC."
echo "Leia docs/estudio-nuvem.md antes de editar vídeo, arte ou áudio. Ao terminar uma entrega: commit e 'git push -u origin <ramo claude/ desta sessão>'."
[ -f SINCRONIA-AVISO.txt ] && { echo "ATENÇÃO, aviso de sincronia:"; head -5 SINCRONIA-AVISO.txt; }
exit 0
