#!/usr/bin/env bash
# Reconstruit le site des logos et le copie à la racine du dépôt (servie par GitHub Pages).
# construire_site.py efface son dossier de sortie : on construit donc dans un dossier
# temporaire, puis on copie index.html, manifest.json, sw.js, icons/ et data/ à la racine.
# Les fichiers de data/ devenus obsolètes ne sont supprimés qu'avec --supprimer.
set -euo pipefail
cd "$(dirname "$0")/.."
TMP=$(mktemp -d); trap 'rm -rf "$TMP"' EXIT
python3 scripts/construire_site.py "$TMP/site"
obsoletes=$( (cd data 2>/dev/null && find . -type f | sort) | while read -r f; do [ -e "$TMP/site/data/$f" ] || echo "data/${f#./}"; done)
if [ -n "$obsoletes" ]; then
  echo "Fichiers obsolètes dans data/ :"; echo "$obsoletes"
  if [ "${1:-}" = "--supprimer" ]; then echo "$obsoletes" | xargs rm -f; else echo "(conservés — relancer avec --supprimer pour les effacer)"; fi
fi
cp "$TMP/site/index.html" "$TMP/site/manifest.json" "$TMP/site/sw.js" .
mkdir -p icons data && cp -r "$TMP/site/icons/." icons/ && cp -r "$TMP/site/data/." data/
grep -o 'VERSION = "[^"]*"' sw.js
