# Terrain metrics & thresholds

How to read `terrain_stats.py` output and turn it into land-use and road
decisions. Slope is percent (rise/run × 100); 100% = 45°. These thresholds come
from standard site-planning and AASHTO grade practice, adapted to CS2's coarser
tools.

## Slope → land-use suitability

| Slope | Suitability | Use it for |
|---|---|---|
| 0–5% | Ideal | Everything: dense downtown, large footprints, rail yards, airports, industry, sports fields. Grid works cleanly. |
| 5–10% | Good | Most development; streets should start bending toward contours; expect minor cut/fill. |
| 10–15% | Marginal | Low-density residential on contour-following streets; avoid large flat-footprint buildings; terracing needed. |
| 15–25% | Poor | Special hillside housing, switchback access only; mostly better as parks/green. |
| >25% | Avoid | Preserve as natural slope/forest; roads need heavy engineering and look unrealistic if forced. |

The script's `buildable.fraction_buildable` (default threshold 15%) is your
headline "how much of this map can I normally build on." Low buildable fraction
→ a compact, terrain-hugging city, not a sprawling grid.

## Slope → road grade limits (by class)

Keep road grades under these (AASHTO-style maxima; lower is better, especially
for freight and transit):

| Class (Carto `Category`) | Desirable max grade | Absolute max |
|---|---|---|
| Highway / freeway | 3–4% | 6% |
| Large / major arterial | 5–6% | 8% |
| Medium / collector | 7–8% | 10% |
| Small / local | 8–10% | 12–15% (short) |
| Rail (`Tram`/`Subway`/`Train`) | 2–3% | 4% (rail hates grades) |

If the terrain slope along a desired alignment exceeds the class limit, the road
must **follow contours** (longer, curved), **switchback**, or accept **cut/fill**
(shows as `Elevation`≠0 in the Network export). Rail especially wants valley
floors, gentle grades, or tunnels.

## Aspect (slope facing)

`aspect_fraction` (N/NE/…/NW) = which way slopes face. Useful for realism and
livability: pole-facing slopes (N in the northern hemisphere) are colder/shaded;
sun-facing slopes (S) are prime residential; prevailing-wind-facing slopes catch
weather. Not a hard constraint in CS2 but adds authenticity to where you put
premium housing vs utilities.

## Relief & structure

`elevation_m.relief` (max−min) tells you the map's drama. Read the landform
*structure*, not just averages:
- **Ridges** (local elevation maxima, lines of high ground) → scenic low-density
  or a spine road with views; keep dense development off the very top for realism.
- **Valleys** (minima, drainage lines) → natural corridors for arterials, rail,
  rivers, and greenways; but watch flooding on the floor.
- **Benches / plateaus** → the `blocks.flattest_buildable` list surfaces these
  with real-coordinate bboxes; these are your best downtown / large-district
  sites.

## Water & flood (`--depth`)

- `water_fraction` = share of the map under water (lakes/sea/rivers).
- `max_depth_m` = deepest water (harbor/ferry feasibility).
- `waterline_elevation_m_approx` = elevation of the lowest land decile — anything
  near it is flood-exposed.
- `low_lying_land_fraction` = share of land in that lowest decile. **Keep dense
  development, critical services (hospitals, power, water treatment), and rail
  above it**; use low ground for parks, drainage, working waterfront, or
  stormwater retention. Realistic cities put value on high-and-dry ground and
  amenities on the floodable edge.

## Turning metrics into siting

1. Downtown / big districts → highest `buildable_fraction` blocks with large
   contiguous flat area, well-connected, **above** the low-lying band.
2. Highways/rail → valley/contour alignments meeting the grade limits above.
3. Hillsides (10–20%) → low-density contour neighborhoods with switchback local
   streets.
4. Steep (>25%) & flood band → preserve / parks / greenways.
Always report the real-coordinate bbox so the user can find the spot in-game.
