# Logos à ajouter

Sources habituelles (dans cet ordre) : site officiel de l'organisme → [vector.ma](https://vector.ma/) → [seeklogo.com](https://seeklogo.com/) → Wikimedia Commons.

| ✓ | Prio | Élément | Variantes voulues | Remarque |
|---|---|---|---|---|
| [ ] | moyenne | ammps | logo officiel (vectoriel) | Agence Marocaine des Médicaments et des Produits de Santé, qui a repris les missions de la DMP (loi 10-22). |
| [ ] | basse | ordre-medecins | emblème couronné avec « المملكة المغربية » sur la couronne, étoile verte, sans « طبيب » | Vu en JPG 447 px seulement (trop petit) — chercher une version ≥ 1000 px ou vectorielle. |

## Fait

| ✓ | Prio | Élément | Variantes | Remarque |
|---|---|---|---|---|
| [x] | — | ministere-sante | `msps-entete-trilingue-centre` (+ N&B `msps-entete-trilingue-centre-nb`) | Source : scan d'un en-tête officiel MSPS, reconstruit en vectoriel (texte vectorisé, armoiries vectorielles) ; N&B générée par `scripts/nb_svg.py` (gamma 1.8). Ajouté le 2026-12-06. |
| [x] | — | msps-direction-regionale | `msps-direction-regionale-<region>` × 12 régions (+ N&B `-nb`) | Mise en page d'après l'en-tête officiel de la DR Béni Mellal-Khénifra ; généré par `outils/entete_direction_regionale.py` (texte vectorisé, polices OFL). Ajouté le 2026-12-09. |
| [x] | — | ordre-medecins-dentistes | `onmd-embleme` (SVG vector.ma), `onmd-embleme-turquoise` (vectorisé), `onmd-badge-fr`, `onmd-entete-trilingue` | Source : images fournies par l'utilisateur ; emblèmes ronds vectorisés (tracé). Ajouté le 2026-12-16. Manque : version vectorielle officielle du badge à légende française. |
| [x] | — | ordre-medecins | `ordre-medecins-embleme-cnom` (vectoriel vector.ma) ; `ordre-medecins-bandeau` remplacé par une copie plus nette (881×122) | Ajouté le 2026-12-16. |
| [x] | — | dmp, pharmacie, symbole-croissant-croix | `dmp-direction-medicament-pharmacie`, `pharmacie-enseigne` (vectorisés), `croissant-croix-sante` (géométrie reconstruite) | Images fournies par l'utilisateur. Ajouté le 2026-12-16. |
| [x] | — | amima | `amima-entete-horizontal` | En-tête horizontal ar/fr, reconstruit en vectoriel d’après un communiqué scanné (pas le fichier original de l’association). Ajouté le 2026-12-24. |
| [x] | — | ministere-sante | `msps-drh-entete` | Repris de la skill installée (absent du dépôt), avec polices et scripts. Ajouté le 2026-12-24. |
| [x] | — | ministere-sante | `msps-maroc` (+ N&B `msps-maroc-nb`) | Source : image d’en-tête (350 px) d’une liste officielle MSPS en PDF, reconstruite en vectoriel par `scripts/entete_msps_drh.py --msps-maroc` ; N&B par `scripts/nb_svg.py` (gamma 1.8). Ajouté le 2026-12-27. |
