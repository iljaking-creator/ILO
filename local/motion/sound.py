#!/usr/bin/env python3
"""Schritt 3: Musikbett und Geraeusche selbst erzeugen (nur numpy, daher lizenzfrei).

Liest out/cues.json (Zeitpunkte aus der Animation) und schreibt
out/music.wav + out/sfx.wav. Jede sichtbare Bewegung mit Gewicht bekommt genau
an ihrem Aufprall-Bild ein Geraeusch.
"""
import json
from pathlib import Path

import numpy as np
import soundfile as sf

SR = 48000
OUT = Path(__file__).resolve().parent / "out"
data = json.loads((OUT / "cues.json").read_text())
N = int(data["total"] * SR)
rng = np.random.default_rng(3)


def env(n, a, d):
    """Huellkurve: a Sekunden Anstieg, danach exponentielles Ausklingen."""
    t = np.arange(n) / SR
    return np.minimum(1, t / max(a, 1e-4)) * np.exp(-np.maximum(0, t - a) / d)


def band(x, lo, hi):
    f = np.fft.rfftfreq(len(x), 1 / SR)
    g = 1 / (1 + (lo / np.maximum(f, 1)) ** 4) / (1 + (f / hi) ** 4)
    return np.fft.irfft(np.fft.rfft(x) * g, len(x))


def tone(f0, f1, dur, d, a=0.002):
    n = int(dur * SR)
    f = np.geomspace(f0, f1, n)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, a, d)


def whoosh(dur, lo, hi):
    n = int(dur * SR)
    x = rng.standard_normal(n)
    pos = np.linspace(0, 1, n)
    low, high = band(x, lo, lo * 3), band(x, hi / 3, hi)
    return (low * (1 - pos) + high * pos) * np.sin(np.pi * pos ** 0.8) ** 2


def rattle(dur, up=False):
    n = int(dur * SR)
    x = band(rng.standard_normal(n), 900, 5200) * 0.5
    phase = np.cumsum(np.linspace(16, 34, n) if not up else np.linspace(34, 18, n)) / SR
    return x * (0.25 + 0.75 * (1 - phase % 1) ** 5)


def bell(f, dur=1.4):
    return sum(a * tone(f * m, f * m, dur, d) for m, a, d in [(1, 1, 0.4), (2.01, 0.45, 0.24), (3.02, 0.2, 0.13)])


def make(kind):
    if kind == "shutter": return 0.30 * rattle(0.62)
    if kind == "shutterUp": return 0.20 * rattle(0.8, up=True)
    if kind == "thud": return 0.9 * tone(150, 48, 0.4, 0.09) + 0.10 * np.pad(band(rng.standard_normal(2400), 300, 2500) * env(2400, .001, .01), (0, int(.4 * SR) - 2400))
    if kind == "land": return 0.42 * tone(260, 120, 0.25, 0.06) + 0.10 * np.pad(tone(900, 1400, 0.12, 0.03), (0, int(.25 * SR) - int(.12 * SR)))
    if kind == "tick": return 0.16 * tone(1700, 900, 0.08, 0.015)
    if kind == "pop": return 0.36 * tone(420, 880, 0.16, 0.035)
    if kind == "pop2": return 0.36 * np.concatenate([tone(523, 784, 0.09, 0.03), tone(784, 1175, 0.2, 0.05)])
    if kind == "buzz": return 0.22 * np.tanh(3 * tone(155, 150, 0.42, 5)) * (np.arange(int(.42 * SR)) < .4 * SR)
    if kind == "whoosh": return 0.55 * whoosh(0.62, 250, 5200)
    if kind == "whooshBig": return 0.85 * whoosh(0.95, 160, 7000)
    if kind == "ding": return 0.17 * (bell(1318.5) + np.roll(bell(1976.0), int(.07 * SR)))
    if kind == "logo": return 0.15 * sum(np.roll(bell(f, 2.0), int(k * .055 * SR)) for k, f in enumerate([523.25, 659.25, 783.99, 1046.5]))
    raise SystemExit(f"Unbekanntes Geraeusch: {kind}")


def put(buf, x, t, pan=0.0):
    i = int(t * SR)
    if i >= len(buf):
        return  # liegt hinter dem Filmende
    x = x[: len(buf) - i]
    buf[i: i + len(x), 0] += x * np.cos((pan + 1) * np.pi / 4) * 1.414
    buf[i: i + len(x), 1] += x * np.sin((pan + 1) * np.pi / 4) * 1.414


def room(x, wet):
    """Kurzer, weicher Raum, damit synthetische Klaenge nicht trocken wirken."""
    n = int(0.9 * SR)
    out = x.copy()
    for ch in range(2):
        ir = band(rng.standard_normal(n), 250, 5000) * np.exp(-np.arange(n) / SR / 0.2)
        ir /= np.sqrt((ir ** 2).sum())
        L = 1 << int(np.ceil(np.log2(len(x) + n)))
        out[:, ch] += wet * np.fft.irfft(np.fft.rfft(x[:, ch], L) * np.fft.rfft(ir, L), L)[: len(x)]
    return out


# ---- Geraeusche -------------------------------------------------------------
sfx = np.zeros((N, 2))
for c in data["cues"]:
    lead = {"whoosh": 0.08, "whooshBig": 0.1}.get(c["type"], 0)  # Luftzug beginnt vor der Bewegung
    put(sfx, make(c["type"]), max(0, c["t"] - lead), {"whoosh": -0.3, "pop": -0.15, "pop2": 0.2}.get(c["type"], 0))
sfx = room(sfx, 0.16)

# ---- Musik: 100 BPM, nachts Moll, ab dem Morgen Dur ---------------------------
beat = 0.6
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
morning = next(c["t"] for c in data["cues"] if c["type"] == "shutterUp")
night = [[57, 60, 64, 71], [53, 57, 60, 67]]
day = [[60, 64, 67, 74], [65, 69, 72, 76], [55, 59, 62, 69], [60, 64, 67, 72]]
music = np.zeros((N, 2))
bar, i = 0.0, 0
turn = round(morning / (4 * beat)) * 4 * beat
while bar < data["total"]:
    light = bar >= turn - 0.01
    ch = day[int(round((bar - turn) / (4 * beat))) % 4] if light else night[i % 2]
    n = int(4.6 * beat * SR)
    t = np.arange(n) / SR
    e = np.minimum(1, t / 0.35) * np.minimum(1, (n / SR - t) / 0.35)
    for k, m in enumerate(ch):
        for det, pan in ((-0.06, -0.6), (0.06, 0.6)):
            f = hz(m + det)
            x = sum(np.sin(2 * np.pi * f * h * t + k + h) / h ** 2.1 for h in range(1, 6 if light else 4))
            put(music, 0.055 * x * e, bar, pan)
    put(music, 0.20 * tone(hz(ch[0] - 24), hz(ch[0] - 24), 4 * beat, 1.6, 0.03), bar)
    steps = 8 if bar >= 4 * beat - 0.01 else 4
    for s in range(steps):
        m = ch[[0, 2, 1, 3, 2, 1, 3, 2][s % 8]] + 12
        put(music, (0.075 if light else 0.055) * bell(hz(m), 0.7), bar + s * 4 * beat / steps, 0.5 * np.sin(s * 2.1))
    if bar >= 8 * beat - 0.01:  # Puls setzt mit dem Assistenten ein
        for b in range(4):
            put(music, 0.30 * tone(120, 46, 0.3, 0.075), bar + b * beat)
            h = band(rng.standard_normal(2400), 6000, 14000) * env(2400, 0.001, 0.012)
            put(music, 0.05 * h, bar + (b + 0.5) * beat, 0.25)
    bar += 4 * beat
    i += 1
music = room(music, 0.30)
fade = np.ones(N)
k = int(1.1 * SR)
fade[-k:] = np.cos(np.linspace(0, np.pi / 2, k)) ** 1.5
for name, x in (("music", music), ("sfx", sfx)):
    x = x * fade[:, None]
    peak = np.abs(x).max()
    sf.write(OUT / f"{name}.wav", x / max(1, peak / 0.89), SR, subtype="PCM_24")
    print(f"{name}: Spitze {20 * np.log10(peak):.1f} dBFS")
