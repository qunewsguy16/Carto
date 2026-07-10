---
name: terrain-responsive-layout
description: >-
  Design realistic city and road layouts that respond to terrain and topography in
  Cities: Skylines II. Use when the map has hills, slopes, valleys, ridges, cliffs,
  rivers, lakes, coastline, or flood-prone land and the user wants a layout that
  follows contours, respects grades, manages drainage, and looks natural rather
  than a flat grid stamped on hills — or when interpreting Carto terrain rasters
  (*Elevation*.tif, *Depth*.tif) into buildable areas, slope-appropriate road
  alignments, waterfronts, and where to place dense vs low development. The lead
  skill for "where should things go on this map" and "make it look realistic".
---

# Terrain-responsive layout

Real cities are shaped by their land. The single rule that makes a CS2 city look
real and work well:

> **Let the terrain decide the layout.** Grid the flats, follow the contours on
> slopes, route through valleys, build on high-and-dry ground, and give the steep
> and the flood-prone back to nature.

Stamping a flat grid across hills is the tell-tale sign of a gamey city (and it
creates ugly cut/fill and steep, unusable streets). This skill reads the land
first and lets everything else — roads, zoning, transit, parks — obey it.

## Always analyze the land first

If terrain exports exist, **start here every time**:

```bash
python3 <carto-data-analysis>/scripts/terrain_stats.py *Elevation*.tif --depth *Depth*.tif --grid 20
```

Read (thresholds in carto-data-analysis `references/terrain-metrics.md`):
- `buildable.fraction_buildable` — how much of the map is easily developable.
- `blocks.flattest_buildable` — real-coordinate bboxes of the best big-development
  sites (downtown, large districts, yards, airports).
- `slope_pct.histogram_fraction` — the flat/marginal/steep breakdown.
- `elevation_m.relief` + structure — ridges, valleys, benches.
- `water.*` — water extent, waterline elevation, low-lying/flood band.
- `aspect_fraction` — sun/shade/wind exposure for premium siting realism.

No terrain files? Ask the user to export the **Elevation** (and **Depth**) rasters
from Carto (Feature tab → raster), or reason qualitatively from the visible
landform — but don't invent slope numbers.

## From land to layout

1. **Classify the land** (from slope): flats (0–5%) → anything; gentle (5–10%) →
   most uses with bending streets; marginal (10–15%) → low-density contour
   neighborhoods; steep (>15–25%) → parks/preserve.
2. **Place the big stuff on the best benches** — downtown and large footprints go
   on the flattest, most connected, **above-flood** blocks the script found.
3. **Route the skeleton with the land** — freeways/arterials/rail follow **valleys
   and contours** within their grade limits (hand alignment specifics to
   road-network-design); rail especially wants gentle grades / valley floors.
4. **Density by ground** — highest density on accessible flats and at transit;
   low density on slopes; nothing dense in the flood band.
5. **Water & steep land → public realm** — waterfronts become promenades/parks
   (public-space-design), steep scenic slopes become greenbelt, valley streams
   become greenway + drainage.
6. **Drainage & flood** — keep critical services and dense zoning above the
   low-lying band; use low ground for parks, retention, working waterfront.

## Reference

- `references/landform-urbanism.md` — grade limits by road class, contour vs grid,
  switchbacks/benching/cut-fill realism, ridge vs valley development, drainage and
  flood avoidance, and how to make natural-looking curvature.

## Hand-offs

Terrain leads the whole-city sequence: it constrains **road-network-design**
(alignments/grades), **city-planning-fundamentals** (where density/services go),
**transit-planning** (rail grades, valley corridors), and **public-space-design**
(water, ridgelines, steep land). Produce the land classification here, then let
each specialist design within it.
