---
name: carto-data-analysis
description: >-
  Read and analyze Carto's exported files to produce data-driven recommendations
  for a Cities: Skylines II city. Use whenever a Carto export exists or is
  referenced — GeoJSON (Network/Building/Zoning/Area/Route/POI *.json) or GeoTIFF
  (*Elevation*.tif, *Depth*.tif and other rasters) — and the user wants analysis
  grounded in their actual map: terrain slope and buildable area, road-hierarchy
  mix and congestion (Volume/Capacity), zoning/density balance, service coverage
  gaps, or transit ridership. Owns the bundled parsing scripts (terrain_stats.py,
  geojson_summary.py) that every other Carto planning skill relies on. This is the
  integration layer between the game data and the expert-knowledge skills.
---

# Carto data analysis — turn exports into metrics

This skill is the bridge between the player's real map and the planning
knowledge. It **locates** Carto exports, **parses** them into planner-legible
numbers, and hands those numbers to a knowledge skill for interpretation. It does
not give design advice itself — it produces the facts the advice stands on.

## The loop

1. **Locate.** Glob the cwd and `…\ModsData\Carto` for the files you need
   (`*Elevation*.tif`, `*Network*.json`, etc. — see
   `carto-urbanist/references/carto-export-reference.md`). Missing? Tell the user
   exactly what to enable in Carto's Feature/Properties tabs and re-export; do
   **not** invent numbers.
2. **Ingest.**
   - **GeoJSON** (text): small files → `Read` directly. Larger files → run
     `scripts/geojson_summary.py <file>` for counts, per-`Category` breakdowns,
     numeric aggregates, congestion, and spatial bins as JSON.
   - **GeoTIFF** (binary): always run `scripts/terrain_stats.py <elevation.tif>
     [--depth <depth.tif>]`. Never try to read a `.tif` as text.
3. **Compute metrics.** The scripts convert geometry into numbers: slope %,
   buildable %, flat benches, flood cells, v/c congestion, density mix, coverage,
   ridership per line. Thresholds for interpreting them live in
   `references/terrain-metrics.md` and each knowledge skill.
4. **Hand off.** Give the metrics to the matching specialist
   (road-network-design, terrain-responsive-layout, etc.) to interpret against
   standards and produce recommendations.

## Running the scripts

```bash
# Terrain (elevation required; depth optional for flood/water analysis)
python3 scripts/terrain_stats.py /path/to/City_Elevation.tif --depth /path/to/City_Depth.tif

# Any Carto GeoJSON
python3 scripts/geojson_summary.py /path/to/City_Network_Centerline.json
```

Both print a single JSON object to stdout. Parse it and reason over it — don't
paste raw JSON at the user; translate it into findings.

- `geojson_summary.py` is **stdlib-only** (needs just Python 3) — always works.
- `terrain_stats.py` prefers `rasterio`+`numpy`, falls back to `tifffile`+`numpy`,
  and if neither is installed prints an actionable `pip install` hint plus a
  `gdalinfo` fallback **instead of crashing**. If it degrades, tell the user what
  to install; don't guess terrain numbers.

## Field meanings

Full attribute catalog with types and planner interpretation is in
`references/geojson-fields.md`. Terrain thresholds (slope→buildability, grade
limits, flood reading) are in `references/terrain-metrics.md`. Ready-to-run
recipes for common questions ("flattest area for downtown", "rank arterials by
congestion", "coverage gaps") are in `references/workflow-recipes.md`.

## Guardrails

- **No fabricated numbers, ever.** A cited figure must trace to a script run or a
  direct file read. No file → no number; ask for the export.
- **Real meters.** Exports are georeferenced; distances/areas are true meters —
  compare them directly to standards (lane widths, radii, spacing).
- **Report what's missing.** If you sampled or capped anything (e.g. downsampled a
  huge raster), say so; don't imply full coverage you didn't do.
