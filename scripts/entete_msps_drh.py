#!/usr/bin/env python3
"""En-tête MSPS + Direction des Ressources Humaines, entièrement vectoriel.
Chaque ligne est ajustée sur la boîte d'encre mesurée dans l'original (3531×1639 px).
Polices identifiées :
  tifinagh  : style IRCAM → Noto Sans Tifinagh + ⵃ redessiné, ⵣ au dessin IRCAM (X à barre haute)
  arabe MS  : Noto Kufi Arabic (successeur de Droid Arabic Kufi)
  arabe DRH : Tajawal
  français  : Inter (Bold / Regular resserré)
Usage : entete_msps_drh.py <armoiries.svg> <sortie.svg> [--msps-maroc]
  --msps-maroc : en-tête du ministère seul (sans le bloc DRH), logo `msps-maroc` ; détails relevés sur
  l'image d'en-tête d'une liste officielle du MSPS (PDF, déc. 2026) : 1re ligne tifinagh grasse, filets
  bleu vif, encre #231f20, kashida dans « الاجتمـاعية ».
(armoiries : assets/logos/royaume/armoiries-maroc.svg ; modèle pour reconstruire d'autres en-têtes)
"""
import re, sys
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
import os
sys.path.insert(0, os.path.dirname(__file__))
from texte_vectoriel import Font, FlatPen, eroded_d

ARM, OUT = sys.argv[1:3]
MAROC = "--msps-maroc" in sys.argv[3:]
F = os.path.join(os.path.dirname(__file__), "..", "assets", "polices") + "/"
INK, RULE, SEP = ("#231f20", "#2786c5", None) if MAROC else ("#252827", "#558dae", "#7a8c94")

tif = Font(F + "NotoSansTifinagh-Regular.ttf")
kufiB = Font(F + "NotoKufiArabic-SemiBold.ttf")
kufiR = Font(F + "NotoKufiArabic-Regular.ttf")
taj = Font(F + "Tajawal-Regular.ttf")
interB = Font(F + "Inter-Bold.ttf")
interR = Font(F + "Inter-Regular.ttf")

parts, report = [], []


def fit(font, text, box, color=INK, stroke=0, track=False):
    """Ajuste le texte sur la boîte d'encre (x0, y0, x1, y1) : taille par la hauteur ; largeur par
    l'interlettrage (track=True, latin) ou par un léger étirement horizontal sx (arabe)."""
    bx0, by0, bx1, by1 = box
    x0, y0, x1, y1 = font.ink(text, 1000)
    s = (by1 - by0) / (y1 - y0)               # facteur sur la taille 1000
    size = 1000 * s
    sp = 0.0
    if track:
        n = len(font.shape(text)[0])
        sp = ((bx1 - bx0) - (x1 - x0) * s) / (n - 1)
        x0, y0, x1, y1 = font.ink(text, size, spacing=sp)
        sx = 1.0
        d = font.path(text, bx0 - x0, by0 - y0, size, spacing=sp)
        report.append(f"{text[:28]:<30} interlettrage={sp / size * 1000:+.1f}/1000 em")
    else:
        sx = ((bx1 - bx0) / (x1 - x0)) / s
        d = font.path(text, bx0 - x0 * s * sx, by0 - y0 * s, size, sx=sx)
    st = f' stroke="{color}" stroke-width="{stroke}" stroke-linejoin="round"' if stroke else ""
    parts.append(f'<path d="{d}" fill="{color}"{st}/>')
    if not track:
        report.append(f"{text[:28]:<30} sx={sx:.3f}")


# --- Tifinagh (style IRCAM), lignes justifiées comme l'original
cmap, hmtx = tif.tt.getBestCmap(), tif.tt["hmtx"]
SUB = {"ⵣ": "ⴳ"}          # ⵣ IRCAM = X à barre haute (= dessin Noto de ⴳ)
HA_ADV = 600


def adv(c):
    if c == "ⵃ":
        return HA_ADV
    return hmtx[cmap[ord(SUB.get(c, c))]][0]


def tifinagh(line, box, thin):
    bx0, by0, bx1, by1 = box
    s = (by1 - by0) / 714                    # hauteur des capitales tifinagh = 714 u
    natural = sum(adv(c) for c in line) * s
    sp = (bx1 - bx0 - natural + 0) / (len(line) - 1)
    pen = FlatPen(tif.gs)
    x, base, has = bx0, by1, []
    first = line[0]
    x -= tif.tt["hmtx"][cmap[ord(SUB.get(first, first))]][1] * s if first not in " ⵃ" else 0
    for c in line:
        if c == "ⵃ":
            has.append(x)
        elif c != " ":
            tif.gs[cmap[ord(SUB.get(c, c))]].draw(TransformPen(pen, (s, 0, 0, -s, x, base)))
        x += adv(c) * s + sp
    g = eroded_d(pen.contours, thin)      # amincissement géométrique (contours vectoriels)
    parts.append(f'<path d="{g}" fill="{INK}"/>')
    for hx in has:   # ⵃ IRCAM : fûts légèrement incurvés + barre médiane, même graisse que les glyphes amincis
        d = "M 95 714 C 165 540 165 174 95 0 M 505 714 C 435 540 435 174 505 0 M 140 357 L 460 357"
        parts.append(f'<path d="{d}" transform="translate({hx:.2f},{base}) scale({s:.5f},{-s:.5f})" '
                     f'fill="none" stroke="{INK}" stroke-width="{89 - 2 * thin / s:.1f}"/>')


TIF = [("ⵜⴰⴳⵍⴷⵉⵜ ⵏ ⵍⵎⵖⵔⵉⴱ", (341, 138, 1386, 240)),
       ("ⵜⴰⵎⴰⵡⴰⵙⵜ ⵍ ⵜⴷⵓⵙⵉ", (339, 310, 1383, 411)),     # « ⵍ » : tel que dessiné dans l'original
       ("ⴷ ⵓⵃⵔⴰⵣ ⴰⵏⴰⵎⵓⵏ", (341, 475, 1384, 576))]
if MAROC:           # lignes légèrement plus larges que sur l'en-tête DRH
    TIF = [(t, (b[0], b[1], 1398, b[3])) for t, b in TIF]
GRAS = 4.0          # msps-maroc : 1re ligne épaissie (érosion négative), boîte réduite d'autant
for i, (line, box) in enumerate(TIF):
    if MAROC and i == 0:
        tifinagh(line, (box[0] + GRAS, box[1] + GRAS, box[2] - GRAS, box[3] - GRAS), -GRAS)
    else:
        tifinagh(line, box, 0.0 if MAROC else 1.3)

# --- Arabe MS (Noto Kufi), justifié par kashida comme l'original
ESP = "\u2009" if MAROC else " "      # msps-maroc : espace fine entre les mots
fit(kufiB, f"المملكـــة{ESP}المغربيـــة", (2181, 101, 3194, 235))
fit(kufiR, f"وزارة{ESP}الصــــــحــــــــة" if MAROC else "وزارة الصـــــــحـــــــة", (2182, 292, 3195, 430))
fit(kufiR, "والحمايةالاجتمـاعية" if MAROC else "والحمايةالاجتماعية", (2180, 465, 3194, 589))

# --- Armoiries vectorielles
arm = open(ARM, encoding="utf-8").read()
vb = re.search(r'viewBox="([^"]+)"', arm).group(1)
inner = re.sub(r"^.*?<svg[^>]*>", "", arm, flags=re.S)
inner = re.sub(r"</svg>\s*$", "", inner.strip())
_, _, vw, vh = map(float, vb.split())
H = 562 if MAROC else 588; W = H * vw / vh
parts.append(f'<svg x="{1781.5 - W / 2:.1f}" y="{330 - H // 2}" width="{W:.1f}" height="{H}" viewBox="{vb}">{inner}</svg>')

# --- Royaume du Maroc + filets bleus, Ministère…
fit(interB, "Royaume du Maroc", (1097, 699, 2428, 834), track=True)
for a, b in [(341, 983), (2558, 3198)]:
    parts.append(f'<rect x="{a}" y="756" width="{b - a}" height="9" fill="{RULE}"/>')
fit(interR, "Ministère de la Santé et de la Protection Sociale", (340, 899, 3204, 1007), track=True)

# --- Bloc DRH
if not MAROC:
    fit(interR, "Direction des", (332, 1223, 1199, 1326), track=True)
    fit(interR, "Ressources Humaines", (39, 1387, 1494, 1491), track=True)
    parts.append(f'<rect x="1757" y="1168" width="10" height="431" fill="{SEP}"/>')
    fit(taj, "مديرية الموارد البشرية", (2051, 1219, 3470, 1361))
    tifinagh("ⵜⴰⵎⵀⵍⴰ ⵏ ⵉⵙⵓⴳⴰⵎ ⵉⵏⵃⴳⴰⵏⵏ", (2025, 1392, 3490, 1493), 0.0)

VB = (311, 20, 2922, 1016) if MAROC else (0, 0, 3531, 1639)
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
       f'viewBox="{" ".join(map(str, VB))}" width="{VB[2]}" height="{VB[3]}">\n' + "\n".join(parts) + "\n</svg>\n")
open(OUT, "w", encoding="utf-8").write(svg)
print("\n".join(report)); print("ok", OUT)
