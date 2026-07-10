#!/usr/bin/env python3
"""Summarize a Carto GeoJSON export into planner-legible metrics.

Stdlib-only (Python 3). Reads a standard FeatureCollection exported by Carto
(Network / Building / Zoning / Area / Route / POI) and emits a single JSON
object to stdout with feature counts, per-category breakdowns, numeric-field
aggregates, road congestion (Volume/Capacity), bounding box / centroid, and a
coarse spatial-bin grid so downstream reasoning can locate concentrations
without a full GIS.

Usage:
    python3 geojson_summary.py <file.json> [--bins N] [--top K]

Design notes:
- Never raises on messy data; unknown/missing fields are skipped, not guessed.
- Distances/areas are in the file's CRS units (Carto exports real meters).
- Output is compact JSON; the caller translates it into findings.
"""

import argparse
import json
import math
import sys
from collections import Counter, defaultdict

# Numeric properties worth aggregating, grouped by the feature type they belong
# to. Keys are the Carto property names (GeoJSON) — Shapefile truncates these.
NUMERIC_FIELDS = [
    "Lane", "Width", "Length", "Limit", "Capacity", "Volume", "Load",
    "Elevation", "Height", "Storey", "Level", "Household", "Resident",
    "Employee", "Labor", "Wage", "Value", "Age", "Area", "Company", "Profit",
    "Passenger", "Usage", "Stop", "Vehicle", "Weight",
]
# Categorical properties worth counting.
CATEGORY_FIELDS = ["Category", "Zone", "Zoning", "Density", "Direction",
                   "Form", "Transport", "Theme", "Route"]


def _num(v):
    """Coerce to float if it looks numeric, else None."""
    if isinstance(v, bool):
        return None
    if isinstance(v, (int, float)):
        return float(v)
    if isinstance(v, str):
        try:
            return float(v.strip())
        except ValueError:
            return None
    return None


def _coords_iter(geom):
    """Yield (x, y) pairs from any GeoJSON geometry."""
    if not geom:
        return
    gtype = geom.get("type")
    coords = geom.get("coordinates")
    if gtype == "GeometryCollection":
        for g in geom.get("geometries", []):
            yield from _coords_iter(g)
        return
    if coords is None:
        return

    def walk(c):
        # A coordinate is [x, y, ...]; nested lists otherwise.
        if (isinstance(c, (list, tuple)) and len(c) >= 2
                and isinstance(c[0], (int, float))
                and isinstance(c[1], (int, float))):
            yield (float(c[0]), float(c[1]))
        elif isinstance(c, (list, tuple)):
            for sub in c:
                yield from walk(sub)

    yield from walk(coords)


def _stats(values):
    """Basic descriptive stats for a list of floats."""
    vals = sorted(v for v in values if v is not None)
    n = len(vals)
    if n == 0:
        return None
    total = math.fsum(vals)

    def pct(p):
        if n == 1:
            return vals[0]
        idx = p / 100.0 * (n - 1)
        lo = int(math.floor(idx))
        hi = int(math.ceil(idx))
        frac = idx - lo
        return vals[lo] * (1 - frac) + vals[hi] * frac

    return {
        "count": n,
        "sum": round(total, 4),
        "min": round(vals[0], 4),
        "max": round(vals[-1], 4),
        "mean": round(total / n, 4),
        "median": round(pct(50), 4),
        "p90": round(pct(90), 4),
    }


def summarize(path, bins=8, top=12):
    with open(path, "r", encoding="utf-8") as fh:
        data = json.load(fh)

    features = data.get("features")
    if features is None and data.get("type") == "Feature":
        features = [data]  # tolerate a bare Feature
    if features is None:
        features = []

    out = {
        "file": path,
        "feature_count": len(features),
        "geometry_types": {},
        "categories": {},
        "numeric": {},
        "congestion": None,
        "bbox": None,
        "centroid": None,
        "spatial_bins": None,
        "notes": [],
    }
    if not features:
        out["notes"].append("No features found — file empty or not a FeatureCollection.")
        return out

    geom_types = Counter()
    cat_counters = defaultdict(Counter)
    numeric_vals = defaultdict(list)
    xs, ys, pts = [], [], []
    # For congestion: pair Volume/Capacity per feature.
    vc_ratios = []
    length_by_category = defaultdict(float)

    for feat in features:
        props = feat.get("properties") or {}
        geom = feat.get("geometry") or {}
        geom_types[geom.get("type", "None")] += 1

        for f in CATEGORY_FIELDS:
            if f in props and props[f] not in (None, ""):
                cat_counters[f][str(props[f])] += 1

        for f in NUMERIC_FIELDS:
            if f in props:
                nv = _num(props[f])
                if nv is not None:
                    numeric_vals[f].append(nv)

        vol = _num(props.get("Volume"))
        cap = _num(props.get("Capacity"))
        if vol is not None and cap and cap > 0:
            vc_ratios.append(vol / cap)

        length = _num(props.get("Length"))
        cat = props.get("Category")
        if length is not None and cat:
            length_by_category[str(cat)] += length

        # Centroid of this feature's vertices for bbox + binning.
        fx = fy = 0.0
        k = 0
        for (x, y) in _coords_iter(geom):
            xs.append(x)
            ys.append(y)
            fx += x
            fy += y
            k += 1
        if k:
            pts.append((fx / k, fy / k))

    out["geometry_types"] = dict(geom_types)
    out["categories"] = {f: dict(c.most_common(top)) for f, c in cat_counters.items()}
    out["numeric"] = {f: _stats(v) for f, v in numeric_vals.items() if v}

    if length_by_category:
        out["length_by_category"] = {
            k: round(v, 2) for k, v in
            sorted(length_by_category.items(), key=lambda kv: -kv[1])
        }

    if vc_ratios:
        cong = _stats(vc_ratios)
        over = sum(1 for r in vc_ratios if r >= 0.85)
        cong["segments_at_or_over_0.85_vc"] = over
        cong["share_over_0.85"] = round(over / len(vc_ratios), 3)
        out["congestion"] = cong
        out["notes"].append(
            "congestion = Volume/Capacity; v/c >= 0.85 ~ approaching capacity, "
            ">= 1.0 over capacity.")

    if xs and ys:
        minx, maxx = min(xs), max(xs)
        miny, maxy = min(ys), max(ys)
        out["bbox"] = [round(minx, 3), round(miny, 3), round(maxx, 3), round(maxy, 3)]
        out["centroid"] = [round(math.fsum(xs) / len(xs), 3),
                           round(math.fsum(ys) / len(ys), 3)]
        # Coarse NxN spatial histogram of feature centroids.
        if pts and maxx > minx and maxy > miny:
            grid = Counter()
            for (px, py) in pts:
                gx = min(bins - 1, int((px - minx) / (maxx - minx) * bins))
                gy = min(bins - 1, int((py - miny) / (maxy - miny) * bins))
                grid[(gx, gy)] += 1
            out["spatial_bins"] = {
                "grid": bins,
                "note": "counts of feature centroids per cell; cell (0,0) is "
                        "SW (min x, min y). Cell width/height = bbox span / grid.",
                "cells": {f"{gx},{gy}": n for (gx, gy), n in
                          sorted(grid.items(), key=lambda kv: -kv[1])[:top]},
            }

    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("path", help="Path to a Carto GeoJSON file")
    ap.add_argument("--bins", type=int, default=8, help="Spatial grid resolution (NxN)")
    ap.add_argument("--top", type=int, default=12, help="Max entries per category/bin list")
    args = ap.parse_args(argv)

    try:
        result = summarize(args.path, bins=max(1, args.bins), top=max(1, args.top))
    except FileNotFoundError:
        print(json.dumps({"error": f"file not found: {args.path}",
                          "hint": "Export it from Carto (Feature tab) or check the path."}),
              file=sys.stderr)
        return 2
    except json.JSONDecodeError as e:
        print(json.dumps({"error": f"not valid JSON/GeoJSON: {e}",
                          "hint": "If this is a Shapefile (.shp), export GeoJSON instead, "
                                  "or read the .dbf separately."}),
              file=sys.stderr)
        return 2

    json.dump(result, sys.stdout, indent=2)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
