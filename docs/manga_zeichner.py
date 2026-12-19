"""Manga-Zeichner V2 – kostenlos, lokal, ohne Credits.
Zeichnet aus vorhandenen Keyframes Manga-Seiten im Tusche-Stil:
  * XDoG-Tuschelinien (sauber, mit Strichstärke statt Kanten-Rauschen)
  * flache Flächen durch kantenerhaltende Glättung (wie Zeichner-Flächen)
  * Rasterfolie als echtes Verlaufsraster (Punktgröße = Dunkelheit)
  * Kreuzschraffur in tiefen Schatten, Vollschwarz für die tiefsten Stellen
  * Speedlines, Panelrahmen, weiße Rinnen
Aufruf: python3 manga_zeichner.py <keyframe_ordner> <ausgabe_ordner> [seitennamen ...]
"""
import sys, math
import numpy as np
import cv2

SS = 2                      # Supersampling für glatte Linien
W, H = 1080, 1920
M, G, B = 36, 18, 6         # Rand, Rinne, Rahmenstärke


def xdog(gray, sigma=1.0, k=1.6, p=22.0, eps=0.12, phi=40.0):
    g1 = cv2.GaussianBlur(gray, (0, 0), sigma)
    g2 = cv2.GaussianBlur(gray, (0, 0), sigma * k)
    d = (1 + p) * g1 - p * g2
    e = np.where(d >= eps, 1.0, 1.0 + np.tanh(phi * (d - eps)))
    return e < 0.5          # True = Tuschestrich


def grid_dist(h, w, period, angle):
    """Abstand jedes Pixels zum nächsten Rasterpunkt (gedrehtes Gitter)."""
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    a = math.radians(angle)
    u = x * math.cos(a) + y * math.sin(a)
    v = -x * math.sin(a) + y * math.cos(a)
    du = (u % period) - period / 2
    dv = (v % period) - period / 2
    return np.sqrt(du * du + dv * dv)


def lines(h, w, period, angle):
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    a = math.radians(angle)
    return (x * math.cos(a) + y * math.sin(a)) % period


def ink(bgr, size, line_sigma=1.0, tone_gain=1.0):
    w, h = size[0] * SS, size[1] * SS
    img = cv2.resize(bgr, (w, h), interpolation=cv2.INTER_LANCZOS4)
    # flache Zeichner-Flächen
    flat = cv2.edgePreservingFilter(img, flags=cv2.RECURS_FILTER, sigma_s=40, sigma_r=0.35)
    gray = cv2.cvtColor(flat, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255.0
    lo, hi = np.percentile(gray, 1), np.percentile(gray, 99)
    gray = np.clip((gray - lo) / max(hi - lo, 1e-3), 0, 1)
    raw = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255.0
    # Tuschelinien: fein (Details) + kräftig (Konturen)
    fine = xdog(raw, sigma=0.9 * SS * line_sigma, p=18, eps=0.10)
    bold = xdog(gray, sigma=1.8 * SS * line_sigma, p=25, eps=0.08)
    ln = fine | bold
    ln = cv2.morphologyEx(ln.astype(np.uint8), cv2.MORPH_OPEN, np.ones((2, 2), np.uint8)) > 0
    # Tonwerte
    dark = np.clip((1.0 - gray) * tone_gain, 0, 1)
    out = np.zeros((h, w), bool)                       # True = schwarz
    out |= dark > 0.86                                 # Vollschwarz
    # Kreuzschraffur 0.62..0.86
    hat = (dark > 0.62) & (dark <= 0.86)
    out |= hat & (lines(h, w, 5 * SS, 35) < 1.2 * SS)
    out |= hat & (dark > 0.72) & (lines(h, w, 5 * SS, -35) < 1.0 * SS)
    # Verlaufsraster 0.18..0.62 (Punktfläche wächst mit Dunkelheit)
    tone = (dark > 0.28) & (dark <= 0.62)
    period = 5 * SS
    cov = np.clip((dark - 0.28) / 0.34, 0, 1) * 0.55 + 0.04
    r = period * np.sqrt(cov / math.pi)
    out |= tone & (grid_dist(h, w, period, 45) < r)
    out |= ln
    page = np.where(out, 0, 255).astype(np.uint8)
    return cv2.resize(page, size, interpolation=cv2.INTER_AREA)


def crop_cover(img, bw, bh, cx, cy, zoom):
    ih, iw = img.shape[:2]
    s = max(bw / iw, bh / ih) * zoom
    cw, ch = bw / s, bh / s
    l = int(min(max(cx * iw - cw / 2, 0), iw - cw))
    t = int(min(max(cy * ih - ch / 2, 0), ih - ch))
    return img[t:t + int(ch), l:l + int(cw)]


def speedlines(panel, cx, cy, n=110, seed=3):
    h, w = panel.shape
    rng = np.random.default_rng(seed)
    m = np.zeros((h, w), np.uint8)
    R = 2 * max(w, h)
    for i in range(n):
        a = 2 * math.pi * i / n + rng.uniform(-0.02, 0.02)
        r0 = (0.30 + rng.uniform(0, 0.18)) * min(w, h)
        p0 = (int(cx * w + r0 * math.cos(a)), int(cy * h + r0 * math.sin(a)))
        p1 = (int(cx * w + R * math.cos(a)), int(cy * h + R * math.sin(a)))
        cv2.line(m, p0, p1, 255, int(rng.integers(1, 4)), cv2.LINE_AA)
    # nur in hellen Bereichen, Figuren bleiben frei
    keep = cv2.GaussianBlur((panel > 200).astype(np.uint8) * 255, (0, 0), 3) > 200
    panel[(m > 128) & keep] = 0
    return panel


def build(src, out, name, panels):
    pg = np.full((H, W), 255, np.uint8)
    iw, ih = W - 2 * M, H - 2 * M
    for (key, rect, cx, cy, zoom, speed) in panels:
        x0 = M + int(rect[0] * iw + (G / 2 if rect[0] > 0 else 0))
        y0 = M + int(rect[1] * ih + (G / 2 if rect[1] > 0 else 0))
        x1 = M + int(rect[2] * iw - (G / 2 if rect[2] < 1 else 0))
        y1 = M + int(rect[3] * ih - (G / 2 if rect[3] < 1 else 0))
        bw, bh = x1 - x0, y1 - y0
        im = cv2.imread(f"{src}/{key}.png")
        p = ink(crop_cover(im, bw, bh, cx, cy, zoom), (bw, bh))
        if speed:
            p = speedlines(p, *speed)
        pg[y0:y1, x0:x1] = p
        cv2.rectangle(pg, (x0, y0), (x1 - 1, y1 - 1), 0, B)
    cv2.imwrite(f"{out}/{name}.png", pg)


if __name__ == "__main__":
    sys.argv, args = sys.argv[:1], sys.argv[1:]
    src, out = args[0], args[1]
    import importlib.util, pathlib
    # Seitenlayout aus manga_seiten.py übernehmen (gleiche Panels)
    txt = pathlib.Path(__file__).with_name("manga_seiten.py").read_text()
    pages_src = txt[txt.index("PAGES = {"):txt.index('if __name__')]
    ns = {}
    exec(pages_src, ns)
    wanted = args[2:] or list(ns["PAGES"])
    for n in wanted:
        build(src, out, n, ns["PAGES"][n])
        print("ok", n)
