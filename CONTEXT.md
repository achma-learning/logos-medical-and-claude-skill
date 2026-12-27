# logos-officiels-maroc — AI Context File
_Last synced: 2026-12-16 @ 1311a59 (+ ONMD)_

## 1. What This Is (Plain English)
- **In one sentence:** a Claude skill that keeps 90 cleaned-up official Moroccan logos (kingdom, Ministry of Health and its 12 regional directorates, CHU Marrakech, FMPM, the dentists' Order ONMD, WHO…) and hands the one you ask for back as a transparent PNG. It can also print two Marrakech Prefecture admin forms as PDFs, and the repo doubles as a searchable logo **website** (works offline and online, on GitHub Pages).
- **Why it exists:** I keep needing these logos for letterheads, title pages, attestations and forms. Hunting for them online each time and cleaning off white backgrounds is a waste.
- **Who uses it:** me, plus anyone I share the skill or repo with (medical students and residents in Marrakech). Public GitHub repo, MIT licence (`LICENSE`). The logos still belong to their institutions (`README.md`, "Avertissement").
- **Vibe:** a polished personal tool. It's small, but the catalogue has to stay accurate because Claude trusts it blindly.
- **This repo is also the backup** of the skill. The logos live in **one place only: `assets/`**. There's no separate copy folder.

## 2. How To Run It
- **Setup once:** `pip install --break-system-packages reportlab arabic-reshaper python-bidi cairosvg scipy pillow` (`SKILL.md`, "Formulaires"). The forms also need the system fonts Liberation Serif and FreeSerif in `/usr/share/fonts/truetype/{liberation,freefont}/`.
  - Optional, only for adding logos: `vtracer` (vectorising), `opencv-contrib-python-headless` + the `EDSR_x4.pb` model (upscaling, `scripts/agrandir_logo.py:1-20`).
- **Get a logo:** `python3 scripts/donner_logo.py chu --lister`, then `python3 scripts/donner_logo.py <id> --sortie ./out`
- **Print a form:** `python3 scripts/formulaire_cessation_reprise.py out.pdf` / `python3 scripts/formulaire_note_stage.py out.pdf`
- **Build / deploy:** `./build.sh`. It redraws `assets/catalogue.png`, checks that everything lists the same logos, and writes `dist/logos-officiels-maroc.zip`. Upload that zip in Claude → Settings → Capabilities → Skills. For Claude Code, copy the folder to `~/.claude/skills/logos-officiels-maroc/`.
- **Rebuild the website:** `./outils/publier_site.sh` (never `construire_site.py .` — see §6). Then commit and merge to `main`; GitHub Pages redeploys on its own.
- **Live site:** https://achma-learning.github.io/logos-medical-and-claude-skill/
- **Required env vars:** none.

## 3. Tech Stack
- **Language + runtime:** Python 3 scripts plus Bash (`build.sh`). No Python version pinned and no `requirements.txt`.
- **Key libraries:** Pillow (all image work), cairosvg (sharp SVG→PNG when enlarging), reportlab + arabic-reshaper + python-bidi (PDF forms with Arabic), scipy/numpy (background removal), vtracer (tracing). No versions pinned anywhere.
- **What kind of project:** a Claude Agent Skill (`SKILL.md` with YAML frontmatter `name` + `description`), plus an asset library and CLI scripts.
- **External services:** none at runtime. Hosting: GitHub Pages, classic « deploy from branch » = `main`, folder `/` (root). Logo sources when adding new ones: official sites, vector.ma, seeklogo.com, Wikimedia Commons.
- **CI:** none (`.github/` absent). The only Actions runs are GitHub's automatic « pages build and deployment ».

## 4. Code Map (The Important Files Only)
- `SKILL.md`: **the brain.** Claude reads it, and its rules (RULE 1 hand out a logo, RULE 2 ask before putting one in a document) drive the behaviour. It also holds a catalogue table per category. Watch out: the frontmatter `description` is 1017 chars, and claude.ai caps it at 1024.
- `assets/catalogue.json`: **the source of truth** for which logos exist. Each entry has `element` (organisation), `variante`, `id`, `categorie`, `description` and `fichiers[]` (with `px` for the PNG). One element can have several variants.
- `assets/logos/<categorie>/<id>.<png|svg|pdf>`: the logo files. Every entry has a PNG; SVG/PDF exist only when a vector version is available.
- `assets/couleur/`, `assets/nb/`: the 3 form logos (colour, and B&W on white). `assets/nb/` is hard-wired into the form scripts (`scripts/formulaire_cessation_reprise.py:18-20`).
- `assets/catalogue.png`: the labelled preview sheet (5 columns, 240 px tiles), drawn by `scripts/planche_catalogue.py`.
- `scripts/donner_logo.py`: **entry point.** Searches without accents across id/element/variant/category/description. Exit code 2 means several matches (Claude must ask which). It writes `<id>.png`; with `--nb` it writes `<id>-nb.png`.
- `scripts/optimiser_logo.py`, `vectoriser_logo.py`, `agrandir_logo.py`: prepare new logos (strip background + crop, trace to SVG, upscale ×4).
- `scripts/formulaire_cessation_reprise.py`, `formulaire_note_stage.py`: A4 PDF forms. `note_stage` imports helpers via `from formulaire_cessation_reprise import *`.
- `scripts/construire_site.py` + `assets/site-template/` (`index.html`, `manifest.json`, `sw.js`): build the static website from `catalogue.json`. Display names and search synonyms live in the `NAMES` / `ALIAS` tables (keyed by **element**) of the template's `index.html`; variants whose id ends in `-nb` also get B&W synonyms (« noir et blanc », N&B, impression, black and white, أبيض وأسود). Catalogue entries with a `region` field (passed through by `construire_site.py`) collapse to one card per element + colour/N&B. The dialog then shows a **region checklist**: click a name to preview it, tick regions to download several at once, and toggle Couleur/N&B.
- Website output at the repo root (generated, don't hand-edit): `index.html`, `manifest.json`, `sw.js`, `icons/`, `data/catalogue.js`, `data/{png,svg,pdf,png-nb}/`.
- `outils/publier_site.sh`: repo-only. Builds the site in a temp folder, then copies it to the root. Stale `data/` files are only listed, and deleted only with `--supprimer`.
- `outils/entete_direction_regionale.py` + `outils/polices/`: repo-only generator of the 24 `msps-direction-regionale-<region>[-nb]` headers (12 regions × colour/B&W). Text is shaped with HarfBuzz and turned into SVG paths, so the output needs no fonts. The fonts are OFL woff2 subsets from Fontsource, all from the Noto family for a clean, modern look (the user's choice over matching the scan): Noto Sans 500 (French), Noto Kufi Arabic 600 (Arabic, no kashida), Noto Sans Tifinagh (lightly stroked). The French block has 5 lines (the region on its own line), so every region name is the same size. Region names live in its `REGIONS` table. Needs `fonttools brotli uharfbuzz cairosvg`. To change a region name: edit `REGIONS`, rerun the script, then update the `px` values in `catalogue.json` and the tables.
- `outils/verifier_catalogue.py`: repo-only check (not shipped in the skill). It exits 1 if `assets/` ≠ `catalogue.json` ≠ the `SKILL.md` / `README.md` tables, or if the "bibliothèque de N logos" count is wrong.
- `build.sh`: preview sheet + check + zip. The zip holds only `SKILL.md README.md LICENSE assets/ scripts/`.
- `to-add.md` (lowercase on purpose; the skill's upstream text sometimes says `TO-ADD.md`): wishlist of missing logos, in the format `| [ ] | prio | element | variantes | remarque |`, plus a "Fait" section.

## 5. Rules For Editing This Code
- **Same logos everywhere.** Any logo change has to land in all of these together: the file in `assets/logos/<categorie>/`, the entry in `catalogue.json`, the row in the `SKILL.md` table, the row in the `README.md` table, and the counts in the `SKILL.md` description / `README.md` intro. Then run `./build.sh`; it fails loudly on any mismatch. Then `./outils/publier_site.sh` so the website shows it too.
- **Syncing a new `.skill` zip from claude.ai:** unzip to a temp folder, `diff -rq`. Copy in what's new, and keep what exists only in the repo (e.g. the 3 `*-nb` MSPS variants were missing from the v50 zip). SVGs that differ only in CRLF are not real changes.
- **Analyse the deployed skill too.** The copy installed in Claude (claude.ai Skills) can lag behind this repo. Before claiming a logo is available, compare the installed skill's `SKILL.md` / catalogue with this repo's `assets/`. Example: on 2026-10-16 the installed description still said 45 logos, while the repo has 48.
- File naming: `<id>.<format>`, where `id` = `<element>-<variante-slug>`, all lowercase and accent-free. Paths in `catalogue.json` are relative to the repo root.
- PNGs are RGBA with a transparent background, cropped to the content plus a 1 % margin (`scripts/optimiser_logo.py`).
- Scripts find files relative to their own location (`os.path.dirname(__file__)/..`). Keep that, because the skill runs from wherever Claude unpacks it.
- Arabic in reportlab: always `get_display(arabic_reshaper.reshape(text))`.
- All user-facing text (SKILL.md, script help, docs) is in French. Keep it French.
- Forms must stay faithful to the scanned originals. Only 2 typos were fixed (see `SKILL.md`). Never add a table to the internship grade form unless asked.

## 6. Fragile Bits & Landmines
- **Looks broken, isn't:** `drapeau-maroc` and `drapeau-region-marrakech-safi` are deliberately solid rectangles. `armoiries-maroc-filigrane` is deliberately very pale. `ministere-jeunesse-culture-communication` is white (dark backgrounds only, and the preview sheet draws it on dark grey). `fmpm-uca-encadre` keeps its white rounded box.
- **B&W printing:** plain greyscale makes the gold of the armoiries and the light green of the MS logo vanish (yellow ≈ white). That's why `--nb` uses gamma 1.6 and the `*-nb` MSPS variants exist.
- **`ms-entete-royaume-bleu`** carries the pre-2021 ministry name. Use it only to reproduce old documents.
- **Small PNGs (< 400 px)** are listed in `SKILL.md`. Don't print them wider than ~3 cm.
- **`construire_site.py` does `rmtree` on its output folder.** Pages serves the repo root, so `construire_site.py .` would wipe the whole repo. Always use `outils/publier_site.sh`.
- **Service-worker cache:** `VERSION` in `sw.js` is a hash of the site's content, so it changes on every rebuild that changes a file. Visitors get the new logos without any manual bump.
- **Search is per element:** putting a variant-only word (like "nb") in `ALIAS` would make every variant of that element match. Use a per-variant rule instead (see the `-nb` rule).
- **`.gitattributes`:** PNG/JPG/PDF/ZIP are marked `binary`, so `text=auto` can never rewrite line endings inside a PDF.
- **Skip on cleanup passes:** `assets/couleur/` isn't read by any script, but it holds the colour originals of the form logos. Keep it.
- `scripts/agrandir_logo.py` contains a hard-coded `/home/claude/...` model path. It's just a fallback location; leave it.

## 7. Current State
- **Last shipped (2026-12-06, PR #3 + this PR):** synced skill v50. That added 5 logos (`msps-entete-trilingue-centre`, `fmpm-nouveau-logo`, `fmpm-palmes-texte-bleu-cartouche-gris`, `hopital-militaire-marrakech-badge-avicenne`, `hopital-militaire-marrakech-ecusson-caducee`), the site template and `construire_site.py`, for 53 logos total. Rebuilt the website. Added `outils/publier_site.sh`, the Avicenne name, FR/AR/EN aliases and B&W search synonyms. Then synced skill v51: `msps-entete-trilingue-centre-nb` + `scripts/nb_svg.py` (SVG → darkened greyscale), for 54 logos.
- **2026-12-09:** added the 12 MSPS regional-directorate headers (`msps-direction-regionale-<region>`) plus their N&B versions, for 78 logos. Layout copied from the official Béni Mellal-Khénifra header. The site's region checklist is new too. The Tifinagh ministry line copies the existing `msps-entete-trilingue-centre` letter for letter (ends in « ⵓⵃⵔⴰⴳ ⴰⵏⴰⵎⵓⵏ »). Fonts deliberately differ from the scan: the user chose a clean, modern style (Noto family) over imitating the scan's Gabriola-like Latin and Hacen-type Arabic.
- **2026-12-16:** added 4 logos of the Ordre National des Médecins Dentistes (element `ordre-medecins-dentistes`, ids `onmd-*`) from user-supplied images, for 82 logos. The red/green emblem is the vector.ma SVG (it replaced a first traced version); the turquoise one is vectorised (vtracer, `--cercle`); the French-text badge stays PNG (400 px — its shaded star traces badly); the trilingual header stays PNG. A 74 px duplicate of the emblem was not added. Needs official `vtracer==0.6.11` (the `vtracer` 1.0.0 on PyPI is a different API). The description is now 1021/1024 chars. Same day: added `ordre-medecins-embleme-cnom` (current CNOM emblem, clean SVG from vector.ma; Arabic legend « الهيئة الوطنية للطبيبات والأطباء », no « طبيب » cartouche — distinct from the older `ordre-medecins-embleme`), and replaced `ordre-medecins-bandeau` with a sharper copy (881×122, same design), for 83 logos. Raster duplicates of the SVG (a pngwing copy with a fake checkerboard, a webp) and a 447 px JPG variant with « المملكة المغربية » on the crown were not added.
- **2026-12-16 (bis):** added `dmp-direction-medicament-pharmacie` (ministere-sante; DMP's role passed to the AMMPS under law 10-22, so it's mostly for older documents), `pharmacie-enseigne` and `croissant-croix-sante` (autres), for 86 logos. DMP and the sign are traced (upscaled ×5 first). The crescent+cross was rebuilt by hand as exact geometry (2 fitted circles + 2 rectangles, 7-line SVG; no pixel differs from the source by more than 0.5 alpha) — a good method for any purely geometric logo.
- **2026-12-24:** added `amima-entete-horizontal` (vector rebuild from a scanned AMIMA letterhead: Noto Kufi Arabic + Dosis) and synced `msps-drh-entete` from the installed skill, with its fonts (`assets/polices/`) and scripts (`scripts/texte_vectoriel.py`, `scripts/entete_msps_drh.py`), for 80 logos.
- **2026-12-26:** merged both branches (ONMD/CNOM/pharmacy logos and the AMIMA + DRH headers), 88 logos in total.
- **2026-12-27:** added `msps-maroc` + `msps-maroc-nb`, for 90 logos. Vector rebuild of the 350 px header image in an official MSPS PDF, made with `scripts/entete_msps_drh.py --msps-maroc` (the flag leaves the DRH output unchanged). Same layout as `msps-entete-trilingue-centre`, but a distinct variant: Inter instead of Arial-like Latin, blue rules, light Tifinagh on lines 2–3. The coat of arms is the library vector, more detailed than the simplified drawing in the PDF.
- **Working on now:** keeping the repo as a shareable backup of the skill.
- **Next up:** Re-upload `dist/logos-officiels-maroc.zip` to Claude. Fill `to-add.md` with the logos that are still missing (currently empty).

## 8. Update Protocol (Verbatim)
> **For the AI Assistant:** When asked to "Update CONTEXT.md":
> 1. Re-run Phase 0 — check for new or changed `CLAUDE.md` / `AGENTS.md` / `GEMINI.md` / `.github/` files, merge what's new, and re-run Phase 3 so each of them still points to `CONTEXT.md`.
> 2. Re-scan the tree, manifests, and `.github/workflows/` for drift.
> 3. Read our recent conversation for new decisions, fragile bits discovered, or shifted goals.
> 4. Refresh the `_Last synced_` line with today's date and current commit SHA.
> 5. Rewrite — do not append. One clean source of truth. Preserve still-true content, revise the rest.
> 6. Keep §1 and §2 in plain English. Keep the file under ~200 lines.
