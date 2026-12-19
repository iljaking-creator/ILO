# Drachen-Saga – Masterplan V4 („Eine Szene statt 13 Schnipsel")

Stand: 19.12.2026 · Kontostand 763,87 · Regel: Credits nur nach klarem Ja.

## 1. Ehrliche Diagnose von Folge 1 V4

| Problem (Nutzer) | Ursache bei uns | Was Studios / die Anime-Studio-Anleitung anders machen |
| --- | --- | --- |
| „billig aneinandergeschnitten" | 13 getrennte 3-s-Renders, jeder startet aus einem Standbild und endet in einer Pose; danach von mir in 1,15-s-Stücke zerhackt | **Eine Szene = ein Render** (bis 45 s) mit nummerierten Einstellungen. Das Modell zeichnet Schnitt, Blickrichtung und Bewegung über den Schnitt selbst durchgehend. Schnitt „auf der Bewegung" (Match on action). |
| „billige Bewegung" | Pro Clip nur 1 Mini-Aktion → KI bewegt Haare/Wasser, Körper bleibt in Pose. Meine Messwerte kamen großteils vom Shake/Flash im Schnitt (irreführend). | Pro Einstellung **eine Kette**: Ausholen (Gewicht, Füße, Hüfte) → Kontakt → Verdrängung → Reaktion. Kamera bleibt beim Treffer ruhig, läuft bei Beschleunigung mit (BODY CAMERA). |
| „sieht nach KI aus" | Stil „Schraffierte Posen-Oper" + überladene Keyframes: jede Schuppe, Schraffur, Glanz | Echte TV-Anime sind **einfach**: klare Linien, flache Zellfarben, 1 harter Schatten, Details nur am Blickpunkt. Leuchten nur auf Effekten (Compositing). |

## 2. Was wir aus den 6 Referenz-Animes übernehmen (Prinzipien, keine Kopie)

| Anime (Studio) | Übernommenes Prinzip |
| --- | --- |
| Demon Slayer (ufotable) | Saubere Linien + starkes Licht-Compositing: Effekte leuchten, Figuren bleiben flach gezeichnet; Kamera fährt durch einen echten Raum. |
| Jujutsu Kaisen (MAPPA) | Räumliche Klarheit und Timing; Kamera dreht/folgt dem Körper; 2–3 schwarz-weiße Tusche-Impact-Bilder beim härtesten Treffer. |
| Solo Leveling (A-1) | Hoher Kontrast: dunkle Flächen gegen leuchtende Energie; dynamisches Storyboard; Ton verstärkt jeden Treffer. |
| Dragon Ball | Lesbare Silhouetten, Druckwellen-Ringe, Trümmer/Wasser fliegen weg, gewaltige Größenunterschiede. |
| Naruto | Taijutsu-Ketten: Schlag → Ausweichen → Konter in einer Einstellung, Kamera tief am Boden. |
| One Piece | Übertriebene Perspektive: Faust/Fuß wird zur Kamera hin gestreckt, Smear-Bögen. |

## 3. Neue Methode

1. **Folge 1 = 2 Szenen à 22 s**, je **ein** Anime-Studio-Render mit nummerierten Einstellungen (Anleitung: kurze Szene bis 45 s braucht eine Quelle; mehrere Kamerawinkel brauchen keine getrennten Renders).
2. **Stil:** „Shounen-Action" (`shounen`, beim V3-Test vom Nutzer gelobt) statt „Schraffiert". `direction: fight`, 24 fps, Ton an, 9:16 über ein vertikales Startbild.
3. **Neue, schlichte Startbilder** (2 × Seedream 2K = 3 Credits) im klaren TV-Anime-Look, damit der Render nicht den überladenen Look erbt.
4. **2 Takes pro Szene** (batch_size 2) → der bessere wird genommen (Studios zeichnen auch nach).
5. **Schnitt minimal:** die Szenen bleiben am Stück (keine Zerhackung), nur der Übergang A→B, Farbangleich, Musik/SFX später.

## 4. Szenen-Drehbuch (Entwurf der Render-Texte)

LOOK (beide Szenen): Modern shounen TV anime key animation: clean confident ink lines, thicker outer contour, flat cel colors with one hard shadow tone, simple readable shapes, no hatching on skin, no glossy rendering, detail only where the eye goes. Light only on effects: dome, shockwave, sky tear glow; sharp spray and debris. On the hardest hit 2–3 stark black-and-white ink impact frames, then color returns. Fast limbs stretch toward the lens with smear arcs; hold the key pose a few frames, then explode. Golden hour, low sun on the far left, warm rim light, cool teal sea.

**Szene A – „Das Erwachen" (22 s, 6 Einstellungen)**
1 (0–3 s) LOW WIDE auf Wasserhöhe: er geht auf die Kamera zu, AUF dem Wasser, jeder Schritt ein Ring, Spiegelbild.
2 (3–6 s) Schnitt auf den Schritt: unter Wasser, der Ring zittert durch die Lichtstrahlen in die Tiefe; das geschlossene Riesenauge am Grund springt auf.
3 (6–10 s) MEDIUM frontal: hinter ihm rechts wölbt sich das Meer, der Drache bricht mit ganzem Körper heraus; er blickt nur seitlich, Grinsen.
4 (10–14 s) BODY CAMERA hinter seiner Schulter: Maul stößt herab, er dreht sich, rechte Handfläche hoch, Kontakt, Sechseck-Kuppel blitzt auf (Tusche-Impact-Bild), Stiefel rutschen über das Wasser, Zähne zusammengebissen.
5 (14–18 s) SEITE WEIT: Risse laufen, er drückt nach vorn mit Schrei-Gesicht, Kuppel platzt in Splitter und weißen Ring.
6 (18–22 s) Kamera folgt dem verdrängten Körper: der GANZE Drache (Kopf bis Schwanz) fliegt nach rechts weg, schlägt ins Meer; er steht, Handfläche noch vorn, atmet aus.

**Szene B – „Die Kombo" (22 s, 7 Einstellungen)**
1 (0–4 s) BODY CAMERA neben der Hüfte: Sprint übers Wasser, Sprung auf die Windung, Lauf den Hals hinauf.
2 (4–7 s) Oben: Sprung über den Kopf, rechte Faust holt aus, Drache dreht den Kopf.
3 (7–10 s) PROFIL: rechte Faust schießt zur Kamera (Smear), Drache weicht aus, klare Luftlücke, weißer Druckkegel nur aus dieser Faust nach oben rechts, Hit-Stop.
4 (10–13 s) LOW ANGLE vom Meer: gerader diagonaler Riss durch die ganze Wolkendecke (unten links → oben rechts), goldenes Licht, Drache starrt hoch.
5 (13–16 s) Schnitt auf die Drehung: Drehung in der Luft, Ferse kracht auf den Kopf, 2 Tusche-Impact-Bilder, Drache wird nach unten geschlagen.
6 (16–19 s) EXTREM WEIT: Aufprall, Wassersäule, Ringwelle an den Felsinseln vorbei.
7 (19–22 s) Er landet auf einem Knie AUF dem Wasser, Gischt regnet; er blickt hoch – im Riss erscheint der riesige weiße geflügelte Himmelsdrache, Augen glühen.

Übergang A→B: A endet mit Drache im Meer, B beginnt mit seinem Angriff (Ursache → Wirkung). Beide Renders unabhängig → parallel.

## 5. Kosten (480p-Entwurf, 1 Credit/s)

| Option | Inhalt | Credits |
| --- | --- | --- |
| **A ★** | 2 Startbilder + Szene A + B, je 2 Takes (88 s) | **91** |
| B | 2 Startbilder + Szene A + B, je 1 Take (44 s) | 47 |
| C | 1 Startbild + nur Szene A, 2 Takes (Test der Methode) | 45,5 |

Danach (neues Ja nötig): beste Takes auf 1080p (44 s × 2,5 = 110) + Musik/SFX (~20).

## 6. Grenzen (ehrlich)
- TikTok/YouTube-Videos kann ich in dieser Umgebung nicht abspielen; die Analyse stützt sich auf Studio-Anleitung, Fachartikel und unsere früheren Messungen der Referenz-TikToks.
- Drachen-Aussehen kommt in den Renders aus dem Text (Referenzbilder würden 16:9 erzwingen) → kleine Abweichungen möglich; deshalb 2 Takes.
- Kinofilm-Niveau ist nicht garantiert, aber die Methode behebt die drei Hauptfehler direkt.

## 7. Neue Referenz: KI-Fan-Clip „Luffy ✘ Naruto" (Kling AI, 45 s) – Analyse

Fremde Figuren → nur Machart übernehmen, nichts kopieren.

| Messwert | Referenz (Kling-Clip) | Unsere Folge 1 V4 |
| --- | --- | --- |
| Länge | 45 s, 16:9, nur 1024×576 | 37,9 s, 9:16 |
| Schnitte (inkl. Blitze) | 75 → Ø 0,6 s, aber in **Salven** (2,5–4,6 s, 7–7,6 s, 10–11 s, 33–36 s, 42–43 s) mit ruhigen 2–4-s-Einstellungen dazwischen | gleichmäßig alle ~1,15 s |
| Bewegung (Ø Bildänderung) | **21,97** | 11,37 |
| Schnelle Momente | **48 %** | 25,5 % |
| Neue Bilder | 99 % | 98 % |
| Dunkler Bildanteil | **55 %** | 32 % |
| Sättigung | 156 | 127 |

**Warum es besser wirkt (die 8 Unterschiede):**
1. **Licht kommt aus der Energie.** Die Welt ist dunkel (Nacht, Teal/Blau), hell sind nur Feuer, Blitz und Aura → Auge weiß sofort, wohin. Bei uns: alles gleich hell (Goldene Stunde überall), kein Blickpunkt.
2. **Komplementärfarben:** Orange-Gold gegen dunkles Teal, später Violett/Magenta. Bei uns: viele Mitteltöne.
3. **Effekte füllen das Bild** (50–100 % der Fläche). Bei uns sind Schild, Welle, Riss klein.
4. **Extreme Einstellungsgrößen:** Faust/Auge/Zähne/Fuß im Großformat, dann winzige Figuren von ganz oben, Krater von oben, Blick nach unten aus dem Himmel. Bei uns: fast alles Halbtotale auf gleicher Distanz.
5. **Impact-Bilder in 3 Varianten:** weißer Blitz auf Schwarz, Tusche-Negativ, reine Linienzeichnung ohne Farbe.
6. **Ständige Steigerung:** Schlagabtausch → Verwandlung → Luftkampf → Krater → Riesenkugel → kosmischer Maßstab → zurück zum Stand-off. Jede Einstellung ist eine neue Idee.
7. **Nur die Spitzen werden gezeigt:** Jede Einstellung beginnt schon in voller Bewegung. Die ruhigen Anfänge der KI-Clips sind weggeschnitten. Bei uns waren Clip-Anfänge (Standbild „erwacht") sichtbar.
8. **Schnitt auf Musik:** Salven auf den Beat, Ruhe vor dem großen Treffer.

Fazit: Der Clip ist kein durchgehender Render, sondern eine **Highlight-Montage aus vielen kurzen KI-Clips**, deren Startbilder als dunkle Kino-Standbilder gestaltet sind. Die Qualität kommt zu 70 % aus Bildgestaltung (Licht, Farbe, Einstellungsgröße, Effektgröße) und Schnitt, nicht aus der Auflösung.

## 8. Überarbeitete Methode (V4.1)

1. **Neues Farbdrehbuch:** Sturm-Dämmerung statt Goldene Stunde – dunkle Teal-See, schwere Wolken. Licht nur aus: türkisem Schild, goldenem Himmelsriss, blauen Drachenaugen und einer **Signatur-Aura des Helden (weiß-gold)**. Palette `storm`.
2. **Stil:** „Handgezeichneter Anime-Film" (`film`) oder „Leuchtende Elemente" (`glow`) statt Schraffur – im Bild-Test vergleichen.
3. **Einstellungsliste mit Extremen:** je Szene mind. 2 Großaufnahmen (Auge, Faust, Fuß auf Wasser, Zähne), 1 Vogelperspektive, 1 Froschperspektive, 1 reine Effekt-Einstellung.
4. **Effekte riesig:** Kuppel, Druckkegel und Riss füllen das halbe Bild.
5. **Highlight-Schnitt:** pro Clip nur die beste Spitze (0,5–2 s), nie den ruhigen Start; Salven + Ruhe, auf Musik geschnitten; 3 Arten Impact-Bilder.
6. **Steigerung:** Erwachen → Schild → Kuppel-Explosion → Kombo → Himmelsriss → Wassersäule → Himmelsdrache (größter Maßstab zum Schluss).

## 9. Neue Referenzen: „Vom Manga zum Anime – Claude + Kling 4.5" (3 Clips, Higgsfield-Anzeige)

- Bildschirm-Aufnahmen: oben der fertige Anime, unten **eine einzige Manga-Seite** (Schwarz-Weiß, 3 Panels, Rasterfolie, Speedlines).
- Der Anime folgt den Panels als Einstellungen: gleiche Komposition, gleiche Posen, gleiche Kamera – nur koloriert und bewegt (Kling 4.5 = Basis von Anime Studio).
- Messwerte nicht aussagekräftig (abgefilmter Bildschirm).
- Warum es sauber wirkt: Die Seite legt **Bildaufbau, Linien, Figuren und Abfolge** fest; die KI muss nichts erfinden, nur ausmalen und bewegen.
- Entspricht dem Anime-Studio-Weg „Referenz-Board als Startbild": Seite = `start_image`, Panels im Text als REFERENCE SHEET benannt, harter Schnitt in die Vollbild-Action, Seite nie wieder zeigen. Proportionen der Seite = Proportionen des Videos → **Hochformat-Seite für 9:16**.

## 10. Methode V5: Erst der Manga, dann der Anime

1. Folge 1 als **Manga mit 6 Hochformat-Seiten**, je 3 Panels (eine Szene pro Seite), mit Seedream 5.5 + Figuren-Referenzen gezeichnet. Learnings aus der Kling-Referenz eingebaut: Großaufnahmen, Vogel-/Froschperspektive, riesige Effekte.
   - S1 Erwachen: Gang auf dem Wasser · Ring zittert in die Tiefe · Auge springt auf
   - S2 Ausbruch: Meer wölbt sich · Drache bricht heraus · Seitenblick-Grinsen
   - S3 Schild: Maul stößt herab · Handfläche + Sechseck-Kuppel (Impact) · Stiefel rutschen
   - S4 Kuppel bricht: Risse + Schrei · Kuppel platzt · ganzer Drache fliegt ins Meer
   - S5 Kombo: Lauf den Hals hinauf · Schlag verfehlt + Druckkegel · Himmelsriss
   - S6 Finale: Drehtritt auf den Kopf · Wassersäule · Landung auf dem Wasser + Himmelsdrache im Riss
2. Seiten-Check (Sakkan-Liste) und Freigabe durch den Nutzer.
3. Jede Seite = 1 Anime-Studio-Render (8 s, 480p, 24 fps, Farbdrehbuch Sturm-Dämmerung im Text), Panels als nummerierte Einstellungen.
4. Schnitt: Board-Anfang wegschneiden, Seiten aneinander, Highlight-Regeln aus §8.
