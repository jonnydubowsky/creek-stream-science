#!/usr/bin/env python3
"""Generate a synthetic Creek / Norwalk River riparian watershed scenario.

Everything produced here is SYNTHETIC sample data for a classroom and field-test
demo. No real satellite scene, field sheet or municipal record is used.
Cell values imitate the shape of Sentinel-2 L2A surface reflectance bands
(green B03, red B04, nir B08, swir22 B12) and the Scene Classification Layer
(SCL), stored as integers scaled by 10000 like the real product.
"""
import json, os, random, hashlib

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
random.seed(20261224)

COLS, ROWS = 30, 20
RES_M = 20.0            # synthetic 20 m grid
ORIGIN_LON, ORIGIN_LAT = -73.4300, 41.1320
DLAT = RES_M / 111_320.0
import math
DLON = RES_M / (111_320.0 * math.cos(math.radians(ORIGIN_LAT)))

def cell_polygon(r, c):
    lon0 = ORIGIN_LON + c * DLON
    lat0 = ORIGIN_LAT - r * DLAT
    lon1, lat1 = lon0 + DLON, lat0 - DLAT
    return [[round(lon0, 7), round(lat0, 7)], [round(lon1, 7), round(lat0, 7)],
            [round(lon1, 7), round(lat1, 7)], [round(lon0, 7), round(lat1, 7)],
            [round(lon0, 7), round(lat0, 7)]]

def river_col(r):
    # river meanders gently down the grid
    return 14 + int(round(2.5 * math.sin(r / 3.1)))

def band(mean, spread=250):
    return int(mean + random.uniform(-spread, spread))

def forest_bands():
    return {"green": band(700), "red": band(450), "nir": band(3600), "swir22": band(1100)}

def cleared_bands():
    return {"green": band(1100), "red": band(1500), "nir": band(2300), "swir22": band(2400)}

def partial_bands():
    return {"green": band(900), "red": band(1050), "nir": band(2250), "swir22": band(1850)}

def water_bands():
    return {"green": band(900), "red": band(500), "nir": band(350), "swir22": band(200)}

def build_frame(year, followup):
    cells = []
    for r in range(ROWS):
        rc = river_col(r)
        for c in range(COLS):
            d = abs(c - rc)
            scl = 4  # vegetation
            if d == 0:
                b = water_bands(); scl = 6
            else:
                b = forest_bands()
            if followup:
                # Clearing A: riparian clearing in the middle sub-basin (rows 8-11, east bank)
                if 8 <= r <= 11 and rc + 1 <= c <= rc + 3:
                    b = cleared_bands(); scl = 5
                # Clearing B: upland clearing in the lower sub-basin, outside the buffer
                if 15 <= r <= 17 and c >= 25:
                    b = cleared_bands(); scl = 5
                # Thinning C: partial canopy loss on the west bank, upper sub-basin
                if 2 <= r <= 4 and rc - 2 <= c <= rc - 1:
                    b = partial_bands(); scl = 4
                # Cloud over part of the lower sub-basin (rows 13-14, cols 2-6)
                if 13 <= r <= 14 and 2 <= c <= 6:
                    scl = 9
                # Two isolated single-cell drops (speckle) that the component filter should remove
                if (r, c) in ((5, 4), (18, 8)):
                    b = cleared_bands(); scl = 5
                # Cloud shadow on one upper-basin cell
                if r == 6 and c == 22:
                    scl = 3
            cells.append({"row": r, "col": c, "scl": scl, **b})
    return {"frame_id": f"synthetic-s2-{year}", "year": year,
            "acquired_window": f"{year}-07-01/{year}-08-31",
            "sensor": "synthetic Sentinel-2 L2A-like composite",
            "reflectance_scale": 10000, "cols": COLS, "rows": ROWS,
            "resolution_m": RES_M, "crs": "EPSG:4326", "cells": cells}

def rect_feature(fid, props, r0, r1, c0, c1):
    lon0 = ORIGIN_LON + c0 * DLON; lon1 = ORIGIN_LON + (c1 + 1) * DLON
    lat0 = ORIGIN_LAT - r0 * DLAT; lat1 = ORIGIN_LAT - (r1 + 1) * DLAT
    ring = [[lon0, lat0], [lon1, lat0], [lon1, lat1], [lon0, lat1], [lon0, lat0]]
    return {"type": "Feature", "id": fid, "properties": {"id": fid, **props},
            "geometry": {"type": "Polygon", "coordinates": [[[round(x, 7), round(y, 7)] for x, y in ring]]}}

def buffer_feature():
    # riparian buffer: cells within 2 columns (40 m) of the river, built as merged cell polygons
    polys = []
    for r in range(ROWS):
        rc = river_col(r)
        for c in range(max(0, rc - 2), min(COLS, rc + 3)):
            if c == rc:
                continue
            polys.append([cell_polygon(r, c)])
    return {"type": "Feature", "id": "RB-30", "properties": {
        "id": "RB-30", "name": "Riparian buffer within 40 m of the channel (synthetic)",
        "buffer_width_m": 40, "crs": "EPSG:4326"},
        "geometry": {"type": "MultiPolygon", "coordinates": polys}}

def main():
    os.makedirs(OUT, exist_ok=True)
    frames = {"baseline": build_frame(2019, False), "followup": build_frame(2025, True)}
    for k, f in frames.items():
        with open(os.path.join(OUT, f"canopy_{k}_{f['year']}.json"), "w") as fh:
            json.dump(f, fh, separators=(",", ":"))
    subs = {"type": "FeatureCollection", "name": "synthetic_sub_basins", "crs_note": "EPSG:4326",
            "features": [
                rect_feature("SB-UP", {"name": "Upper Norwalk River sub-basin (synthetic)", "order": 1}, 0, 6, 0, COLS - 1),
                rect_feature("SB-MID", {"name": "Middle Norwalk River sub-basin (synthetic)", "order": 2}, 7, 13, 0, COLS - 1),
                rect_feature("SB-LOW", {"name": "Lower Norwalk River sub-basin (synthetic)", "order": 3}, 14, 19, 0, COLS - 1)]}
    with open(os.path.join(OUT, "sub_basins.geojson"), "w") as fh:
        json.dump(subs, fh)
    buf = {"type": "FeatureCollection", "name": "synthetic_riparian_buffer", "crs_note": "EPSG:4326",
           "features": [buffer_feature()]}
    with open(os.path.join(OUT, "riparian_buffer.geojson"), "w") as fh:
        json.dump(buf, fh)
    reviews = [
        {"review_id": "RV-001", "target": "patch:SB-MID:A", "decision": "confirmed",
         "reviewer_role": "reviewing teacher (role only)", "reviewed_at": "2026-10-20T15:00:00Z",
         "evidence": "Classroom field walk found cut stumps and bare soil inside the buffer."},
        {"review_id": "RV-002", "target": "patch:SB-LOW:A", "decision": "confirmed",
         "reviewer_role": "reviewing scientist (role only)", "reviewed_at": "2026-10-21T15:00:00Z",
         "evidence": "Municipal aerial photo from 2025 shows a cleared lot."},
        {"review_id": "RV-003", "target": "patch:SB-UP:A", "decision": "held",
         "reviewer_role": "reviewing teacher (role only)", "reviewed_at": "2026-10-22T15:00:00Z",
         "evidence": "Partial loss could be seasonal; revisit planned for next summer window."}]
    with open(os.path.join(OUT, "reviews.json"), "w") as fh:
        json.dump(reviews, fh, indent=1)
    print("wrote synthetic data to", os.path.abspath(OUT))

if __name__ == "__main__":
    main()
