"""Seite 1 – Ruhe. Komplett selbst gezeichnet (Code-Tusche), keine KI, keine Credits.
Aufruf: python3 seite1.py <ausgabe_ordner>
"""
import sys, math, random
import numpy as np
from PIL import Image, ImageDraw
from ink import Panel, bez, curve, ellipse_pts, SS

W, H, M, G, B = 1080, 1920, 36, 18, 5
IW, IH = W - 2 * M, H - 2 * M
random.seed(7)


def rect(r):
    x0 = M + int(r[0] * IW + (G / 2 if r[0] > 0 else 0))
    y0 = M + int(r[1] * IH + (G / 2 if r[1] > 0 else 0))
    x1 = M + int(r[2] * IW - (G / 2 if r[2] < 1 else 0))
    y1 = M + int(r[3] * IH - (G / 2 if r[3] < 1 else 0))
    return x0, y0, x1, y1


# ---------------------------------------------------------------- Figur
def held(p, cx, foot_y, s, backlit=True):
    """Held frontal, geht auf uns zu. cx/foot_y = Fußpunkt, s = Figurhöhe (0..1)."""
    def T(x, y):  # Figur-Koordinaten (-0.5..0.5 breit, 0=Scheitel .. 1=Sohle) -> Panel
        return (cx + x * s, foot_y - (1 - y) * s)

    def TT(pts):
        return [T(x, y) for x, y in pts]

    HS, HC = 1.28, 0.13  # Kopf-Skalierung (Anime-Proportionen)

    def TH(pts):
        return [T(x * HS, HC + (y - HC) * HS) for x, y in pts]

    # --- Hose (weit, Schritt: linkes Bein vorn) ---
    hose_l = TT([(-0.085, 0.53), (-0.13, 0.62), (-0.14, 0.76), (-0.12, 0.88), (-0.085, 0.925),
                 (-0.02, 0.925), (-0.005, 0.80), (0.0, 0.62)])
    hose_r = TT([(0.0, 0.62), (0.01, 0.78), (0.03, 0.885), (0.085, 0.89), (0.11, 0.80),
                 (0.115, 0.66), (0.085, 0.53)])
    huefte = TT([(-0.085, 0.53), (0.085, 0.53), (0.09, 0.60), (0.0, 0.64), (-0.09, 0.60)])
    for poly in (hose_l, hose_r, huefte):
        p.fill(poly, 255)
    hm = p.mask(hose_l) | p.mask(hose_r) | p.mask(huefte)
    p.tone(hm, 0.62 if backlit else 0.45, period=5, angle=45)
    # Falten (dunkle Schattenkeile)
    for f in [[(-0.10, 0.62), (-0.08, 0.70), (-0.095, 0.80)], [(-0.06, 0.66), (-0.04, 0.76), (-0.05, 0.86)],
              [(0.05, 0.64), (0.07, 0.73), (0.06, 0.83)], [(0.09, 0.68), (0.095, 0.78)],
              [(-0.03, 0.56), (-0.015, 0.62)], [(0.02, 0.57), (0.035, 0.63)]]:
        p.stroke(TT(curve(*f, n=20)), 3.0, (0.1, 1, 0.2))
    for poly in (hose_l, hose_r):
        p.line(poly + [poly[0]], 1.6)
    # Licht von hinten: helle Kante
    p.stroke(TT(curve((-0.13, 0.62), (-0.14, 0.76), (-0.12, 0.88), n=20)), 1.3, (0.1, 1, 0.1), 255)
    p.stroke(TT(curve((0.115, 0.66), (0.11, 0.80), n=12)), 1.1, (0.1, 1, 0.1), 255)

    # --- Knöchelbinden + Stiefel ---
    for (x0, x1, y0, y1, big) in [(-0.10, -0.01, 0.905, 0.95, 1), (0.035, 0.10, 0.875, 0.92, 0)]:
        band = TT([(x0, y0), (x1, y0), (x1 - 0.005, y1), (x0 + 0.005, y1)])
        p.fill(band, 255); p.line(band + [band[0]], 1.2)
        for k in range(4):
            yy = y0 + (y1 - y0) * (k + 0.5) / 4
            p.line(TT([(x0 + 0.004, yy - 0.006), (x1 - 0.004, yy + 0.006)]), 0.6)
    boot_l = TT(curve((-0.105, 0.95), (-0.12, 0.985), (-0.075, 1.0), (-0.03, 1.0), (0.0, 0.985), (-0.01, 0.95), n=30))
    boot_r = TT(curve((0.03, 0.92), (0.025, 0.95), (0.06, 0.962), (0.10, 0.955), (0.105, 0.92), n=26))
    for b in (boot_l, boot_r):
        p.fill(b, 0)
    p.line(TT([(-0.058, 0.965), (-0.055, 1.0)]), 0.9, 255)  # geteilte Zehe
    p.line(TT([(0.068, 0.935), (0.07, 0.96)]), 0.7, 255)

    # --- Oberteil schwarz, ärmellos, Stehkragen ---
    torso = TT([(-0.135, 0.255), (-0.05, 0.225), (0.05, 0.225), (0.135, 0.255), (0.115, 0.33),
                (0.085, 0.42), (0.08, 0.53), (-0.08, 0.53), (-0.085, 0.42), (-0.115, 0.33)])
    p.fill(torso, 0)
    # Brustmuskel-/Bauchlinien als weiße Lichter (Gegenlicht -> nur Kanten)
    for c in [[(-0.11, 0.27), (-0.12, 0.33), (-0.09, 0.42)], [(0.11, 0.27), (0.12, 0.33), (0.09, 0.42)]]:
        p.stroke(TT(curve(*c, n=16)), 1.4, (0.1, 1, 0.1), 255)
    p.stroke(TT(curve((-0.06, 0.32), (0.0, 0.335), (0.06, 0.32), n=16)), 0.9, (0.1, 1, 0.1), 255)
    p.stroke(TT(curve((0.0, 0.345), (0.0, 0.40), (0.0, 0.48), n=12)), 0.7, (0.1, 1, 0.1), 255)
    kragen = TT([(-0.042, 0.2), (0.042, 0.2), (0.05, 0.235), (-0.05, 0.235)])
    p.fill(kragen, 0)
    p.line(TT([(-0.04, 0.203), (0.04, 0.203)]), 0.8, 255)

    # --- Schärpe weiß + Knoten + flatternde Enden ---
    sash = TT([(-0.083, 0.49), (0.083, 0.49), (0.085, 0.535), (-0.085, 0.535)])
    p.fill(sash, 255); p.line(sash + [sash[0]], 1.3)
    p.line(TT(curve((-0.08, 0.512), (0.0, 0.516), (0.08, 0.512), n=12)), 0.6)
    knot = TT(curve((-0.06, 0.495), (-0.035, 0.49), (-0.03, 0.53), (-0.055, 0.535), (-0.06, 0.495), n=20))
    p.fill(knot, 255); p.line(knot, 1.2)
    for tail in [[(-0.05, 0.53), (-0.08, 0.58), (-0.12, 0.62), (-0.15, 0.64)],
                 [(-0.04, 0.53), (-0.06, 0.60), (-0.09, 0.66), (-0.105, 0.70)]]:
        a = TT(curve(*tail, n=20)); bpts = TT(curve(*[(x + 0.018, y - 0.004) for x, y in tail], n=20))
        poly = a + bpts[::-1]
        p.fill(poly, 255); p.line(a, 1.1); p.line(bpts, 1.1)

    # --- Arme (muskulös), Unterarm-Bandagen, Fäuste ---
    for sgn in (-1, 1):
        oa = TT([(sgn * 0.12, 0.25), (sgn * 0.175, 0.27), (sgn * 0.185, 0.33), (sgn * 0.175, 0.385),
                 (sgn * 0.14, 0.385), (sgn * 0.12, 0.33)])
        p.fill(oa, 0)
        p.stroke(TT(curve((sgn * 0.178, 0.275), (sgn * 0.188, 0.33), (sgn * 0.176, 0.38), n=14)), 1.3, (0.1, 1, 0.1), 255)
        p.stroke(TT(curve((sgn * 0.145, 0.30), (sgn * 0.15, 0.35), n=8)), 0.6, (0.1, 1, 0.1), 255)
        ua = TT([(sgn * 0.14, 0.385), (sgn * 0.175, 0.385), (sgn * 0.168, 0.47), (sgn * 0.15, 0.47)])
        p.fill(ua, 255); p.line(ua + [ua[0]], 1.2)
        for k in range(6):
            yy = 0.395 + k * 0.013
            p.line(TT([(sgn * 0.142, yy), (sgn * 0.172, yy + 0.008)]), 0.55)
        faust = TT(curve((sgn * 0.145, 0.47), (sgn * 0.14, 0.49), (sgn * 0.152, 0.515), (sgn * 0.172, 0.512),
                         (sgn * 0.178, 0.49), (sgn * 0.17, 0.47), n=22))
        p.fill(faust, 0)
        for k in range(3):
            p.line(TT([(sgn * (0.148 + 0.008 * k), 0.497), (sgn * (0.152 + 0.008 * k), 0.509)]), 0.45, 255)

    # --- Hals + Choker ---
    hals = TT([(-0.03, 0.175), (0.03, 0.175), (0.036, 0.205), (-0.036, 0.205)])
    p.fill(hals, 255); p.tone(p.mask(hals), 0.55, 5); p.line(hals[1:3], 1.0); p.line([hals[0], hals[3]], 1.0)
    p.fill(TT([(-0.033, 0.188), (0.033, 0.188), (0.034, 0.196), (-0.034, 0.196)]), 0)

    # --- Gesicht (im Gegenlicht: Halbton, Augen klar) ---
    face = TH(curve((-0.052, 0.10), (-0.055, 0.135), (-0.042, 0.165), (-0.02, 0.183), (0.0, 0.188),
                    (0.02, 0.183), (0.042, 0.165), (0.055, 0.135), (0.052, 0.10), n=40))
    p.fill(face, 255)
    p.tone(p.mask(face), 0.38, 5, 45)
    p.line(face, 1.4)
    # Augen: scharfe Oberlider, Iris, Lichtpunkt
    for sgn in (-1, 1):
        lid = TH(curve((sgn * 0.012, 0.128), (sgn * 0.026, 0.123), (sgn * 0.041, 0.127), n=14))
        p.stroke(lid, 2.4, (0.4, 1, 0.2))
        eye = TH([(sgn * 0.014, 0.129), (sgn * 0.039, 0.128), (sgn * 0.034, 0.137), (sgn * 0.018, 0.137)])
        p.fill(eye, 255)
        ix, iy = TH([(sgn * 0.026, 0.132)])[0]
        p.ellipse(ix, iy, 0.0045 * s * HS, 0.0075 * s * HS, fill=0)
        p.ellipse(ix + 0.0015 * s, iy - 0.002 * s, 0.0012 * s, 0.0016 * s, fill=255)
        brow = TH(curve((sgn * 0.008, 0.112), (sgn * 0.03, 0.106), (sgn * 0.048, 0.11), n=14))
        p.stroke(brow, 2.2, (0.6, 1, 0.1))
    p.stroke(TH([(0.002, 0.135), (0.006, 0.152), (0.0, 0.155)]), 0.9, (0.2, 1, 0.3))   # Nase
    p.stroke(TH(curve((-0.012, 0.168), (0.0, 0.169), (0.012, 0.167), n=10)), 1.0, (0.2, 1, 0.3))  # Mund ruhig
    p.stroke(TH([(-0.04, 0.145), (-0.03, 0.152)]), 0.8, (0.3, 1, 0.3))  # Narbe rechte Wange
    p.stroke(TH([(-0.037, 0.152), (-0.034, 0.144)]), 0.5, (0.3, 1, 0.3))

    # --- Haare: weiß, stachelig, im Wind leicht nach rechts ---
    spikes = []
    rng = random.Random(3)
    n = 15
    for i in range(n + 1):
        a = math.radians(195 + 150 * i / n)
        r_in = 0.058
        r_out = 0.105 + 0.03 * rng.random() + (0.02 if 230 < 195 + 150 * i / n < 310 else 0)
        base = (math.cos(a) * r_in, 0.105 + math.sin(a) * r_in * 1.05)
        am = a + math.radians(5)  # Wind
        tip = (math.cos(am) * r_out + 0.012, 0.105 + math.sin(am) * r_out * 1.05)
        spikes.append(base); spikes.append(tip)
    hair = TH(spikes + [(0.06, 0.12), (0.05, 0.10), (-0.05, 0.10), (-0.06, 0.12)])
    p.fill(hair, 255)
    p.line(hair + [hair[0]], 1.5)
    # Pony-Strähnen über der Stirn
    for x0, x1, y1 in [(-0.05, -0.035, 0.125), (-0.03, -0.012, 0.118), (-0.008, 0.004, 0.122),
                       (0.012, 0.028, 0.118), (0.03, 0.046, 0.126)]:
        st = TH([(x0, 0.088), ((x0 + x1) / 2 + 0.006, y1), (x1, 0.088)])
        p.fill(st, 255); p.stroke(TH([(x0, 0.088), ((x0 + x1) / 2 + 0.006, y1)]), 1.2, (1, 0.8, 0.1)); p.stroke(TH([((x0 + x1) / 2 + 0.006, y1), (x1, 0.09)]), 1.0, (0.1, 0.8, 1))
    for i in range(10):  # feine Strähnenlinien
        a = math.radians(205 + 130 * i / 9)
        p.stroke(TH([(math.cos(a) * 0.05, 0.105 + math.sin(a) * 0.05), (math.cos(a + 0.08) * 0.09 + 0.01, 0.105 + math.sin(a + 0.08) * 0.09)]), 0.5, (0.1, 1, 0.1))


# ---------------------------------------------------------------- Panel 1
def panel1(w, h):
    p = Panel(w, h)
    hz = 0.50   # Horizont
    gx, gy = 0.5, 0.20  # Lichtspalt hinter dem Kopf
    # Himmel: Sturm, dunkel oben, hell am Spalt
    r, ang = p.radial_grid(gx, gy)
    sky = np.zeros((p.h, p.w), bool); sky[: int(hz * p.h)] = True
    lvl = np.clip(0.08 + r * 1.25, 0, 0.82)
    p.tone(sky, lvl, period=5, angle=45)
    # Wolkenbänke: gewellte Konturen, Unterseite schraffiert
    rng = random.Random(11)
    for row, (yb, dens) in enumerate([(0.09, 0.9), (0.16, 0.8), (0.27, 0.7), (0.36, 0.6), (0.43, 0.5)]):
        for side in (-1, 1):
            x = gx + side * (0.12 + 0.03 * row)
            while 0 <= x <= 1:
                rw = 0.04 + 0.05 * rng.random()
                top = ellipse_pts(x, yb, rw, rw * 0.55, 180, 360, 24)
                p.stroke(top, 1.6, (0.2, 1, 0.2))
                bm = p.mask_ellipse(x, yb + rw * 0.25, rw * 0.95, rw * 0.3) & sky
                p.hatch(bm, angle=-20 + 10 * side, spacing=3.2, width=1.0)
                x += side * rw * 1.4
    # Lichtstrahlen aus dem Spalt (weiße Keile)
    for k in range(11):
        a0 = math.radians(-172 + k * 16.5 + rng.uniform(-4, 4))
        da = math.radians(rng.uniform(0.5, 1.4))
        ray = [(gx, gy), (gx + math.cos(a0) * 1.2, gy + math.sin(a0) * 1.2), (gx + math.cos(a0 + da) * 1.2, gy + math.sin(a0 + da) * 1.2)]
        m = p.mask(ray) & sky
        arr = np.array(p.img); sel = m & (r > 0.09) & (r < 0.42)
        arr[sel] = 255
        p.img = Image.fromarray(arr); p.d = ImageDraw.Draw(p.img)
    p.paint(p.mask_ellipse(gx, gy, 0.07, 0.045), 255)
    # Felsinseln (schwarz, Lichtkante zum Spalt)
    for pts, lit in [([(0, hz), (0, 0.33), (0.05, 0.30), (0.09, 0.345), (0.13, 0.36), (0.17, 0.41), (0.22, 0.44), (0.25, hz)], 1),
                     ([(0.74, hz), (0.79, 0.43), (0.84, 0.38), (0.88, 0.35), (0.93, 0.37), (1, 0.34), (1, hz)], -1),
                     ([(0.30, hz), (0.33, 0.475), (0.36, 0.47), (0.385, hz)], 1)]:
        p.fill(pts, 0)
        p.stroke(pts[1:-1], 1.0, (0.2, 1, 0.2), 255)
        pm = p.mask(pts)
        p.hatch(pm & (p.radial_grid(gx, gy)[0] < 0.45), angle=70 * lit, spacing=5, width=0.7, v=255)
    # Meer: Spiegel des Himmels (gespiegelter Ton) + waagerechte Glanzlinien
    sea = np.zeros((p.h, p.w), bool); sea[int(hz * p.h):] = True
    r2, _ = p.radial_grid(gx, 2 * hz - gy)
    p.tone(sea, np.clip(0.12 + r2 * 1.1, 0, 0.78), period=5, angle=45)
    for pts in ([(0, hz), (0, 0.67), (0.05, 0.70), (0.09, 0.655), (0.13, 0.64), (0.17, 0.59), (0.22, 0.56), (0.25, hz)],
                [(0.74, hz), (0.79, 0.57), (0.84, 0.62), (0.88, 0.65), (0.93, 0.63), (1, 0.66), (1, hz)]):
        p.paint(p.mask(pts) & sea, 0)
    y = hz + 0.004
    step = 0.004
    while y < 1:
        x0 = rng.uniform(-0.1, 0.9); L = rng.uniform(0.05, 0.35)
        p.line([(x0, y), (x0 + L, y)], 0.35 + (y - hz) * 1.2, 255)
        y += step; step *= 1.06
    p.line([(0, hz), (1, hz)], 0.8, 255)
    # Spiegelbild der Figur (verzerrt, dunkel), dann Figur
    fy, fs = 0.80, 0.66
    ref = Panel(w, h, 255)
    held(ref, 0.5, fy, fs)
    refimg = ref.img.transpose(Image.FLIP_TOP_BOTTOM)
    arr = np.array(refimg).astype(np.float32)
    shift = int((2 * fy - 1) * p.h)  # Spiegelachse = Fußlinie
    reflect = np.full_like(arr, 255)
    if shift >= 0:
        reflect[shift:] = arr[: p.h - shift]
    reflect = reflect.astype(np.uint8)
    # Wellen-Brüche: waagerechte Versätze
    for yy in range(int(fy * p.h), p.h, 6 * SS):
        off = int(rng.uniform(-6, 6) * SS)
        reflect[yy:yy + 4 * SS] = np.roll(reflect[yy:yy + 4 * SS], off, axis=1)
    base = np.array(p.img)
    m = reflect < 128
    base[m] = 0
    p.img = Image.fromarray(base); p.d = ImageDraw.Draw(p.img)
    # weiße Wellenlinien durch das Spiegelbild
    yy = fy + 0.01
    while yy < 1:
        p.line([(0.38, yy), (0.62, yy)], 0.5, 255); yy += 0.012
    # Ringe um den vorderen Stiefel
    for k, (rx, ry, wd) in enumerate([(0.07, 0.012, 1.2), (0.13, 0.02, 0.9), (0.2, 0.03, 0.6)]):
        pts = ellipse_pts(0.455, fy + 0.002, rx, ry)
        p.line(pts, wd, 255 if k else 0)
        p.line([(x, y + 0.003) for x, y in pts], wd * 0.6, 0)
    held(p, 0.5, fy, fs)
    # Randlicht um die Figur (Gegenlicht): Glow-Ring
    return p.result()


# ---------------------------------------------------------------- Panel 2: Stiefel setzt auf
def panel2(w, h):
    p = Panel(w, h)
    wl = 0.62
    sky = np.zeros((p.h, p.w), bool); sky[: int(wl * p.h)] = True
    _, _ = p.radial_grid(0.5, 0.5)
    yy = np.linspace(0, 1, p.h)[:, None] * np.ones((1, p.w))
    p.tone(sky, 0.10 + 0.35 * (1 - yy / wl), period=5)
    sea = ~sky
    p.tone(sea, 0.25 + 0.3 * (yy - wl), period=5)
    # Hosensaum (weit, gerafft) + Binden + Stiefel im Profil
    hem = curve((0.30, 0.0), (0.26, 0.18), (0.30, 0.30), (0.62, 0.32), (0.70, 0.20), (0.66, 0.0), n=40)
    p.fill(hem, 255); p.tone(p.mask(hem), 0.6, 5); p.line(hem, 2.2)
    for f in [[(0.36, 0.02), (0.34, 0.18), (0.38, 0.28)], [(0.50, 0.0), (0.52, 0.15), (0.48, 0.29)], [(0.60, 0.05), (0.63, 0.2)]]:
        p.stroke(curve(*f, n=16), 5, (0.1, 1, 0.2))
    band = [(0.38, 0.30), (0.60, 0.31), (0.60, 0.46), (0.39, 0.46)]
    p.fill(band, 255); p.line(band + [band[0]], 1.8)
    for k in range(5):
        y = 0.32 + k * 0.03
        p.line([(0.385, y), (0.60, y + 0.02)], 1.0)
    boot = curve((0.38, 0.46), (0.36, 0.53), (0.33, 0.585), (0.36, 0.615), (0.55, 0.618), (0.74, 0.612),
                 (0.80, 0.585), (0.70, 0.54), (0.61, 0.50), (0.60, 0.46), n=60)
    p.fill(boot, 0)
    p.stroke(curve((0.62, 0.505), (0.72, 0.55), (0.79, 0.583), n=20), 1.6, (0.1, 1, 0.1), 255)
    p.line([(0.69, 0.585), (0.70, 0.612)], 1.4, 255)  # Zehenspalt
    p.line([(0.36, 0.612), (0.78, 0.612)], 1.2, 255)  # Sohle berührt die Oberfläche
    # Spiegelbild (gestaucht, gebrochen)
    refl = curve((0.36, 0.62), (0.34, 0.66), (0.40, 0.70), (0.60, 0.70), (0.76, 0.66), (0.79, 0.63), n=40)
    p.fill(refl, 0)
    y = 0.635
    while y < 0.72:
        p.line([(0.3, y), (0.85, y)], 0.9, 255); y += 0.014
    # Ringe vom Aufsetzpunkt
    for k, (rx, ry) in enumerate([(0.22, 0.03), (0.36, 0.055), (0.52, 0.085)]):
        pts = ellipse_pts(0.56, 0.625, rx, ry)
        p.line(pts, 2.2 - k * 0.5, 255)
        p.line([(x, y + 0.006) for x, y in pts], 1.2 - k * 0.3, 0)
    p.line([(0, wl), (1, wl)], 1.0, 255)
    return p.result()


# ---------------------------------------------------------------- Panel 3: ruhige Augen
def panel3(w, h):
    p = Panel(w, h)
    # Hautfläche mit weichem Halbton, dunklerer Rand (Gegenlicht)
    yy = np.linspace(0, 1, p.h)[:, None] * np.ones((1, p.w))
    xx = np.ones((p.h, 1)) * np.linspace(0, 1, p.w)[None, :]
    full = np.ones((p.h, p.w), bool)
    p.tone(full, 0.18 + 0.25 * np.abs(xx - 0.5) * 2, period=5)
    for sgn, cx in ((-1, 0.27), (1, 0.73)):
        # Augenweiß
        eye = curve((cx - 0.17 * -sgn * -1 if False else cx - 0.17, 0.50), (cx - 0.08, 0.40), (cx + 0.08, 0.40),
                    (cx + 0.17, 0.47), (cx + 0.06, 0.62), (cx - 0.10, 0.60), (cx - 0.17, 0.50), n=50)
        p.fill(eye, 255)
        # Iris + Pupille + Glanz
        p.ellipse(cx + 0.01, 0.50, 0.075, 0.115, fill=0)
        irm = p.mask_ellipse(cx + 0.01, 0.50, 0.062, 0.10)
        p.paint(irm, 255); p.tone(irm, 0.55, 4, 30)
        p.hatch(irm & (np.linspace(0, 1, p.h)[:, None] * np.ones((1, p.w)) < 0.47), 90, 3, 1.0)
        p.ellipse(cx + 0.01, 0.50, 0.03, 0.05, fill=0)
        p.ellipse(cx + 0.035, 0.455, 0.016, 0.026, fill=255)
        p.ellipse(cx - 0.02, 0.54, 0.007, 0.011, fill=255)
        # Augapfel unten abgeschnitten durch Lid-Form
        lower = curve((cx - 0.17, 0.50), (cx - 0.10, 0.60), (cx + 0.06, 0.62), (cx + 0.17, 0.47), n=30)
        outside = lower + [(cx + 0.2, 0.75), (cx - 0.2, 0.75)]
        m = p.mask(outside)
        p.paint(m, 255); p.tone(m, 0.18 + 0.1, 5)
        # Oberlid dick (G-Feder), Unterlid dünn, Wimpernspitze
        p.stroke(curve((cx - 0.18, 0.51), (cx - 0.09, 0.395), (cx + 0.08, 0.385), (cx + 0.19, 0.46), n=40), 16, (0.3, 1, 0.5))
        p.stroke(curve((cx - 0.10, 0.60), (cx + 0.05, 0.62), (cx + 0.15, 0.50), n=30), 3, (0.1, 1, 0.3))
        p.stroke(curve((cx + 0.17, 0.46), (cx + 0.21, 0.44), n=6), 6, (1, 0.6, 0.1))
        # Augenbraue: ruhig, gerade
        p.stroke(curve((cx - 0.20, 0.27), (cx - 0.05, 0.22), (cx + 0.15, 0.24), (cx + 0.22, 0.26), n=40), 14, (0.9, 1, 0.1))
        # Lidfalte
        p.stroke(curve((cx - 0.10, 0.355), (cx + 0.05, 0.34), (cx + 0.15, 0.37), n=20), 2.5, (0.1, 1, 0.1))
    # Nasenrücken
    p.stroke(curve((0.50, 0.45), (0.505, 0.70), (0.49, 0.95), n=20), 3, (0.1, 1, 0.6))
    # weiße Haarsträhnen im Wind, quer über das Bild
    rng = random.Random(5)
    for k in range(9):
        y0 = rng.uniform(-0.05, 0.35); x0 = rng.uniform(-0.1, 0.9)
        pts = curve((x0, y0), (x0 + 0.12, y0 + 0.08 + rng.uniform(0, 0.1)), (x0 + 0.28, y0 + 0.05 + rng.uniform(0, 0.2)), n=30)
        poly = pts + [(x + 0.02, y - 0.03) for x, y in pts[::-1]]
        p.fill(poly, 255)
        p.stroke(pts, 3, (0.1, 1, 0.1)); p.stroke([(x + 0.02, y - 0.03) for x, y in pts], 2.5, (0.1, 1, 0.1))
        p.stroke([(x + 0.01, y - 0.015) for x, y in pts], 0.8, (0.1, 1, 0.1))
    return p.result()


# ---------------------------------------------------------------- Panel 4: Vogelperspektive
def panel4(w, h):
    p = Panel(w, h)
    rng = random.Random(21)
    full = np.ones((p.h, p.w), bool)
    # Meer: Grundton + Wolkenschatten (dunkle weiche Flecken)
    lvl = np.full((p.h, p.w), 0.30, np.float32)
    for cx, cy, rr in [(0.15, 0.2, 0.35), (0.9, 0.75, 0.4), (0.7, 0.05, 0.25), (0.1, 0.95, 0.3)]:
        r, _ = p.radial_grid(cx, cy)
        lvl += 0.35 * np.clip(1 - r / rr, 0, 1)
    rc, _ = p.radial_grid(0.5, 0.55)
    lvl -= 0.25 * np.clip(1 - rc / 0.25, 0, 1)   # heller um ihn (Lichtspalt)
    p.tone(full, lvl, period=5)
    # Wellen-Textur: kurze weiße Bögen
    for _ in range(900):
        x, y = rng.random(), rng.random()
        L = rng.uniform(0.01, 0.03)
        p.stroke(curve((x, y), (x + L / 2, y - 0.004), (x + L, y), n=6), 0.9, (0.1, 1, 0.1), 255)
    # Felsinseln von oben: schwarze Formen, Gischtring
    for cx, cy, rr, n in [(0.15, 0.18, 0.09, 13), (0.83, 0.82, 0.12, 15), (0.88, 0.2, 0.05, 9)]:
        pts = []
        for i in range(n):
            a = 2 * math.pi * i / n
            rad = rr * rng.uniform(0.7, 1.15)
            pts.append((cx + math.cos(a) * rad, cy + math.sin(a) * rad * w / h))
        foam = [(cx + (x - cx) * 1.25, cy + (y - cy) * 1.25) for x, y in pts]
        p.fill(foam, 255); p.line(foam + [foam[0]], 0.8)
        p.fill(pts, 0)
        p.hatch(p.mask(pts) & p.mask_ellipse(cx - rr * 0.3, cy - rr * 0.3, rr * 0.6, rr * 0.6 * w / h), 60, 4, 0.8, 255)
    # Ringe um ihn
    for k in range(6):
        rr = 0.03 + k * 0.055
        pts = ellipse_pts(0.5, 0.55, rr, rr * w / h, n=90)
        p.line(pts, 2.4 - k * 0.3, 255)
        p.line([(x + 0.002, y + 0.002) for x, y in pts], 0.8, 0)
    # winzige Figur von oben: weißes Haar, schwarze Schultern, Schatten
    p.ellipse(0.508, 0.562, 0.012, 0.009, fill=0)               # Schatten/Spiegel
    p.fill(ellipse_pts(0.5, 0.553, 0.016, 0.008), 0)            # Schultern
    hair = []
    for i in range(16):
        a = 2 * math.pi * i / 16
        rad = 0.008 if i % 2 else 0.012
        hair.append((0.5 + math.cos(a) * rad, 0.55 + math.sin(a) * rad * w / h))
    p.fill(hair, 255); p.line(hair + [hair[0]], 0.7)
    return p.result()


def seite(out):
    page = Image.new("L", (W, H), 255)
    d = ImageDraw.Draw(page)
    for fn, r in [(panel1, (0, 0, 1, .52)), (panel2, (0, .52, .42, .78)), (panel3, (0, .78, .42, 1)), (panel4, (.42, .52, 1, 1))]:
        x0, y0, x1, y1 = rect(r)
        page.paste(fn(x1 - x0, y1 - y0), (x0, y0))
        d.rectangle([x0, y0, x1 - 1, y1 - 1], outline=0, width=B)
    page.save(f"{out}/seite1_selbst_gezeichnet.png")


if __name__ == "__main__":
    seite(sys.argv[1])
    print("ok")
