#!/usr/bin/env python3
"""Génère l'en-tête « Direction Régionale » (couleur + N&B) du Ministère de la Santé et de la Protection sociale
pour les 12 régions du Maroc (découpage de 2015) : SVG + PDF + PNG, texte vectorisé.

Mise en page (d'après l'en-tête officiel de la Direction Régionale Béni Mellal-Khénifra) :
  français à gauche (Royaume du Maroc / Ministère de la Santé / et de la Protection sociale /
  Direction Régionale <région>), armoiries au centre, arabe + tifinagh à droite.

Outil du dépôt (hors skill) : il lit les polices de outils/polices/ (OFL, voir LICENCES-OFL.txt).
Polices : Noto Sans (français), Noto Kufi Arabic (arabe), Noto Sans Tifinagh — une seule famille, style sobre.
Dépendances : pip install fonttools brotli uharfbuzz cairosvg pillow

Usage :
  python3 outils/entete_direction_regionale.py              # les 12 régions -> assets/logos/ministere-sante/
  python3 outils/entete_direction_regionale.py souss-massa  # une seule région
  python3 outils/entete_direction_regionale.py --lister     # slugs disponibles
  python3 outils/entete_direction_regionale.py --sortie DOSSIER [slug…]
"""
import io, os, re, subprocess, sys

import cairosvg
import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from PIL import Image

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.normpath(os.path.join(ICI, ".."))
POL = os.path.join(ICI, "polices")
ARMOIRIES = os.path.join(RACINE, "assets", "logos", "royaume", "armoiries-maroc.svg")
SORTIE = os.path.join(RACINE, "assets", "logos", "ministere-sante")

# slug : (nom français après « Direction Régionale », nom arabe après « المديرية الجهوية »)
REGIONS = {
    "tanger-tetouan-al-hoceima": ("Tanger-Tétouan-Al Hoceïma", "طنجة-تطوان-الحسيمة"),
    "oriental": ("de l’Oriental", "للشرق"),
    "fes-meknes": ("Fès-Meknès", "فاس-مكناس"),
    "rabat-sale-kenitra": ("Rabat-Salé-Kénitra", "الرباط-سلا-القنيطرة"),
    "beni-mellal-khenifra": ("Béni Mellal-Khénifra", "بني ملال-خنيفرة"),
    "casablanca-settat": ("Casablanca-Settat", "الدار البيضاء-سطات"),
    "marrakech-safi": ("Marrakech-Safi", "مراكش-آسفي"),
    "draa-tafilalet": ("Drâa-Tafilalet", "درعة-تافيلالت"),
    "souss-massa": ("Souss-Massa", "سوس-ماسة"),
    "guelmim-oued-noun": ("Guelmim-Oued Noun", "كلميم-واد نون"),
    "laayoune-sakia-el-hamra": ("Laâyoune-Sakia El Hamra", "العيون-الساقية الحمراء"),
    "dakhla-oued-ed-dahab": ("Dakhla-Oued Ed-Dahab", "الداخلة-وادي الذهب"),
}

ENCRE = "#1a1a1a"
FICHIERS_POLICES = {
    # Style sobre et moderne : une seule famille (Noto) pour les trois écritures.
    "fr": "noto-sans-latin-500-normal.woff2",
    "ar": "noto-kufi-arabic-arabic-600-normal.woff2",
    "ar-lat": "noto-kufi-arabic-latin-600-normal.woff2",   # le trait d'union des noms arabes
    "tif": "noto-sans-tifinagh-tifinagh-400-normal.woff2",
}
_cache = {}


def police(cle):
    if cle not in _cache:
        tt = TTFont(os.path.join(POL, FICHIERS_POLICES[cle]))
        tt.flavor = None
        buf = io.BytesIO(); tt.save(buf)
        face = hb.Face(buf.getvalue())
        _cache[cle] = (tt, hb.Font(face), tt["head"].unitsPerEm)
    return _cache[cle]


def faconner(cle, texte, rtl=False):
    """-> liste de (nom_glyphe, x, y) en unités de police, + avance totale (ordre visuel)."""
    tt, font, upem = police(cle)
    buf = hb.Buffer(); buf.add_str(texte); buf.guess_segment_properties()
    if rtl:
        buf.direction = "rtl"
    hb.shape(font, buf, {"kern": True, "liga": True})
    ordre = tt.getGlyphOrder()
    out, x = [], 0
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        out.append((cle, ordre[info.codepoint], x + pos.x_offset, pos.y_offset))
        x += pos.x_advance
    return out, x


def ligne(texte, cle, rtl=False):
    """Façonne une ligne ; en arabe, le trait d'union vient de la police latine sœur."""
    if cle != "ar" or "-" not in texte:
        return faconner(cle, texte, rtl)
    morceaux = texte.split("-")[::-1]   # ordre visuel gauche -> droite
    glyphes, x = [], 0
    for i, m in enumerate(morceaux):
        if i:
            g, a = faconner("ar-lat", "-")
            glyphes += [(c, n, gx + x, gy) for c, n, gx, gy in g]; x += a
        g, a = faconner("ar", m, True)
        glyphes += [(c, n, gx + x, gy) for c, n, gx, gy in g]; x += a
    return glyphes, x


def chemin(glyphes, taille, x0, base):
    d = []
    for cle, nom, gx, gy in glyphes:
        tt, _, upem = police(cle)
        s = taille / upem
        pen = SVGPathPen(tt.getGlyphSet())
        tt.getGlyphSet()[nom].draw(TransformPen(pen, (s, 0, 0, -s, x0 + gx * s, base - gy * s)))
        d.append(pen.getCommands())
    return "".join(d)


def bloc(lignes, cx, y_haut, largeur_max):
    """lignes = [(texte, cle, taille, interligne_avant)] -> (paths, y_bas)."""
    paths, y = [], y_haut
    for texte, cle, taille, avant in lignes:
        g, av = ligne(texte, cle, rtl=(cle == "ar"))
        _, _, upem = police(cle)
        if av * taille / upem > largeur_max:          # nom de région trop long : on réduit la ligne
            taille = largeur_max * upem / av
        y += avant
        w = av * taille / upem
        # tifinagh : Noto n'existe qu'en regular -> léger contour pour retrouver la graisse du scan
        epais = f' stroke="{ENCRE}" stroke-width="2.2" stroke-linejoin="round"' if cle == "tif" else ""
        paths.append(f'<path d="{chemin(g, taille, cx - w / 2, y)}"{epais}/>')
    return paths, y


def armoiries(x, y, h):
    s = open(ARMOIRIES, encoding="utf-8").read()
    vb = re.search(r'viewBox="([^"]+)"', s).group(1)
    vw, vh = map(float, vb.split()[2:])
    w = h * vw / vh
    interieur = s[s.index(">", s.index("<svg")) + 1:s.rindex("</svg>")]
    return (f'<svg x="{x - w / 2:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" viewBox="{vb}">'
            f'{interieur}</svg>')


def svg(slug):
    fr, ar = REGIONS[slug]
    W, H = 2600, 640
    LARG = 960                       # armoiries : x 1027…1573 -> ~45 px de blanc de chaque côté
    gauche, _ = bloc([
        # 5 lignes, en miroir des 5 lignes arabe/tifinagh : la région a sa propre ligne,
        # donc même taille pour toutes les régions (même Tanger-Tétouan-Al Hoceïma)
        ("Royaume du Maroc", "fr", 52, 0),
        ("Ministère de la Santé", "fr", 52, 82.5),
        ("et de la Protection sociale", "fr", 52, 82.5),
        ("Direction Régionale", "fr", 52, 82.5),
        (fr, "fr", 52, 82.5),                     # « de l’Oriental » reste en minuscule (suite de la ligne)
    ], 500, 210, LARG)
    droite, _ = bloc([
        ("المملكة المغربية", "ar", 52, 0),
        ("ⵜⴰⴳⵍⴷⵉⵜ ⵏ ⵍⵎⵖⵔⵉⴱ", "tif", 38, 64),
        ("وزارة الصحة والحماية الاجتماعية", "ar", 52, 100),
        ("ⵜⴰⵎⴰⵡⴰⵙⵜ ⵏ ⵜⴷⵓⵙⵉ ⴷ ⵓⵃⵔⴰⴳ ⴰⵏⴰⵎⵓⵏ", "tif", 38, 64),
        ("المديرية الجهوية " + ar, "ar", 52, 102),
    ], 2100, 210, LARG)
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'viewBox="0 0 {W} {H}" width="{W}" height="{H}">\n'
            f'<title>Ministère de la Santé et de la Protection sociale — Direction Régionale {fr}</title>\n'
            f'<g fill="{ENCRE}">\n' + "\n".join(gauche + droite) + "\n</g>\n"
            + armoiries(W / 2, 40, 560) + "\n</svg>\n")


def rogner(png_bytes, marge=0.01):
    im = Image.open(io.BytesIO(png_bytes)).convert("RGBA")
    bb = im.getchannel("A").point(lambda a: 255 if a > 8 else 0).getbbox()
    im = im.crop(bb)
    m = round(max(im.size) * marge)
    out = Image.new("RGBA", (im.width + 2 * m, im.height + 2 * m), (0, 0, 0, 0))
    out.alpha_composite(im, (m, m))
    return out


def exporter(base):
    """<base>.svg -> <base>.pdf + <base>.png (rogné, marge 1 %)."""
    s = open(base + ".svg", encoding="utf-8").read().encode()
    cairosvg.svg2pdf(bytestring=s, write_to=base + ".pdf")
    im = rogner(cairosvg.svg2png(bytestring=s, output_width=2600))
    im.save(base + ".png", optimize=True)
    return im.size


def generer(slug, dossier):
    """Couleur + N&B (scripts/nb_svg.py, gamma 1.8, comme msps-entete-trilingue-centre-nb)."""
    base = os.path.join(dossier, f"msps-direction-regionale-{slug}")
    open(base + ".svg", "w", encoding="utf-8").write(svg(slug))
    taille = exporter(base)
    subprocess.run([sys.executable, os.path.join(RACINE, "scripts", "nb_svg.py"),
                    base + ".svg", base + "-nb.svg", "1.8"], check=True)
    exporter(base + "-nb")
    return base, taille


def main(argv):
    if "--lister" in argv:
        for k, (fr, ar) in REGIONS.items():
            print(f"{k:28} {fr:28} {ar}")
        return
    dossier = SORTIE
    if "--sortie" in argv:
        i = argv.index("--sortie"); dossier = argv[i + 1]; del argv[i:i + 2]
    os.makedirs(dossier, exist_ok=True)
    slugs = argv or list(REGIONS)
    for s in slugs:
        if s not in REGIONS:
            sys.exit(f"région inconnue : {s} (voir --lister)")
        base, (w, h) = generer(s, dossier)
        print(f"{base}[-nb].{{svg,pdf,png}}  {w}x{h}")


if __name__ == "__main__":
    main(sys.argv[1:])
