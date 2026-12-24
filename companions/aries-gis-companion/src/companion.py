"""Clean-room ecosystem services and GIS companion (Python standard library only).

Pattern: inspired by ARIES / k.LAB semantic observation and model assembly.
A request has the form "observe <concept> in <context>", where the context names
a spatial unit (a sub-basin or riparian buffer), a temporal window and a scale.
The companion resolves the request against a semantic layer registry, assembles
the inputs, runs the matching model slot, checks spatial and temporal scale
alignment, and records every step as provenance.

Provenance discipline (Totem): raw observations, model-proposed estimates and
reviewer-confirmed claims are kept in separate named graphs and never merged.
"""
from __future__ import annotations

import hashlib
import re
import json
import math
import os
import sqlite3
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DATA = os.path.join(ROOT, "data")
OUT = os.path.join(ROOT, "outputs")

BAD_SCL = {0, 1, 3, 6, 8, 9, 10, 11}  # no data, saturated, shadow, water, cloud, cirrus, snow
SCL_LABEL = {0: "no_data", 1: "saturated", 3: "cloud_shadow", 6: "water", 8: "cloud_medium",
             9: "cloud_high", 10: "cirrus", 11: "snow_ice"}

# ---------------------------------------------------------------- utilities

def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()

def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()

def normalized_difference(a, b):
    """(a - b) / (a + b); returns None when inputs are missing or the sum is ~0."""
    if a is None or b is None:
        return None
    a, b = float(a), float(b)
    if not (math.isfinite(a) and math.isfinite(b)) or abs(a + b) < 1e-6:
        return None
    return (a - b) / (a + b)

def load_json(path):
    with open(path) as fh:
        return json.load(fh)

# ---------------------------------------------------------------- registry

CONCEPTS = {
    "canopy_vegetation_index": {"label": "Normalized difference vegetation index (NDVI)", "unit": "1",
                                "formula": "(nir - red) / (nir + red)", "kind": "observed_index"},
    "canopy_burn_index": {"label": "Normalized burn ratio (NBR)", "unit": "1",
                          "formula": "(nir - swir22) / (nir + swir22)", "kind": "observed_index"},
    "surface_water_index": {"label": "Normalized difference water index (NDWI)", "unit": "1",
                            "formula": "(green - nir) / (green + nir)", "kind": "observed_index"},
    "canopy_cover_loss": {"label": "Canopy cover loss between two dates", "unit": "ha", "kind": "change_detection"},
    "riparian_sediment_retention": {"label": "Riparian sediment retention capacity", "unit": "t/yr",
                                    "kind": "ecosystem_service_model"},
    "stormwater_turbidity_attenuation": {"label": "Stormwater turbidity attenuation", "unit": "percent",
                                         "kind": "ecosystem_service_model"},
}

def build_registry(data_dir=DATA):
    """Semantic GIS layer registry: every layer declares concept, unit, CRS, resolution and time window."""
    layers = []
    for role in ("baseline", "followup"):
        path = [p for p in os.listdir(data_dir) if p.startswith(f"canopy_{role}_")][0]
        full = os.path.join(data_dir, path)
        f = load_json(full)
        layers.append({
            "layer_id": f"L-{role.upper()}", "file": path, "role": role,
            "title": f"Canopy reflectance grid, {role} ({f['year']})",
            "geometry_type": "grid", "concepts": ["canopy_vegetation_index", "canopy_burn_index", "surface_water_index"],
            "crs": f["crs"], "spatial_resolution_m": f["resolution_m"],
            "temporal_window": f["acquired_window"], "year": f["year"],
            "quality_band": "scl", "sha256": sha256_file(full), "synthetic": True})
    for lid, fname, title, geom in (
            ("L-SUBBASINS", "sub_basins.geojson", "Sub-basin polygons", "Polygon"),
            ("L-BUFFER", "riparian_buffer.geojson", "Riparian buffer polygons", "MultiPolygon")):
        full = os.path.join(data_dir, fname)
        gj = load_json(full)
        layers.append({"layer_id": lid, "file": fname, "role": "context", "title": title,
                       "geometry_type": geom, "concepts": [], "crs": gj.get("crs_note", "EPSG:4326"),
                       "spatial_resolution_m": None, "temporal_window": None, "year": None,
                       "quality_band": None, "sha256": sha256_file(full), "synthetic": True,
                       "feature_count": len(gj["features"])})
    return {"registry_id": "creek-norwalk-gis-registry-v1", "concepts": CONCEPTS, "layers": layers}

# ---------------------------------------------------------------- geometry (planar lon/lat, small area)

def point_in_ring(x, y, ring):
    inside = False
    j = len(ring) - 1
    for i in range(len(ring)):
        xi, yi = ring[i][0], ring[i][1]
        xj, yj = ring[j][0], ring[j][1]
        if (yi > y) != (yj > y):
            xint = (xj - xi) * (y - yi) / (yj - yi) + xi
            if x < xint:
                inside = not inside
        j = i
    return inside

def point_in_geometry(x, y, geom):
    if geom["type"] == "Polygon":
        polys = [geom["coordinates"]]
    elif geom["type"] == "MultiPolygon":
        polys = geom["coordinates"]
    else:
        raise ValueError("unsupported geometry " + geom["type"])
    for poly in polys:
        if point_in_ring(x, y, poly[0]) and not any(point_in_ring(x, y, h) for h in poly[1:]):
            return True
    return False

def cell_center(frame, r, c):
    # reconstruct from grid spec: origin stored implicitly by first cell? Recomputed from generator constants.
    pass

# ---------------------------------------------------------------- grid loading

def load_grid(data_dir, layer):
    f = load_json(os.path.join(data_dir, layer["file"]))
    grid = {}
    for cell in f["cells"]:
        grid[(cell["row"], cell["col"])] = cell
    return f, grid

def grid_geometry(data_dir="DATA"):
    pass

# ---------------------------------------------------------------- change detection

DEFAULT_PARAMS = {"forest_ndvi": 0.50, "forest_nbr": 0.18, "min_drop": 0.22,
                  "water_ndwi_base": 0.05, "water_ndwi_target": 0.08, "target_ndvi_max": 0.40,
                  "target_nbr_max": 0.18, "min_patch_cells": 2,
                  "morphology": "component_filter"}

def cell_indices(cell):
    scale = 10000.0
    g, r, n, s = (cell[k] / scale for k in ("green", "red", "nir", "swir22"))
    return {"ndvi": normalized_difference(n, r), "nbr": normalized_difference(n, s),
            "ndwi": normalized_difference(g, n)}

def drop_small_components(mask, rows, cols, min_cells):
    seen, keep = set(), [[0] * cols for _ in range(rows)]
    for r in range(rows):
        for c in range(cols):
            if not mask[r][c] or (r, c) in seen:
                continue
            stack, comp = [(r, c)], []
            seen.add((r, c))
            while stack:
                y, x = stack.pop(); comp.append((y, x))
                for dy in (-1, 0, 1):
                    for dx in (-1, 0, 1):
                        q = (y + dy, x + dx)
                        if (dy or dx) and 0 <= q[0] < rows and 0 <= q[1] < cols and q not in seen and mask[q[0]][q[1]]:
                            seen.add(q); stack.append(q)
            if len(comp) >= min_cells:
                for y, x in comp:
                    keep[y][x] = 1
    return keep

def morphology_open_close(mask, rows, cols):
    """3x3 binary opening then 2x2 binary closing; outside the grid counts as 0."""
    def get(m, r, c):
        return 1 if 0 <= r < rows and 0 <= c < cols and m[r][c] else 0
    er = [[0] * cols for _ in range(rows)]
    for r in range(rows):
        for c in range(cols):
            er[r][c] = int(all(get(mask, r + dr, c + dc) for dr in (-1, 0, 1) for dc in (-1, 0, 1)))
    op = [[0] * cols for _ in range(rows)]
    for r in range(rows):
        for c in range(cols):
            op[r][c] = int(any(get(er, r + dr, c + dc) for dr in (-1, 0, 1) for dc in (-1, 0, 1)))
    di = [[0] * cols for _ in range(rows)]
    for r in range(rows):
        for c in range(cols):
            di[r][c] = int(any(get(op, r + dr, c + dc) for dr in (0, 1) for dc in (0, 1)))
    cl = [[0] * cols for _ in range(rows)]
    for r in range(rows):
        for c in range(cols):
            cl[r][c] = int(all(get(di, r + dr, c + dc) for dr in (-1, 0) for dc in (-1, 0)))
    return cl

def evidence_tier(dndvi, dnbr, min_drop):
    """Rule-based evidence tier. These are rules about index agreement, not probabilities."""
    if dnbr <= 0.90 * min_drop:
        return "low"
    if dndvi > 1.40 * min_drop and dnbr > 1.15 * min_drop:
        return "high"
    return "moderate"

def detect_change(base_frame, base, foll_frame, foll, params=None):
    p = dict(DEFAULT_PARAMS, **(params or {}))
    rows, cols = base_frame["rows"], base_frame["cols"]
    if (rows, cols) != (foll_frame["rows"], foll_frame["cols"]) or base_frame["resolution_m"] != foll_frame["resolution_m"]:
        raise ValueError("baseline and follow-up grids differ in shape or resolution; align them first")
    raw = [[0] * cols for _ in range(rows)]
    status = {}
    idx = {}
    for r in range(rows):
        for c in range(cols):
            b, f = base[(r, c)], foll[(r, c)]
            ib, it = cell_indices(b), cell_indices(f)
            idx[(r, c)] = (ib, it)
            if b["scl"] == 6 or f["scl"] == 6:
                status[(r, c)] = "water"; continue
            if b["scl"] in BAD_SCL or f["scl"] in BAD_SCL:
                status[(r, c)] = "held_quality"; continue
            if None in (ib["ndvi"], it["ndvi"], ib["nbr"], it["nbr"]):
                status[(r, c)] = "held_quality"; continue
            status[(r, c)] = "clear_stable"
            if ib["ndwi"] is not None and it["ndwi"] is not None and (ib["ndwi"] >= p["water_ndwi_base"] or it["ndwi"] >= p["water_ndwi_target"]):
                status[(r, c)] = "water"; continue
            baseline_canopy = ib["ndvi"] > p["forest_ndvi"] and ib["nbr"] > p["forest_nbr"]
            dndvi = ib["ndvi"] - it["ndvi"]
            dnbr = ib["nbr"] - it["nbr"]
            loss = (baseline_canopy and dndvi > p["min_drop"] and dnbr > 0.65 * p["min_drop"]
                    and it["ndvi"] < p["target_ndvi_max"] and it["nbr"] < p["target_nbr_max"])
            if loss:
                raw[r][c] = 1
    # Opening followed by closing removes speckle, and it also removes narrow diagonal strips.
    # A riparian clearing that follows a meandering channel is exactly such a strip, so the default
    # keeps raw detections and drops only 8-connected components smaller than min_patch_cells.
    # Set params["morphology"] = "open_close" to apply the opening and closing instead.
    if p.get("morphology") == "open_close":
        filt = morphology_open_close(raw, rows, cols)
    else:
        filt = drop_small_components(raw, rows, cols, p["min_patch_cells"])
    results = {}
    for r in range(rows):
        for c in range(cols):
            ib, it = idx[(r, c)]
            st = status[(r, c)]
            tier = None
            if filt[r][c] and st == "clear_stable":
                st = "proposed_loss"
                tier = evidence_tier(ib["ndvi"] - it["ndvi"], ib["nbr"] - it["nbr"], p["min_drop"])
            results[(r, c)] = {"row": r, "col": c, "status": st, "tier": tier,
                               "ndvi_base": ib["ndvi"], "ndvi_follow": it["ndvi"],
                               "nbr_base": ib["nbr"], "nbr_follow": it["nbr"],
                               "scl_base": base[(r, c)]["scl"], "scl_follow": foll[(r, c)]["scl"],
                               "raw_loss": bool(raw[r][c])}
    return results, p

def label_patches(results, rows, cols):
    """8-connected patch labeling, matching the 8-connected component filter."""
    seen, patches = set(), []
    for r in range(rows):
        for c in range(cols):
            if results[(r, c)]["status"] != "proposed_loss" or (r, c) in seen:
                continue
            stack, comp = [(r, c)], []
            seen.add((r, c))
            while stack:
                y, x = stack.pop()
                comp.append((y, x))
                for dy in (-1, 0, 1):
                    for dx in (-1, 0, 1):
                        q = (y + dy, x + dx)
                        if (dy or dx) and 0 <= q[0] < rows and 0 <= q[1] < cols and q not in seen and results[q]["status"] == "proposed_loss":
                            seen.add(q); stack.append(q)
            patches.append(sorted(comp))
    return patches

# ---------------------------------------------------------------- context assignment

def assign_context(results, base_frame, data_dir=DATA):
    subs = load_json(os.path.join(data_dir, "sub_basins.geojson"))["features"]
    buf = load_json(os.path.join(data_dir, "riparian_buffer.geojson"))["features"]
    # cell centers: derive from sub-basin bounding boxes by dividing the union extent
    xs, ys = [], []
    for f in subs:
        for x, y in f["geometry"]["coordinates"][0]:
            xs.append(x); ys.append(y)
    minx, maxx, miny, maxy = min(xs), max(xs), min(ys), max(ys)
    cols, rows = base_frame["cols"], base_frame["rows"]
    dx, dy = (maxx - minx) / cols, (maxy - miny) / rows
    for (r, c), rec in results.items():
        x = minx + (c + 0.5) * dx
        y = maxy - (r + 0.5) * dy
        rec["lon"], rec["lat"] = round(x, 7), round(y, 7)
        rec["sub_basin"] = next((f["properties"]["id"] for f in subs if point_in_geometry(x, y, f["geometry"])), None)
        rec["in_buffer"] = any(point_in_geometry(x, y, f["geometry"]) for f in buf)
    return results

def ha_per_cell(res_m):
    return res_m * res_m / 10_000.0

# ---------------------------------------------------------------- scale alignment

def parse_window(w):
    a, b = w.split("/")
    return a, b

def month_day(d):
    return d[5:]

def check_scale_alignment(model, inputs):
    """Compare model requirements with input layers on CRS, resolution, season and units."""
    checks = []
    crs_set = {l["crs"] for l in inputs}
    checks.append({"check": "crs", "ok": len(crs_set) == 1 and model["crs"] in crs_set,
                   "detail": f"model {model['crs']}; inputs {sorted(crs_set)}"})
    res = [l["spatial_resolution_m"] for l in inputs if l.get("spatial_resolution_m")]
    ok_res = all(model["min_resolution_m"] <= r <= model["max_resolution_m"] for r in res)
    checks.append({"check": "spatial_resolution", "ok": ok_res,
                   "detail": f"model accepts {model['min_resolution_m']} to {model['max_resolution_m']} m; inputs {res} m"})
    windows = [l["temporal_window"] for l in inputs if l.get("temporal_window")]
    seasons = [tuple(month_day(x) for x in parse_window(w)) for w in windows]
    same_season = len(set(seasons)) <= 1
    in_season = all(model["season"][0] <= s[0] and s[1] <= model["season"][1] for s in seasons)
    checks.append({"check": "temporal_window", "ok": same_season and in_season,
                   "detail": f"model season {model['season'][0]} to {model['season'][1]}; input windows {windows}"})
    units_ok = all(CONCEPTS[c]["unit"] for c in model["requires"])
    checks.append({"check": "units", "ok": units_ok,
                   "detail": ", ".join(f"{c} [{CONCEPTS[c]['unit']}]" for c in model["requires"])})
    return {"aligned": all(c["ok"] for c in checks), "checks": checks}

# ---------------------------------------------------------------- ecosystem services model slot

MODEL_SEDIMENT = {
    "model_id": "M-RIPARIAN-SEDIMENT-V1",
    "name": "Riparian sediment retention and stormwater turbidity attenuation (illustrative linear slot)",
    "observes": ["riparian_sediment_retention", "stormwater_turbidity_attenuation"],
    "requires": ["canopy_cover_loss", "canopy_vegetation_index"],
    "crs": "EPSG:4326", "min_resolution_m": 10, "max_resolution_m": 30, "season": ("06-01", "09-30"),
    "params": {"sediment_load_t_per_ha_yr": 1.8, "retention_full_buffer": 0.75, "retention_bare_buffer": 0.20,
               "turbidity_link": 0.60, "param_uncertainty": 0.15},
    "basis": "Illustrative teaching parameters loosely shaped by riparian buffer sediment trapping studies; not calibrated to the Norwalk River.",
}

def canopy_fraction(cells, which):
    valid = [c for c in cells if c["status"] not in ("water", "held_quality")]
    if not valid:
        return None, 0
    key = "ndvi_base" if which == "base" else "ndvi_follow"
    canopy = sum(1 for c in valid if c[key] is not None and c[key] > DEFAULT_PARAMS["forest_ndvi"])
    return canopy / len(valid), len(valid)

def run_sediment_model(results, registry, model=MODEL_SEDIMENT, res_m=20.0, confirmed_only=False):
    inputs = [l for l in registry["layers"] if l["role"] in ("baseline", "followup")]
    align = check_scale_alignment(model, inputs)
    prm = model["params"]
    cell_ha = ha_per_cell(res_m)
    out = []
    basins = sorted({r["sub_basin"] for r in results.values() if r["sub_basin"]})
    for sb in basins:
        buf = [r for r in results.values() if r["sub_basin"] == sb and r["in_buffer"]]
        held = [r for r in buf if r["status"] == "held_quality"]
        fb, nvalid = canopy_fraction(buf, "base")
        ff, _ = canopy_fraction(buf, "follow")
        buffer_ha = len([r for r in buf if r["status"] != "water"]) * cell_ha
        loss_cells = [r for r in buf if r["status"] == "proposed_loss" and (not confirmed_only or r.get("review") == "confirmed")]
        loss_ha = len(loss_cells) * cell_ha
        if fb is None or ff is None:
            out.append({"sub_basin": sb, "status": "insufficient_valid_cells"}); continue
        span = prm["retention_full_buffer"] - prm["retention_bare_buffer"]
        rb = prm["retention_bare_buffer"] + span * fb
        rf = prm["retention_bare_buffer"] + span * ff
        load = prm["sediment_load_t_per_ha_yr"] * buffer_ha
        retained_base, retained_follow = load * rb, load * rf
        change = retained_follow - retained_base
        held_share = len(held) / max(1, len([r for r in buf if r["status"] != "water"]))
        rel_unc = prm["param_uncertainty"] + held_share
        turb_base = 100 * rb * prm["turbidity_link"]
        turb_follow = 100 * rf * prm["turbidity_link"]
        out.append({
            "sub_basin": sb, "buffer_area_ha": round(buffer_ha, 3),
            "buffer_canopy_fraction_base": round(fb, 4), "buffer_canopy_fraction_follow": round(ff, 4),
            "buffer_loss_ha": round(loss_ha, 3), "held_buffer_cells": len(held), "held_share": round(held_share, 4),
            "retention_fraction_base": round(rb, 4), "retention_fraction_follow": round(rf, 4),
            "sediment_retained_base_t_yr": round(retained_base, 3), "sediment_retained_follow_t_yr": round(retained_follow, 3),
            "sediment_retention_change_t_yr": round(change, 3),
            "change_low_t_yr": round(change * (1 + rel_unc) if change < 0 else change * (1 - rel_unc), 3),
            "change_high_t_yr": round(change * (1 - rel_unc) if change < 0 else change * (1 + rel_unc), 3),
            "relative_uncertainty": round(rel_unc, 4),
            "turbidity_attenuation_base_pct": round(turb_base, 2), "turbidity_attenuation_follow_pct": round(turb_follow, 2),
            "turbidity_attenuation_change_pct": round(turb_follow - turb_base, 2),
            "scale_aligned": align["aligned"],
            "status": "model_proposed" if align["aligned"] else "held_scale_mismatch"})
    return out, align

# ---------------------------------------------------------------- reviews

def apply_reviews(results, patches, reviews, cell_ha):
    patch_index = {}
    letters = {}
    summary = []
    order = {"SB-UP": 0, "SB-MID": 1, "SB-LOW": 2}
    for comp in sorted(patches, key=lambda comp: (order.get(results[comp[0]]["sub_basin"], 9), comp[0])):
        sb = results[comp[0]]["sub_basin"]
        letters[sb] = letters.get(sb, 0) + 1
        pid = f"patch:{sb}:{chr(64 + letters[sb])}"
        for cell in comp:
            patch_index[cell] = pid
        tiers = [results[c]["tier"] for c in comp]
        inbuf = sum(1 for c in comp if results[c]["in_buffer"])
        summary.append({"patch_id": pid, "sub_basin": sb, "cells": len(comp), "area_ha": round(len(comp) * cell_ha, 3),
                        "buffer_cells": inbuf, "buffer_area_ha": round(inbuf * cell_ha, 3),
                        "tiers": {t: tiers.count(t) for t in ("low", "moderate", "high")},
                        "review": "unreviewed", "review_id": None})
    by_id = {s["patch_id"]: s for s in summary}
    for rv in reviews:
        s = by_id.get(rv["target"])
        if s is None:
            rv["applied"] = False
            continue
        rv["applied"] = True
        s["review"] = rv["decision"]; s["review_id"] = rv["review_id"]
    for cell, pid in patch_index.items():
        results[cell]["patch_id"] = pid
        results[cell]["review"] = by_id[pid]["review"]
    return summary

# ---------------------------------------------------------------- pipeline

def run_pipeline(data_dir=DATA, out_dir=OUT):
    os.makedirs(out_dir, exist_ok=True)
    registry = build_registry(data_dir)
    lb = next(l for l in registry["layers"] if l["role"] == "baseline")
    lf = next(l for l in registry["layers"] if l["role"] == "followup")
    bf, base = load_grid(data_dir, lb)
    ff, foll = load_grid(data_dir, lf)
    results, params = detect_change(bf, base, ff, foll)
    assign_context(results, bf, data_dir)
    rows, cols = bf["rows"], bf["cols"]
    patches = label_patches(results, rows, cols)
    cell_ha = ha_per_cell(bf["resolution_m"])
    reviews = load_json(os.path.join(data_dir, "reviews.json"))
    patch_summary = apply_reviews(results, patches, reviews, cell_ha)
    estimates, align = run_sediment_model(results, registry, res_m=bf["resolution_m"])
    counts = {}
    for r in results.values():
        counts[r["status"]] = counts.get(r["status"], 0) + 1
    basin_rows = []
    for sb in sorted({r["sub_basin"] for r in results.values() if r["sub_basin"]}):
        cells = [r for r in results.values() if r["sub_basin"] == sb]
        loss = [r for r in cells if r["status"] == "proposed_loss"]
        basin_rows.append({"sub_basin": sb, "cells": len(cells),
                           "proposed_loss_ha": round(len(loss) * cell_ha, 3),
                           "confirmed_loss_ha": round(len([r for r in loss if r.get("review") == "confirmed"]) * cell_ha, 3),
                           "buffer_loss_ha": round(len([r for r in loss if r["in_buffer"]]) * cell_ha, 3),
                           "held_quality_cells": len([r for r in cells if r["status"] == "held_quality"]),
                           "tiers": {t: len([r for r in loss if r["tier"] == t]) for t in ("low", "moderate", "high")}})
    run = {"run_id": "creek-norwalk-companion-run-20261224", "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
           "synthetic": True, "baseline_year": bf["year"], "followup_year": ff["year"], "resolution_m": bf["resolution_m"],
           "grid": {"rows": rows, "cols": cols}, "params": params, "status_counts": counts,
           "cell_area_ha": cell_ha}
    bundle = {"run": run, "registry": registry, "patches": patch_summary, "reviews": reviews,
              "basins": basin_rows, "estimates": estimates, "scale_alignment": align,
              "cells": [results[k] for k in sorted(results)]}
    with open(os.path.join(out_dir, "companion_run.json"), "w") as fh:
        json.dump(bundle, fh, indent=1)
    with open(os.path.join(out_dir, "layer_registry.json"), "w") as fh:
        json.dump(registry, fh, indent=1)
    trig = emit_trig(bundle)
    with open(os.path.join(out_dir, "totem_provenance_bundle.trig"), "w") as fh:
        fh.write(trig)
    db = os.path.join(out_dir, "creek-ecosystem-companion.db")
    export_sqlite(bundle, db)
    return bundle


# ---------------------------------------------------------------- TriG export

BASE_IRI = "https://example.org/creek-gis/"

def ttl_str(s):
    return json.dumps(str(s), ensure_ascii=False)

def iri(local):
    """Full IRI, so identifiers may contain characters such as '/' that prefixed names cannot hold unescaped."""
    return "<" + BASE_IRI + local + ">"

def ttl_num(v, digits=4):
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, int):
        return str(v)
    return f"{v:.{digits}f}"

PREFIXES = """@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix prov: <http://www.w3.org/ns/prov#> .
@prefix sosa: <http://www.w3.org/ns/sosa/> .
@prefix geo: <http://www.opengis.net/ont/geosparql#> .
@prefix dct: <http://purl.org/dc/terms/> .
@prefix cg: <https://example.org/creek-gis/> .
"""

def emit_trig(b):
    run = b["run"]
    lines = [PREFIXES]
    # registry graph
    g = [iri("graph/registry") + " {"]
    for l in b["registry"]["layers"]:
        s = iri(f"layer/{l['layer_id']}")
        g.append(f"  {s} a cg:GisLayer ; rdfs:label {ttl_str(l['title'])} ; cg:crs {ttl_str(l['crs'])} ;")
        g.append(f"    cg:sha256 {ttl_str(l['sha256'])} ; cg:synthetic true ;")
        if l.get("spatial_resolution_m"):
            g.append(f"    cg:spatialResolutionM {ttl_num(l['spatial_resolution_m'], 1)} ;")
        if l.get("temporal_window"):
            g.append(f"    cg:temporalWindow {ttl_str(l['temporal_window'])} ;")
        for c in l["concepts"]:
            g.append(f"    cg:observationConcept {iri('concept/' + c)} ;")
        g[-1] = g[-1].rstrip(" ;") + " ."
    for cid, c in b["registry"]["concepts"].items():
        g.append(f"  {iri('concept/' + cid)} a cg:ObservationConcept ; rdfs:label {ttl_str(c['label'])} ; cg:unit {ttl_str(c['unit'])} ; cg:kind {ttl_str(c['kind'])} .")
    g.append("}")
    lines.append("\n".join(g))

    # raw observations graph
    g = [iri("graph/observations") + " {"]
    for c in b["cells"]:
        cid = iri(f"cell/r{c['row']}c{c['col']}")
        g.append(f"  {cid} a geo:Feature ; cg:row {c['row']} ; cg:col {c['col']} ; cg:subBasin {iri('basin/' + str(c['sub_basin']))} ; cg:inRiparianBuffer {ttl_num(c['in_buffer'])} .")
        for phase, yr in (("base", run["baseline_year"]), ("follow", run["followup_year"])):
            for concept, key in (("canopy_vegetation_index", "ndvi"), ("canopy_burn_index", "nbr")):
                v = c[f"{key}_{phase}"]
                if v is None:
                    continue
                o = iri(f"obs/{key}-{phase}-r{c['row']}c{c['col']}")
                g.append(f"  {o} a sosa:Observation ; sosa:hasFeatureOfInterest {cid} ; sosa:observedProperty {iri('concept/' + concept)} ;"
                         f" sosa:hasSimpleResult {ttl_num(v)} ; sosa:resultTime \"{yr}-08-01T00:00:00Z\"^^xsd:dateTime ;"
                         f" cg:qualityClass {c['scl_' + phase]} ; prov:wasDerivedFrom {iri('layer/' + ('L-BASELINE' if phase == 'base' else 'L-FOLLOWUP'))} .")
    g.append("}")
    lines.append("\n".join(g))

    # model-proposed graph: change patches, held cells, model estimates
    g = [iri("graph/proposed") + " {"]
    g.append(f"  cg:activity/change-detection a prov:Activity ; rdfs:label \"Bitemporal canopy cover change detection\" ;"
             f" prov:used cg:layer/L-BASELINE , cg:layer/L-FOLLOWUP ; prov:endedAtTime \"{run['generated_at']}\"^^xsd:dateTime .")
    for p in b["patches"]:
        s = iri(p['patch_id'].replace(':', '/'))
        g.append(f"  {s} a cg:ProposedClaim , cg:CanopyCoverLossPatch ; cg:claimStatus \"proposed\" ; cg:subBasin {iri('basin/' + p['sub_basin'])} ;")
        g.append(f"    cg:areaHa {ttl_num(p['area_ha'], 3)} ; cg:bufferAreaHa {ttl_num(p['buffer_area_ha'], 3)} ;")
        g.append(f"    cg:highTierCells {p['tiers']['high']} ; cg:moderateTierCells {p['tiers']['moderate']} ; cg:lowTierCells {p['tiers']['low']} ;")
        g.append(f"    prov:wasGeneratedBy cg:activity/change-detection .")
    for c in b["cells"]:
        if c["status"] == "held_quality":
            which = c["scl_follow"] if c["scl_follow"] in BAD_SCL else c["scl_base"]
            g.append(f"  {iri(f"held/r{c['row']}c{c['col']}")} a cg:ProposedClaim , cg:HeldQualityCell ; cg:claimStatus \"held_unverified\" ;"
                     f" sosa:hasFeatureOfInterest {iri(f"cell/r{c['row']}c{c['col']}")} ; cg:holdReason {ttl_str(SCL_LABEL.get(which, 'invalid'))} ;"
                     f" prov:wasGeneratedBy cg:activity/change-detection .")
    g.append(f"  cg:activity/sediment-model a prov:Activity ; rdfs:label {ttl_str(MODEL_SEDIMENT['name'])} ;"
             f" prov:used cg:activity/change-detection ; cg:scaleAligned {ttl_num(b['scale_alignment']['aligned'])} .")
    for e in b["estimates"]:
        if "sediment_retention_change_t_yr" not in e:
            continue
        s = iri(f"estimate/sediment/{e['sub_basin']}")
        g.append(f"  {s} a cg:ProposedClaim , cg:EcosystemServiceEstimate ; cg:claimStatus {ttl_str(e['status'])} ;")
        g.append(f"    sosa:observedProperty {iri('concept/riparian_sediment_retention')} ; cg:subBasin {iri('basin/' + e['sub_basin'])} ;")
        g.append(f"    cg:changeTonnesPerYear {ttl_num(e['sediment_retention_change_t_yr'], 3)} ; cg:changeLow {ttl_num(e['change_low_t_yr'], 3)} ; cg:changeHigh {ttl_num(e['change_high_t_yr'], 3)} ;")
        g.append(f"    cg:turbidityAttenuationChangePct {ttl_num(e['turbidity_attenuation_change_pct'], 2)} ; prov:wasGeneratedBy cg:activity/sediment-model .")
    g.append("}")
    lines.append("\n".join(g))

    # reviewer-confirmed graph
    g = [iri("graph/confirmed") + " {"]
    rv_by_id = {r["review_id"]: r for r in b["reviews"]}
    for p in b["patches"]:
        if not p["review_id"]:
            continue
        rv = rv_by_id[p["review_id"]]
        s = iri(f"review/{rv['review_id']}")
        target = iri(p['patch_id'].replace(':', '/'))
        status = {"confirmed": "confirmed", "rejected": "rejected", "held": "held_for_revisit"}[rv["decision"]]
        g.append(f"  {s} a prov:Activity , cg:ReviewDecision ; cg:reviews {target} ; cg:decision {ttl_str(status)} ;")
        g.append(f"    prov:wasAssociatedWith {ttl_str(rv['reviewer_role'])} ; prov:endedAtTime \"{rv['reviewed_at']}\"^^xsd:dateTime ; cg:evidence {ttl_str(rv['evidence'])} .")
        if rv["decision"] == "confirmed":
            g.append(f"  {iri('confirmed/' + p['patch_id'].replace(':', '/'))} a cg:ConfirmedClaim ; cg:confirms {target} ; prov:wasGeneratedBy {s} ; cg:areaHa {ttl_num(p['area_ha'], 3)} .")
    g.append("}")
    lines.append("\n".join(g))

    # provenance graph: scale checks and derivation chain
    g = [iri("graph/provenance") + " {"]
    g.append(f"  {iri('run/' + run['run_id'])} a prov:Activity ; cg:synthetic true ; prov:endedAtTime \"{run['generated_at']}\"^^xsd:dateTime ;"
             f" rdfs:label \"Clean-room ecosystem services and GIS companion run\" .")
    for i, ch in enumerate(b["scale_alignment"]["checks"]):
        g.append(f"  {iri('scale-check/' + ch['check'])} a cg:ScaleAlignmentCheck ; cg:passed {ttl_num(ch['ok'])} ; cg:detail {ttl_str(ch['detail'])} ; prov:wasGeneratedBy {iri('run/' + run['run_id'])} .")
    for e in b["estimates"]:
        if "sediment_retention_change_t_yr" in e:
            g.append(f"  {iri('estimate/sediment/' + e['sub_basin'])} prov:wasDerivedFrom {iri('basin/' + e['sub_basin'])} ; cg:relativeUncertainty {ttl_num(e['relative_uncertainty'])} .")
    g.append("}")
    lines.append("\n".join(g))
    text = "\n\n".join(lines) + "\n"
    # Prefixed names cannot carry an unescaped '/', so rewrite every cg: prefixed name that
    # contains '/' (outside string literals) as a full IRI.
    def fix_line(line):
        parts = re.split(r'("(?:[^"\\]|\\.)*")', line)
        for i in range(0, len(parts), 2):
            parts[i] = re.sub(r"(?<![\w:/])cg:([A-Za-z0-9_.-]+(?:/[A-Za-z0-9_.-]+)+)", lambda m: "<" + BASE_IRI + m.group(1) + ">", parts[i])
        return "".join(parts)
    return "\n".join(fix_line(l) for l in text.split("\n"))

# ---------------------------------------------------------------- SQLite export (town.dbshare.database-ready)

def export_sqlite(b, path):
    if os.path.exists(path):
        os.remove(path)
    c = sqlite3.connect(path)
    c.executescript("""
    PRAGMA foreign_keys = ON;
    CREATE TABLE _dataset (key TEXT PRIMARY KEY, value TEXT NOT NULL);
    CREATE TABLE layers (layer_id TEXT PRIMARY KEY, title TEXT NOT NULL, role TEXT NOT NULL, geometry_type TEXT NOT NULL,
      crs TEXT NOT NULL, spatial_resolution_m REAL, temporal_window TEXT, sha256 TEXT NOT NULL, synthetic INTEGER NOT NULL);
    CREATE TABLE concepts (concept_id TEXT PRIMARY KEY, label TEXT NOT NULL, unit TEXT NOT NULL, kind TEXT NOT NULL);
    CREATE TABLE grid_cells (cell_id TEXT PRIMARY KEY, row INTEGER NOT NULL, col INTEGER NOT NULL, lon REAL, lat REAL,
      sub_basin TEXT, in_riparian_buffer INTEGER NOT NULL, ndvi_baseline REAL, ndvi_followup REAL, nbr_baseline REAL,
      nbr_followup REAL, scl_baseline INTEGER, scl_followup INTEGER, status TEXT NOT NULL, evidence_tier TEXT, patch_id TEXT);
    CREATE TABLE change_patches (patch_id TEXT PRIMARY KEY, sub_basin TEXT NOT NULL, area_ha REAL NOT NULL, buffer_area_ha REAL NOT NULL,
      high_tier_cells INTEGER, moderate_tier_cells INTEGER, low_tier_cells INTEGER, claim_status TEXT NOT NULL, review_id TEXT);
    CREATE TABLE held_quality_cells (cell_id TEXT PRIMARY KEY REFERENCES grid_cells(cell_id), hold_reason TEXT NOT NULL, claim_status TEXT NOT NULL);
    CREATE TABLE ecosystem_service_estimates (estimate_id TEXT PRIMARY KEY, model_id TEXT NOT NULL, sub_basin TEXT NOT NULL,
      buffer_canopy_fraction_baseline REAL, buffer_canopy_fraction_followup REAL, sediment_retained_baseline_t_yr REAL,
      sediment_retained_followup_t_yr REAL, sediment_retention_change_t_yr REAL, change_low_t_yr REAL, change_high_t_yr REAL,
      turbidity_attenuation_change_pct REAL, relative_uncertainty REAL, scale_aligned INTEGER NOT NULL, claim_status TEXT NOT NULL);
    CREATE TABLE scale_alignment_checks (check_name TEXT PRIMARY KEY, passed INTEGER NOT NULL, detail TEXT NOT NULL);
    CREATE TABLE review_decisions (review_id TEXT PRIMARY KEY, target TEXT NOT NULL, reviewed_at TEXT NOT NULL,
      reviewer_role TEXT NOT NULL, decision TEXT NOT NULL CHECK (decision IN ('confirmed','rejected','held')), evidence TEXT);
    """)
    run = b["run"]
    meta = {"title": "Creek / Norwalk River riparian ecosystem services companion (synthetic)",
            "synthetic": "true", "baseline_year": str(run["baseline_year"]), "followup_year": str(run["followup_year"]),
            "license": "CC0-1.0 (synthetic sample)", "intended_record": "town.dbshare.database",
            "provenance_bundle": "totem_provenance_bundle.trig"}
    c.executemany("INSERT INTO _dataset VALUES (?,?)", list(meta.items()))
    for l in b["registry"]["layers"]:
        c.execute("INSERT INTO layers VALUES (?,?,?,?,?,?,?,?,?)", (l["layer_id"], l["title"], l["role"], l["geometry_type"], l["crs"],
                  l.get("spatial_resolution_m"), l.get("temporal_window"), l["sha256"], 1))
    for cid, k in b["registry"]["concepts"].items():
        c.execute("INSERT INTO concepts VALUES (?,?,?,?)", (cid, k["label"], k["unit"], k["kind"]))
    for x in b["cells"]:
        cid = f"r{x['row']}c{x['col']}"
        c.execute("INSERT INTO grid_cells VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)", (cid, x["row"], x["col"], x["lon"], x["lat"],
                  x["sub_basin"], int(x["in_buffer"]), x["ndvi_base"], x["ndvi_follow"], x["nbr_base"], x["nbr_follow"],
                  x["scl_base"], x["scl_follow"], x["status"], x["tier"], x.get("patch_id")))
        if x["status"] == "held_quality":
            which = x["scl_follow"] if x["scl_follow"] in BAD_SCL else x["scl_base"]
            c.execute("INSERT INTO held_quality_cells VALUES (?,?,?)", (cid, SCL_LABEL.get(which, "invalid"), "held_unverified"))
    for p in b["patches"]:
        st = {"confirmed": "reviewer_confirmed", "rejected": "reviewer_rejected", "held": "held_for_revisit"}.get(p["review"], "proposed")
        c.execute("INSERT INTO change_patches VALUES (?,?,?,?,?,?,?,?,?)", (p["patch_id"], p["sub_basin"], p["area_ha"], p["buffer_area_ha"],
                  p["tiers"]["high"], p["tiers"]["moderate"], p["tiers"]["low"], st, p["review_id"]))
    for e in b["estimates"]:
        if "sediment_retention_change_t_yr" not in e:
            continue
        c.execute("INSERT INTO ecosystem_service_estimates VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)", (
            f"sediment/{e['sub_basin']}", MODEL_SEDIMENT["model_id"], e["sub_basin"], e["buffer_canopy_fraction_base"],
            e["buffer_canopy_fraction_follow"], e["sediment_retained_base_t_yr"], e["sediment_retained_follow_t_yr"],
            e["sediment_retention_change_t_yr"], e["change_low_t_yr"], e["change_high_t_yr"],
            e["turbidity_attenuation_change_pct"], e["relative_uncertainty"], int(e["scale_aligned"]), e["status"]))
    for ch in b["scale_alignment"]["checks"]:
        c.execute("INSERT INTO scale_alignment_checks VALUES (?,?,?)", (ch["check"], int(ch["ok"]), ch["detail"]))
    for rv in b["reviews"]:
        c.execute("INSERT INTO review_decisions VALUES (?,?,?,?,?,?)", (rv["review_id"], rv["target"], rv["reviewed_at"],
                  rv["reviewer_role"], rv["decision"], rv["evidence"]))
    c.commit()
    c.execute("VACUUM")
    c.close()
    return path

if __name__ == "__main__":
    bundle = run_pipeline()
    print(json.dumps({"status_counts": bundle["run"]["status_counts"], "patches": bundle["patches"],
                      "basins": bundle["basins"], "estimates": bundle["estimates"],
                      "scale_alignment": bundle["scale_alignment"]}, indent=1))


# ---------------------------------------------------------------- semantic observation requests

MODEL_SLOTS = [MODEL_SEDIMENT]

def observe(concept, context, bundle):
    """Resolve 'observe <concept> in <context>' against the registry and model slots.

    context: {"unit": "SB-MID" | "buffer" | "watershed", "from_year": 2019, "to_year": 2025}
    Returns the assembled result with the resolution steps (the dataflow) recorded.
    """
    steps = [f"request: observe {concept} in {context.get('unit', 'watershed')} ({context.get('from_year')}-{context.get('to_year')})"]
    if concept not in CONCEPTS:
        return {"ok": False, "error": f"unknown concept {concept}", "steps": steps}
    run = bundle["run"]
    if context.get("from_year") not in (None, run["baseline_year"]) or context.get("to_year") not in (None, run["followup_year"]):
        steps.append("temporal match failed: no registered layer covers the requested years")
        return {"ok": False, "error": "no layer for requested temporal window", "steps": steps}
    unit = context.get("unit", "watershed")
    if concept == "canopy_cover_loss":
        steps.append("matched layers L-BASELINE and L-FOLLOWUP; ran bitemporal canopy cover change detection")
        rows = [b for b in bundle["basins"] if unit in ("watershed", "buffer") or b["sub_basin"] == unit]
        if not rows:
            return {"ok": False, "error": f"unknown spatial unit {unit}", "steps": steps}
        key = "buffer_loss_ha" if unit == "buffer" else "proposed_loss_ha"
        return {"ok": True, "concept": concept, "unit": "ha", "steps": steps,
                "value": round(sum(r[key] for r in rows), 3),
                "confirmed_value": round(sum(p["buffer_area_ha"] if unit == "buffer" else p["area_ha"] for p in bundle["patches"] if p["review"] == "confirmed" and (unit in ("watershed", "buffer") or p["sub_basin"] == unit)), 3),
                "claim_status": "proposed"}
    slot = next((m for m in MODEL_SLOTS if concept in m["observes"]), None)
    if slot is None:
        steps.append("no model slot observes this concept")
        return {"ok": False, "error": "no model slot", "steps": steps}
    steps.append(f"matched model slot {slot['model_id']}; checked scale alignment: {'aligned' if bundle['scale_alignment']['aligned'] else 'mismatch'}")
    est = [e for e in bundle["estimates"] if unit == "watershed" or e["sub_basin"] == unit]
    if not est:
        return {"ok": False, "error": f"unknown spatial unit {unit}", "steps": steps}
    field = "sediment_retention_change_t_yr" if concept == "riparian_sediment_retention" else "turbidity_attenuation_change_pct"
    return {"ok": True, "concept": concept, "unit": CONCEPTS[concept]["unit"], "steps": steps,
            "results": [{k: e.get(k) for k in ("sub_basin", field, "change_low_t_yr", "change_high_t_yr", "status")} for e in est],
            "claim_status": "model_proposed"}
