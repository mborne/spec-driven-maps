#!/bin/sh
# Simplifie le GeoJSON brut des communes de France métropolitaine avec mapshaper.
# 0.05% des sommets conservés (Visvalingham) : tracé fidèle à l'échelle nationale,
# topologie partagée préservée (pas de trou ni chevauchement entre communes).
# Résultat : data/communes-metropole.geojson (~12 Mo) et .gz (~2 Mo).
# Le GeoJSON plain de 34 746 communes ne peut pas passer sous 2 Mo non compressé
# (les seules propriétés pèsent ~5,5 Mo) : la carte charge la version .gz.
set -e
cd "$(dirname "$0")/.."
NODE_OPTIONS=--max-old-space-size=16000 npx -y mapshaper@0.6.66 \
  data/communes-metropole-brut.geojson \
  -clean -simplify 0.05% keep-shapes \
  -o precision=0.0001 format=geojson data/communes-metropole.geojson
gzip -9 -k data/communes-metropole.geojson
