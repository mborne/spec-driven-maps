# Spécification – Communes de France métropolitaine en géométrie simplifiée

## Demande initiale

> Produire une carte des communes de France métropolitaine à partir de `commune.parquet` (BD TOPO® GeoParquet), avec une géométrie simplifiée produisant un GeoJSON de moins de 2 Mo, sur fond Plan IGN en niveaux de gris.

## Objectif

Démontrer qu'une géométrie de communes France métropolitaine simplifiée (sans trou ni chevauchement entre communes voisines) peut être servie en moins de 2 Mo (GeoJSON compressé en gzip) et affichée rapidement dans une carte web MapLibre, avec une choroplèthe de population.

## Public

Grand public et agents souhaitant une lecture rapide du peuplement de la France métropolitaine à l'échelle communale.

## Contenu

- Toutes les communes de France métropolitaine (métropole + Corse, ~34 800 communes) issues de `commune.parquet` (édition BD TOPO la plus récente).
- Propriétés conservées : `code_insee`, `nom_officiel`, `population`, `superficie_cadastrale` (ha), `date_du_recensement`.
- Densité de population en habitants par km² (population municipale Insee / superficie cadastrale), représentée en choroplèthe.
- Un fond de carte Plan IGN en niveaux de gris pour se repérer sans concurrencer la symbologie.

## Critères d'acceptation

- [ ] Les données servies à la carte pèsent moins de 2 Mo (`communes-metropole.geojson.gz` ≈ 2 Mo ; le GeoJSON non compressé de 34 746 communes ne peut pas passer sous 2 Mo, les seules propriétés pesant ~5,5 Mo).
- [ ] Toutes les communes de France métropolitaine sont présentes.
- [ ] La couleur de chaque commune dépend de sa densité (classes lisibles, rampe séquentielle) avec une légende indiquant les classes et l'unité.
- [ ] Un clic sur une commune affiche son nom, son code INSEE, sa population, sa superficie et sa densité.
- [ ] Un message informe du chargement en cours des données, puis disparaît une fois les communes affichées (ou signale un échec).
- [ ] Les contours simplifiés ne présentent ni trou ni chevauchement entre communes voisines.
- [ ] Les sources sont attribuées (IGN BD TOPO®, Insee).
- [ ] Le pied de carte « GitHub / Mentions légales » est centré en bas de carte, séparé des attributions des sources (contrôle d'attribution MapLibre, en bas à droite).
- [ ] La carte est utilisable sur mobile.
- [ ] La carte est un site statique publiable sur GitHub Pages (aucun serveur applicatif).
