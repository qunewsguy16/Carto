# Workflow recipes

Copy-run analysis recipes: locate → run script → read metric → apply threshold →
hand to the knowledge skill. All coordinates come back in real meters.

## 1. "Where should downtown / a large district go?"

```bash
python3 scripts/terrain_stats.py *Elevation*.tif --depth *Depth*.tif --grid 20
```
Read `blocks.flattest_buildable` — the top entries are large flat, buildable
areas with real-coordinate bboxes. Cross-check they're **above**
`water.waterline_elevation_m_approx` and near existing/planned arterials. Hand
the winning bbox to **city-planning-fundamentals** (land use) and
**road-network-design** (skeleton). → terrain-responsive-layout for realism.

## 2. "Fix my traffic / find the bottlenecks."

```bash
python3 scripts/geojson_summary.py *Network*.json
```
Read `congestion`: `share_over_0.85` and `segments_at_or_over_0.85_vc`. If high,
the network is capacity-short. Then decide *why* with **road-network-design**:
- Bottleneck on `Small`/`Medium` roads carrying through-traffic → hierarchy
  failure (local roads doing arterial work); add/upgrade a parallel arterial.
- Bottleneck on `Highway` at ramps → interchange/weaving problem.
- Whole corridor saturated → capacity is a **transit** problem, not a lane
  problem; hand to **transit-planning** (a rail line moves far more than a lane).

## 3. "Is my road hierarchy balanced?"

```bash
python3 scripts/geojson_summary.py *Network*.json
```
Read `length_by_category`. Healthy networks are mostly local streets with a thin
skeleton of arterials and a little freeway (rough real-world orders of magnitude:
most lane-miles local/collector, a minority arterial, a few % freeway). If
`Highway`+`Large` dominate total length, the city is over-built for cars
(stroady, expensive); if there are almost no arterials, local streets are
overloaded (see recipe 2). → road-network-design.

## 4. "Check my zoning / density balance."

```bash
python3 scripts/geojson_summary.py *Zoning*.json
python3 scripts/geojson_summary.py *Building*.json
```
Read `categories.Zoning`/`Zone` and `categories.Density`. Look for: a residential
monoculture (no jobs → commute traffic), industry with no buffer, `High` density
scattered far from transit/center (should be a gradient). Cross with district
**Area** stats (`geojson_summary.py *Area*.json`) for jobs–housing balance
(`Employee` vs `Resident`). → city-planning-fundamentals.

## 5. "Service / amenity coverage gaps."

```bash
python3 scripts/geojson_summary.py *POI*.json
python3 scripts/geojson_summary.py *Building*.json      # for Category + Location
```
Read `categories.Category` and `spatial_bins` to see where services cluster vs
where population (Building `Household`/`Resident`) concentrates. A populated
spatial bin with no nearby POI of a needed type (health, fire, school, transit)
is a coverage gap. → city-planning-fundamentals (services-and-goods) or
public-space-design (parks).

## 6. "Rank transit lines by ridership / utilization."

```bash
python3 scripts/geojson_summary.py *Route*.json
```
Read `categories.Transport` and the `Passenger`/`Usage`/`Stop`/`Length`
aggregates. Compute stop spacing = `Length ÷ (Stop−1)` per line if you read
features directly. Packed + high usage → upgrade mode; empty → re-route or cut. →
transit-planning.

## 7. "Flood / drainage risk."

```bash
python3 scripts/terrain_stats.py *Elevation*.tif --depth *Depth*.tif
```
Read `water.low_lying_land_fraction` and `waterline_elevation_m_approx`. Flag any
dense zoning or critical service sitting in the low band (cross-reference the
Building/Zoning export by coordinate). → terrain-responsive-layout.

## Notes on running

- Globs like `*Elevation*.tif` assume you're in the export folder; otherwise pass
  full paths. If multiple maps' files are present, disambiguate by base name.
- If `terrain_stats.py` reports `georeferenced: false` or degrades to a hint,
  tell the user to install `rasterio` (or `tifffile`) and/or re-export; don't
  invent slope numbers.
- Translate every result into findings + in-game actions. Never paste raw JSON at
  the user.
