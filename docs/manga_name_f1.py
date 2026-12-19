"""Name (Seiten-Rohentwurf) für Manga Folge 1, Clip 1 – kostenlos, lokal.
Eine Datenquelle für: Thumbnail-Layouts (PNG) + Seitendrehbuch (Markdown).
Aufruf: python3 manga_name_f1.py <ausgabe_ordner>
"""
import sys, textwrap
from PIL import Image, ImageDraw, ImageFont

# (rect x0,y0,x1,y1 in 0..1, zeit, kamera, inhalt, art)
# art: "" normal | "impact" = Tusche-Negativ | "flash" = weißer Blitz auf Schwarz | "linie" = reine Linienzeichnung | "bleed" = randlos
SEITEN = [
    ("Ruhe", "0,0–5,5 s", [
        ((0, 0, 1, .52), "0,0–2,5", "FROSCH, Wasserhöhe",
         "Er geht AUF spiegelglattem Meer auf uns zu, perfektes Spiegelbild, Lichtspalt hinter dem Kopf, Felsinseln.", "bleed"),
        ((0, .52, .42, .78), "2,5–3,5", "DETAIL, Stiefel",
         "Stiefelsohle setzt auf, ein dünner Ring läuft aus. Wasser bleibt glatt wie Glas.", ""),
        ((0, .78, .42, 1), "3,5–4,0", "INSERT, Augen",
         "Ruhige Augen, Wind in den weißen Haaren. Kein Grinsen.", ""),
        ((.42, .52, 1, 1), "4,0–5,5", "VOGEL, extrem hoch",
         "Winzige Figur auf endlosem Meer, der Ring wächst, Felsinseln, Sturmwolken-Schatten.", ""),
    ]),
    ("Tiefe", "5,5–11,0 s", [
        ((0, 0, 1, .38), "5,5–7,5", "UNTERWASSER, Blick nach oben",
         "Helle Wasserdecke, seine kleine Silhouette darauf, der Ring zittert die Lichtstrahlen hinab.", ""),
        ((0, .38, 1, .66), "7,5–9,0", "EXTREM WEIT, Meeresgrund",
         "In der Schwärze: der riesige zusammengerollte Drache, nur Umrisse – zeigt die Größe.", ""),
        ((0, .66, 1, 1), "9,0–11,0", "EXTREM NAH, Auge",
         "Das Drachenauge REISST auf, Schlitzpupille zieht sich zusammen, Sand springt, Fokuslinien.", ""),
    ]),
    ("Ausbruch", "11,0–16,5 s", [
        ((0, 0, .5, .4), "11,0–12,5", "FROSCH, frontal",
         "Hinter ihm wölbt sich das Meer zur riesigen Kuppel, er geht ruhig weiter.", ""),
        ((.5, 0, 1, .4), "12,5–13,5", "NAH, Seitenblick",
         "Halbes Gesicht, Auge rutscht zur Seite, kleines Grinsen im Mundwinkel.", ""),
        ((0, .4, 1, 1), "13,5–16,5", "WEIT, Splash-Panel",
         "Der GANZE Drache bricht heraus (Kopf bis Schwanz), Wasserexplosion füllt alles, er winzig AUF dem Wasser davor.", "bleed"),
    ]),
    ("Angriff", "16,5–22,0 s", [
        ((0, 0, 1, .46), "16,5–18,5", "VOGEL, über dem Drachen",
         "Das aufgerissene Maul stößt von oben auf ihn herab, er hebt die rechte Handfläche.", ""),
        ((0, .46, 1, .64), "18,5–19,5", "IMPACT 1: Tusche-Negativ",
         "Zähne treffen die Sechseck-Kuppel: Tusche-Negativ (Bild invertiert), Splitterlinien.", "impact"),
        ((0, .64, .55, 1), "19,5–21,0", "FROSCH, Stiefel",
         "Stiefel rutschen AUF dem Wasser zurück, zwei helle Furchen, Gischt.", ""),
        ((.55, .64, 1, 1), "21,0–22,0", "NAH, Zähne",
         "Zusammengebissene Zähne, Schweiß, Kuppellicht im Gesicht.", ""),
    ]),
    ("Bruch", "22,0–27,5 s", [
        ((0, 0, 1, .3), "22,0–23,5", "SEITE, weit",
         "Risse rasen über die Kuppel, er drückt mit Schrei-Gesicht nach vorn, Drache presst von rechts.", ""),
        ((0, .3, 1, .44), "23,5–24,0", "IMPACT 2: Blitz",
         "Kuppel platzt: fast ganz Schwarz, nur ein greller weißer Ring und weiße Sechseck-Splitter.", "flash"),
        ((0, .44, 1, 1), "24,0–27,5", "WEIT, großes Panel",
         "Der GANZE Drache fliegt wie ein geschleudertes Seil nach rechts hinten, schlägt ins Meer. Er klein links AUF dem Wasser, Hand noch vorn.", ""),
    ]),
    ("Lauf", "27,5–33,0 s", [
        ((0, 0, 1, .34), "27,5–29,0", "KÖRPERKAMERA, hinter der Schulter",
         "Sprint übers Wasser, jeder Schritt ein Ring, Speedlines, Absprung auf die Windung.", ""),
        ((0, .34, .5, 1), "29,0–31,0", "DIAGONAL, hochkant",
         "Er rennt den gekrümmten Hals hinauf, Schuppen splittern, der Kopf dreht sich nach ihm.", ""),
        ((.5, .34, 1, 1), "31,0–33,0", "FROSCH, Silhouette",
         "Sprung über den Kopf, rechte Faust holt aus, schwarze Silhouette vor dem Sturmhimmel.", ""),
    ]),
    ("Himmelsriss", "33,0–38,5 s", [
        ((0, 0, 1, .34), "33,0–34,5", "VERKÜRZUNG, Faust zur Kamera",
         "Riesige Faust füllt das Bild, Drache weicht aus, sichtbare Luftlücke zwischen Faust und Kopf.", ""),
        ((0, .34, 1, .48), "34,5–35,0", "IMPACT 3: Linie",
         "Druckkegel nur aus dieser Faust, schräg nach oben rechts: reine Linienzeichnung, weißes Papier, keine Töne.", "linie"),
        ((0, .48, 1, 1), "35,0–38,5", "FROSCH vom Meer, ganze Breite",
         "Ein gerader diagonaler Riss durch die GESAMTE Wolkendecke, Licht strömt heraus, der Drache starrt hinauf.", "bleed"),
    ]),
    ("Ankunft", "38,5–44,0 s", [
        ((0, 0, 1, .27), "38,5–40,0", "SEITE, Drehung",
         "Drehtritt: Ferse kracht auf den Drachenkopf, Impact-Sterne, Kopf wird nach unten geschlagen.", ""),
        ((0, .27, 1, .5), "40,0–41,5", "MEISTER, über die Schulter",
         "Vorn links auf einer Felsinsel der Meister in 3/4-Rückenansicht (linke Gesichtshälfte: milchig-weißes blindes linkes Auge, Narbe über der Nase, Ziegenbart). Hinten: Wassersäule bis in die Wolken, Held winzig. Einziger Auftritt in der Saga.", ""),
        ((0, .5, .45, .72), "41,5–42,5", "NAH, Landung",
         "Landung auf einem Knie AUF der Wasseroberfläche (Knie trocken, nicht eingesunken), Gischt regnet.", ""),
        ((.45, .5, 1, .72), "(42,5)", "RÜCKEN, er blickt hoch",
         "Von hinten: er hebt den Kopf zum Himmel.", ""),
        ((0, .72, 1, 1), "42,5–44,0", "FROSCH, Himmel",
         "Im Riss erscheint der riesige weiße geflügelte Himmelsdrache (Vierbeiner, Wolfskopf, liegend wie fliegend), Augen glühen.", "bleed"),
    ]),
]

W, H, M, G = 540, 960, 18, 9
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def thumb(nr, titel, zeit, panels):
    im = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(im)
    f, fb, ft = ImageFont.truetype(F, 13), ImageFont.truetype(FB, 14), ImageFont.truetype(FB, 16)
    iw, ih = W - 2 * M, H - 2 * M - 26
    d.text((M, 6), f"Seite {nr} – {titel}   ({zeit})", font=ft, fill="black")
    for i, (r, t, kam, inh, art) in enumerate(panels, 1):
        x0 = M + r[0] * iw + (G / 2 if r[0] > 0 else 0)
        y0 = M + 26 + r[1] * ih + (G / 2 if r[1] > 0 else 0)
        x1 = M + r[2] * iw - (G / 2 if r[2] < 1 else 0)
        y1 = M + 26 + r[3] * ih - (G / 2 if r[3] < 1 else 0)
        bg, fg = ("black", "white") if art in ("impact", "flash") else ("#f2f2f2" if art == "bleed" else "white", "black")
        d.rectangle([x0, y0, x1, y1], fill=bg, outline="black", width=3)
        d.text((x0 + 8, y0 + 6), f"{i} · {kam}", font=fb, fill=fg)
        d.text((x0 + 8, y0 + 24), f"{t} s", font=f, fill="#f88" if art in ("impact", "flash") else "#c00")
        chars = max(12, int((x1 - x0 - 16) / 7.2))
        y = y0 + 44
        for line in textwrap.wrap(inh, chars):
            if y > y1 - 16:
                break
            d.text((x0 + 8, y), line, font=f, fill=fg)
            y += 16
    return im


def markdown():
    out = []
    for nr, (titel, zeit, panels) in enumerate(SEITEN, 1):
        out.append(f"### Seite {nr} – {titel} ({zeit})")
        for i, (r, t, kam, inh, art) in enumerate(panels, 1):
            tag = {"impact": " [Impact: Tusche-Negativ]", "flash": " [Impact: weißer Blitz]", "linie": " [Impact: reine Linie]", "bleed": " [randlos]"}.get(art, "")
            out.append(f"{i}. **{kam}** ({t} s){tag}: {inh}")
        out.append("")
    return "\n".join(out)


if __name__ == "__main__":
    o = sys.argv[1]
    ths = [thumb(n, *s) for n, s in enumerate(SEITEN, 1)]
    for n, t in enumerate(ths, 1):
        t.save(f"{o}/name_seite{n}.png")
    sheet = Image.new("RGB", (W * 4 + 30, H * 2 + 10), "#888")
    for n, t in enumerate(ths):
        sheet.paste(t, ((n % 4) * (W + 10), (n // 4) * (H + 10)))
    sheet.save(f"{o}/_name_uebersicht.jpg", quality=88)
    open(f"{o}/name.md", "w").write(markdown())
    print("ok", len(ths), "Seiten,", sum(len(s[2]) for s in SEITEN), "Panels")
