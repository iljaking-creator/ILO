"""Tusche-Werkzeugkasten zum Selberzeichnen (lokal, ohne KI, ohne Credits).
Alles wird in doppelter Auflösung gezeichnet und am Ende verkleinert (glatte Linien).
Koordinaten im Panel: 0..1 (x nach rechts, y nach unten).
"""
import math
import numpy as np
from PIL import Image, ImageDraw

SS = 2


class Panel:
    def __init__(self, w, h, bg=255):
        self.w, self.h = w * SS, h * SS
        self.img = Image.new("L", (self.w, self.h), bg)
        self.d = ImageDraw.Draw(self.img)

    # --- Koordinaten ---
    def P(self, x, y):
        return (x * self.w, y * self.h)

    def PP(self, pts):
        return [self.P(x, y) for x, y in pts]

    def px(self, v):  # Strichbreite relativ zur Panelbreite
        return v * self.w

    # --- Grundformen ---
    def fill(self, pts, v=0):
        self.d.polygon(self.PP(pts), fill=v)

    def ellipse(self, cx, cy, rx, ry, fill=None, outline=None, width=1.0):
        box = [self.P(cx - rx, cy - ry), self.P(cx + rx, cy + ry)]
        self.d.ellipse([box[0], box[1]], fill=fill, outline=outline,
                       width=max(1, int(self.px(width / 1000))) if outline is not None else 0)

    def mask(self, pts):
        m = Image.new("L", (self.w, self.h), 0)
        ImageDraw.Draw(m).polygon(self.PP(pts), fill=255)
        return np.array(m) > 0

    def mask_ellipse(self, cx, cy, rx, ry):
        m = Image.new("L", (self.w, self.h), 0)
        ImageDraw.Draw(m).ellipse([self.P(cx - rx, cy - ry), self.P(cx + rx, cy + ry)], fill=255)
        return np.array(m) > 0

    # --- G-Feder-Strich: dünn – dick – dünn ---
    def stroke(self, pts, w=1.0, taper=(0.15, 1.0, 0.15), v=0):
        """pts in 0..1, w = maximale Breite in Promille der Panelbreite."""
        pts = np.array(self.PP(pts), float)
        if len(pts) < 2:
            return
        n = len(pts)
        t = np.linspace(0, 1, n)
        a, b, c = taper
        prof = np.where(t < 0.5, a + (b - a) * (t / 0.5), b + (c - b) * ((t - 0.5) / 0.5))
        width = prof * self.px(w / 1000)
        d = np.gradient(pts, axis=0)
        nrm = np.stack([-d[:, 1], d[:, 0]], 1)
        nrm /= np.maximum(np.linalg.norm(nrm, axis=1, keepdims=True), 1e-6)
        left = pts + nrm * width[:, None] / 2
        right = pts - nrm * width[:, None] / 2
        poly = [tuple(p) for p in left] + [tuple(p) for p in right[::-1]]
        self.d.polygon(poly, fill=v)

    def line(self, pts, w=1.0, v=0):
        self.stroke(pts, w, (1, 1, 1), v)

    # --- Töne ---
    def tone(self, m, level, period=7, angle=45):
        """Punktraster in Maske m; level 0..1 = Anteil Schwarz (Array oder Zahl)."""
        h, w = self.h, self.w
        y, x = np.mgrid[0:h, 0:w].astype(np.float32)
        a = math.radians(angle)
        p = period * SS
        u = x * math.cos(a) + y * math.sin(a)
        vv = -x * math.sin(a) + y * math.cos(a)
        du = (u % p) - p / 2
        dv = (vv % p) - p / 2
        dist = np.sqrt(du * du + dv * dv)
        lvl = np.clip(level, 0, 0.95)
        r = p * np.sqrt(lvl / math.pi)
        arr = np.array(self.img)
        arr[m & (dist < r)] = 0
        arr[m & ~(dist < r)] = 255
        self.img = Image.fromarray(arr)
        self.d = ImageDraw.Draw(self.img)

    def hatch(self, m, angle=45, spacing=6, width=1.2, v=0):
        h, w = self.h, self.w
        y, x = np.mgrid[0:h, 0:w].astype(np.float32)
        a = math.radians(angle)
        u = (x * math.cos(a) + y * math.sin(a)) % (spacing * SS)
        arr = np.array(self.img)
        arr[m & (u < width * SS)] = v
        self.img = Image.fromarray(arr)
        self.d = ImageDraw.Draw(self.img)

    def paint(self, m, v):
        arr = np.array(self.img)
        arr[m] = v
        self.img = Image.fromarray(arr)
        self.d = ImageDraw.Draw(self.img)

    def radial_grid(self, cx, cy):
        h, w = self.h, self.w
        y, x = np.mgrid[0:h, 0:w].astype(np.float32)
        X, Y = x / w - cx, (y / h - cy) * h / w
        return np.sqrt(X * X + Y * Y), np.arctan2(Y, X)

    def result(self):
        return self.img.resize((self.w // SS, self.h // SS), Image.LANCZOS)


def bez(p0, p1, p2, p3, n=24):
    t = np.linspace(0, 1, n)[:, None]
    p0, p1, p2, p3 = map(np.array, (p0, p1, p2, p3))
    pts = (1 - t) ** 3 * p0 + 3 * (1 - t) ** 2 * t * p1 + 3 * (1 - t) * t ** 2 * p2 + t ** 3 * p3
    return [tuple(p) for p in pts]


def curve(*pts, n=40):
    """Glatte Kurve durch Punkte (Catmull-Rom)."""
    P = [np.array(p, float) for p in pts]
    P = [P[0]] + P + [P[-1]]
    out = []
    seg = max(2, n // (len(P) - 3))
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for t in np.linspace(0, 1, seg, endpoint=False):
            t2, t3 = t * t, t * t * t
            out.append(tuple(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t2 + (-p0 + 3 * p1 - 3 * p2 + p3) * t3)))
    out.append(tuple(P[-2]))
    return out


def ellipse_pts(cx, cy, rx, ry, a0=0, a1=360, n=60):
    return [(cx + rx * math.cos(math.radians(a)), cy + ry * math.sin(math.radians(a))) for a in np.linspace(a0, a1, n)]
