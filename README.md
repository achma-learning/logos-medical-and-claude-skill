# logos-officiels-maroc

Skill Claude : bibliothèque de **90 logos officiels marocains** (PNG transparent + SVG/PDF vectoriels quand disponibles) et générateurs PDF des formulaires de la Préfecture de Marrakech.

![catalogue](assets/catalogue.png)

## Installation

- **Claude (app)** : `./build.sh` → importer `dist/logos-officiels-maroc.zip` dans Paramètres → Capacités → Skills.
- **Claude Code** : copier le dossier dans `~/.claude/skills/logos-officiels-maroc/`.

## Usage rapide

```bash
python3 scripts/donner_logo.py chu --lister          # chercher
python3 scripts/donner_logo.py <id> --sortie ./out    # remettre en PNG transparent
```

## Structure

```
SKILL.md                 instructions lues par Claude
assets/catalogue.json    index des logos (id, variante, fichiers)
assets/catalogue.png     planche d'aperçu
assets/logos/<catégorie>/ fichiers des logos (seul emplacement — pas de copie ailleurs)
assets/couleur, assets/nb logos des formulaires PDF
assets/site-template/    gabarit du site web (index.html, manifest.json, sw.js)
scripts/                 donner / optimiser / agrandir / vectoriser / nb_svg / planche / construire_site + formulaires PDF
outils/                  vérification du catalogue, publication du site, générateur des en-têtes de directions régionales + polices OFL (hors skill)
index.html, sw.js, data/ site web des logos (GitHub Pages) — généré, ne pas éditer à la main
build.sh                 planche + vérification + zip de la skill dans dist/
CONTEXT.md               contexte du projet pour les assistants IA
```

## Catalogue

### royaume

| id | description | formats |
|---|---|---|
| `armoiries-maroc` | Armoiries du Royaume (couleur) | pdf, png, svg |
| `armoiries-maroc-filigrane` | Armoiries en gris très clair — filigrane / fond de page | png |
| `royaume-maroc-entete-ar-fr-tifinagh` | Armoiries + « المملكة المغربية / Royaume du Maroc / ⵜⴰⴳⵍⴷⵉⵜ ⵏ ⵍⵎⵖⵔⵉⴱ » (horizontal) | png |
| `drapeau-maroc` | Drapeau du Maroc | pdf, png, svg |
| `carte-maroc` | Carte du Maroc (silhouette rouge, intégrité territoriale) | pdf, png, svg |
| `carte-maroc-regions` | Carte du Maroc avec les 12 régions | pdf, png, svg |
| `carte-maroc-etoile` | Carte du Maroc rouge avec l'étoile verte | png |

### ministere-sante

| id | description | formats |
|---|---|---|
| `ms-embleme` | Emblème MS seul (carré bleu, croissant, vague) — vectoriel | pdf, png, svg |
| `msps-logo-vertical` | Logo MSPS : emblème + texte arabe / tifinagh / français dessous — vectoriel | pdf, png, svg |
| `msps-logo-horizontal` | Logo MSPS horizontal : texte trilingue à gauche, emblème à droite | png |
| `ms-entete-royaume-bleu` | Bandeau d'en-tête bleu : Royaume du Maroc / Ministère de la Santé + armoiries (ancien nom) | png |
| `msps-entete-royaume` | Bandeau d'en-tête : Royaume du Maroc / Ministère de la Santé et de la Protection sociale + armoiries | png |
| `msps-entete-trilingue-centre` | En-tête MSPS : tifinagh à gauche, armoiries au centre, arabe à droite, « Royaume du Maroc » entre deux filets puis « Ministère de la Santé et de la Protection Sociale » sur toute la largeur — reconstruit à partir d'un scan (texte vectorisé, armoiries vectorielles) | pdf, png, svg |
| `msps-entete-trilingue-centre-nb` | Version noir et blanc (niveaux de gris assombris, gamma 1.8) de msps-entete-trilingue-centre — pour impression N&B, fond transparent, vectorielle | pdf, png, svg |
| `msps-maroc` | MSPS Maroc — en-tête officiel récent (tifinagh · armoiries · arabe ; « Royaume du Maroc » entre deux filets bleus ; « Ministère de la Santé et de la Protection Sociale ») — reconstruit en vectoriel d'après l'en-tête d'une liste officielle du MSPS (PDF, déc. 2026) : polices Inter, Noto Kufi Arabic, Noto Sans Tifinagh, armoiries vectorielles | pdf, png, svg |
| `msps-maroc-nb` | Version noir et blanc (niveaux de gris assombris, gamma 1.8) de msps-maroc — pour impression N&B, fond transparent, vectorielle | pdf, png, svg |
| `msps-drh-entete` | En-tête MSPS + Direction des Ressources Humaines (tifinagh · armoiries · arabe ; Royaume du Maroc ; Ministère de la Santé et de la Protection Sociale ; Direction des Ressources Humaines / مديرية الموارد البشرية) — reconstruit en vectoriel d'après une présentation officielle DRH (déc. 2026) : polices identifiées (Inter, Noto Kufi Arabic, Tajawal, Noto Sans Tifinagh style IRCAM), armoiries vectorielles | pdf, png, svg |
| `ms-embleme-nb` | Emblème du Ministère de la Santé en niveaux de gris (impression N&B, fond transparent) — même rendu que le formulaire cessation/reprise | pdf, png, svg |
| `msps-logo-vertical-nb` | Logo MSPS vertical trilingue en niveaux de gris (impression N&B, fond transparent) | pdf, png, svg |
| `msps-logo-horizontal-nb` | Logo MSPS horizontal trilingue en niveaux de gris (impression N&B, fond transparent) | png |
| `dmp-direction-medicament-pharmacie` | Direction des Médicaments et de la Pharmacie (DMP, Ministère de la Santé) — sigle dMP + nom ; missions reprises par l'AMMPS (loi 10-22) — vectorisé (tracé) | pdf, png, svg |

#### Directions régionales MSPS (12 régions, couleur + N&B)

En-tête « Direction Régionale » : français à gauche, armoiries au centre, arabe + tifinagh à droite. Style sobre et moderne (Noto Sans, Noto Kufi Arabic, Noto Sans Tifinagh). Généré par `outils/entete_direction_regionale.py` (polices OFL dans `outils/polices/`).

| id | description | formats |
|---|---|---|
| `msps-direction-regionale-tanger-tetouan-al-hoceima` | Direction Régionale Tanger-Tétouan-Al Hoceïma — couleur | pdf, png, svg |
| `msps-direction-regionale-tanger-tetouan-al-hoceima-nb` | Direction Régionale Tanger-Tétouan-Al Hoceïma N&B — noir & blanc (gris assombri, gamma 1.8) | pdf, png, svg |
| `msps-direction-regionale-oriental` | Direction Régionale l’Oriental — couleur | pdf, png, svg |
| `msps-direction-regionale-oriental-nb` | Direction Régionale l’Oriental N&B — noir & blanc (gris assombri, gamma 1.8) | pdf, png, svg |
| `msps-direction-regionale-fes-meknes` | Direction Régionale Fès-Meknès — couleur | pdf, png, svg |
| `msps-direction-regionale-fes-meknes-nb` | Direction Régionale Fès-Meknès N&B — noir & blanc (gris assombri, gamma 1.8) | pdf, png, svg |
| `msps-direction-regionale-rabat-sale-kenitra` | Direction Régionale Rabat-Salé-Kénitra — couleur | pdf, png, svg |
| `msps-direction-regionale-rabat-sale-kenitra-nb` | Direction Régionale Rabat-Salé-Kénitra N&B — noir & blanc (gris assombri, gamma 1.8) | pdf, png, svg |
| `msps-direction-regionale-beni-mellal-khenifra` | Direction Régionale Béni Mellal-Khénifra — couleur | pdf, png, svg |
| `msps-direction-regionale-beni-mellal-khenifra-nb` | Direction Régionale Béni Mellal-Khénifra N&B — noir & blanc (gris assombri, gamma 1.8) | pdf, png, svg |
| `msps-direction-regionale-casablanca-settat` | Direction Régionale Casablanca-Settat — couleur | pdf, png, svg |
| `msps-direction-regionale-casablanca-settat-nb` | Direction Régionale Casablanca-Settat N&B — noir & blanc (gris assombri, gamma 1.8) | pdf, png, svg |
| `msps-direction-regionale-marrakech-safi` | Direction Régionale Marrakech-Safi — couleur | pdf, png, svg |
| `msps-direction-regionale-marrakech-safi-nb` | Direction Régionale Marrakech-Safi N&B — noir & blanc (gris assombri, gamma 1.8) | pdf, png, svg |
| `msps-direction-regionale-draa-tafilalet` | Direction Régionale Drâa-Tafilalet — couleur | pdf, png, svg |
| `msps-direction-regionale-draa-tafilalet-nb` | Direction Régionale Drâa-Tafilalet N&B — noir & blanc (gris assombri, gamma 1.8) | pdf, png, svg |
| `msps-direction-regionale-souss-massa` | Direction Régionale Souss-Massa — couleur | pdf, png, svg |
| `msps-direction-regionale-souss-massa-nb` | Direction Régionale Souss-Massa N&B — noir & blanc (gris assombri, gamma 1.8) | pdf, png, svg |
| `msps-direction-regionale-guelmim-oued-noun` | Direction Régionale Guelmim-Oued Noun — couleur | pdf, png, svg |
| `msps-direction-regionale-guelmim-oued-noun-nb` | Direction Régionale Guelmim-Oued Noun N&B — noir & blanc (gris assombri, gamma 1.8) | pdf, png, svg |
| `msps-direction-regionale-laayoune-sakia-el-hamra` | Direction Régionale Laâyoune-Sakia El Hamra — couleur | pdf, png, svg |
| `msps-direction-regionale-laayoune-sakia-el-hamra-nb` | Direction Régionale Laâyoune-Sakia El Hamra N&B — noir & blanc (gris assombri, gamma 1.8) | pdf, png, svg |
| `msps-direction-regionale-dakhla-oued-ed-dahab` | Direction Régionale Dakhla-Oued Ed-Dahab — couleur | pdf, png, svg |
| `msps-direction-regionale-dakhla-oued-ed-dahab-nb` | Direction Régionale Dakhla-Oued Ed-Dahab N&B — noir & blanc (gris assombri, gamma 1.8) | pdf, png, svg |

### chu-marrakech

| id | description | formats |
|---|---|---|
| `chu-mohammed-vi-embleme` | CHU Mohammed VI Marrakech — palmier + nom (vertical, grand) | png |
| `chu-mohammed-vi-paysage` | CHU Mohammed VI — palmier + nom ar/fr (horizontal) | png |
| `chu-mohammed-vi-entete-msps` | Bandeau Royaume + MSPS + CHU Mohammed VI (ar/fr, très large) | png |
| `chu-mohammed-vi-portrait` | CHU Mohammed VI — version portrait (petite, 180 px) | png |
| `hopital-ibn-tofail-entete` | En-tête Hôpital Ibn Tofail (CHU Mohammed VI) | png |
| `radiologie-ibn-tofail-hit` | Service Imagerie Médicale HIT (Ibn Tofail) — petit, 192 px | png |

### fmpm-uca

| id | description | formats |
|---|---|---|
| `fmpm-uca-couleur` | FMPM + UCA (palmes cuivre + texte ar/fr, horizontal) | png |
| `fmpm-texte-bleu` | FMPM texte seul ar/fr en bleu | png |
| `fmpm-uca-encadre` | FMPM + UCA avec cadre arrondi (petit, 339 px) | png |
| `fmpm-nouveau-logo` | FMPM + UCA, nouvelle version vectorielle (palmes cuivre, MARRAKECH, séparateur vertical, texte ar/fr) | pdf, png, svg |
| `fmpm-palmes-texte-bleu-cartouche-gris` | FMPM + UCA : palmes cuivre, MARRAKECH, texte ar/fr bleu dans un cartouche gris clair à barre verticale bleue | png |
| `uca-universite-cadi-ayyad` | Université Cadi Ayyad Marrakech — vectoriel | pdf, png, svg |

### international

| id | description | formats |
|---|---|---|
| `oms-fr` | OMS — Organisation mondiale de la Santé (français) | png, svg |
| `who-en` | WHO — World Health Organization (anglais) — vectoriel | pdf, png, svg |

### organismes-sante

| id | description | formats |
|---|---|---|
| `ordre-medecins-embleme` | Conseil National de l'Ordre des Médecins — emblème doré — vectoriel | pdf, png, svg |
| `ordre-medecins-embleme-cnom` | Conseil National de l'Ordre des Médecins — emblème actuel (légende « الهيئة الوطنية للطبيبات والأطباء ») — vectoriel | pdf, png, svg |
| `ordre-medecins-bandeau` | Ordre National des Médecins — bandeau ar/tifinagh/fr + emblème | png |
| `onmd-embleme` | Ordre National des Médecins Dentistes (ONMD) — emblème rond rouge/vert — vectoriel (vector.ma) | pdf, png, svg |
| `onmd-embleme-turquoise` | ONMD — emblème rond monochrome turquoise — vectorisé (tracé) | pdf, png, svg |
| `onmd-badge-fr` | ONMD — badge rond, légende française | png |
| `onmd-entete-trilingue` | ONMD — en-tête horizontal fr/en · emblème · ar/tifinagh | png |
| `croissant-rouge-marocain` | Croissant-Rouge Marocain — vectoriel | pdf, png, svg |
| `ligue-lutte-tuberculose` | Ligue Marocaine de Lutte contre la Tuberculose — vectoriel | pdf, png, svg |
| `cts-centre-transfusion-sanguine` | Centre (Régional) de Transfusion Sanguine — générique, sans nom de ville — vectoriel | pdf, png, svg |
| `cts-errachidia` | Centre Régional de Transfusion Sanguine Errachidia — vectoriel | pdf, png, svg |
| `fondation-mohammed-v` | Fondation Mohammed V pour la Solidarité — vectoriel | pdf, png, svg |

### militaire

| id | description | formats |
|---|---|---|
| `far-forces-armees-royales` | Forces Armées Royales (écusson) — vectoriel | pdf, png, svg |
| `hopital-militaire-marrakech` | Hôpital Militaire Marrakech — écusson + texte | png |
| `hopital-militaire-marrakech-v2` | Hôpital Militaire Marrakech — variante (écusson avec anneaux) | png |
| `hopital-militaire-marrakech-badge-avicenne` | Hôpital Militaire Avicenne Marrakech — badge rond bilingue (écusson à caducée) ; anneau et textes redessinés en vectoriel, écusson vectorisé (tracé) depuis une photo d’écran, six inscriptions arabes recomposées en vectoriel (texte confirmé par l’utilisateur) | pdf, png, svg |
| `hopital-militaire-marrakech-ecusson-caducee` | Hôpital Militaire Avicenne Marrakech — écusson jaune à caducée seul ; vectorisé (tracé) depuis une photo d’écran, six inscriptions arabes recomposées en vectoriel (texte confirmé par l’utilisateur) | pdf, png, svg |

### autres

| id | description | formats |
|---|---|---|
| `faculte-pharmacie-paris-saclay` | Faculté de Pharmacie — Université Paris-Saclay | png, svg |
| `banque-populaire` | Banque Populaire du Maroc — vectoriel | pdf, png, svg |
| `ministere-transition-numerique` | Ministère de la Transition numérique et de la Réforme de l'Administration (en-tête) | png, svg |
| `ministere-jeunesse-culture-communication` | Ministère de la Jeunesse, de la Culture et de la Communication (blanc, pour fond sombre) | png, svg |
| `pharmacie-enseigne` | Enseigne « PHARMACIE » — panneau vert, texte blanc, filet blanc et cadre noir — vectorisé (tracé) | pdf, png, svg |
| `croissant-croix-sante` | Symbole santé / secours générique : croissant + croix rouges (#be1e2d) — vectoriel (géométrie reconstruite : 2 cercles + 2 rectangles). Ne pas confondre avec le logo du Croissant-Rouge Marocain | pdf, png, svg |

### region-marrakech-safi

| id | description | formats |
|---|---|---|
| `region-marrakech-safi-embleme` | Région Marrakech-Safi — emblème (rosace bleue/orange) seul | png |
| `region-marrakech-safi-vertical` | Région Marrakech-Safi — emblème + « جهة مراكش أسفي / Région Marrakech Safi » dessous | png |
| `region-marrakech-safi-horizontal` | Région Marrakech-Safi — texte ar/tifinagh/fr + emblème à droite (petit, 297 px) | png |
| `drapeau-region-marrakech-safi` | Drapeau de la Région Marrakech-Safi — vectoriel | pdf, png, svg |
| `armoiries-ville-marrakech` | Grandes armoiries de la ville de Marrakech (couronne, Koutoubia) — vectoriel | pdf, png, svg |

### associations

| id | description | formats |
|---|---|---|
| `almoquim-association-medecins-residents-marrakech` | ALMOQUIM (المقيم) — Association des Médecins Résidents de Marrakech — badge rond vectoriel : illustration et textes tracés, anneaux en cercles exacts, rosace marocaine redessinée en traits continus sur la géométrie mesurée de l'original | pdf, png, svg |
| `amima-association-medecins-internes-marrakech` | A.M.I.M.A — Association des Médecins Internes de Marrakech (جمعية الأطباء الداخليين بمراكش) — badge rond — vectorisé (tracé depuis JPG 447 agrandi ×4) ; couleurs aplaties | pdf, png, svg |
| `amima-entete-horizontal` | A.M.I.M.A — en-tête horizontal : badge rond + nom en arabe (جمعية الأطباء الداخليين بمراكش), filet rouge, nom en français (Association des Médecins Internes de Marrakech) — reconstruit en vectoriel d’après un communiqué (déc. 2026) : polices Noto Kufi Arabic et Dosis | pdf, png, svg |

## Contribuer

Logos manquants → voir [`to-add.md`](to-add.md). Après ajout d'un fichier : mettre à jour `assets/catalogue.json` et les tableaux de `SKILL.md` / `README.md`, puis lancer `./build.sh` (régénère `catalogue.png` et signale tout écart).

## Avertissement

Les logos, armoiries et emblèmes restent la propriété de leurs organismes respectifs. Ce dépôt est un outil personnel ; leur usage doit respecter les règles de chaque institution.
