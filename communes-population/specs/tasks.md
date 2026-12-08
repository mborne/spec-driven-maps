# Tâches – communes-population

- [x] Créer l'arborescence et rédiger les specs (`spec.md`, `plan.md`, `tasks.md`)
- [x] Télécharger `commune.parquet` et filtrer la France métropolitaine (`scripts/fetch_data.py`) → `data/communes-metropole-brut.geojson` (34 746 communes)
- [x] Simplifier avec mapshaper (`scripts/simplify.sh`, 0,05 % keep-shapes) → `data/communes-metropole.geojson` (12,4 Mo) + `.gz` (2,0 Mo)
- [x] Écrire `index.html` (fond Plan IGN gris, choroplèthe, légende, popup, chargement gzip, pied de carte)
- [x] Rédiger le `README.md` de la carte
- [x] Tester localement : `python3 -m http.server -d communes-population 8000`
- [ ] Vérifier les critères d'acceptation de `spec.md` dans un navigateur
- [x] Ajouter la carte au tableau du README racine
- [ ] Publier sur GitHub Pages
