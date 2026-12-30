#!/usr/bin/env bash
# Kompletter Film mit einem Befehl:
#   PIPER_MODEL=/pfad/de_DE-thorsten-high.onnx ./make.sh
# Optional: PYTHON=/pfad/venv/bin/python
set -euo pipefail
cd "$(dirname "$0")"
: "${PIPER_MODEL:?Bitte PIPER_MODEL auf die .onnx-Stimme setzen (siehe README.md)}"
PY="${PYTHON:-python3}"
"$PY" voice.py --model "$PIPER_MODEL"    # 1 Stimme + Zeiten
node render.mjs --still 0                # schreibt out/cues.json fuer den Ton
"$PY" sound.py &                         # 3 Musik + Geraeusche (parallel zum Bild)
snd=$!
node render.mjs                          # 2 Bild
wait "$snd"
./mix.sh                                 # 4 Mischung + Master
echo "Fertig: $PWD/out/final.mp4"
