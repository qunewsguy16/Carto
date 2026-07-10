# CS2 network mapping & reading Carto Network data

Translate the standards into what you actually do in Cities: Skylines II, and how
to read the game's own numbers back out of a Carto `Network` export.

## Standard class → CS2 road choice

CS2 road assets pre-bundle lane count, width, speed, median, parking, and
transit/bike lanes. Your job is to pick the asset that matches the **functional
class** and terrain, not to over-build.

| Functional class | CS2 asset family | Carto `Category` it exports as |
|---|---|---|
| Local street | Small (two-lane) roads, alleys; low speed; on-street parking | `Small` |
| Collector | Medium roads (2–4 lane), often with parking/trees; some transit/bike lanes | `Medium` |
| Minor/major arterial | Large roads (4–6 lane, divided, median, dedicated bus/tram lanes) | `Large` |
| Freeway/expressway | Highway assets (limited access, no zoning, ramps/interchanges) | `Highway` |
| Dedicated transit | Bus lanes on roads; tram tracks; subway/train track | `Bus`,`Tram`,`Subway`,`Train` |
| Bike/ped | Bike-lane roads; pedestrian paths | `Bicycle`,`Pathway` |

Guidance:
- Use **Highway** assets only for true limited-access mobility; they don't accept
  zoning — keep them for the skeleton, feed them via ramps and arterials.
- Put **dedicated bus/tram lanes** in the median of `Large` arterials (reserve the
  median for this from the start).
- Prefer **more connections of modest roads** over a few oversized ones
  (connectivity beats capacity).
- Use CS2's **one-way** roads to build one-way pairs on dense grids (doubles
  effective capacity, simplifies signals) — they export with `Direction`.

## Junction tools in CS2

- **Roundabouts** for balanced moderate junctions (build a circle or use a
  roundabout asset). Great default.
- **Signalized/stop** control is managed via junction settings / mods; align to
  the control guidance in `intersections-interchanges.md`.
- **Interchanges**: build diamonds as the default freeway×arterial; use
  DDI/SPUI/parclo/stack per the volume table. Watch **ramp spacing** — CS2 punishes
  weaving hard; add collector-distributor lanes when ramps are close.
- **Grade separation**: use elevation/tunnel tools; the result exports with
  `Elevation`≠0.

## Reading a Carto `Network` export for level of service

Fields (see carto-export-reference for full list):

- **Level of service (LOS)** ≈ `Volume ÷ Capacity`:
  - < 0.6 → A–C (free/stable)
  - 0.6–0.85 → D (busy but OK)
  - 0.85–1.0 → E (at capacity, fragile)
  - ≥ 1.0 → F (over capacity, jams)
- **Hierarchy mix**: sum `Length` by `Category` (carto-data-analysis recipe 3).
  Expect a broad base of `Small`/`Medium`, a thinner set of `Large`, a little
  `Highway`. Inverted pyramids (mostly `Large`/`Highway`) are over-built stroady
  networks; missing `Large` means arterials are absent and locals are overloaded.
- **`Direction`**: confirms one-way pairs; a lone one-way with no pair often
  strands access.
- **`Limit` vs `Category`**: speed should rise with class. A `Small` road at high
  `Limit` invites cut-through; a `Large` arterial at low `Limit` wastes capacity.
- **`Lane`/`Width` vs `Category`**: a `Highway` with too few `Lane`s is
  under-built; a `Small` road with many lanes is a stroad candidate.
- **`Elevation`**: grade-separated/bridged segments; check they align with steep
  `terrain_stats.py` slopes (real) rather than gratuitous bridges.

## From diagnosis to in-game action (always close with this)

Translate findings into concrete moves, keyed to real coordinates from the
export, e.g.:
- "Segment near (x, y) is `Small` at v/c 1.2 carrying through-traffic — build a
  parallel `Large` arterial one block east and downgrade this to local."
- "Diamond at (x, y) backs up on left turns — rebuild as a DDI."
- "Two on-ramps within ~150 m near (x, y) are weaving — add a C-D lane or space
  them out."
- "Arterial grid missing between districts A and B — add a `Large` road on the
  valley alignment (grade < 6%)."
