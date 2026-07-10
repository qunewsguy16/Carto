# Landform urbanism

How to shape streets, blocks, and development to real terrain so a CS2 city is
both **functional** (drivable grades, dry ground, good drainage) and **realistic**
(looks grown, not stamped). Use with `terrain_stats.py` output; slope is percent
(rise/run × 100).

## Grid vs contour: choose by slope

| Slope | Street pattern | Why |
|---|---|---|
| 0–5% (flat) | **Grid** works cleanly | Rectilinear blocks, easy drainage, dense/mixed use |
| 5–10% (gentle) | **Warped grid / gentle bends** | Align the grid to run *along* the gentler direction; streets start following contours |
| 10–15% (marginal) | **Contour-following** streets + short cross-connectors | Roads run along the hill; only short, steeper connectors climb |
| 15–25% (steep) | **Switchbacks / hillside terraces**, low density | Climb with zig-zags; benched building pads |
| >25% | **Preserve** (parks/forest) | Roads here need heavy engineering and look unnatural |

Key idea: on a slope, **run streets along the contour (across the hill)** and let
only a few connectors take the grade. A grid forced straight up a hill produces
streets over the grade limit and massive cut/fill.

## Grade limits (recap, by road class)

Keep longitudinal grades under: **freeway 6%, arterial 8%, collector 10%, local
12–15% (short), rail 4% (prefer 2–3%).** If the terrain along a desired line is
steeper, you must do one of:
- **Follow contours** — lengthen the road along the hillside to cut the grade
  (the natural, realistic fix).
- **Switchback** — zig-zag up steep faces (mountain roads).
- **Cut & fill / bench** — carve the slope for a flatter alignment (shows as
  `Elevation`≠0 in Carto Network); keep it modest for realism.
- **Bridge / tunnel** — span a valley or bore a ridge for high-class roads/rail.

Check the actual slope along your intended alignment against these before drawing
it.

## Landform features → use

- **Valley floors** → natural corridors for arterials, rail, rivers, and greenways
  (gentle grades, logical desire lines) — but mind flooding on the very bottom.
- **Ridgelines** → scenic drives and low-density with views; keep the crest itself
  green for realism; a spine road just below the top reads well.
- **Benches / plateaus / terraces** → the prime flat building sites (the
  `flattest_buildable` blocks); put downtown and large footprints here.
- **Hillsides** → contour neighborhoods, terraced low-density, switchback access.
- **Basins** → grand flat cores (room for grid + boulevards) — but check drainage
  and flood.
- **Coast/lakeshore/riverbank** → waterfronts (public realm), ports where deep
  enough (`max_depth_m`), setbacks above the flood band.

## Density by ground

Put **intensity where the land supports it**: highest density on accessible flats
and at transit; medium on gentle slopes; low on hillsides; **none dense in the
flood band or on steep ground**. This aligns with the density-gradient rule in
city-planning-fundamentals *and* the terrain — the two should reinforce each
other. Premium housing can go on sunny (`aspect` S-facing) slopes with views;
utilities/industry on the less scenic, flatter, well-connected edges.

## Drainage & flood

- **Water flows downhill**; low ground collects it. Read `water.*` from
  terrain_stats: `low_lying_land_fraction` and `waterline_elevation_m_approx` mark
  the flood-exposed band.
- Keep **dense development and critical services (hospital, power, water/sewage,
  rail)** above that band.
- Use **low ground for parks, stormwater retention, greenways, and working
  waterfront** — amenities that tolerate occasional water.
- Put **water intakes upstream** and **sewage outfalls downstream** (use flow
  direction) so the city doesn't drink its own waste — coordinate with
  services-and-goods.
- Stream/river corridors double as **greenway + drainage spine**; don't build over
  them.

## Making it look natural

- **Curves, not kinks.** Follow contours with smooth, gentle curves; avoid sudden
  angle breaks. Real hill roads sweep.
- **Vary block size** with the terrain — bigger regular blocks on flats, smaller
  irregular ones on slopes and around landform features.
- **Let the landform interrupt the grid** — a park on the steep bit, a bend around
  the knoll, a boulevard along the ridge. The seams read as authentic.
- **Anchor the origin to a landform reason** — harbor, river crossing, valley
  mouth, defensible hill (see city-form-history) — and grow outward with the land.

## Workflow recap

1. `terrain_stats.py *Elevation*.tif --depth *Depth*.tif` → classify land.
2. Place big development on `flattest_buildable`, above the flood band.
3. Route skeleton along valleys/contours within grade limits (→
   road-network-design).
4. Grade density to slope + transit (→ city-planning-fundamentals).
5. Water/steep/low land → public realm & drainage (→ public-space-design).
6. Report every placement with the real-coordinate bbox so the user can find it
   in-game.
