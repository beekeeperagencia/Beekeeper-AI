#!/usr/bin/env bash
# Estúdio de social media na nuvem (iPad da Letícia).
# Cole este arquivo inteiro no campo "Setup script" do ambiente "Beekeeper Social" em claude.ai/code.
# Roda como root, uma vez por ambiente (o resultado fica guardado). Também é chamado pelo
# scripts/nuvem/ao-abrir.sh quando a sessão abre sem as ferramentas.
# Não guarda senha nem token: o acesso ao Drive vem das variáveis do ambiente (ver docs/estudio-nuvem.md).
set -u
export DEBIAN_FRONTEND=noninteractive
SUDO=""; [ "$(id -u)" -ne 0 ] && command -v sudo >/dev/null 2>&1 && SUDO="sudo"

passo() { echo "[estudio] $*"; }

# 1. Vídeo, áudio e Drive
passo "ffmpeg, rclone, fontconfig"
$SUDO apt-get update -qq >/dev/null 2>&1
$SUDO apt-get install -y -qq ffmpeg rclone fontconfig unzip >/dev/null 2>&1 || passo "AVISO: apt falhou"

# 2. Transcrição (legenda) e download de referências
passo "faster-whisper, yt-dlp"
python3 -m pip install -q --break-system-packages faster-whisper yt-dlp >/dev/null 2>&1 \
  || python3 -m pip install -q faster-whisper yt-dlp >/dev/null 2>&1 || passo "AVISO: pip falhou"

# 3. Fontes das identidades visuais (Google Fonts, licença OFL)
passo "fontes"
FONTES=/usr/local/share/fonts/beekeeper
$SUDO mkdir -p "$FONTES"
TMP=$(mktemp -d)
if git clone -q --depth 1 --filter=blob:none --sparse https://github.com/google/fonts "$TMP/gf" 2>/dev/null; then
  (cd "$TMP/gf" && git sparse-checkout set ofl/montserrat ofl/inter ofl/poppins ofl/nunito ofl/archivo \
     ofl/anton ofl/playfairdisplay ofl/opensans ofl/dmsans ofl/cormorantgaramond ofl/barlow \
     ofl/barlowcondensed ofl/bebasneue ofl/oswald >/dev/null 2>&1)
  find "$TMP/gf/ofl" -name '*.ttf' -exec $SUDO cp {} "$FONTES/" \;
fi
rm -rf "$TMP"
$SUDO fc-cache -f >/dev/null 2>&1

# 4. Modelo do Whisper já baixado (small: rápido em CPU; medium baixa na hora se pedir)
passo "modelo do Whisper"
python3 - <<'PY' >/dev/null 2>&1 || echo "[estudio] AVISO: modelo do Whisper não baixou (baixa no primeiro uso)"
from faster_whisper import WhisperModel
WhisperModel("small", device="cpu", compute_type="int8")
PY

passo "pronto: $(ffmpeg -version 2>/dev/null | head -1 | cut -c1-40) | rclone $(rclone version 2>/dev/null | head -1 | awk '{print $2}') | fontes $(ls "$FONTES" 2>/dev/null | wc -l)"
exit 0
