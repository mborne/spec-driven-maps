# AGENTS.md — spec-driven-maps

Ce fichier guide les assistants de codage (Claude Code, Vibe, etc.) travaillant sur ce dépôt.

## Projet

**EXPERIMENTATION** — [Specification-Driven Development (SDD)](https://github.com/github/spec-kit/blob/main/spec-driven.md) appliqué à la production de cartes statiques avec des assistants de codage et des connecteurs d'accès aux données (ex. [MCP geocontext](https://github.com/ignfab/geocontext)).

## Structure

- Chaque carte = un dossier à la racine (ex. `montmorillon-bdtopo-3d/`, `vignobles/`).
- Chaque dossier est un **site statique** hébergé sur GitHub Pages.
- Chaque dossier contient :
  - `README.md` — description de la carte et méthode de création ;
  - `specs/spec.md` — **quoi et pourquoi** (demande, objectif, public, critères d'acceptation) ;
  - `specs/plan.md` — **comment** (sources de données, traitements, symbologie, rendu) ;
  - `specs/tasks.md` — tâches de réalisation.

## Conventions communes

- **Pied de carte** : « GitHub / Mentions légales » centré en bas de la carte, séparé des attributions des sources (contrôle d'attribution MapLibre, en bas à droite) :
  - « GitHub » → `https://github.com/mborne/spec-driven-maps/tree/main/<dossier>#readme` ;
  - « Mentions légales » → <https://mborne.github.io/mentions-legales/>.

## Skills disponibles (`.agents/skills/`)

Utiliser ces skills quand la tâche correspond à leur description :

| Skill | Quand l'utiliser |
|---|---|
| [`bdtopo-parquet`](.agents/skills/bdtopo-parquet/SKILL.md) | Lister, télécharger ou interroger les couches BD TOPO® en GeoParquet / FlatGeoBuf via le service « chunk » de la Géoplateforme (`data.geopf.fr/chunk/telechargement`), ou trouver l'équivalent GeoParquet d'une couche WFS `BDTOPO_V3:<nom>` (ex. `batiment.parquet`). |
| [`geopf-wfs-download`](.agents/skills/geopf-wfs-download/SKILL.md) | Télécharger ou exporter des couches WFS de la Géoplateforme (BD TOPO, ADMIN EXPRESS, cadastre) vers GeoJSON, GeoPackage, Shapefile, GeoParquet, GML, etc. avec **ogr2ogr** depuis `https://data.geopf.fr/wfs/ows`. |
| [`mapshaper-simplify`](.agents/skills/mapshaper-simplify/SKILL.md) | Simplifier des limites de polygones avec **Mapshaper** en préservant la topologie partagée (réduire les sommets / la taille avant cartographie ou jointure de statistiques). |

Les skills sont référencés dans [`skills-lock.json`](skills-lock.json) (source : dépôt `ignfab/geoskills`).
