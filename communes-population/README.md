# communes-population

Carte web de la **densité de population des communes de France métropolitaine** (~34 700 communes), en habitants par km², à partir d'une géométrie simplifiée.

## La carte

- 34 746 communes de France métropolitaine colorées selon 7 classes de densité (de < 25 à ≥ 1000 hab/km²).
- Géométrie simplifiée avec mapshaper (0,05 % des sommets conservés, topologie partagée préservée) : `data/communes-metropole.geojson` (~12 Mo), servi en gzip (~2 Mo) et décompressé à la volée dans le navigateur.
- Un message indique le chargement en cours des communes.
- Un clic sur une commune affiche son nom, code INSEE, population, superficie, densité et année de recensement.
- Fond Plan IGN vecteur en niveaux de gris, rendu MapLibre GL JS.
- Sources : © IGN – BD TOPO® (`commune.parquet`, édition 2026-09-15), population municipale Insee.
- « [GitHub](https://github.com/mborne/spec-driven-maps/tree/main/communes-population#readme) / [Mentions légales](https://mborne.github.io/mentions-legales/) » centré en bas de carte, séparé des attributions.

## Méthode

Code généré avec **VS Code + Mistral Vibe** (extension `mistralai.mistral-vibe-code` 1.30.0), modèle **`mistral-medium-3-5`**.

1. **Demande** : voir [specs/spec.md](specs/spec.md) (demande initiale et critères d'acceptation).
2. **Plan** : voir [specs/plan.md](specs/plan.md) (source GeoParquet, traitement, symbologie, rendu).
3. **Tâches** : voir [specs/tasks.md](specs/tasks.md).
4. **Implémentation** :
   - [scripts/fetch_data.py](scripts/fetch_data.py) télécharge `commune.parquet` (BD TOPO® GeoParquet, service « chunk » de la Géoplateforme), filtre la France métropolitaine et calcule la densité (`data/communes-metropole-brut.geojson`, non versionné) ;
   - [scripts/simplify.sh](scripts/simplify.sh) simplifie les contours avec [mapshaper](https://mborne.github.io/outils/mapshaper/) et produit [data/communes-metropole.geojson](data/communes-metropole.geojson) (+ version `.gz`) ;
   - [index.html](index.html) affiche la carte.

## Régénérer les données

```bash
PYTHONPATH=<env-avec-duckdb> python3 scripts/fetch_data.py   # nécessite le paquet Python duckdb
bash scripts/simplify.sh                                       # nécessite Node.js (npx)
```

## Tester en local

```bash
python3 -m http.server -d communes-population 8000
# puis ouvrir http://localhost:8000/
```
