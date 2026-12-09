"""Construit le site web des logos : index.html + data/ (images séparées par format).

Usage : python3 scripts/construire_site.py [DOSSIER_SORTIE]   (défaut : ./logos-site)

Résultat :
  index.html, manifest.json, sw.js, icons/
  data/catalogue.js                 (liste des logos, chargée par <script> -> marche en file://)
  data/png/<id>.png                 PNG transparent
  data/svg/<id>.svg                 SVG (si dispo)
  data/pdf/<id>.pdf                 PDF vectoriel (si dispo)
  data/png-nb/<id>-nb.png           PNG N&B pour impression (gamma 1.6)

Hors ligne : double-clic sur index.html. En ligne : héberger le dossier tel quel
(GitHub Pages, Netlify…) ; le service worker met tout en cache à la 1re visite.
"""
import hashlib, json, os, shutil, sys
from PIL import Image

ICI = os.path.dirname(os.path.abspath(__file__))
SK = os.path.normpath(os.path.join(ICI, ".."))
sys.path.insert(0, ICI)
import donner_logo as dl  # png(), noir_blanc()

sortie = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else "logos-site")
if os.path.isdir(sortie):
    shutil.rmtree(sortie)
for d in ("png", "svg", "pdf", "png-nb"):
    os.makedirs(os.path.join(sortie, "data", d))
os.makedirs(os.path.join(sortie, "icons"))

cat = json.load(open(os.path.join(SK, "assets", "catalogue.json"), encoding="utf-8"))
kb = lambda p: round(os.path.getsize(p) / 1024, 1)
out = []
for e in cat:
    formats = {}
    for f in e["fichiers"]:
        src = os.path.join(SK, f["fichier"])
        fm = f["format"]
        dst = os.path.join(sortie, "data", fm, f"{e['id']}.{fm}")
        shutil.copyfile(src, dst)
        formats[fm] = {"kb": kb(dst)}
        if fm == "png":
            formats[fm]["px"] = f.get("px") or "x".join(map(str, Image.open(dst).size))
    # N&B (PNG assombri, transparence conservée)
    im = dl.noir_blanc(dl.png(e, None), 1.6)
    nb = os.path.join(sortie, "data", "png-nb", f"{e['id']}-nb.png")
    im.save(nb, optimize=True)
    formats["nb"] = {"kb": kb(nb)}
    item = {"id": e["id"], "element": e["element"], "variante": e["variante"],
            "categorie": e["categorie"], "description": e["description"], "formats": formats}
    if e.get("region"):          # variantes par région (sélecteur de région du site)
        item["region"] = e["region"]
    out.append(item)

with open(os.path.join(sortie, "data", "catalogue.js"), "w", encoding="utf-8") as fh:
    fh.write("/* Généré par scripts/construire_site.py — ne pas éditer à la main. */\n")
    fh.write("window.LOGOS = " + json.dumps(out, ensure_ascii=False, indent=1) + ";\n")

# icônes (armoiries sur fond blanc)
arm = Image.open(os.path.join(sortie, "data", "png", "armoiries-maroc.png")).convert("RGBA")
for n in (192, 512):
    t = Image.new("RGBA", (n, n), (255, 255, 255, 255))
    a = arm.copy(); a.thumbnail((int(n * .78), int(n * .78)))
    t.alpha_composite(a, ((n - a.width) // 2, (n - a.height) // 2))
    t.convert("RGB").save(os.path.join(sortie, "icons", f"icon-{n}.png"))

tpl = os.path.join(SK, "assets", "site-template")
for nom in ("index.html", "manifest.json"):
    shutil.copyfile(os.path.join(tpl, nom), os.path.join(sortie, nom))

# service worker : liste des fichiers à mettre en cache + version
fichiers = ["./", "index.html", "manifest.json"]
for racine, _, noms in os.walk(sortie):
    for n in sorted(noms):
        rel = os.path.relpath(os.path.join(racine, n), sortie).replace(os.sep, "/")
        if rel not in ("sw.js",) and rel not in fichiers:
            fichiers.append(rel)
h = hashlib.sha1()
for rel in fichiers[1:]:
    h.update(open(os.path.join(sortie, rel), "rb").read())
sw = open(os.path.join(tpl, "sw.js"), encoding="utf-8").read()
sw = sw.replace("__VERSION__", "logos-" + h.hexdigest()[:10]).replace("__FILES__", json.dumps(fichiers, ensure_ascii=False))
open(os.path.join(sortie, "sw.js"), "w", encoding="utf-8").write(sw)

tot = sum(os.path.getsize(os.path.join(r, n)) for r, _, ns in os.walk(sortie) for n in ns)
print(f"{len(out)} logos -> {sortie}  ({tot/1048576:.1f} Mo)")
