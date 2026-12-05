#!/usr/bin/env bash
# Cria (ou completa) as pastas do Google Drive "Beekeeper Social". Só cria; nunca apaga nem move.
# Uso (na nuvem ou no notebook com rclone configurado): bash scripts/nuvem/drive-estrutura.sh
set -u
REMOTO="${REMOTO_DRIVE:-gdrive:}"
CLIENTES="beekeeper jonas-pessoal 9eixos-brasil agsmb altiv-capital aprova-brasil center-pet-feliz
dr-sergio-almeida essenza-doces faktor marrom-motors maxcar vanessa-machado"
SUB="1-Brutos 2-Prontos 3-Fotos-reais 4-Marca 5-Referencias-virais"

rclone lsd "$REMOTO" >/dev/null 2>&1 || { echo "Drive não conectado (rclone, remoto $REMOTO)"; exit 1; }
for c in $CLIENTES; do
  for s in $SUB; do rclone mkdir "${REMOTO}${c}/${s}"; done
done
for clima in animada calma corporativa emocional suspense tendencia; do
  rclone mkdir "${REMOTO}_Trilhas/${clima}"
done
rclone mkdir "${REMOTO}_Efeitos-sonoros"
echo "Pastas prontas em ${REMOTO}"
rclone lsf "$REMOTO" --dirs-only
