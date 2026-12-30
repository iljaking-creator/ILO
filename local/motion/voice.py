#!/usr/bin/env python3
"""Schritt 1: Sprecherstimme offline erzeugen (Piper, laeuft auf jeder CPU).

Schreibt out/voice.wav (trockene Stimme) und out/voice.js (exakte Zeiten je
Satz und Wort). Die Animation richtet sich nach diesen Zeiten, nie umgekehrt.

    python voice.py --model /pfad/de_DE-thorsten-high.onnx
"""
import argparse
import json
import re
from pathlib import Path

import numpy as np
import soundfile as sf

try:
    from piper_tts import PiperVoice, SynthesisConfig
except ImportError:  # aeltere Piper-Versionen
    from piper import PiperVoice, SynthesisConfig

HERE = Path(__file__).resolve().parent


def trim(x: np.ndarray, sr: int, thresh: float = 0.012, pad: float = 0.03) -> np.ndarray:
    """Stille an den Raendern entfernen, damit Pausen nur aus script.json kommen."""
    idx = np.flatnonzero(np.abs(x) > thresh)
    if not len(idx):
        raise SystemExit("Die Stimme hat Stille geliefert, bitte Text/Modell pruefen")
    p = int(pad * sr)
    return x[max(0, idx[0] - p): idx[-1] + p]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True, help="Piper-Stimme (.onnx, .onnx.json daneben)")
    ap.add_argument("--speed", type=float, default=1.0, help="<1 schneller, >1 langsamer")
    args = ap.parse_args()

    script = json.loads((HERE / "script.json").read_text(encoding="utf-8"))
    out = HERE / "out"
    out.mkdir(exist_ok=True)
    voice = PiperVoice.load(args.model)
    cfg = SynthesisConfig(length_scale=args.speed, noise_scale=0.6, noise_w_scale=0.7)
    sr = voice.config.sample_rate

    t = script["lead_in"]
    parts = [np.zeros(int(t * sr), dtype=np.float32)]
    lines = []
    for line in script["lines"]:
        raw = np.concatenate([c.audio_float_array for c in voice.synthesize(line["say"], cfg)])
        clip = trim(raw.astype(np.float32), sr)
        dur = len(clip) / sr
        # Wortzeiten: Satzdauer anteilig nach Wortlaenge (genau genug fuer Untertitel).
        words = re.findall(r"\S+", line["show"])
        weights = [len(w.strip("*.,!?")) + 1.5 for w in words]
        acc, timed = 0.0, []
        for w, g in zip(words, weights):
            timed.append({"w": w.strip("*"), "hot": "*" in w, "t": round(t + dur * acc / sum(weights), 3)})
            acc += g
        lines.append({"id": line["id"], "start": round(t, 3), "end": round(t + dur, 3), "words": timed})
        parts += [clip, np.zeros(int(line["pause"] * sr), dtype=np.float32)]
        t += dur + line["pause"]
    total = round(t + script["tail"], 3)
    parts.append(np.zeros(int(script["tail"] * sr), dtype=np.float32))
    sf.write(out / "voice.wav", np.concatenate(parts), sr)
    (out / "voice.js").write_text(
        "window.VOICE = " + json.dumps({"total": total, "lines": lines}, ensure_ascii=False, indent=1) + ";\n",
        encoding="utf-8",
    )
    for l in lines:
        print(f"{l['start']:6.2f}-{l['end']:6.2f}  {l['id']}")
    print(f"Gesamt: {total:.2f} s")


if __name__ == "__main__":
    main()
