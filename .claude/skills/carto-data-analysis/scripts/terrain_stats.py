#!/usr/bin/env python3
"""Analyze a Carto terrain GeoTIFF into buildability metrics.

Reads a `*Elevation*.tif` (single-band, meters) exported by Carto and emits a
single JSON object with elevation stats, a slope histogram bucketed by
buildability, aspect distribution, percent buildable land, a coarse block grid
locating the flattest buildable areas in real coordinates, and — if a
`*Depth*.tif` is supplied — water extent and low-lying / flood-prone flags.

Usage:
    python3 terrain_stats.py <elevation.tif> [--depth <depth.tif>]
                             [--buildable-slope 15] [--grid 16] [--max-cells 4000000]

Dependency strategy (never crashes the advice flow):
    1. rasterio + numpy      (preferred: clean band read + geotransform in meters)
    2. tifffile + numpy      (fallback: band + GeoTIFF tags; georef may be approx)
    3. neither -> print an actionable install hint + a gdalinfo fallback command,
       and exit non-zero WITHOUT a traceback. Do not guess terrain numbers.

Slope is rise/run as a percent (100 * tan(angle)), computed from the elevation
gradient and the pixel size in meters. Buildability buckets follow common
site-planning practice (see references/terrain-metrics.md).
"""

import argparse
import json
import sys

# ---- numpy is required for any computation --------------------------------
try:
    import numpy as np
except Exception:  # pragma: no cover
    sys.stderr.write(json.dumps({
        "error": "numpy is not available",
        "hint": "pip install numpy rasterio  (or: pip install numpy tifffile)",
    }) + "\n")
    raise SystemExit(3)

BUCKETS = [(0, 5), (5, 10), (10, 15), (15, 25), (25, float("inf"))]
ASPECTS = ["N", "NE", "E", "SE", "S", "SW", "W", "NW"]


# ---- loaders ---------------------------------------------------------------
def _load_rasterio(path):
    import rasterio
    with rasterio.open(path) as src:
        band = src.read(1, masked=True).astype("float64")
        arr = np.ma.filled(band, np.nan)
        nod = src.nodata
        if nod is not None:
            arr = np.where(arr == nod, np.nan, arr)
        xres = abs(src.transform.a)
        yres = abs(src.transform.e)
        # top-left origin
        ox, oy = src.transform.c, src.transform.f
        crs = str(src.crs) if src.crs else None
        return arr, xres, yres, ox, oy, crs, "rasterio", True


def _load_tifffile(path):
    import tifffile
    with tifffile.TiffFile(path) as tif:
        page = tif.pages[0]
        arr = page.asarray().astype("float64")
        if arr.ndim == 3:  # take first band if multi-band
            arr = arr[..., 0]
        xres = yres = 1.0
        ox = oy = 0.0
        crs = None
        georef = False
        tags = page.tags
        scale = tags.get("ModelPixelScaleTag")
        if scale is not None and len(scale.value) >= 2:
            xres = abs(float(scale.value[0])) or 1.0
            yres = abs(float(scale.value[1])) or 1.0
            georef = True
        tie = tags.get("ModelTiepointTag")
        if tie is not None and len(tie.value) >= 6:
            ox = float(tie.value[3])
            oy = float(tie.value[4])
        # nodata sometimes stored in GDAL_NODATA tag
        nod = tags.get("GDAL_NODATA")
        if nod is not None:
            try:
                arr = np.where(arr == float(nod.value), np.nan, arr)
            except (TypeError, ValueError):
                pass
        return arr, xres, yres, ox, oy, crs, "tifffile", georef


def load_raster(path):
    errs = []
    for loader in (_load_rasterio, _load_tifffile):
        try:
            return loader(path)
        except ImportError as e:
            errs.append(str(e))
        except Exception as e:  # file exists but this backend choked
            errs.append(f"{loader.__name__}: {e}")
    raise RuntimeError("; ".join(errs) or "no raster backend available")


def _load_band_only(path):
    """Just the 2-D array (for the depth raster); reuse the same backends."""
    arr = load_raster(path)[0]
    return arr


# ---- metrics ---------------------------------------------------------------
def _pct(a, q):
    return round(float(np.nanpercentile(a, q)), 3)


def _maybe_downsample(arr, max_cells):
    r, c = arr.shape
    if r * c <= max_cells:
        return arr, 1
    import math
    step = int(math.ceil(math.sqrt(r * c / max_cells)))
    return arr[::step, ::step], step


def analyze(elev_path, depth_path=None, buildable_slope=15.0, grid=16,
            max_cells=4_000_000):
    arr, xres, yres, ox, oy, crs, backend, georef = load_raster(elev_path)
    arr = arr.astype("float64")
    full_shape = list(arr.shape)
    arr, step = _maybe_downsample(arr, max_cells)
    sx, sy = xres * step, yres * step

    valid = np.isfinite(arr)
    out = {
        "file": elev_path,
        "backend": backend,
        "crs": crs,
        "georeferenced": bool(georef),
        "pixel_size_m": [round(sx, 4), round(sy, 4)],
        "raster_shape": full_shape,
        "downsample_step": step,
        "notes": [],
    }
    if not georef:
        out["notes"].append(
            "Pixel size / origin not found in tags; assumed 1 m. Slope %% and "
            "coordinates are approximate — prefer the rasterio backend.")
    if step > 1:
        out["notes"].append(
            f"Raster downsampled by {step}x for speed ({full_shape[0]}x"
            f"{full_shape[1]} cells); stats are representative, not per-cell.")
    if valid.sum() == 0:
        out["notes"].append("No valid elevation cells (all nodata).")
        return out

    ev = arr[valid]
    out["elevation_m"] = {
        "min": round(float(ev.min()), 3),
        "max": round(float(ev.max()), 3),
        "mean": round(float(ev.mean()), 3),
        "relief": round(float(ev.max() - ev.min()), 3),
        "p10": _pct(ev, 10), "median": _pct(ev, 50), "p90": _pct(ev, 90),
    }

    # Slope (percent) from the gradient; fill nan to avoid propagation, then mask.
    filled = np.where(valid, arr, np.nanmean(ev))
    gy, gx = np.gradient(filled, sy, sx)  # rows=y, cols=x
    slope_pct = np.sqrt(gx * gx + gy * gy) * 100.0
    slope_v = slope_pct[valid]

    hist = {}
    for lo, hi in BUCKETS:
        label = f"{lo}-{hi if hi != float('inf') else '+'}%"
        m = (slope_v >= lo) & (slope_v < hi)
        hist[label] = round(float(m.mean()), 4)
    out["slope_pct"] = {
        "mean": round(float(slope_v.mean()), 3),
        "median": _pct(slope_v, 50),
        "p90": _pct(slope_v, 90),
        "histogram_fraction": hist,
    }
    out["buildable"] = {
        "slope_threshold_pct": buildable_slope,
        "fraction_buildable": round(float((slope_v <= buildable_slope).mean()), 4),
        "note": "fraction of valid land at or below the slope threshold "
                "(flat enough for normal development).",
    }

    # Aspect (compass direction the slope faces), 8 bins.
    aspect = (np.degrees(np.arctan2(-gx, gy)) + 360.0) % 360.0
    asp_v = aspect[valid & (slope_pct > 1.0)]  # ignore ~flat cells
    if asp_v.size:
        idx = ((asp_v + 22.5) // 45).astype(int) % 8
        counts = np.bincount(idx, minlength=8)
        out["aspect_fraction"] = {ASPECTS[i]: round(float(counts[i] / counts.sum()), 3)
                                  for i in range(8)}

    # Coarse block grid to locate the flattest buildable areas in real coords.
    out["blocks"] = _block_grid(arr, slope_pct, valid, sx, sy, ox, oy, step,
                                grid, buildable_slope)

    # Optional depth raster -> water + flood.
    if depth_path:
        out["water"] = _water_flood(depth_path, arr, valid, ev, max_cells)

    return out


def _block_grid(arr, slope_pct, valid, sx, sy, ox, oy, step, grid, thr):
    r, c = arr.shape
    bl = max(1, grid)
    rows = np.array_split(np.arange(r), min(bl, r))
    cols = np.array_split(np.arange(c), min(bl, c))
    blocks = []
    for bi, rr in enumerate(rows):
        for bj, cc in enumerate(cols):
            sub_valid = valid[rr[0]:rr[-1] + 1, cc[0]:cc[-1] + 1]
            if sub_valid.sum() == 0:
                continue
            sub_slope = slope_pct[rr[0]:rr[-1] + 1, cc[0]:cc[-1] + 1][sub_valid]
            sub_elev = arr[rr[0]:rr[-1] + 1, cc[0]:cc[-1] + 1][sub_valid]
            # real-world bbox of this block (top-left origin, y decreasing)
            x0 = ox + cc[0] * sx
            x1 = ox + (cc[-1] + 1) * sx
            y0 = oy - rr[0] * sy
            y1 = oy - (rr[-1] + 1) * sy
            blocks.append({
                "block": [bi, bj],
                "bbox_xy": [round(min(x0, x1), 1), round(min(y0, y1), 1),
                            round(max(x0, x1), 1), round(max(y0, y1), 1)],
                "mean_elevation_m": round(float(sub_elev.mean()), 2),
                "mean_slope_pct": round(float(sub_slope.mean()), 2),
                "buildable_fraction": round(float((sub_slope <= thr).mean()), 3),
            })
    flattest = sorted(
        [b for b in blocks if b["buildable_fraction"] >= 0.5],
        key=lambda b: (b["mean_slope_pct"], -b["buildable_fraction"]))[:8]
    return {
        "grid": bl,
        "note": "bbox_xy is [minx,miny,maxx,maxy] in the raster CRS (meters). "
                "flattest_buildable ranks blocks best for dense/large development.",
        "flattest_buildable": flattest,
        "count": len(blocks),
    }


def _water_flood(depth_path, elev, valid, ev, max_cells):
    try:
        depth = _load_band_only(depth_path)
    except Exception as e:
        return {"error": f"could not read depth raster: {e}"}
    depth, _ = _maybe_downsample(depth.astype("float64"), max_cells)
    if depth.shape != elev.shape:
        return {"error": f"depth shape {list(depth.shape)} != elevation "
                         f"{list(elev.shape)}; export both at the same resolution."}
    water = np.isfinite(depth) & (depth > 0.01)
    # Denominator is the mapped area (land-or-water); water cells often still
    # carry a finite bed elevation, so union rather than sum to avoid double count.
    area = float((valid | water).sum())
    water_frac = float(water.sum()) / max(1.0, area)
    # Low-lying land = valid land in the bottom decile of elevation, a rough
    # flood-exposure proxy near the waterline.
    land = valid & ~water
    res = {
        "water_fraction": round(water_frac, 4),
        "max_depth_m": round(float(np.nanmax(depth)) if np.isfinite(depth).any() else 0.0, 2),
    }
    if land.sum():
        low_thr = float(np.nanpercentile(elev[land], 10))
        low = land & (elev <= low_thr)
        res["waterline_elevation_m_approx"] = round(low_thr, 2)
        res["low_lying_land_fraction"] = round(float(low.sum()) / float(land.sum()), 4)
        res["note"] = ("low_lying_land_fraction = share of land in the lowest "
                       "elevation decile — first to flood / needs drainage; keep "
                       "dense development above it.")
    return res


def main(argv=None):
    ap = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("elevation", help="Path to a Carto *Elevation*.tif")
    ap.add_argument("--depth", help="Optional Carto *Depth*.tif for water/flood")
    ap.add_argument("--buildable-slope", type=float, default=15.0,
                    help="Max slope %% considered buildable (default 15)")
    ap.add_argument("--grid", type=int, default=16, help="Block grid resolution")
    ap.add_argument("--max-cells", type=int, default=4_000_000,
                    help="Downsample above this many cells")
    args = ap.parse_args(argv)

    import os
    if not os.path.exists(args.elevation):
        sys.stderr.write(json.dumps({
            "error": f"file not found: {args.elevation}",
            "hint": "Export the Elevation raster from Carto (Feature tab -> raster).",
        }) + "\n")
        return 2

    try:
        result = analyze(args.elevation, depth_path=args.depth,
                         buildable_slope=args.buildable_slope, grid=args.grid,
                         max_cells=args.max_cells)
    except RuntimeError as e:
        sys.stderr.write(json.dumps({
            "error": "no GeoTIFF backend available or read failed",
            "detail": str(e),
            "hint": "pip install rasterio  (preferred)  OR  pip install tifffile",
            "fallback": f"gdalinfo -stats \"{args.elevation}\"  gives min/max/mean "
                        "if GDAL is on PATH.",
        }) + "\n")
        return 4

    json.dump(result, sys.stdout, indent=2)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
