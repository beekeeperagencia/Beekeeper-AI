#!/usr/bin/env bash
# Hook SessionStart: só age na nuvem (CLAUDE_CODE_REMOTE=true). No notebook sai na hora.
# Puxa a main mais recente e mostra aviso de sincronia. O que sai aqui entra no contexto do Claude, por isso é curto.
# Estúdio de vídeo (ffmpeg, Whisper, Drive) DESLIGADO por decisão do Jonas em 06/12/2026: só instala
# se o ambiente tiver a variável ESTUDIO=1 (ver docs/estudio-nuvem.md).
[ "${CLAUDE_CODE_REMOTE:-}" = "true" ] || exit 0
RAIZ="${CLAUDE_PROJECT_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"
cd "$RAIZ" || exit 0

if [ "${ESTUDIO:-}" = "1" ]; then
  LOG=/tmp/estudio-setup.log
  if ! command -v ffmpeg >/dev/null 2>&1 || ! command -v rclone >/dev/null 2>&1; then
    bash scripts/nuvem/setup.sh >"$LOG" 2>&1
  fi
  if [ -f scripts/arte/package.json ] && [ ! -d scripts/arte/node_modules ]; then
    (cd scripts/arte && npm install --silent --no-audit --no-fund >>"$LOG" 2>&1)
  fi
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

echo "Sessão na nuvem (iPad). $SYNC. Ao terminar uma entrega: commit e 'git push -u origin <ramo claude/ desta sessão>'."
[ -f SINCRONIA-AVISO.txt ] && { echo "ATENÇÃO, aviso de sincronia:"; head -5 SINCRONIA-AVISO.txt; }
exit 0
