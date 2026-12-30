# Motion-Test: erzählter Werbeclip, komplett lokal

Beispielfilm für K&I (17 s, 1080×1920): deutsche Stimme, Animation, Musik und
Geräusche. Läuft auf jeder CPU, ohne GPU, ohne Credits.
Regeln und Hintergründe: [`docs/VIDEO_PLAYBOOK.md`](../../docs/VIDEO_PLAYBOOK.md)

## Einmalig einrichten
Voraussetzung: Node 18+, Python 3.10+, FFmpeg. Unter Windows am besten in WSL.

```bash
cd local/motion
npm i --no-save playwright && npx playwright install chromium
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python -m piper_tts.download_voices de_DE-thorsten-high
```

## Film bauen
```bash
PYTHON=.venv/bin/python PIPER_MODEL=$PWD/de_DE-thorsten-high.onnx ./make.sh
# Ergebnis: out/final.mp4
```

| Datei | Aufgabe |
| --- | --- |
| `script.json` | **Hier Text ändern.** Quelle für Stimme und Untertitel |
| `voice.py` | Stimme + exakte Satz- und Wortzeiten |
| `scene.html`, `scene.js` | Bild und Bewegung, ausgerichtet an der Stimme |
| `render.mjs` | Rendert Bild für Bild mit adaptiver Bewegungsunschärfe |
| `sound.py` | Musik und Geräusche, selbst erzeugt |
| `mix.sh` | Stimme bearbeiten, mischen, auf −14 LUFS mastern |

Schnelle Bildprüfung: `node render.mjs --still 1.0,6.0,11.3` → `out/still-*.png`.
Live-Vorschau (nach `voice.py`): `scene.html?play` im Browser öffnen.

## Lizenzen
Schrift Outfit: SIL OFL (`fonts/OFL-LICENSE.txt`) · GSAP: „No Charge" ·
Stimme Thorsten: CC0-Datensatz · Piper: GPL-3.0 (nur Werkzeug) · Musik und Geräusche: selbst erzeugt.
