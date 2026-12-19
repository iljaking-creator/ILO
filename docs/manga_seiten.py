"""Baut Manga-Seiten (Schwarz-Weiß, Tusche + Rasterfolie) aus vorhandenen Keyframes.
Kostet keine Credits. Aufruf: python3 manga_seiten.py <keyframe_ordner> <ausgabe_ordner>
"""
import sys, math
from PIL import Image, ImageFilter, ImageOps, ImageChops, ImageDraw

SRC, OUT = sys.argv[1], sys.argv[2]
W, H = 1080, 1920
M, G, B = 36, 18, 6  # Rand, Abstand, Rahmenstärke


def screentone(size, period=7, angle=45, r=1.6):
    """Punktraster-Maske (255 = Punkt)."""
    big = int(max(size) * 1.5)
    t = Image.new("L", (big, big), 0)
    d = ImageDraw.Draw(t)
    for y in range(0, big, period):
        for x in range(0, big, period):
            d.ellipse([x - r, y - r, x + r, y + r], fill=255)
    t = t.rotate(angle)
    l = (big - size[0]) // 2
    u = (big - size[1]) // 2
    return t.crop((l, u, l + size[0], u + size[1]))


def to_manga(img, size):
    g = ImageOps.autocontrast(img.convert("L"), cutoff=1)
    g = g.resize(size, Image.LANCZOS)
    soft = g.filter(ImageFilter.GaussianBlur(1.2))
    # Tuschelinien aus Kanten
    e = soft.filter(ImageFilter.FIND_EDGES)
    e = e.point(lambda v: 255 if v > 22 else 0)
    e = e.filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.MinFilter(1))
    # Tonwerte: Schwarz, zwei Raster, Weiß
    black = soft.point(lambda v: 255 if v < 45 else 0)
    mid_dark = soft.point(lambda v: 255 if 45 <= v < 105 else 0)
    mid_light = soft.point(lambda v: 255 if 105 <= v < 165 else 0)
    page = Image.new("L", size, 255)
    page.paste(0, mask=ImageChops.multiply(mid_dark, screentone(size, 6, 45, 1.9)))
    page.paste(0, mask=ImageChops.multiply(mid_light, screentone(size, 7, 45, 1.1)))
    page.paste(0, mask=black)
    page.paste(0, mask=e)
    return page


def crop_cover(img, box_w, box_h, cx, cy, zoom):
    iw, ih = img.size
    scale = max(box_w / iw, box_h / ih) * zoom
    cw, ch = box_w / scale, box_h / scale
    l = min(max(cx * iw - cw / 2, 0), iw - cw)
    t = min(max(cy * ih - ch / 2, 0), ih - ch)
    return img.crop((int(l), int(t), int(l + cw), int(t + ch)))


def speedlines(size, cx, cy, n=90):
    s = Image.new("L", size, 0)
    d = ImageDraw.Draw(s)
    w, h = size
    for i in range(n):
        a = 2 * math.pi * i / n + (i % 3) * 0.01
        r0 = 0.38 * min(w, h) + (i * 37 % 60)
        x0, y0 = cx * w + r0 * math.cos(a), cy * h + r0 * math.sin(a)
        x1, y1 = cx * w + 2 * max(w, h) * math.cos(a), cy * h + 2 * max(w, h) * math.sin(a)
        d.line([x0, y0, x1, y1], fill=255, width=1 + i % 3)
    return s


def page(name, panels):
    """panels: Liste (bild, (x0,y0,x1,y1) in 0..1, cx, cy, zoom, speed)."""
    pg = Image.new("L", (W, H), 255)
    iw, ih = W - 2 * M, H - 2 * M
    for (src, rect, cx, cy, zoom, speed) in panels:
        x0 = M + int(rect[0] * iw + (G / 2 if rect[0] > 0 else 0))
        y0 = M + int(rect[1] * ih + (G / 2 if rect[1] > 0 else 0))
        x1 = M + int(rect[2] * iw - (G / 2 if rect[2] < 1 else 0))
        y1 = M + int(rect[3] * ih - (G / 2 if rect[3] < 1 else 0))
        bw, bh = x1 - x0, y1 - y0
        im = Image.open(f"{SRC}/{src}.png")
        c = crop_cover(im, bw, bh, cx, cy, zoom)
        m = to_manga(c, (bw, bh))
        if speed:
            m.paste(0, mask=ImageChops.multiply(speedlines((bw, bh), *speed),
                                                ImageOps.invert(m.point(lambda v: 0 if v < 128 else 255)).point(lambda v: 255 - v)))
        pg.paste(m, (x0, y0))
        ImageDraw.Draw(pg).rectangle([x0, y0, x1, y1], outline=0, width=B)
    pg.save(f"{OUT}/{name}.png")
    return pg


PAGES = {
    # Seite 1 – Erwachen: Gang auf dem Wasser | Ring zittert in die Tiefe | Auge springt auf
    "seite1_erwachen": [
        ("S1", (0, 0, 0.56, 0.62), 0.5, 0.42, 1.0, None),
        ("S3", (0.56, 0, 1, 0.62), 0.5, 0.42, 1.0, None),
        ("E4", (0, 0.62, 1, 1), 0.42, 0.47, 1.25, (0.42, 0.5)),
    ],
    # Seite 2 – Ausbruch: Meer wölbt sich | Drache bricht heraus | Seitenblick-Grinsen
    "seite2_ausbruch": [
        ("S5", (0, 0, 0.5, 0.58), 0.6, 0.42, 1.0, None),
        ("E5", (0.5, 0, 1, 0.58), 0.62, 0.38, 1.0, None),
        ("E5", (0, 0.58, 1, 1), 0.5, 0.5, 1.55, None),
    ],
    # Seite 3 – Schild: Maul stößt herab | Kontakt + Sechseck-Kuppel | Stiefel rutschen
    "seite3_schild": [
        ("S6", (0, 0, 0.5, 0.62), 0.55, 0.42, 1.0, None),
        ("E6", (0.5, 0, 1, 0.62), 0.55, 0.42, 1.0, (0.62, 0.3)),
        ("E6", (0, 0.62, 1, 1), 0.5, 0.74, 1.35, None),
    ],
    # Seite 4 – Kuppel bricht: Risse | Kuppel platzt | ganzer Drache fliegt ins Meer
    "seite4_kuppel": [
        ("S8", (0, 0, 0.5, 0.45), 0.35, 0.5, 1.0, None),
        ("E8", (0.5, 0, 1, 0.45), 0.3, 0.55, 1.0, (0.3, 0.55)),
        ("E8", (0, 0.45, 1, 1), 0.55, 0.45, 1.0, None),
    ],
    # Seite 5 – Kombo: Lauf den Hals hinauf | Schlag verfehlt + Druckkegel | Himmelsriss
    "seite5_kombo": [
        ("E9", (0, 0, 0.5, 0.4), 0.4, 0.55, 1.0, None),
        ("K2", (0.5, 0, 1, 0.4), 0.45, 0.3, 1.0, (0.62, 0.25)),
        ("S11", (0, 0.4, 1, 1), 0.5, 0.5, 1.0, None),
    ],
    # Seite 6 – Finale: Drehtritt | Wassersäule | Landung auf dem Wasser | Himmelsdrache
    "seite6_finale": [
        ("E12", (0, 0, 1, 0.34), 0.55, 0.4, 1.0, (0.85, 0.55)),
        ("S13", (0, 0.34, 0.5, 0.67), 0.5, 0.45, 1.0, None),
        ("S14b", (0.5, 0.34, 1, 0.67), 0.5, 0.45, 1.0, None),
        ("S15", (0, 0.67, 1, 1), 0.72, 0.52, 1.0, None),
    ],
}

if __name__ == "__main__":
    for n, p in PAGES.items():
        page(n, p)
        print("ok", n)
