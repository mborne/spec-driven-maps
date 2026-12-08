---
name: bdtopo-parquet
description: Accès aux fichiers GeoParquet de la BD TOPO® via le service de
  téléchargement "chunk" de la Géoplateforme
  (https://data.geopf.fr/chunk/telechargement). Utiliser ce skill quand
  l'utilisateur veut lister, télécharger ou interroger les couches BD TOPO en
  GeoParquet ou FlatGeoBuf, ou cherche l'équivalent GeoParquet d'une couche WFS
  BDTOPO_V3 (ex. BDTOPO_V3:batiment → batiment.parquet).
---
# BD TOPO® GeoParquet (Géoplateforme)

La BD TOPO® est distribuée en formats "cloud ready" (GeoParquet, FlatGeoBuf) via le service
de téléchargement par fichiers de la Géoplateforme. Toutes les URL suivantes acceptent
`Accept: application/json` pour renvoyer du JSON (sinon Atom XML par défaut).

## Structure du service

Trois niveaux, tous en GET :

1. **Catalogue des produits**
   `https://data.geopf.fr/chunk/telechargement/resource/BDTOPO_PQT`
   → liste les produits disponibles. Chaque `entry` a un `title` (ex.
   `BDTOPO_TOUSTHEMES_3-5_GEOPARQUET_WGS84G_FRA_2026-09-15`), une `editionDate`,
   une `zone` (`FRA` France entière) et un `format` (`GeoParquet`, `FlatGeoBuf`,
   `geoflatbuffer/sozip`). Les produits sont nommés selon le schéma
   `BDTOPO_TOUSTHEMES_<version>_<FORMAT>_WGS84G_FRA_<date édition>` ; il existe aussi
   un produit GeoParquet "GeoArrow" (`GEOPQT-GA`). Environ 3 éditions par an
   (dates du type 2026-03-15, 2026-06-15, 2026-09-15) : prendre la plus récente.

2. **Liste des fichiers d'un produit**
   `https://data.geopf.fr/chunk/telechargement/resource/BDTOPO_PQT/<produit>`
   → une `entry` par fichier, avec :
   - `link[0].href` : URL de téléchargement directe
   - `length` : taille en octets (fichiers jusqu'à ~14 Go, ex. zone_de_vegetation)
   - `content` : somme de contrôle MD5
   - `category` : CRS (EPSG:4326 / WGS84)

   Pagination : `pagesize` est fixe (10) ; parcourir avec `?page=1..pagecount`
   (`page`, `pagecount`, `totalentries` sont dans la réponse).

3. **Téléchargement direct**
   `https://data.geopf.fr/chunk/telechargement/download/BDTOPO_PQT/<produit>/<couche>.parquet`
   → un fichier par couche, France entière. Comme le nom de fichier est prévisible
   (voir équivalence WFS ci-dessous), on peut construire l'URL directement sans
   parcourir la liste.

Le service global (toutes ressources GPF, dont ADMIN EXPRESS) :
`https://data.geopf.fr/chunk/telechargement/capabilities` (25 ressources environ).

## Exemples

Catalogue en JSON :

```bash
curl -H "Accept: application/json" \
  "https://data.geopf.fr/chunk/telechargement/resource/BDTOPO_PQT"
```

Téléchargement d'une couche :

```bash
curl -O "https://data.geopf.fr/chunk/telechargement/download/BDTOPO_PQT/BDTOPO_TOUSTHEMES_3-5_GEOPARQUET_WGS84G_FRA_2026-09-15/batiment.parquet"
```

Interrogation distante sans tout télécharger (DuckDB, lecture par plages HTTP) :

```sql
INSTALL httpfs; LOAD httpfs;
SELECT * FROM read_parquet('https://data.geopf.fr/chunk/telechargement/download/BDTOPO_PQT/BDTOPO_TOUSTHEMES_3-5_GEOPARQUET_WGS84G_FRA_2026-09-15/batiment.parquet')
LIMIT 10;
```

En Python (geopandas + pyarrow) :

```python
import geopandas as gpd
url = "https://data.geopf.fr/chunk/telechargement/download/BDTOPO_PQT/BDTOPO_TOUSTHEMES_3-5_GEOPARQUET_WGS84G_FRA_2026-09-15/batiment.parquet"
gdf = gpd.read_parquet(url)  # géométries en WGS84 (EPSG:4326)
```

## Équivalence avec les couches WFS BDTOPO_V3

Chaque couche WFS `BDTOPO_V3:<nom>` (ex. `BDTOPO_V3:batiment`) a un équivalent
GeoParquet : le fichier `<nom>.parquet` dans le produit `TOUSTHEMES` (même nom,
minuscules, un fichier par couche). Exemples :

| Couche WFS BDTOPO_V3 | Fichier GeoParquet |
| --- | --- |
| BDTOPO_V3:batiment | batiment.parquet (~7,4 Go) |
| BDTOPO_V3:troncon_de_route | troncon_de_route.parquet (~3,9 Go) |
| BDTOPO_V3:commune | commune.parquet (~296 Mo) |
| BDTOPO_V3:zone_de_vegetation | zone_de_vegetation.parquet (~14 Go) |

Le produit contient aussi des tables supplémentaires sans couche WFS directe :
`adresse_ban.parquet` (adresses de la BAN), `batiment_rnb_lien_bdtopo.parquet`
(liaison bâtiments ↔ Référentiel National des Bâtiments). Les tables de liaison du
modèle BD TOPO (ex. `lien_adresse_vers_bdtopo.parquet`) sont également présentes.

La liste complète des fichiers de l'édition 2026-09-15 (59 fichiers, avec tailles
et MD5) est dans `layers.md` : la re-générer via l'API de niveau 2 si besoin.
