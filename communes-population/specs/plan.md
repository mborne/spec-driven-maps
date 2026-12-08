# Plan technique – communes-population

## Données

| Élément | Choix |
|---|---|
| Source | GeoParquet BD TOPO® via le service « chunk » de la Géoplateforme : `https://data.geopf.fr/chunk/telechargement/download/BDTOPO_PQT/BDTOPO_TOUSTHEMES_3-5_GEOPARQUET_WGS84G_FRA_2026-09-15/commune.parquet` (~296 Mo, France entière, EPSG:4326) |
| Filtre | France métropolitaine : `code_insee_du_departement` ∈ départements 01–95, 2A, 2B (métropole + Corse) |
| Propriétés | `code_insee`, `nom_officiel`, `population`, `superficie_cadastrale` (ha), `date_du_recensement`, géométrie |

## Traitement (`scripts/fetch_data.py`)

- Téléchargement de `commune.parquet` (intermédiaire non versionné, `.gitignore`) puis filtrage avec DuckDB : sélection des communes de métropole, calcul de `densite = population / (NULLIF(superficie_cadastrale,0) / 100)` en hab/km² arrondie à 0,1 (superficie Insee, cohérente avec les densités publiées ; `NULLIF` car quelques communes ont une superficie cadastrale nulle).
- Export GeoJSON EPSG:4326, coordonnées arrondies à 4 décimales (~11 m).
- Sortie : `data/communes-metropole-brut.geojson` (~397 Mo), intermédiaire non versionné.

## Simplification (`scripts/simplify.sh`)

Avec [mapshaper](https://mborne.github.io/outils/mapshaper/) (`npx mapshaper`, Node.js requis) :

```bash
mapshaper data/communes-metropole-brut.geojson -clean -simplify 0.05% keep-shapes -o precision=0.0001 format=geojson data/communes-metropole.geojson
```

- `-clean` répare la topologie ; `-simplify 0.05%` (Visvalingam) conserve 0,05 % des sommets ; `keep-shapes` évite la disparition des petites communes ; mapshaper travaille sur la topologie partagée (pas de trou ni chevauchement).
- Itération réalisée sur `<p>` (1 % → 16,1 Mo ; 0,5 % → 14,1 Mo ; 0,1 % → 12,5 Mo ; 0,05 % → 12,4 Mo) : la taille est dominée par les propriétés (~5,5 Mo pour 34 746 communes), le GeoJSON non compressé ne peut donc pas passer sous 2 Mo. Retenu : 0,05 %, fidèle à l'échelle nationale, servi en **gzip (~2 Mo)** décompressé à la volée (`DecompressionStream`) dans `index.html`.
- Sortie : `data/communes-metropole.geojson` (+ `.gz`), versionnée pour la reproductibilité.

## Symbologie

Choroplèthe en classes fixes adaptées à une distribution très asymétrique (classes inspirées de `commune-doubs`, à affiner sur la distribution nationale) :

| Classe (hab/km²) | Couleur |
|---|---|
| < 25 | `#ffffb2` |
| 25 – 50 | `#fed976` |
| 50 – 100 | `#feb24c` |
| 100 – 250 | `#fd8d3c` |
| 250 – 500 | `#fc4e2a` |
| 500 – 1000 | `#e31a1c` |
| ≥ 1000 | `#b10026` |

Opacité de remplissage 0,75, contours blancs de 0,5 px. Les couches sont insérées sous les libellés du fond.

## Rendu

- MapLibre GL JS v5 (CDN jsdelivr), un seul fichier `index.html`.
- Fond : Plan IGN vecteur en niveaux de gris (style officiel `gris`), `https://data.geopf.fr/annexes/ressources/vectorTiles/styles/PLAN.IGN/gris.json`.
- Vue initiale : emprise de la France métropolitaine `[[-5.3, 41.3], [9.7, 51.2]]`.
- Chargement : message « Chargement des communes… » centré sur la carte (`role="status"`), masqué une fois le GeoJSON (gzip ~2 Mo, décompressé via `DecompressionStream`, repli sur le GeoJSON plain) chargé dans la source `communes` ; remplacé par un message d'échec en cas d'erreur.
- Pied de carte « GitHub / Mentions légales » : liens vers le README de la carte dans le dépôt (`https://github.com/mborne/spec-driven-maps/tree/main/communes-population#readme`) et vers `https://mborne.github.io/mentions-legales/`, centré en bas de carte, séparé des attributions (convention commune). Les sources restent dans le contrôle d'attribution MapLibre, en bas à droite.

## Hébergement

GitHub Pages depuis la racine du dépôt. La carte est servie sous `/<depot>/communes-population/`. Tous les chemins sont relatifs.
