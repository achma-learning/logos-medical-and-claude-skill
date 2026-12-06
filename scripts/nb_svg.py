#!/usr/bin/env python3
"""Convertit un SVG couleur en niveaux de gris assombris (impression N&B).
Même formule que donner_logo.py --nb : luminance Rec.601 puis gamma.
Usage : nb_svg.py entree.svg sortie.svg [gamma=1.8]"""
import re, sys
src, dst = sys.argv[1:3]
g = float(sys.argv[3]) if len(sys.argv) > 3 else 1.8
def gris(m):
    h = m.group(1)
    if len(h) == 3: h = "".join(c * 2 for c in h)
    r, gg, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    l = (0.299 * r + 0.587 * gg + 0.114 * b) / 255
    v = round(255 * l ** g)
    return "#%02x%02x%02x" % (v, v, v)
s = open(src, encoding="utf-8").read()
s = re.sub(r"#([0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b", gris, s)
open(dst, "w", encoding="utf-8").write(s)
