# Manga Folge 1 – V2: Plan für den Manga in höchster Qualität

Stand 19.12.2026. Bisher wurden für V2 **keine Credits** ausgegeben. Alles auf dieser Seite wurde lokal erstellt.
Ziel: Clip 1 (Szene A + B, 44 s) als sauberer Manga, der später 1:1 animiert wird.

## 1. Methode in einem Satz
Wie in echten Studios: **Name (Rohentwurf) → Model Sheets → Reinzeichnung Seite für Seite → Animation**.
Jede Manga-Seite ist hochkant (9:16) und wird später als Startbild eines Anime-Studio-Renders von etwa 5,5 s genutzt.

## 2. Wie viele Bilder? (die Frage „viele Bilder pro Sekunde?")
- **Nein, keine vielen Bilder pro Sekunde.** Der Manga liefert die **Schlüsselposen** (Genga). Die 24 Bilder pro Sekunde dazwischen erzeugt die Animation.
- Mehr Panels pro Seite bedeuten kleinere Panels, weniger Detail und ein verwirrtes Videomodell. Ideal sind 3 bis 5 Panels pro Seite.
- **Ergebnis: 8 Seiten, 28 Panels, 44 s.** Das ist etwa ein Panel pro 1,5 s, so viel wie echte Kampf-Storyboards.

## 3. Was aus den Tests übernommen wird
Aus dem Test mit GPT Image 2.6 (Seite 1 und 4) und den Referenz-TikToks:
1. **Extreme Kamerawinkel:** Froschperspektive auf Wasserhöhe, Vogelperspektive, Unterwasser-Blick nach oben, Verkürzung (Faust zur Kamera). Es gibt kaum mittlere Einstellungen.
2. **Spiegelbild und Ringe:** Er steht immer AUF dem Wasser, das Spiegelbild beweist es.
3. **Größe zeigen:** Er ist klein im Bild, der Drache riesig. Der GANZE Drachenkörper ist sichtbar.
4. **Lichtspalt und Energie als einzige Lichtquelle**, dazu tiefe Schwarzflächen.
5. **Negativ-Impact-Panels** (weiß auf schwarz) bei den 3 härtesten Treffern.
6. **Panelgröße folgt der Wichtigkeit:** Splash- und randlose Panels nur für die Höhepunkte (Ausbruch, Himmelsriss, Himmelsdrache).
7. **Ruhe vor dem Sturm:** Seite 1 ist bewusst ruhig. Danach steigert sich jede Seite.
8. **Klare Lesereihenfolge:** zeilenweise von oben nach unten, links vor rechts. Das ist wichtig, damit die Animation die Reihenfolge versteht.

## 4. Seitendrehbuch (Name)
Die Layouts liegen in `entwuerfe/manga/name_f1/`; erzeugt werden sie mit `python3 docs/manga_name_f1.py <ordner>`.

### Seite 1 – Ruhe (0,0–5,5 s)
1. **FROSCH, Wasserhöhe** (0,0–2,5 s) [randlos]: Er geht AUF spiegelglattem Meer auf uns zu, perfektes Spiegelbild, Lichtspalt hinter dem Kopf, Felsinseln.
2. **DETAIL, Stiefel** (2,5–3,5 s): Stiefelsohle setzt auf, ein dünner Ring läuft aus. Wasser bleibt glatt wie Glas.
3. **INSERT, Augen** (3,5–4,0 s): Ruhige Augen, Wind in den weißen Haaren. Kein Grinsen.
4. **VOGEL, extrem hoch** (4,0–5,5 s): Winzige Figur auf endlosem Meer, der Ring wächst, Felsinseln, Sturmwolken-Schatten.

### Seite 2 – Tiefe (5,5–11,0 s)
1. **UNTERWASSER, Blick nach oben** (5,5–7,5 s): Helle Wasserdecke, seine kleine Silhouette darauf, der Ring zittert die Lichtstrahlen hinab.
2. **EXTREM WEIT, Meeresgrund** (7,5–9,0 s): In der Schwärze: der riesige zusammengerollte Drache, nur Umrisse – zeigt die Größe.
3. **EXTREM NAH, Auge** (9,0–11,0 s): Das Drachenauge REISST auf, Schlitzpupille zieht sich zusammen, Sand springt, Fokuslinien.

### Seite 3 – Ausbruch (11,0–16,5 s)
1. **FROSCH, frontal** (11,0–12,5 s): Hinter ihm wölbt sich das Meer zur riesigen Kuppel, er geht ruhig weiter.
2. **NAH, Seitenblick** (12,5–13,5 s): Halbes Gesicht, Auge rutscht zur Seite, kleines Grinsen im Mundwinkel.
3. **WEIT, Splash-Panel** (13,5–16,5 s) [randlos]: Der GANZE Drache bricht heraus (Kopf bis Schwanz), Wasserexplosion füllt alles, er winzig AUF dem Wasser davor.

### Seite 4 – Angriff (16,5–22,0 s)
1. **VOGEL, über dem Drachen** (16,5–18,5 s): Das aufgerissene Maul stößt von oben auf ihn herab, er hebt die rechte Handfläche.
2. **IMPACT 1: Tusche-Negativ** (18,5–19,5 s) [Impact: Tusche-Negativ]: Zähne treffen die Sechseck-Kuppel: Tusche-Negativ (Bild invertiert), Splitterlinien.
3. **FROSCH, Stiefel** (19,5–21,0 s): Stiefel rutschen AUF dem Wasser zurück, zwei helle Furchen, Gischt.
4. **NAH, Zähne** (21,0–22,0 s): Zusammengebissene Zähne, Schweiß, Kuppellicht im Gesicht.

### Seite 5 – Bruch (22,0–27,5 s)
1. **SEITE, weit** (22,0–23,5 s): Risse rasen über die Kuppel, er drückt mit Schrei-Gesicht nach vorn, Drache presst von rechts.
2. **IMPACT 2: Blitz** (23,5–24,0 s) [Impact: weißer Blitz]: Kuppel platzt: fast ganz Schwarz, nur ein greller weißer Ring und weiße Sechseck-Splitter.
3. **WEIT, großes Panel** (24,0–27,5 s): Der GANZE Drache fliegt wie ein geschleudertes Seil nach rechts hinten, schlägt ins Meer. Er klein links AUF dem Wasser, Hand noch vorn.

### Seite 6 – Lauf (27,5–33,0 s)
1. **KÖRPERKAMERA, hinter der Schulter** (27,5–29,0 s): Sprint übers Wasser, jeder Schritt ein Ring, Speedlines, Absprung auf die Windung.
2. **DIAGONAL, hochkant** (29,0–31,0 s): Er rennt den gekrümmten Hals hinauf, Schuppen splittern, der Kopf dreht sich nach ihm.
3. **FROSCH, Silhouette** (31,0–33,0 s): Sprung über den Kopf, rechte Faust holt aus, schwarze Silhouette vor dem Sturmhimmel.

### Seite 7 – Himmelsriss (33,0–38,5 s)
1. **VERKÜRZUNG, Faust zur Kamera** (33,0–34,5 s): Riesige Faust füllt das Bild, Drache weicht aus, sichtbare Luftlücke zwischen Faust und Kopf.
2. **IMPACT 3: Linie** (34,5–35,0 s) [Impact: reine Linie]: Druckkegel nur aus dieser Faust, schräg nach oben rechts: reine Linienzeichnung, weißes Papier, keine Töne.
3. **FROSCH vom Meer, ganze Breite** (35,0–38,5 s) [randlos]: Ein gerader diagonaler Riss durch die GESAMTE Wolkendecke, Licht strömt heraus, der Drache starrt hinauf.

### Seite 8 – Ankunft (38,5–44,0 s)
1. **SEITE, Drehung** (38,5–40,0 s): Drehtritt: Ferse kracht auf den Drachenkopf, Impact-Sterne, Kopf wird nach unten geschlagen.
2. **MEISTER, über die Schulter** (40,0–41,5 s): Vorn links auf einer Felsinsel der Meister in 3/4-Rückenansicht (linke Gesichtshälfte: milchig-weißes blindes linkes Auge, Narbe über der Nase, Ziegenbart). Hinten: Wassersäule bis in die Wolken, Held winzig. Einziger Auftritt in der Saga.
3. **NAH, Landung** (41,5–42,5 s): Landung auf einem Knie AUF der Wasseroberfläche (Knie trocken, nicht eingesunken), Gischt regnet.
4. **RÜCKEN, er blickt hoch** ((42,5) s): Von hinten: er hebt den Kopf zum Himmel.
5. **FROSCH, Himmel** (42,5–44,0 s) [randlos]: Im Riss erscheint der riesige weiße geflügelte Himmelsdrache (Vierbeiner, Wolfskopf, liegend wie fliegend), Augen glühen.

## 5. Stil-Block V2 (feine Linien, GPT-Image-Qualität)
```
Premium Japanese shounen manga page, vertical 9:16, black and white ink only, final published quality.
Line art: very thin, precise technical-pen lines (0.1–0.3 mm) for all details – hair strands, scale edges,
fabric folds, water ripples – and only the outer silhouettes in a slightly thicker G-pen line.
Clean, sharp, no sketch lines, no smudges, no blur. Tones: fine gradient screentone, delicate parallel
hatching and cross-hatching, large solid spot blacks for depth, crisp white highlights.
Effects drawn by hand: hairline speed lines, focus lines, splash droplets with inked outlines.
Clean white gutters, thin black panel borders, layout read row by row top to bottom, left before right.
NO speech bubbles, NO text, NO letters, NO sound effects, NO watermark, NO colour.
```
Außerdem gilt immer der Figurenblock aus `MANGA_FOLGE1.md`: Held ohne Schal und ohne Tattoo, steht immer AUF dem Wasser; Drachenkopf und Körper sind immer verbunden.

## 6. Model Sheets zuerst (nötig für saubere Figuren)
1. **Held:** Manga-Model-Sheet von vorn, seitlich, hinten und in 3/4-Ansicht, dazu 4 Gesichter (ruhig, Grinsen, Schrei, zusammengebissen).
2. **Seedrache:** ganzer Körper in einer S-Kurve in Aktionspose, dazu Kopf im Detail und das Auge. **Kein** stehendes Sheet, das wird sonst wieder ein Werwolf.
3. **Himmelsdrache:** Vierbeiner liegend oder fliegend, Flügel offen, Wolfskopf. Er wird direkt als Keyframe gezeichnet, nicht als Sheet.

## 7. Sakkan-Prüfung pro Seite (vor jeder Freigabe)
- Panelzahl und Lesereihenfolge wie im Name
- kein Text, kein Schal, kein Tattoo
- er steht AUF dem Wasser (Sohle oder Knie auf der Oberfläche, Spiegelbild)
- der ganze Drache ist zu sehen, wo es verlangt ist; Kopf und Körper verbunden
- Hände und Finger korrekt, keine doppelten Glieder
- rechte und linke Hand stimmen mit dem Drehbuch überein (Schild = rechte Handfläche)
- die Physik stimmt: Gischt geht vom Aufprall weg, Licht kommt aus der Energiequelle

## 8. Kosten (erst nach einem klaren Ja)
| Schritt | Inhalt | Credits |
| --- | --- | --- |
| A | 2 Model Sheets (Held, Seedrache), GPT Image 2.6 | 4 |
| B | Testseite 5 (schwerste Seite: Held + ganzer Drache + Kuppel + Impact) | 2 |
| C | übrige Seiten 1–4, 6–8 (7 × 2) | 14 |
| Puffer | etwa 4 Neuzeichnungen | 8 |
| **Manga gesamt** | | **etwa 28** |
| später | Animation 44 s als 480p-Entwurf (1 pro s) | 44 |
| später | 1080p-Endfassung (2,5 pro s) | 110 |

Reihenfolge, damit keine Credits verschwendet werden: A → prüfen → B → prüfen → C seitenweise.

## 9. Punkte für das höchste Niveau (alle in den Prompts eingebaut)
1. **Model Sheets als Referenz auf jeder Seite.** Held und Drache sehen dadurch auf allen 28 Panels gleich aus.
2. **Feine Linienhierarchie:** dünne Technikstift-Linien für alle Details, nur die Umrisse etwas dicker. Das ist der GPT-Image-Look aus dem Test.
3. **Drei Tiefenebenen in jedem weiten Panel** (Vordergrund, Aktion, Hintergrund), damit die Bilder tief wirken und nicht flach.
4. **Blickrichtung halten:** Stehen Held und Drache seitlich im selben Panel, ist der Held links und der Drache rechts. So springt die Animation nicht hin und her (180-Grad-Regel).
5. **Eine Lichtquelle:** nur der Wolkenspalt bzw. der Himmelsriss und seine Energie. Licht und Schatten bleiben von Panel zu Panel logisch.
6. **Gleiche Welt:** dasselbe Meer, dieselben Felsinseln, derselbe Sturmhimmel. Die Felsinseln dienen als Größenmaßstab.
7. **Rhythmus „ruhig – laut“:** vor jedem Treffer ein ruhiges Panel (Augen, Zähne), dann das Impact-Panel.
8. **Übergänge:** Das letzte Panel jeder Seite führt ins erste der nächsten (Ursache → Wirkung), so werden die Renders später nahtlos.
9. **Lesereihenfolge = Zeitreihenfolge:** zeilenweise, links vor rechts, damit das Videomodell die Abfolge richtig animiert.
10. **Rechte und linke Hand festgelegt** (Schild und Druck mit der RECHTEN Handfläche, Schlag mit der RECHTEN Faust).
11. **Anatomie und Physik geprüft:** fünf Finger, Gischt weg vom Aufprall, Knie trocken auf der Wasseroberfläche.
12. **Kein Text im Bild:** Er würde in der Animation flackern und muss deshalb raus.

## 10. Fehleranalyse der Prompts (vor dem Generieren, erledigt)
| Risiko | Behebung |
| --- | --- |
| Held sinkt ins Wasser ein (wie auf der alten Seite 6) | In jedem Prompt steht: „boot soles or knee rest on the surface, never sinking in“. Auf Seite 8, Panel 3 zusätzlich: „knee rests dry“. |
| Seedrache wird aufrecht oder mit Beinen gezeichnet (wie das alte Sheet) | Sheet-Prompt: „NOT standing upright, NO legs, S-curve swimming pose“ |
| Himmelsdrache steht aufrecht wie ein Werwolf | Seite 8, Panel 5: „four-legged, body horizontal as if flying“. Er wird direkt im Panel gezeichnet, ohne eigenes Sheet. |
| Zwei Panels sehen fast gleich aus (wie die alte Seite 2) | Jedes Panel hat eine andere Kameraart; gleiche Einstellungen folgen nie direkt aufeinander. |
| Text oder Zahlen im Bild | „NO text, NO letters, NO numbers“ |
| Blickrichtung erzwingt falsche Posen | Die Regel gilt nur für seitliche Panels mit beiden Figuren. |
| Kopf ohne Körper beim Drachen | „head and whole body always connected“ |
| Meister: falsches Auge blind, oder er schaut frontal statt von hinten | „three-quarter rear view“, „blind milky-white LEFT eye“; die Kamera steht links hinter ihm, sodass genau die linke Gesichtshälfte zu sehen ist |
| Impact-Panels sehen alle gleich aus | drei feste Typen mit eigener Beschreibung (Negativ, Blitz, Linie) |

Fertige Prompts: `entwuerfe/manga/name_f1/prompts_v2.json`, erzeugt mit `python3 docs/manga_prompts_f1.py <datei>`.

## 11. Entscheidungen (vom Nutzer an mich übergeben, 19.12.2026)
1. **Der Meister erscheint in Clip 1** (Nutzerentscheidung 19.12.2026): auf Seite 8, Panel 2, über die Schulter, vorn auf einer Felsinsel in 3/4-Rückenansicht. Die linke Gesichtshälfte zeigt das milchig-weiße blinde linke Auge, die Narbe über der Nase und den Ziegenbart. Hinten steht die Wassersäule, der Held ist winzig. Das ist sein **einziger** Auftritt in der Saga, in Folge 2 kommt er nicht mehr vor. Er braucht kein eigenes Sheet, weil er nur in einem Panel vorkommt (spart Credits).
2. **Testseite ist Seite 5 statt Seite 1.** Seite 1 hat der Test schon bewiesen. Seite 5 ist die schwerste (Held, ganzer Drache, Kuppel, Impact, Blickrichtung). Klappt sie, klappen auch die anderen.
3. **Stil-Referenz:** Die GPT-Testseite 1 (Job 96229980) wird bei jeder Seite als Bild 3 mitgegeben, damit Linien und Raster auf allen 8 Seiten gleich aussehen. Bild 1 ist das Held-Sheet, Bild 2 das Seedrachen-Sheet.
4. **Keine lokalen Probeseiten aus alten Keyframes:** Für 18 der 28 Panels gibt es keine passenden alten Bilder (Meeresgrund, Vogelperspektive, Faust-Verkürzung …). Die Vorschau würde täuschen. Der Rohentwurf ist die bessere Vorschau.
5. **Die alten 6 Seiten (lokal V2)** bleiben ein Archiv. Ihre 3 Fehler werden nicht mehr behoben, weil der neue 8-Seiten-Plan sie ersetzt.

## 12. Schon jetzt für die Animation mitgeplant
- **Farbplan:** Der Manga ist schwarz-weiß, der Anime wird farbig. Palette „storm“ in der Abenddämmerung: kühles Türkis für Meer und Schatten, warmes Orange und Gold nur aus Wolkenspalt, Kuppel und Himmelsriss (Komplementärkontrast aus der Referenzanalyse). Etwa 55 % des Bildes sind dunkel.
- **Takt:** Die Treffer liegen bei 18,5 s, 23,5 s, 34,5 s und 38,5 s. Bei der Musikwahl werden diese Treffer auf Beats gelegt (Schnitt auf den Takt, Punkt 8 der Referenzanalyse).
- **Panel = Einstellung:** Jedes Panel wird in der Animation zu einer bildfüllenden Einstellung. Die Hauptaktion liegt deshalb in der Panelmitte (sichere Zone für 9:16).
- **Übergang Seite zu Seite:** Das letzte Panel einer Seite ist das erste Bild des nächsten Renders, so entstehen keine Brüche.

## 13. Szenen auf Referenz-Niveau – und darüber (für Manga und Animation)
Die TikTok-Referenzen sind das Ziel; diese Punkte sollen sie übertreffen:
1. **Halten, dann explodieren:** Vor jedem Treffer gibt es einen kurzen Stillstand von 2 bis 4 Bildern (Hit-Stop). Dann folgt die Explosion in 2 bis 3 Bildern. Im Manga ist das jeweils das ruhige Panel vor dem Impact.
2. **Drei Arten von Treffer-Bildern**, jede mit festem Platz:
   - Treffer 1 (Zähne auf Kuppel, 18,5 s): **Tusche-Negativ**
   - Treffer 2 (Kuppel platzt, 23,5 s): **weißer Blitz auf Schwarz**
   - Treffer 3 (Druckkegel, 34,5 s): **reine Linienzeichnung**
   - Höhepunkt (Fersentritt, 38,5 s): alle drei nacheinander in der Animation
3. **Effekt-Katalog mit festem Design** (steht in jedem Prompt):
   - Kuppel aus Sechsecken, Risse starten am Kontaktpunkt
   - Schockwelle als ein weißer Ring mit Splittern
   - Himmelsriss als gerade Diagonale, die sichtbar bleibt
   - Wassersäule mit Nebelkrone und Ringwelle
4. **Riesige Effekte**, die das halbe Bild füllen, statt kleiner Funken.
5. **Bewegungsbögen und Wischlinien im Manga** zeigen die Richtung jeder schnellen Bewegung. Die Animation folgt diesen Linien, statt zu raten.
6. **Kamera folgt der Bewegung** (Körperkamera, Mitschwenk), mit Bewegung über den Schnitt: Der Schlag beginnt in Einstellung A und trifft in Einstellung B.
7. **Ständige Steigerung:** Jeder Treffer ist größer als der vorige: Kuppel-Treffer → Kuppel-Explosion → Himmelsriss → Wassersäule → Himmelsdrache.
8. **Lange Takes statt Schnipsel:** ein Render pro Seite von etwa 5,5 s mit mehreren Einstellungen, statt 13 kurzer Clips wie in V4. Keine sichtbaren „Standbild erwacht“-Starts mehr.
9. **Wo wir die Referenzen schlagen:**
   - natives 9:16 in 1080p statt 16:9 in 1024×576
   - Figuren bleiben dank Sheets gleich, statt sich zu verwandeln
   - logische Geschichte statt zufälliger Treffer
   - jedes Bild vorher als Manga-Panel geplant
   - eine durchgehende Linienqualität

## 14. Startfreigabe
Die Vorbereitung ist abgeschlossen. Der Start geschieht nur mit einem klaren Ja und Betrag, zuerst **Schritt A: 2 Sheets für 4 Credits**.
