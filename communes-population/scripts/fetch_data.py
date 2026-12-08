#!/usr/bin/env python3
"""Télécharge commune.parquet (BD TOPO GeoParquet) et exporte le GeoJSON brut
de la France métropolitaine (EPSG:4326, coordonnées arrondies à 4 décimales).

Usage : PYTHONPATH=<env duckdb> python3 scripts/fetch_data.py
"""
import json
import os
import urllib.request

import duckdb

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(BASE, "data")
PARQUET = os.path.join(DATA, "commune.parquet")
URL = (
    "https://data.geopf.fr/chunk/telechargement/download/BDTOPO_PQT/"
    "BDTOPO_TOUSTHEMES_3-5_GEOPARQUET_WGS84G_FRA_2026-09-15/commune.parquet"
)
OUT = os.path.join(DATA, "communes-metropole-brut.geojson")

# Départements de France métropolitaine + Corse
DEPTS_METRO = [f"{i:02d}" for i in range(1, 96)] + ["2A", "2B"]


def main():
    os.makedirs(DATA, exist_ok=True)
    if not os.path.exists(PARQUET):
        print(f"Téléchargement de {URL} ...")
        urllib.request.urlretrieve(URL, PARQUET)
    print(f"{PARQUET} : {os.path.getsize(PARQUET) / 1e6:.0f} Mo", flush=True)

    con = duckdb.connect()
    con.execute("INSTALL spatial; LOAD spatial;")

    depts = ", ".join(f"'{d}'" for d in DEPTS_METRO)
    rows = con.execute(f"""
        SELECT
            code_insee,
            nom_officiel,
            population,
            superficie_cadastrale,
            CAST(date_du_recensement AS VARCHAR) AS date_du_recensement,
            round(population / (NULLIF(superficie_cadastrale, 0) / 100.0), 1) AS densite,
            ST_AsGeoJSON(ST_ReducePrecision(geom, 0.0001)) AS geom_json
        FROM read_parquet('{PARQUET}')
        WHERE code_insee_du_departement IN ({depts})
        ORDER BY code_insee
    """).fetchall()
    print(f"{len(rows)} communes de France métropolitaine", flush=True)

    features = [
        {
            "type": "Feature",
            "properties": {
                "code_insee": r[0],
                "nom_officiel": r[1],
                "population": r[2],
                "superficie_cadastrale": r[3],
                "date_du_recensement": r[4],
                "densite": r[5],
            },
            "geometry": json.loads(r[6]),
        }
        for r in rows
    ]
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(
            {"type": "FeatureCollection", "features": features},
            f, ensure_ascii=False, separators=(",", ":"),
        )
    print(f"{OUT} : {os.path.getsize(OUT) / 1e6:.1f} Mo", flush=True)


if __name__ == "__main__":
    main()
