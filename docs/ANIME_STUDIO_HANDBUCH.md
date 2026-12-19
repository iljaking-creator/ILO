# Anime-Studio-Handbuch – wie große Studios arbeiten und wie wir es nachbauen

Stand 19.12.2026 · gilt für alle Folgen der Drachen-Saga · Pflichtlektüre vor jeder Generierung.

---

## Teil A – Die Produktionskette eines großen Studios (Schritt für Schritt)

| # | Schritt (japanisch) | Wer | Was genau passiert | Wirkung auf das Bild |
| --- | --- | --- | --- | --- |
| 1 | **Vorlage: Manga** | Mangaka | Geschichte, Panels, Posen, Figurendesign existieren schon als Zeichnung | Jede Pose ist durchdacht und „ikonisch“ |
| 2 | **Serienkomposition / Drehbuch** | Autor | Welche Panels in welcher Folge, Spannungsbogen, Cliffhanger | Klare Story-Logik |
| 3 | **Storyboard (e-konte)** | Regisseur | Jeder Schnitt gezeichnet: Kamera, Bildausschnitt, Bewegung, Dialog, **Länge in Frames** | Rhythmus und Logik stehen fest, bevor gezeichnet wird |
| 4 | **Figuren-/Effekt-Designs (settei)** | Charakterdesigner | Model-Sheets von allen Seiten, Farbmodelle, Effekt-Designs (Feuer/Wasser-Stil) | Figuren sehen in jedem Bild gleich aus |
| 5 | **Layout (LO)** | Key-Animator | Pro Schnitt: Kameraeinstellung, Perspektive, Hintergrund-Skizze, Figurenposition. Vom Regisseur geprüft. | **Kamera und Hintergrund bleiben im Schnitt fest**, nur Figuren bewegen sich |
| 6 | **Key-Animation (genga)** | Key-Animator | Alle **Extremposen**: Ausholen, Kontakt, Nachschwingen. Dazu das **Timing-Sheet** (welches Bild wie viele Frames). | Bestimmt Wucht, Gewicht, Persönlichkeit |
| 7 | **Animations-Regie (sakkan)** | Animation Director | Korrigiert jede Key-Zeichnung auf Model-Treue, Anatomie, Gesicht | Keine „Ausrutscher“ |
| 8 | **Zwischenbilder (douga)** | In-Betweener | Zeichnet die Bilder zwischen den Keys sauber nach Timing-Sheet | Flüssige, kontrollierte Bewegung |
| 9 | **Kolorierung (shiage)** | Painter | Flache Cel-Farben, 1–2 Schattentöne, Glanzlichter nach Farbmodell | Klarer, „gezeichneter“ Look |
| 10 | **Hintergrund (bijutsu)** | Background Artist | Handgemalte Hintergründe, getrennt von den Figuren | Detail und Atmosphäre ohne Wackeln |
| 11 | **3DCG** | CG-Team | Kamerafahrten, komplexe Objekte, Effekt-Unterstützung | Kamera, die sich frei durch den Raum bewegt |
| 12 | **Effekt-Animation** | Effekt-Animator | Feuer, Wasser, Blitz, Druckwellen gezeichnet (bei Demon Slayer: Zeichnung + Fotografie + 3DCG kombiniert) | Signatur-Look der Angriffe |
| 13 | **Fotografie / Compositing (satsuei)** | Compositing-Team | Alles zusammensetzen; dann **Licht, Leuchten, Partikel, Tiefenunschärfe, Farbstimmung, Kamerawackeln, Blitze** | **Hier entsteht der „Premium-Look“** von ufotable (Demon Slayer). Der Compositing-Chef hat dort das letzte Wort über Licht. |
| 14 | **Schnitt** | Editor | Schneiden auf Bewegung, Pausen, Rhythmus | Spannung |
| 15 | **Ton** | Sound-Team | Geräusche pro Aktion, Musik auf Schnitte gelegt, Stille als Effekt | Die Hälfte der Wucht |

### Timing – das Geheimnis der Bewegung

- **Auf Einsen (24 Zeichnungen/s):** sehr schnelle Aktion, Sakuga-Momente.
- **Auf Zweien (12/s):** normale Bewegung, Standard bei TV-Anime.
- **Auf Dreien (8/s):** ruhige Momente.
- **Faustregel:** Zweien für normale Aktion, Einsen für sehr schnelle Aktion.
- **Halten:** Eine Pose steht kurz still (Spannung), dann explodiert die Bewegung. Kontrast langsam ↔ schnell statt gleichmäßig.
- **Smear-Frame:** ein verwischtes Einzelbild zeigt die Bahn einer schnellen Bewegung.
- **Impact-Frame:** ein kontrastreiches (oft schwarz-weißes) Bild genau beim Treffer, ganz kurz gehalten.

## Teil B – Warum unser Ergebnis noch nicht so aussieht (ehrlich)

| Studio-Schritt | Bei uns bisher | Folge |
| --- | --- | --- |
| Storyboard mit Frame-Längen | Textbeschreibung, das Modell improvisiert | unlogische Abläufe, Lücken |
| Layout (Kamera fest) | Start- und Endbild mit verschiedener Kamera | Bild „springt“ (Stiltest V1/V3) |
| Key-Animation (alle Extremposen) | nur 1–2 Bilder pro 10-s-Clip | KI erfindet die Posen → weich, „KI-Look“ |
| Sakkan (Korrektur) | Fehler erst nach dem Video entdeckt | Schal, Hautton, falscher Arm, Kopf ohne Körper |
| Getrennter Hintergrund | jedes Bild komplett neu generiert | Hintergründe wackeln/ändern sich |
| Effekt-Design | Effekte nur beschrieben | generische Lichtstrahlen statt Signatur-Effekt |
| Compositing | einfacher Farbfilter | flach, ohne Lichtzauber |
| Ton | generischer Clip-Ton + Platzhalter-Musik | wenig Wucht |

## Teil C – So bauen wir jeden Schritt nach

| Studio-Schritt | Unser Werkzeug | Regel |
| --- | --- | --- |
| 1 Manga-Vorlage | Seedream-Schlüsselbilder im **Manga-Look** | Look-Block (Teil D) in jedem Bild |
| 3 Storyboard | Schnittliste im Masterplan mit Sekunden pro Schnitt | jede Ursache vor der Wirkung; Seiten fest (Held links, Drache rechts) |
| 4 Model-Sheets | Blätter: Schüler, Seedrache, Ozean, Himmelsdrache | immer als Referenz mitgeben, Figurentext wörtlich gleich |
| 5 Layout | **Endbild wird aus dem Startbild erzeugt** (Startbild als Referenz: „gleiche Kamera, gleicher Hintergrund, nur Pose ändern“) | Kamera innerhalb eines Clips nie ändern |
| 6 Key-Animation | Start- + Endbild = zwei Extremposen; ein Clip = eine Bewegung (3–4 s) | Endbild = stärkster Moment (Kontakt / Treffer) |
| 6 Timing-Sheet | Prompt mit Zeitangaben: Halten → Explosion → Treffer-Stopp → Nachwirkung | kein gleichmäßiges Tempo |
| 7 Sakkan | **Checkliste (Teil E)** für jedes Schlüsselbild **vor** dem Video | fehlerhaftes Bild wird neu gezeichnet, nicht animiert |
| 8 Douga | Anime Studio, Stil „Schraffierte Posen-Oper“, **24 Zeichnungen/s** | – |
| 9 Kolorierung | flache Cel-Farben im Look-Block | keine Verläufe auf Figuren |
| 10 Hintergrund | Ozean-Blatt als Referenz, gleiche Wolkendecke | – |
| 12 Effekte | Effekt-Designs fest definieren: **Schild** = türkises Sechseck-Gitter, weißer Kern, dunkle Außenlinie · **Druckwelle** = weißer Luftkegel mit schwarzen Tusche-Linien · **Wasser** = getuschte Pinselwellen · **Himmelsriss** = gerade Diagonale unten links → oben rechts mit goldenem Licht | in jedem Bild identisch beschreiben |
| 13 Compositing | ffmpeg | Leuchten nur auf hellsten Stellen, Weißblitz + Tusche-Impact-Frame beim Treffer, Kamerawackeln, Farbstimmung pro Szene, Schärfe |
| 14 Schnitt | ffmpeg | Haltephasen kürzen, auf Bewegung schneiden, Einstieg mit stärkstem Bild |
| 15 Ton | Musik + Epidemic-Effekte | Einschlag genau auf dem Treffer-Frame |

## Teil D – Look-Block (wörtlich in jedes Schlüsselbild)

```text
Hand-inked Japanese manga artwork turned into high-end TV anime key animation: G-pen and brush ink lines with strong line-weight variation, thick outer contours, fine inner lines, solid spot blacks, screentone dot shading and cross-hatching in the shadows, flat cel colors with one or two hard-edged shadow tones, no gradients on characters, no airbrush, no glossy 3D shading, hand-drawn background with clear graphic shapes, water drawn as inked brush waves. Golden hour: low sun on the far LEFT behind dark rock islands, warm orange rim light, cool teal sea, the same drawn cloud deck.
```

## Teil E – Sakkan-Checkliste (jedes Schlüsselbild, vor dem Video)

1. Gesicht, weiße Haare, Narbe rechte Wange, heller warmer Hautton, **kein Schal**, Schärpe nur an der Taille, Bandagen
2. Drache: Hörner, violette Flossenränder, Barthaare, blaue Augen, **Körper sichtbar**
3. Seiten: Held links, Drache rechts (außer bewusst gezeigter Seitenwechsel)
4. Licht: Sonne links tief, goldene Stunde; Himmel gleich
5. Physik: steht/landet **auf** dem Wasser, nie darin
6. Hand: Der Arm, der ausholt, ist derselbe, der schlägt; Effekt kommt aus **dieser** Faust
7. Start- und Endbild: **gleiche Kamera** und gleicher Hintergrund
8. Figur in Aktionsszenen groß genug (halbnah oder näher)
9. Endbild Clip N passt logisch zu Startbild Clip N+1

Quellen:
- [Toei Animation – Produktion](https://corp.toei-anim.co.jp/en/company/animation_production/animation_production-2.html)
- [Toei Animation – Produktion Teil 3](https://corp.toei-anim.co.jp/en/company/animation_production/animation_production-3.html)
- [General production process](https://somon.neocities.org/anime_guide/general_process)
- [Kanzenshuu – Animation production process](https://kanzenshuu.com/animation-production/process)
- [ANN – Interview Yuichi Terao (ufotable Digital Team)](https://www.animenewsnetwork.com/feature/2018-01-10/interview-yuichi-terao-chief-of-ufotable-digital-team/.125658)
- [Sportskeeda – Demon Slayer animation secrets](https://sportskeeda.com/anime/demon-slayer-director-reveals-secrets-behind-show-s-jaw-dropping-animation)
- [Color Culture – Demon Slayer](https://colorculture.org/demon-slayer/)
- [Prolific Studio – Smear frames](https://prolificstudio.co/blog/smear-frames/)
- [Sakuga Glossary](https://skool.com/sakuga-design-club-8919/sakuga-glossary)
