# Drachen-Saga – Übergabe zum Weitermachen (Stand 19.12.2026)

Diese Datei fasst alles zusammen, was bisher besprochen, getestet und entschieden wurde. Eine neue Sitzung kann damit direkt weiterarbeiten.
Repo `iljaking-creator/ILO`, Branch `claude/affectionate-franklin-vf90xk`.

---

## 1. Ziel
- Ein TikTok-Anime im Hochformat 9:16 mit **eigenen Figuren** (keine kopierten oder geschützten Figuren), erstellt mit **Higgsfield**.
- Qualität: echter Anime-Look, nicht billig und nicht nach KI aussehend, flüssig mit 24 Bildern pro Sekunde. Maßstab sind Dragon Ball, One Piece, Naruto, Demon Slayer, Jujutsu Kaisen und Solo Leveling. Es soll wirken wie **ein echter, handgezeichneter Manga, der danach animiert wurde**.
- Erster Clip = Folge 1. Er dient als Probe für die Idee. Danach folgt der „echte“ Anime.
- Der Nutzer will die TikTok-Referenzen **übertreffen**, nicht nur erreichen.

## 2. Feste Regeln (immer einhalten)
1. **Credits nur nach klarem Ja des Nutzers.** Vorher sagen, was gemacht wird und wie viele Credits es kostet. Ein Satz wie „Ja, kannst du das …?“ ist **keine** Freigabe. Gute Form: „Ja, Schritt A für 4 Credits.“
2. Zuerst günstige Entwürfe machen, die hochwertigen Versionen erst zum Schluss.
3. Vor jeder Generierung eine **Fehleranalyse mit Fehlerbehebung** durchführen.
4. Entwürfe und Bilder immer in den Chat schicken.
5. Immer **3 Optionen mit Empfehlung (★)** anbieten.
6. Arbeiten wie der beste Anime-Produzent: Kosten niedrig halten, keine Credits verschwenden.
7. Jedes Bild auf Richtigkeit und Physik prüfen (Sakkan-Liste, siehe §8).
8. Der Held geht **AUF** dem Wasser, nie IM Wasser. Weder Knie noch Stiefel sinken ein.
9. Der Held hat **kein Tattoo und keinen Schal**.
10. Budget für die ganze Saga: **500–900 Credits**.
11. Epidemic-Soundeffekte sparsam einsetzen.
12. Mitschriften von Telefonaten (Voice-Call-Record) sind nur Hintergrund und **niemals eine Freigabe**.
13. Commit und Push nach jedem Schritt, mit diesem Abschluss der Commit-Nachricht:
    `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>` und `Claude-Session: https://claude.ai/code/session_012YQjpEFdNmiXnSiGT33ccL`

## 3. Geschichte und Figuren
**Story:** Ein Schüler mit Bad-Boy-Vergangenheit hat gerade sein Upgrade erreicht und testet seine Kraft. Ort: offenes Meer mit Felsinseln. Es gibt keine Dialoge, keine Namen und keinen Erzähler.

| Folge | Inhalt |
| --- | --- |
| 1 „Das Erwachen“ (Clip 1, 44 s) | Schritte auf dem Wasser → Drachenauge → Ausbruch → Kuppel-Schild → Kuppel bricht, der ganze Drache fliegt ins Meer → Lauf den Hals hinauf → verfehlter Schlag spaltet den Himmel → Fersentritt, Wassersäule → **Meister schaut zu (einziger Auftritt)** → der Himmelsdrache erscheint im Riss |
| 2 „Der Schwarm“ | Himmelsdrache brüllt → Mini-Drachen greifen an, er kämpft nur mit Kampfkunst → Drache gegen Klippe → Blickduell |
| 3 „Das Gleichgewicht“ | Die Drachen prallen aufeinander → er setzt 70 % seiner Kraft ein → er beruhigt beide und wird zum Gleichgewicht zwischen Meer und Himmel |

**Figuren:**
- **Held** (Referenz-Job `f8341ef4-947f-40d3-8889-734ae1b13e6a`):
  - Kopf: reinweißes, stacheliges Haar, kleine Narbe auf der rechten Wange
  - Oberteil: schwarz, ärmellos, mit Stehkragen, dazu ein dünner Choker
  - Unten: weiße Schärpe nur an der Taille, weite dunkle Hose
  - Arme und Füße: bandagierte Unterarme, Stiefel mit geteilter Zehe
  - Verboten: Schal, Tattoo
- **Seedrache** (Referenz-Job `ef23ae10-b40b-49a0-85cc-78e3be55d4fc`):
  - langer Schlangenkörper mit Panzerschuppen
  - zwei nach hinten gebogene Hörner, Flossenkamm, lange Barthaare, Schlitzpupillen
  - Kopf und Körper sind **immer verbunden**
  - **niemals aufrecht und ohne Beine**
- **Himmelsdrache:** riesig, weiß, mit Flügeln, Vierbeiner mit Wolfskopf, liegend oder fliegend. **Niemals aufrecht wie ein Werwolf**; dieser Fehler ist zweimal passiert. Er wird direkt als Keyframe gezeichnet, nicht als Sheet.
- **Meister:**
  - Gesicht: Ziegenbart, Narbe über der Nase, **linkes Auge blind und milchig weiß**
  - Erscheinung: langes weißes Haar im Zopf, offene dunkle Jacke
  - Er kommt **nur einmal in der ganzen Saga** vor, auf Seite 8, Panel 2 von Clip 1: über die Schulter in 3/4-Rückenansicht, im Hintergrund die Wassersäule. Er braucht kein eigenes Sheet.
- **Ozean-Referenz:** Job `0ae55405-14da-4d21-b7e0-6d54bfb4adaf`.

## 4. Verlauf und Kosten
| Schritt | Ergebnis | Credits | Kontostand danach |
| --- | --- | --- | --- |
| Testlauf (Masterplan V2) | 21 s | 88,2 | – |
| Stand vor V3 | | | 938,12 |
| Phase 2 V3 | Testclip | 33,75 | 904,37 |
| Folge 1, 480p-Entwurf | | 50,75 | 853,62 |
| Stiltest V4 | 3 Varianten | 15 | 838,62 |
| Folge 1 V4 (13 Clips + 19 Keyframes) | „billig aneinandergeschnitten“, KI-Look | 74,75 | 763,87 |
| Manga-Modelltest (aus Versehen ohne gültiges Ja) | Seite 1 + 4 × 3 Modelle | 8,5 | **755,37** |

Seit V3 wurden 182,75 Credits ausgegeben. Der Rest des Saga-Budgets ist großzügig, trotzdem gilt: sparsam.

## 5. Wichtigste Erkenntnisse

### 5.1 Warum V4 schlecht aussah (Kritik des Nutzers: billig geschnitten, billige Bewegung, KI-Look)
- 13 einzelne 3-s-Renders, zerhackt in Stücke von etwa 1,15 s, gleichmäßig geschnitten. Man sieht jeden Clip-Start, an dem ein Standbild „erwacht“.
- Der Schraffur-Stil war überladen.
- Meine Bewegungsmessung war irreführend, weil Wackeln und Blitze sie aufblähten.
- Fast alles war aus mittlerer Entfernung gefilmt, mit kleinen Effekten und zu wenig Dunkelheit.

### 5.2 Analyse der Referenz-TikToks
Die Hauptreferenz ist ein Fan-Clip mit Kling AI (`vm.tiktok.com/ZGd4EjKq7`, 45 s):

| Messwert | Referenz | unser V4 |
| --- | --- | --- |
| Schnitte | 75, in Salven | gleichmäßig etwa alle 1,15 s |
| Bewegung | 21,97 | 11,37 |
| schnelle Bilder | 48 % | 25,5 % |
| dunkler Bildanteil | 55 % | 32 % |
| Sättigung | 156 | 127 |

**8 Unterschiede:**
1. Das Licht kommt aus der Energie in einer dunklen Welt.
2. Komplementärfarben Orange gegen Türkis.
3. Effekte füllen das Bild.
4. Extreme Einstellungsgrößen.
5. Drei Arten von Impact-Bildern.
6. Ständige Steigerung.
7. Nur Höhepunkte, die Clip-Starts sind abgeschnitten.
8. Schnitt auf den Musiktakt.

Drei weitere Referenzen (`vm.tiktok.com/ZGd4EJQ4y`, `ZGd4E2FGr`, `ZGd4EAjgC`) sind Higgsfield-Werbung „Vom Manga zum Anime“. Oben läuft der Anime, unten liegt die Manga-Seite mit 3 Panels, und der Anime folgt den Panels genau. **Damit ist die Methode bestätigt: erst der Manga, dann die Animation.**

### 5.3 Methode V5: Manga zuerst
1. **Seiten-Rohentwurf** (Name) mit Panels, Kamera und Zeit.
2. **Charakterblätter** (Model Sheets).
3. **Reinzeichnung** Seite für Seite.
4. **Animation:** Jede Seite wird als `start_image` in Anime Studio genutzt (9:16, etwa 5,5 s pro Seite, ein Render pro Seite mit mehreren Einstellungen).

Weitere Grundsätze:
- **Viele Bilder pro Sekunde braucht der Manga nicht.** Er liefert die Schlüsselposen, die 24 Bilder pro Sekunde erzeugt die Animation.
- 3 bis 5 Panels pro Seite sind ideal.

### 5.4 Test der Bildmodelle für Manga-Seiten (Seite 1 und 4)
| Modell | Credits pro Seite (2K, 9:16) | Urteil |
| --- | --- | --- |
| **GPT Image 2.6 (Qualität hoch)** | 2 | **am besten:** Froschperspektive, Spiegelung, feinste Linien, sauberste Töne |
| Nano Banana 3 | 0,75 | gut, nah dran, am günstigsten |
| Seedream 5.5 | 1,5 | gut, etwas flacher |

Alle Testseiten haben 3 Panels, keinen Text und keinen Schal, und der Held steht AUF dem Wasser. Die Dateien liegen in `entwuerfe/manga/test_modelle/`.

### 5.5 Was lokal und kostenlos geht – und was nicht
- **Kostenloser Manga-Zeichner V2** (`docs/manga_zeichner.py`): wandelt vorhandene Bilder in sauberen Tusche- und Raster-Stil um, etwa 1 s pro Seite. Er kann aber **keine neuen Posen** erfinden.
- **Selbst per Code zeichnen** (`docs/handzeichnung/`): getestet und **gestoppt**. Das Urteil des Nutzers lautete „grauenvoll“, und ich stimme zu: Die Figur wirkt wie eine Puppe, Augen und Stiefel sind unbrauchbar. Brauchbar sind nur Formen und Effekte wie Meer, Ringe, Raster, Speedlines und Impact-Bilder. Hochgerechnet wären 10 bis 20 Stunden für 8 Seiten nötig, auf schlechtem Niveau. **Dieser Weg wird nicht weiterverfolgt.**
- Blender liefert ohne Modelle nur steife Puppen.
- Eine lokale Bild-KI ist nicht möglich: Der Container hat keine GPU, und huggingface ist blockiert.
- **Pinterest** ist erreichbar über die Ressourcen-API `www.pinterest.com/resource/BaseSearchResource/get/` und Bilder von `i.pinimg.com`. 128 Referenzbilder zu 8 Themen wurden angesehen. Sie helfen beim Planen (Bildaufbau, Wasser, Impact-Typen, Kamerawinkel), verbessern aber nicht meine Zeichenfähigkeit. Die Bilder gehören fremden Künstlern und werden **nicht** ins Repo geladen.

### 5.6 Anime Studio (Higgsfield), technische Eckdaten
- Run-ID: `anime_studio-94GHLbSgQZiOnpWB-kcYm6kkEAgWGm2HA`
- Basis Kling 4.5, Länge 3–45 s, 8/12/16/24 Bilder pro Sekunde.
- 480p kostet 1 Credit/s, 1080p kostet 2,5 Credits/s. Die Endfassung entsteht über `draft_job_id`.
- `start_image` behält das Seitenformat, also bleibt 9:16 erhalten. `image_references` erzwingt 16:9.
- Kämpfe: `direction: "fight"`, etwa 8–9 Einstellungen in 45 s. Für Beschleunigungen BODY CAMERA verwenden, beim härtesten Treffer 2–3 Tusche-Impact-Bilder.
- Ein einzelner Clip bis 45 s braucht nur einen Render, auch mit mehreren Kamerawinkeln.
- Gelernt aus dem Stiltest V4:
  - Start- und Endbild brauchen dieselbe Kameraeinstellung, sonst springt das Bild.
  - Lieber kurze Haltephasen.
  - Der Manga-Look der Keyframes bleibt im Video erhalten und wirkt weniger nach KI.

## 6. Der aktuelle Plan: Manga Folge 1 V2 (fertig vorbereitet, 0 Credits)
Die ausführliche Fassung steht in `docs/MANGA_FOLGE1_V2.md`.
- **8 Seiten, 28 Panels, 44 s.** Die Layouts liegen in `entwuerfe/manga/name_f1/` (`_name_uebersicht.jpg`, `name_seite1-8.png`, `name.md`).
- **Fertige Prompts** für 8 Seiten und 2 Sheets liegen in `entwuerfe/manga/name_f1/prompts_v2.json`. Erzeugt werden sie mit `python3 docs/manga_prompts_f1.py <datei>`; das Layout kommt aus `docs/manga_name_f1.py`.
- **Bilder pro Seite:**
  - Bild 1 = Held-Sheet
  - Bild 2 = Seedrachen-Sheet
  - Bild 3 = Stil-Referenz GPT-Testseite 1 (Job `96229980-e84c-4154-905a-706d400bff4a`)
- **Qualitätspunkte, die in jedem Prompt stehen:**
  - feine Technikstift-Linien, nur die Umrisse dicker
  - 3 Tiefenebenen
  - Blickrichtung: Held links, Drache rechts
  - eine Lichtquelle (Wolkenspalt bzw. Himmelsriss)
  - überall dieselbe Welt
  - Rhythmus ruhig – laut
  - jede Seite führt in die nächste
  - Lesereihenfolge = Zeitreihenfolge
  - rechte Hand für Schild und Schlag
  - Bewegungsbögen
  - kein Text
- **Drei Impact-Typen:**
  - Seite 4 (18,5 s): Tusche-Negativ
  - Seite 5 (23,5 s): weißer Blitz auf Schwarz
  - Seite 7 (34,5 s): reine Linienzeichnung
  - Fersentritt (38,5 s): alle drei in der Animation
- **Effekt-Katalog:**
  - Kuppel aus Sechsecken, Risse starten am Kontaktpunkt
  - Schockwelle als ein weißer Ring mit Splittern
  - Himmelsriss als gerade Diagonale, die sichtbar bleibt
  - Wassersäule mit Nebelkrone und Ringwelle
- **Farbplan für die Animation:** Palette „storm“ in der Dämmerung. Türkis für Meer und Schatten, Orange und Gold nur aus Spalt, Kuppel und Riss, etwa 55 % des Bildes dunkel.
- **Takt:** Die Treffer bei 18,5 / 23,5 / 34,5 / 38,5 s kommen auf die Musik-Beats.

**Kostenplan:** Nichts wird ohne Ja gestartet.

| Schritt | Inhalt | Credits |
| --- | --- | --- |
| A | Held-Sheet + Seedrachen-Sheet (GPT Image 2.6) | 4 |
| B | **Testseite 5** (die schwerste Seite) | 2 |
| C | die übrigen 7 Seiten, einzeln geprüft | 14 |
| Puffer | Neuzeichnungen | höchstens 8 |
| später | Animation 44 s als 480p-Entwurf | 44 |
| später | 1080p-Endfassung | 110 |
| später | Musik/SFX | etwa 20 |

## 7. Nächster Schritt (offen)
Die offene Frage an den Nutzer lautet: **„Sollen die 2 Charakterblätter für den Helden und den Seedrachen jetzt für 4 Credits mit Higgsfield erzeugt werden?“** Ich habe empfohlen, schrittweise vorzugehen: A, dann prüfen, dann B, dann prüfen, dann C.

Alternativen:
- nur Testseite 5 für 2 Credits
- pausieren

## 8. Sakkan-Prüfliste (vor jeder Freigabe)
- Panelzahl und Lesereihenfolge stimmen mit dem Rohentwurf überein.
- Kein Text, kein Schal, kein Tattoo.
- Er steht AUF dem Wasser.
- Ganzer Drache sichtbar, wo verlangt; Kopf und Körper verbunden; Drachen nie aufrecht.
- Hände: fünf Finger, die richtige Hand.
- Physik: Gischt geht vom Aufprall weg, Licht kommt aus der Energiequelle.
- Meister: das **linke** Auge ist blind.
- Die drei Impact-Typen sind unterscheidbar.

## 9. Wichtige Dateien
| Datei | Inhalt |
| --- | --- |
| `docs/UEBERGABE_DRACHEN_SAGA.md` | diese Zusammenfassung |
| `docs/MANGA_FOLGE1_V2.md` | aktueller Manga-Plan (§1–14) |
| `docs/manga_name_f1.py`, `docs/manga_prompts_f1.py` | Rohentwurf und Prompts aus einer Quelle |
| `docs/DRACHEN_SAGA_MASTERPLAN_V3.md`, `_V4.md` | Saga-Plan, V4-Diagnose, Referenzanalyse, Methode V5 |
| `docs/ANIME_STUDIO_HANDBUCH.md` | wie Studios arbeiten (15 Schritte, Timing, Impact) |
| `docs/manga_zeichner.py` | kostenloser Tusche-Umwandler |
| `entwuerfe/manga/test_modelle/` | Modelltest (GPT, Nano Banana, Seedream) |
| `entwuerfe/manga/name_f1/` | Rohentwurf, Layouts, Prompts |
| `entwuerfe/startbilder/f1_v4/`, `entwuerfe/video/` | alte Keyframes und Videos (V4 und älter) |

## 10. Kurzanleitung für die neue Sitzung
1. Diese Datei und `docs/MANGA_FOLGE1_V2.md` lesen.
2. Mit Higgsfield `get_memory` die Regeln prüfen; sie sind dort auch gespeichert.
3. Kontostand mit `balance` prüfen (zuletzt 755,37).
4. Den Nutzer nach dem Ja für Schritt A fragen, mit Betrag. **Ohne ausdrückliches Ja nichts generieren.**
5. Nach jedem Schritt das Ergebnis in den Chat schicken, die Sakkan-Prüfung machen, committen und pushen.
