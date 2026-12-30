# 🎬 Video-Playbook: animierte Erzählvideos und Werbeclips, lokal und kostenlos

*Stand: 30.12.2026. Gedacht zum Weitergeben an eine andere Sitzung.*

**Belegstufen:** 🧪 = hier selbst gemessen · 🔗 = Quelle am Ende · ✋ = Handwerksregel aus Erfahrung, kein Messwert

---

## 0. Auftrag an die nächste Sitzung (kopierbar)

> Lies `docs/VIDEO_PLAYBOOK.md` und sieh dir `local/motion/` an (fertiger, getesteter Beispielfilm).
> 1. Vergleiche das Playbook mit unserem System (`local/generate_local.py`, `storyboard.json`, `src/clips.ts`, `src/platform/media/`, `web/studio.html`). Was passt, was fehlt, was widerspricht sich?
> 2. Prüfe die vier Befunde in Abschnitt 14 am Code und behebe sie, wenn sie stimmen.
> 3. Beantworte: Gibt es einen besseren Weg als „Code-Animation + lokale Stimme, KI-Clips nur als Zutat"? Vergleiche besonders **HyperFrames** (Apache-2.0) mit unserem kleinen Renderer in `local/motion/`.
> 4. Teste auf meinem Rechner und miss Zeit und Qualität. Alles kostenlos und lokal. **Higgsfield nur, wenn ich es ausdrücklich freigebe.**
> 5. Nimm jeden Film nach der Checkliste in Abschnitt 13 ab.

---

## 1. Was geprüft wurde und was nicht

- ❌ **Das Instagram-Reel (`DhfDuueNo8U`) konnte nicht angesehen werden.** Instagram verlangt eine Anmeldung und antwortet mit HTTP 429. Dieses Playbook beschreibt daher die *Gattung* „flüssig animierter, erzählter Werbeclip", nicht dieses eine Video. Sobald die Videodatei vorliegt, gehört ein Abschnitt „Analyse des Vorbilds" dazu (Vorlage: Abschnitt 15).
- ✅ **Lokal machbar? Ja, für animierte Erzählvideos.** Ein kompletter Clip (17,3 s, 1080×1920, deutsche Stimme, Musik, Geräusche) wurde nur auf der CPU gebaut: 0 €, keine GPU, keine Cloud-KI. 🧪
- ⚠️ **Fotorealistische oder 3D-Film-Optik per KI** braucht lokal eine NVIDIA-Grafikkarte. Das wurde hier **nicht** getestet, weil diese Umgebung keine GPU hat.
- ⚠️ Die Stimme wurde technisch gemessen (Pegel, Abstand zur Musik), aber **nicht angehört**. Klang und Betonung muss ein Mensch beurteilen.

---

## 2. Der Sinn: warum solche Videos funktionieren

1. **Eine Idee pro Video.** Ein Problem, eine Wendung, ein Versprechen. Wer zwei Dinge sagt, sagt nichts.
2. **Die Stimme führt, das Bild beweist.** Jeder Halbsatz bekommt genau eine sichtbare Handlung. Erst wird die Stimme aufgenommen, dann wird animiert, nie andersherum.
3. **Bewegung lenkt den Blick.** Es bewegt sich immer nur *eine* Hauptsache. Alles andere steht oder atmet leise.
4. **Nichts wird geschnitten, alles verwandelt sich.** Das Auge verliert nie den Faden. Das wirkt „teuer".
5. **Ton macht die Hälfte der Qualität.** Jeder Aufprall hat ein Geräusch, exakt auf dem Bild.
6. **Offene Frage am Anfang, Auflösung am Ende.** Das hält die Leute bis zum Logo.

„Perfekt flüssig" ist also kein Knopf und kein Modell. Es ist die Summe aus **Timing, Beschleunigungskurven, Bewegungsunschärfe, durchgehenden Übergängen und Ton auf dem Punkt**.

---

## 3. Vier Bauarten: welche wofür?

| Bauart | Ergebnis | Lokal ohne GPU | Stärke | Schwäche |
| --- | --- | --- | --- | --- |
| **A. Code-Animation** (HTML/SVG + GSAP → Video) | Motion Design, Erklärfilm, Logo, Text, Oberflächen | ✅ 🧪 | Pixelgenau, Text immer richtig, beliebig oft änderbar, serientauglich | Figuren muss man zeichnen |
| **B. 2D/3D in Blender** | Figuren, Produkte, echte 3D-Kamera | ✅ langsam, mit GPU gut | Höchste Kontrolle, Studio-Niveau möglich | Lernaufwand |
| **C. KI-Clips** (Wan, LTX) | Film-Look, Natur, Menschen, Stimmungsbilder | ❌ GPU nötig | Schnell beeindruckend | Kurze Clips, Text und Logos kaputt, Figuren wandern |
| **D. Hybrid** | KI- oder Blender-Bilder als Zutat, Text/Übergänge/Marke aus A | teils | **Beste Qualität pro Stunde** | Braucht einen klaren Ablauf |

**Empfehlung:** Mit **A** anfangen (läuft sofort überall), **D** als Ziel. C nie allein für Werbung nutzen, weil Preise, Namen und Logos im KI-Bild unzuverlässig sind. ✋

---

## 4. Der Ablauf, Schritt für Schritt

Kein Schritt beginnt, bevor der vorige abgenommen ist. Änderungen kosten am Anfang Minuten, am Ende Tage.

1. **Auftrag in einem Satz:** „Nach dem Video soll *[wer]* *[was]* tun, weil *[Grund]*."
2. **Kernbild finden:** Welches eine Bild erklärt alles ohne Ton? Bei uns: Laden zu, Chat antwortet trotzdem.
3. **Skript schreiben.** Laut vorlesen, dann 20 % kürzen. Etwa 130–150 Wörter pro Minute 🔗. Unser Test: 41 Wörter in 17,3 s 🧪.
4. **Zwei Spalten:** links jeder Halbsatz, rechts genau eine sichtbare Handlung.
5. **Storyboard:** 1 Skizze pro Handlung, dazu der **Übergang** zur nächsten.
6. **Stil-Bilder (Styleframes):** 2–3 Bilder in Endqualität. Farben, Schrift, Licht und Formen festlegen. Danach wird der Stil nicht mehr geändert.
7. **Stimme aufnehmen oder erzeugen** und die Zeiten je Satz und Wort festhalten.
8. **Animatic:** Standbilder auf die echte Stimme legen. Langweilt es hier, rettet es keine Animation. **Wichtigste Abnahme.**
9. **Grobe Bewegung (Blocking):** nur Start- und Endposen, richtige Zeitpunkte.
10. **Kurven (Spline):** Beschleunigung, Ausholen, Überschwingen, Nachlauf.
11. **Feinschliff (Polish):** Unschärfe, Schatten, Partikel, Blinzeln, leises Atmen.
12. **Tondesign:** Geräusche auf den Aufprall, Musik auf die Wendepunkte, Stille vor dem wichtigsten Satz.
13. **Mischen und Mastern:** Sprache vorn, Musik weicht aus, Lautheit normen.
14. **Abnahme** nach Checkliste (Abschnitt 13): ohne Ton, nur Ton, auf dem Handy, Bild für Bild.
15. **Varianten:** gleicher Film mit 3 verschiedenen ersten 2 Sekunden. Der Einstieg entscheidet am meisten.

---

## 5. Regeln nach Können

### Stufe 1: Amateur (die Fehler, die jeder sieht)
- Lineare Bewegung ohne Beschleunigung · alles bewegt sich gleichzeitig · harte Schnitte überall
- Mehr als 2 Schriften, mehr als 4 Farben · Text zu klein oder zu kurz sichtbar
- Musik übertönt die Stimme · keine Geräusche · Effekte ohne Grund

### Stufe 2: Solide
- Nichts startet oder stoppt abrupt. **Hereinkommen = schnell starten, weich landen** (`ease-out`). **Hinausgehen = weich starten, schnell weg** (`ease-in`).
- 1 Schriftfamilie, 1 Hauptfarbe, 1 Akzentfarbe, 1 Neutralton
- Text steht mindestens so lange, wie man ihn zweimal lesen kann
- Raster und gleiche Abstände, ein klarer Mittelpunkt pro Bild

### Stufe 3: Profi
- **Versatz (Stagger):** Elemente kommen 2–4 Bilder nacheinander, nicht zusammen
- **Ausholen → Aktion → Überschwingen → Ruhe** bei jeder wichtigen Bewegung
- **Bögen statt Geraden:** Lebendiges fliegt nie geradeaus
- **Gewicht:** Schweres bewegt sich träge und schwingt kaum nach, Leichtes schnappt 🔗
- **Gleiche Dinge, gleiche Kurve:** sonst wirkt es wie verschiedene Physik 🔗
- **Echte Bewegungsunschärfe** (180°) bei schnellen Bewegungen
- Untertitel wortgenau, Musikschnitte auf dem Takt

### Stufe 4: Meister
- **Leitobjekt:** Ein Ding führt durch den ganzen Film und wird am Ende zum Logo. (Im Test: die leuchtende Kugel wird zum i-Punkt von „K&I".)
- **Eine durchgehende Kamera** über mehrere Ebenen (Parallaxe) statt Szenenwechsel
- **Kontrast im Tempo:** schnell, schnell, *Pause*, groß. Ohne Ruhe wirkt nichts schnell.
- **Squash & Stretch mit gleichem Volumen:** wird es breiter, muss es flacher werden
- **Leben im Stillstand:** 2–8 Pixel Eigenbewegung, Blinzeln, nie ganz eingefroren
- **Rückbezug:** Das Anfangsbild kehrt verändert zurück (Rollladen zu → Rollladen auf)
- Licht und Farbe erzählen mit (Nacht → Morgen = Problem → Lösung)

### Stufe 5: die besten 0,00001 %
- **Man könnte jedes beliebige Bild anhalten und als Plakat drucken.**
- **Jede Bewegung hat ein Motiv.** Auf die Frage „Warum bewegt sich das?" gibt es immer eine Antwort aus der Geschichte.
- **Form folgt Aussage:** Der Übergang *ist* der Gedanke (Chatblase wird Auftragszettel = „aus Frage wird Auftrag").
- **Drei Lesarten:** ohne Ton verständlich, nur mit Ton verständlich, zusammen mehr als beides.
- **Unterlassen:** Die Hälfte der Effekte wird am Schluss wieder entfernt.
- Eigene Bildsprache statt Trend: Man erkennt die Marke ohne Logo.
- Bild-für-Bild-Korrektur der 10 wichtigsten Momente von Hand.
- Ein Gefühl, das am nächsten Tag noch da ist. Technik ist dafür nur die Eintrittskarte.

### Stufe 6: das „unbezahlbare" Projekt
Geld ersetzt hier nichts, diese fünf Dinge schon:
1. **Eine wahre Beobachtung** über den Kunden („22 Uhr, Laden zu, Handy vibriert").
2. **Eine Figur mit Wunsch**, nicht ein Produkt mit Funktionen.
3. **Ein Regelwerk für die Welt:** Formen, Licht, Tempo, Klang schriftlich festgelegt und nie gebrochen.
4. **Zeit für 5–10 Durchgänge** mit ehrlicher Kritik von Leuten, die das Produkt nicht kennen.
5. **Konsequenz über Serien:** gleiche Figur, gleicher Klang, gleiche Farben über 20 Clips.

---

## 6. Flüssigkeit in Zahlen

### Dauer bei 30 Bildern pro Sekunde ✋
| Bewegung | Bilder | Sekunden |
| --- | --- | --- |
| Blinzeln, Klick | 3–5 | 0,10–0,17 |
| Kleines Element erscheint | 8–12 | 0,27–0,40 |
| Wort im Untertitel | 9–13 | 0,30–0,43 |
| Großes Element (Telefon, Karte) | 15–28 | 0,50–0,95 |
| Kamerafahrt | 30–90 | 1,0–3,0 |
| Versatz zwischen Elementen | 2–4 | 0,07–0,13 |
| Nachschwingen bis zur Ruhe | 20–40 | 0,7–1,4 |

Hinausgehen dauert etwa 60–70 % der Zeit vom Hereinkommen.

### Kurven (GSAP-Namen, so im Test verwendet)
| Zweck | Kurve |
| --- | --- |
| Text herein | `expo.out` |
| Element springt herein | `back.out(1.3–2.0)`, je leichter desto höher |
| Fallen | `power2.in`, danach Aufprall |
| Nachfedern nach Aufprall | `elastic.out(1.1, 0.35)` |
| Kamera | `power3.inOut` |
| Hinaus | `power3.in` |
| Ganz langsame Dauerbewegung | `none` (einziger erlaubter linearer Fall) |

### Bewegungsunschärfe
- **180°-Verschluss** = das Bild ist die halbe Bildzeit belichtet (bei 30 fps also 1/60 s). Üblicher Ausgangspunkt in After Effects: Winkel 180°, Phase −90° 🔗. Kein Naturgesetz, aber der bewährte Startwert.
- 🧪 **Wichtigster Befund aus dem Test:** Zu wenige Zwischenbilder sehen *schlechter* aus als keine. Mit festen 4 Zwischenbildern war der Text auf der fallenden Karte vierfach zu sehen. **Lösung:** Anzahl nach Tempo wählen, alle ~6 Pixel Weg ein Zwischenbild, höchstens 24. Damit entsteht echte, weiche Unschärfe.
- Vibrieren bei 30 fps: mindestens 2 Bilder je Schwung, sonst flimmert es. 🧪

### Bildrate
- 24 = Kino-Gefühl · **30 = Standard für Reels** · 60 = Oberflächen, Sport, sehr schnelle Grafik
- **Nie mischen.** Einen Wert am Anfang festlegen und alles darin rendern.
- KI-Clips auf 60 fps hochrechnen (RIFE) nur bei echter Kamerabewegung. Handgezeichneter Stil mit gehaltenen Bildern wird dadurch matschig. ✋

### Übergänge, nach Wirkung sortiert
1. **Verwandlung** (Blase → Karte) 2. **Leitobjekt fliegt mit** 3. **Kamera fährt hinein/hinaus** 4. **Formgleicher Schnitt** (Mond → Kugel) 5. **Blende aus dem Bild heraus** (Kugel wächst zur Fläche) 6. **Schnitt in der Bewegung** 7. harter Schnitt auf dem Takt 8. Überblendung (nur für „Zeit vergeht")

**Bewegungsrichtung bleibt über den Schnitt gleich.** Geht es rechts hinaus, kommt das Nächste von links.

---

## 7. Gestaltung

- **Schrift:** Reels mindestens ~60 px für Untertitel (bei 1080 Breite), höchstens 2–3 Zeilen, 1 Wort farbig betont ✋
- **Kontrast:** Text gegen Hintergrund mindestens 4,5:1
- **Tiefe:** Hintergrund heller/blasser, Vordergrund satter. 3–5 Ebenen reichen.
- **Licht:** eine Hauptrichtung für den ganzen Film, Schatten wandern beim Fallen mit (klein → groß)
- **Farbe:** 60 % Grundton, 30 % Zweitton, 10 % Akzent. Der Akzent gehört nur dem Wichtigsten.
- **Verläufe** bekommen feines Korn, sonst entstehen nach der Kompression Streifen
- **Text und Logo nie von Video-KI erzeugen lassen**, immer als echte Schrift darüberlegen

---

## 8. Klare Stimme

**Skript fürs Ohr:** kurze Hauptsätze, ein Gedanke pro Satz, keine Klammern. Zahlen ausschreiben („Zweiundzwanzig Uhr"). Punkte sind Regieanweisungen.

**Bearbeitung in dieser Reihenfolge** (fertig in `local/motion/mix.sh`):
Tiefen unter 75 Hz weg → bei 280 Hz −2,5 dB (Mulm) → bei 3,2 kHz +2,5 dB (Klarheit) → Höhen +2 dB → Zischlaute dämpfen → Kompressor 3:1 → Lautheit normen.

**Abstand Stimme zu Musik:** mindestens 12 dB während gesprochen wird. Im Test 12–15 dB 🧪, erreicht durch automatisches Absenken der Musik (Sidechain).

### Lokale deutsche Stimmen
| Modell | Lizenz | Hardware | Einschätzung |
| --- | --- | --- | --- |
| **Piper „Thorsten"** | Stimme: CC0-Datensatz, Programm: GPL-3.0 | CPU, 3–12× schneller als Echtzeit 🧪 | Läuft überall, sehr verständlich, aber hörbar synthetisch |
| **Qwen3-TTS** (0,6B/1,7B) | Apache-2.0 🔗 | GPU empfohlen | **Erste Wahl zum Testen.** Deutsch offiziell dabei, Stimme per Beschreibung entwerfen oder klonen |
| **Chatterbox Multilingual** | MIT 🔗 | GPU empfohlen | Ausdrucksstark. Eine Quelle meldet Version 3 als eingestellt, vorher prüfen |
| **VoxCPM** | Apache-2.0 (Paket) 🔗 | GPU | Prüfkandidat, Deutsch vorher testen |
| **Eigene Stimme + Mikrofon** | gehört dir | ab ~50 € | **Für Ortsgeschäfte oft am überzeugendsten** |

❌ Nicht für Werbung ohne genaue Lizenzprüfung: XTTS-v2 und F5-TTS. Der *Programmcode* ist frei, die *Stimmmodelle* sind meist nur nicht-kommerziell lizenziert. ❌ Kokoro führt Deutsch offiziell nicht auf 🔗.

**Stimmen klonen nur mit schriftlicher Erlaubnis der Person.**

---

## 9. Musik, Geräusche, Mischung

- **Aufbau:** Problem = dünn und dunkel · Wendung = Rhythmus setzt ein · Lösung = Dur, voller · Logo = Schlussakkord. Genau so ist es im Test gebaut.
- **Geräusch auf das Aufprall-Bild**, Luftzug beginnt 2–3 Bilder *vor* der Bewegung
- Drei Schichten für teuren Klang: Körper (tief), Anschlag (mittig), Glanz (hoch)
- Kurzer gemeinsamer Hall verbindet alle Geräusche zu einem Raum
- **0,3–0,6 s Stille** vor dem wichtigsten Satz wirkt stärker als jeder Effekt
- **Ziel:** −14 LUFS, Spitze höchstens −1,5 dB. Ergebnis im Test: −14,1 LUFS / −1,4 dB 🧪. Der LUFS-Wert ist gängige Praxis aus Zweitquellen, keine Vorgabe von Meta 🔗.

**Kostenlose Quellen:** selbst erzeugt (`sound.py`, keine Rechte Dritter) · **ACE-Step 1.5** für Musik (MIT, laut Modellkarte kommerziell nutzbar 🔗, GPU) · Freesound (**nur CC0 filtern**) · Pixabay (Lizenz lesen). Trend-Musik aus der Instagram-App ist für Firmenkonten oft nicht freigegeben.

---

## 10. Werbung für kleine Firmen

### Bauplan für 15–20 Sekunden
| Zeit | Inhalt |
| --- | --- |
| 0–2 s | **Haken:** konkrete Alltagsszene, Bewegung ab dem ersten Bild |
| 2–5 s | **Problem:** Was geht gerade verloren? |
| 5–9 s | **Wendung:** die Lösung *in Aktion*, nicht erklärt |
| 9–13 s | **Gewinn:** wie der nächste Morgen aussieht |
| 13–17 s | **Marke + ein Satz**, dann eine Handlung („Schreib uns") |

- Marke oder Kernbotschaft in den ersten 5 Sekunden zeigen: laut Meta-Angaben, über Social Media Today berichtet, deutlich bessere Chancen auf hohe Kaufabsicht 🔗
- 15–30 Sekunden gelten als guter Bereich 🔗
- **Muss ohne Ton funktionieren** und mit Ton besser sein
- Nur zeigen, was es wirklich gibt. Im Test antwortet deshalb der *Chat*: Laut `docs/STATUS.md` ist die Telefon-KI bisher nur ein Gerüst.

### Fünf Einstiege, die für fast jede Branche passen
1. **Uhrzeit:** „22 Uhr. Dein Laden ist zu." 2. **Verlust:** „Dieser Anruf war 800 Euro wert." *(nur mit belegbarer Zahl)* 3. **Rolle:** „Du bist Friseurin. Kein Callcenter." 4. **Frage:** „Wer antwortet, wenn du schläfst?" 5. **Umkehr:** „Mach mal nichts. Wir machen das."

### Serien statt Einzelstücke
Nur `script.json`, Farben, Ladenname und Schild austauschen: Aus einem Film werden Varianten für Friseur, Handwerk, Restaurant, Ferienwohnung. **Das ist der größte Vorteil gegenüber reiner Video-KI.**

---

## 11. Werkzeuge: kostenlos und lokal

| Aufgabe | Werkzeug | Lizenz (geprüft am 30.12.2026) |
| --- | --- | --- |
| Code-Animation | **HyperFrames** | Apache-2.0, mit Claude-Code-Befehlen, Node 22 + FFmpeg 🔗 |
| | Motion Canvas / Revideo | MIT. Motion Canvas: letzte npm-Version Dez. 2024 |
| | Remotion | Frei für Einzelpersonen und Firmen **bis 3 Beschäftigte**, darüber kostenpflichtig |
| | GSAP | „No Charge", kommerziell frei. Achtung: nicht in einen visuellen Animations-Baukasten einbauen, der Webflow Konkurrenz macht 🔗 |
| | Lottie-web, Rive-Runtime | MIT |
| Erklär-/Mathe-Animation | Manim | MIT |
| 2D-/3D-Animation | **Blender** (inkl. Grease Pencil) | GPL. Eure Filme gehören euch |
| Schnitt, Farbe, Ton | DaVinci Resolve (gratis) | Bis UHD/60 fps, ohne Wasserzeichen, teils nur 8 Bit 🔗 |
| | Kdenlive, Shotcut, Audacity | Open Source |
| KI-Oberfläche | **ComfyUI** | Open Source, lokal |
| Rendern, Mischen | FFmpeg | Open Source |
| Untertitel aus Sprache | faster-whisper / WhisperX | MIT / BSD |
| Freistellen | rembg | MIT (Modelle einzeln prüfen) |
| Hochskalieren | SeedVR2 | Apache-2.0 🔗 |
| Zwischenbilder | RIFE (Practical-RIFE) | MIT 🔗 |
| Lippenbewegung | MuseTalk | MIT laut Quellen 🔗. Wav2Lip: keine Lizenzdatei, meiden 🔗 |

---

## 12. KI-Videomodelle lokal (nur mit NVIDIA-GPU)

| Modell | Lizenz | Grafikspeicher | Urteil |
| --- | --- | --- | --- |
| **Wan 2.2** (5B und 14B) | Apache-2.0 | 5B: ab 8 GB laut ComfyUI, besser 12–16 | **Erste Wahl.** Wan 2.5, 2.6, 2.7 und 3.0 gibt es nach den meisten Quellen nur als Cloud-Dienst 🔗 |
| Wan2.2-Animate-2 | Apache-2.0 | groß | Figuren nach Vorlage bewegen (seit Aug. 2026) 🔗 |
| **LTX-2.x** | Gemeinschaftslizenz, kostenlos unter 10 Mio. $ Umsatz | 16–32 GB, Quellen widersprechen sich | Einzige mit Ton in einem Durchgang 🔗 |
| ❌ **HunyuanVideo 1.5** | **EU, UK und Südkorea laut mehreren Quellen ausgeschlossen** | ~14 GB | **In Deutschland nicht verwenden** 🔗 |

**Tempo-Anhaltspunkt:** RTX 3060 12 GB, Wan 5B, 5 Sekunden in 1280×704, 20 Schritte: rund 16 Minuten 🔗. Mit 4-Schritt-Beschleuniger werden etwa 2,5–3 Minuten genannt, aber ohne Angabe der Auflösung 🔗.

**Figuren und Startbilder:** Qwen-Image-Edit-2511 (Apache-2.0, stark bei gleicher Figur), FLUX.2 klein **4B** (Apache-2.0), Z-Image (Apache-2.0) 🔗. FLUX.2 klein *9B* und *dev* haben andere Lizenzen.

### Regeln für gute KI-Clips
1. **Nie Text → Video, immer Bild → Video.** Erst das perfekte Startbild, dann bewegen.
2. **Start- und Endbild vorgeben** (First-Last-Frame) für nahtlose Übergänge 🔗
3. **Eine Bewegung und eine Kamerabewegung pro Clip**, 3–5 Sekunden
4. Prompt-Aufbau: Motiv → Handlung → Kamera → Licht → Stil → Tempo
5. **Clips nicht endlos aus dem letzten Bild verlängern.** Ein Praxisbericht zeigt, dass das Bild dabei abdriftet. Besser immer dasselbe Startbild und 10 Bilder Überlappung 🔗
6. 5–10 Versuche pro Einstellung, nur den besten nehmen
7. Danach: beste 2–3 Sekunden schneiden → SeedVR2 → einheitliche Farbkorrektur → Korn über alles
8. Klein testen (480p, wenige Schritte), erst den Sieger groß rendern

---

## 13. Abnahme-Checkliste

**Geschichte** ☐ In 2 Sekunden klar, worum es geht ☐ Eine Botschaft ☐ Ohne Ton verständlich ☐ Nur mit Ton verständlich ☐ Alles Gezeigte stimmt wirklich

**Bewegung** ☐ Bewegung ab Bild 1 ☐ Keine linearen Stopps ☐ Keine doppelten Konturen in schnellen Bildern ☐ Keine ungewollten Sprünge oder doppelten Bilder ☐ Nichts ganz eingefroren ☐ Übergänge haben ein Motiv

**Bild** ☐ 10 zufällige Standbilder sehen einzeln gut aus ☐ Text im sicheren Bereich ☐ Logo eindeutig lesbar ☐ Keine Streifen in Verläufen

**Ton** ☐ −14 LUFS ±1, Spitze ≤ −1 dB ☐ Stimme ≥ 12 dB über Musik ☐ Jeder Aufprall hat ein Geräusch ☐ Auf Handylautsprecher verständlich ☐ **Von einem Menschen angehört**

**Datei (Reels)** ☐ 1080×1920 ☐ 30 fps konstant ☐ H.264, yuv420p, BT.709 ☐ AAC 48 kHz ☐ 8–15 Mbit/s 🔗 ☐ oben ~250 px und unten ~340 px frei von Wichtigem 🔗

**Recht** ☐ Alle Lizenzen notiert ☐ KI-Kennzeichnung geprüft ☐ Einwilligung bei Gesichtern und Stimmen

### KI-Kennzeichnung (EU AI Act, Art. 50)
Gilt seit 2. August 2026 🔗. Realistisch wirkende KI-Bilder, -Videos oder -Stimmen, die echt erscheinen könnten, müssen sichtbar gekennzeichnet werden, laut Quellen **auch erfundene, realistisch wirkende Personen** 🔗. Klar erkennbare Zeichentrick-Grafik ist deutlich unkritischer. Ob eine synthetische Sprecherstimme ohne reales Vorbild darunterfällt, war nicht eindeutig zu klären. **Praktischer Rat:** kurzer Hinweis „Stimme: KI-generiert" in der Beschreibung. Das ist keine Rechtsberatung.

---

## 14. Abgleich mit unserem System

### Test in `local/motion/` 🧪
| Messwert | Ergebnis |
| --- | --- |
| Film | 17,3 s, 1080×1920, 30 fps, H.264 + AAC |
| Rechner | 4 CPU-Kerne, 16 GB RAM, **keine GPU** |
| Bild rendern | ~90 s (518 Bilder aus 2.308 Aufnahmen) |
| Stimme / Musik + Geräusche / Mischung | wenige s / ~2 s / ~35 s |
| Lautheit | −14,1 LUFS, Spitze −1,4 dB |
| Kosten | 0 € |

**Fehler, die erst die Bildprüfung gezeigt hat:** Die Figur zwischen K und I las sich als „KOI" · Untertitel ragte ins Telefon · Chatblasen saßen falsch · Mehrfachkonturen bei schneller Bewegung. *Lehre: Immer Standbilder ansehen, nie nur dem Code vertrauen.*

### Passt schon
GSAP liegt bereits in `web/vendor/`. `storyboard.json` als einzige Quelle ist genau die richtige Idee. Die Galerie (`web/studio.html`) kann fertige MP4s direkt zeigen.

### Vier Befunde im bestehenden Code
1. **`local/generate_local.py` rendert mit 16 fps und 81 Bildern.** Wan2.2-TI2V-5B ist laut Modellkarte für **24 fps** ausgelegt 🔗. Das Ergebnis wirkt dadurch zu langsam und ruckelig. → `--fps 24 --frames 121`
2. **`--image-to-video` erzeugt kein Bild-zu-Video.** Der Schalter kürzt nur den Prompt und nutzt weiter die Text-Pipeline ohne Startbild. → `WanImageToVideoPipeline` mit echtem Startbild einbauen. Das ist der größte Qualitätshebel für KI-Clips.
3. **`RESEARCH_OPEN_SOURCE_VIDEO.md`** empfiehlt HunyuanVideo mit „Review nötig". Die Lizenz schließt laut Quellen die EU aus → als „nicht verwenden" markieren. LTX-Eintrag ebenfalls veraltet.
4. **`storyboard.json`** nennt „Pixar/DreamWorks style" und „Studio-Ghibli-inspired". Für Werbung besser eigene Stilbeschreibungen („weiche 3D-Formen, warmes Gegenlicht"). Clips haben außerdem weder Sprechertext noch Übergänge.

### Vorschlag für die Zielarchitektur
```
script.json (Text, Stimme, Untertitel)
   ├─ Stimme: Piper (CPU)  → später Qwen3-TTS (GPU)
   ├─ Szene:  HTML/SVG + GSAP, optional KI-/Blender-Clips als Ebene
   ├─ Ton:    eigene Klänge, optional ACE-Step
   └─ Render: Chromium + FFmpeg → Prüfung → web/clips/ → Galerie
```
**Nächste Ausbaustufe:** Vorlagen je Branche · Qwen3-TTS gegen Piper im Blindvergleich · HyperFrames gegen eigenen Renderer · ein Hybrid-Clip mit Wan 2.2, falls eine GPU da ist.

---

## 15. Vorlage: Analyse eines Vorbild-Videos

Sobald die Datei vorliegt, Bild für Bild notieren:
1. Länge, Bildrate, Format, Zahl der Schnitte, mittlere Länge pro Einstellung
2. Skript wörtlich mit Zeiten, Wörter pro Minute, Art des Einstiegs
3. Bauart (A–D), Stil, Farben, Schriften, Figuren
4. Tabelle: Zeit | Bild | Bewegung + Kurve | Übergang | Geräusch
5. Leitobjekt, Rückbezug, Wendepunkt
6. Was davon geht lokal, was braucht GPU, was braucht Handarbeit

---

## 16. Offene Punkte
- [ ] Reel als Videodatei nachreichen und nach Abschnitt 15 auswerten
- [ ] Welche Grafikkarte und wie viel Arbeitsspeicher hat der lokale Rechner?
- [ ] Stimme von einem Menschen beurteilen lassen
- [ ] Qwen3-TTS und Wan 2.2 auf echter GPU testen
- [ ] Lizenzdateien der Modelle direkt beim Anbieter lesen, bevor etwas verkauft wird

---

## 17. Quellen

Lizenzen der Programme stammen direkt aus npm- und PyPI-Paketen (30.12.2026). Angaben zu Grafikspeicher und Tempo kommen überwiegend aus Blogs und sind Richtwerte.

**Video-Modelle:** [Wan2.2-TI2V-5B (Modellkarte)](https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B) · [ComfyUI: Wan 2.2](https://docs.comfy.org/tutorials/video/wan/wan2_2) · [Letztes offenes Wan](https://dev.to/kama0630cmyk/wan-22-is-still-the-last-open-weight-wan-you-can-run-locally-in-comfyui-3meg) · [Aktuelle Wan-Versionen](https://wan27.org/blog/latest-wan-model) · [RTX 3060 gegen 3090, gemessen](https://insiderllm.com/guides/local-ai-video-rtx-3060-vs-3090/) · [Workflow mit 4 Schritten](https://github.com/Cordux/ComfyUI-Wan2.2-workflow) · [LTX-2.3 (Hersteller)](https://ltx.io/model/ltx-2-3) · [LTX-2 Lizenz und Hardware](https://magichour.ai/blog/ltx-2-3-vs-wan-2-2) · [Hunyuan-Lizenz](https://deepwiki.com/Tencent/HunyuanVideo/5-license-and-legal) · [HunyuanVideo-1.5 README](https://huggingface.co/tencent/HunyuanVideo-1.5/blob/refs%2Fpr%2F6/README.md) · [First-Last-Frame-Workflow](https://comfy.org/workflows/video_wan2_2_14B_flf2v/)
**Bild-Modelle:** [Lizenz-Übersicht](https://invideo.io/blog/open-source-image-models-licenses/) · [Qwen-Image-Edit-2511](https://aiindigo.com/tool/qwen-image-edit-2511)
**Stimme:** [Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS) · [Modellkarte 1.7B](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base) · [TTS-Vergleich](https://www.kugelaudio.com/en/articles/open-source-self-hosted-tts-models-2026)
**Animation:** [HyperFrames](https://github.com/heygen-com/hyperframes) · [Schnellstart](https://hyperframes.heygen.com/quickstart) · [GSAP-Lizenz](https://gsap.com/community/standard-license/) · [Easing und Konsistenz](https://cursa.app/en/page/easing-and-motion-curves-smooth-starts-smooth-stops-and-natural-feel) · [Figma: Kurven](https://help.figma.com/hc/en-us/articles/41414048690839) · [Unschärfe in After Effects](https://www.provideocoalition.com/tip_create_cinematic_motion_blur_in_after_effects_and_in_life/) · [Kritik an der 180°-Regel](https://wipster.io/blog/debunking-the-180-degree-shutter-rule)
**Nachbearbeitung und Musik:** [SeedVR2 in ComfyUI](https://docs.comfy.org/tutorials/utility/seedvr2) · [RIFE](https://huggingface.co/daydreamlive/RIFE/blob/main/README.md) · [ACE-Step 1.5](https://huggingface.co/ACE-Step/acestep-v15-base/blob/main/README.md) · [Lippensynchronisation: Lizenzen](https://www.creativeainews.com/articles/open-source-lip-sync-licenses-commercial-use-2026/) · [Resolve: gratis gegen Studio](https://www.adorama.com/alc/davinci-resolve-free-studio)
**Ablauf und Werbung:** [Erklärvideo in 8 Schritten](https://www.yumyumvideos.com/blog/explainer-video-production-process/) · [StudioBinder](https://www.studiobinder.com/blog/product-explainer-video/) · [Meta-Tipps zu Reels](https://socialmediatoday.com/news/meta-shares-tips-on-reels-hooks-creative-diversification-in-ads-and-threa/808182) · [Reels-Maße](https://argil.ai/blog/instagram-reel-size-e350f) · [Sichere Bereiche](https://postsyncer.com/tips/instagram-reels-size-and-safe-areas)
**Recht:** [EU-Kommission: Leitlinien](https://digital-strategy.ec.europa.eu/en/policies/guidelines-ai-transparency-obligations) · [EU-Kommission: FAQ](https://digital-strategy.ec.europa.eu/en/faqs/transparency-obligations-under-article-50-ai-act) · [Inkrafttreten](https://www.goodwinlaw.com/en/insights/publications/2026/08/alerts-technology-dpc-eu-ai-act-transparency-obligations-now-in-force) · [Deepfake-Kennzeichnung](https://www.wbs.legal/allgemein/eu-vorgaben-verschaerft-warum-bald-fast-jedes-ki-bild-als-deepfake-gekennzeichnet-werden-muss-87088/)
