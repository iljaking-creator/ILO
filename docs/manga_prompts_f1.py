"""Baut die fertigen Generier-Prompts (EN) für Manga Folge 1 V2 – nur Text, keine Credits.
Layout (Panelpositionen, Zeiten) kommt aus manga_name_f1.py, damit Name und Prompt nie auseinanderlaufen.
Aufruf: python3 manga_prompts_f1.py <ausgabe.json>
"""
import json, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from manga_name_f1 import SEITEN

STYLE = (
    "Premium Japanese shounen manga page, vertical 9:16, black and white ink only, final published quality. "
    "Line art: very thin, precise technical-pen lines for all details - individual hair strands, every scale edge, "
    "fabric folds, water ripples - and only the outer silhouettes in a slightly thicker G-pen line; clear line-weight "
    "hierarchy. Clean and sharp, no sketch lines, no smudges, no blur, no grey airbrush. Tones: fine gradient screentone, "
    "delicate parallel hatching and cross-hatching, large solid spot blacks for depth, crisp white highlights. "
    "Effects drawn by hand: hairline speed lines, focus lines, splash droplets with inked outlines. "
    "Every fast movement shows its direction with hand-drawn motion arcs and smear lines. "
    "Match the ink line quality and screentone technique of image 3 exactly (style reference only - do not copy its layout or content). "
    "Every wide panel has three depth layers: foreground element, the action in the midground, background. "
    "Clean white gutters, thin black panel borders. NO speech bubbles, NO text, NO letters, NO numbers, "
    "NO sound-effect lettering, NO watermark, NO colour."
)
EFFECTS = (
    "Fixed effect designs (identical whenever they appear): SHIELD = a translucent dome of clean hexagon cells, cracks always start at the contact point; "
    "SHOCKWAVE = one thin white ring plus flying hexagon shards; SKY TEAR = one perfectly straight diagonal cut through the whole cloud deck with jagged glowing edges, "
    "it stays visible afterward; WATER COLUMN = a towering cylinder of water with a mist crown and a ring wave at its base. Effects are huge and fill large parts of the panel."
)
CAST = (
    "The young fighter from image 1: pure white spiky hair, small scar on the right cheek, black sleeveless high-collar "
    "top, thin choker, NO scarf, NO tattoo, white sash only at the waist, baggy dark trousers, bandaged forearms, "
    "split-toe boots. Whenever he is on the sea he stands ON TOP of the water surface like on glass - boot soles or knee "
    "rest on the surface, never sinking in. The sea dragon from image 2: very long serpentine body, armoured scales, two "
    "swept-back horns, fin crest along the back, long whiskers, slit-pupil eyes; its head and its whole body are always "
    "connected. Continuity: whenever fighter and dragon share a side-on panel, the fighter is on the left and the dragon on the right (keep screen "
    "direction); the only light comes from the gap in the storm clouds and from his energy. Same sea, same dark rock "
    "islands, same storm sky in every panel. Correct anatomy: five fingers, no extra limbs."
)

EN = [
    [  # Seite 1 – Ruhe
        "Extreme low camera exactly at water level, borderless panel. The fighter walks toward the reader on a mirror-calm sea, a perfect upside-down mirror reflection below the waterline, a narrow bright gap in the heavy storm clouds right behind his head, dark rock islands left and right. Calm confident face.",
        "Detail shot of one split-toe boot sole touching the glassy surface, a single thin ripple ring spreading out; the water stays perfectly smooth.",
        "Insert close-up of his calm eyes, strands of white hair moving in the wind. No smile.",
        "Extreme bird's-eye view from very high above: a tiny figure standing on an endless flat sea, the ripple ring expanding around him, rock islands, dark cloud shadows sweeping over the water.",
    ],
    [  # Seite 2 – Tiefe
        "View from deep underwater looking straight up: the bright water surface like a ceiling of light, his small dark silhouette standing on it, the ripple ring sending a trembling wave down the shafts of light.",
        "Extreme wide shot of the pitch-black sea floor: the gigantic coiled body of the sea dragon, only its outline and a few lit scale edges visible, showing its enormous size.",
        "Extreme close-up: the giant dragon eye SNAPS open, vertical slit pupil contracting, armoured scales around it, sand grains jumping up, dense focus lines bursting from the eye, solid blacks.",
    ],
    [  # Seite 3 – Ausbruch
        "Low frontal camera: behind him the sea bulges up into a gigantic dome of water, he keeps walking calmly toward the reader.",
        "Close-up of half his face, his eye sliding to the side, a small smirk at the corner of his mouth.",
        "Borderless splash panel, wide shot: the WHOLE sea dragon - head, neck and the entire long body to the tail - bursts out of the sea in a colossal water explosion that fills the panel; the fighter tiny in the foreground, standing ON TOP of the water.",
    ],
    [  # Seite 4 – Angriff
        "High angle from above and behind the dragon's head: its open jaws plunge down toward the tiny fighter, who raises his RIGHT palm.",
        "IMPACT TYPE 1 - ink negative: the whole panel tonally inverted like a photo negative (black sky, white ink lines): the teeth strike the hexagon dome at one contact point, shatter lines radiating from it.",
        "Worm's-eye view at water level: his boots slide backward ON TOP of the water, leaving two bright furrows of spray.",
        "Close-up: clenched teeth, a drop of sweat, the glow of the dome lighting his face.",
    ],
    [  # Seite 5 – Bruch
        "Wide side view: cracks race across the hexagon dome, the fighter on the left drives his RIGHT palm forward with a fierce shout face, the dragon presses its jaws against the dome from the right.",
        "IMPACT TYPE 2 - white flash on black: the panel almost completely solid black, only a blinding white ring shockwave and white hexagon shards bursting outward, radial white focus lines.",
        "Large wide panel: the WHOLE dragon, head to tail tip, is hurled back to the upper right through the air like a thrown rope, eyes wide in shock, about to crash into the sea with a gigantic splash; the fighter small on the lower left, standing ON TOP of the water, palm still forward, hexagon shards falling.",
    ],
    [  # Seite 6 – Lauf
        "Body camera right behind his shoulder: he sprints across the water, every step leaving a ring, speed lines, he leaps onto the first coil of the dragon's body.",
        "Tall diagonal panel: he runs up the curved neck of the dragon, scales splintering under his boots, the dragon's head turning toward him.",
        "Worm's-eye view: he jumps high above the dragon's head, right fist pulled back, a solid black silhouette against the bright storm sky.",
    ],
    [  # Seite 7 – Himmelsriss
        "Extreme foreshortening: his right fist rushes toward the camera and fills half the panel, the dragon dodges its head aside, a clearly visible gap of air between fist and head.",
        "IMPACT TYPE 3 - pure line art: white paper, no tones at all, only bold black contour lines: the fist at the tip of a cone of pressure blasting diagonally to the upper right, dense straight speed lines.",
        "Borderless panel, low camera from the sea, full width: one straight diagonal tear cuts through the ENTIRE cloud deck from lower left to upper right, light pouring out of it, the dragon staring up in shock.",
    ],
    [  # Seite 8 – Ankunft
        "Side view: a spinning heel kick slams down onto the dragon's head, impact stars, the head driven downward.",
        "Over-the-shoulder shot: in the left foreground, standing on a dark rock island, THE MASTER seen in three-quarter rear view - an old martial-arts master in an open dark jacket over a robe, hands clasped behind his back, long white hair tied in a braid; the left side of his face visible: a blind milky-white LEFT eye, a scar running across the bridge of his nose, a short goatee; calm, watching. Far behind him: a colossal water column rising up to the clouds, a ring wave racing past the rock islands, the fighter tiny on the sea.",
        "Close shot: he lands on one knee ON TOP of the water surface - the knee rests dry on the surface, not sunk in - spray raining down around him.",
        "From behind: he lifts his head toward the sky.",
        "Borderless panel, low camera up at the sky: inside the tear appears the colossal white winged sky dragon - a four-legged beast with a wolf-like head, body horizontal as if flying, wings spread - its eyes glowing.",
    ],
]


def pos(r):
    v = "top" if r[1] < 0.05 else ("bottom" if r[3] > 0.95 else "middle")
    h = "full width" if r[2] - r[0] > 0.95 else ("left" if r[0] < 0.05 else "right")
    return f"{v}, {h}, {round((r[2]-r[0])*100)}% wide x {round((r[3]-r[1])*100)}% tall"


def build():
    out = {}
    for n, ((titel, zeit, panels), en) in enumerate(zip(SEITEN, EN), 1):
        assert len(panels) == len(en), f"Seite {n}: {len(panels)} Panels, {len(en)} Texte"
        parts = [STYLE, EFFECTS, CAST, f"PAGE LAYOUT: exactly {len(panels)} panels, read row by row from top to bottom, left before right."]
        for i, (p, txt) in enumerate(zip(panels, en), 1):
            parts.append(f"PANEL {i} ({pos(p[0])}): {txt}")
        out[f"seite{n}"] = {"titel": titel, "zeit": zeit, "prompt": " ".join(parts)}
    out["sheet_held"] = {"prompt": STYLE.split(' Every wide')[0] + " Character model sheet on one vertical page: the young fighter from image 1 in front view, side view, back view and three-quarter view, full body, standing on a flat line, plus four head close-ups: calm, smirk, fierce shout, clenched teeth. " + CAST.split(' The sea dragon')[0]}
    out["sheet_seedrache"] = {"prompt": STYLE.split(' Every wide')[0] + " Creature model sheet on one vertical page: the sea dragon from image 2, NOT standing upright, NO legs: the whole serpentine body in one big S-curve swimming pose from head to tail tip, plus a detail of the head in profile and a close-up of one slit-pupil eye. Long serpentine body, armoured scales, two swept-back horns, fin crest along the back, long whiskers."}
    return out


if __name__ == "__main__":
    d = build()
    json.dump(d, open(sys.argv[1], "w"), ensure_ascii=False, indent=1)
    for k, v in d.items():
        print(k, len(v["prompt"]), "Zeichen")
