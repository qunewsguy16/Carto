# GeoJSON field interpretation

What each Carto attribute *means for planning* — beyond the raw type. Types are
authoritative (from `IO/IO.cs`). Field keys are as they appear in GeoJSON
`properties`; Shapefile truncates to ≤10 chars.

## Reading the road network (`Network`)

| Field | Planner reading |
|---|---|
| `Category` | Functional-class proxy. `Highway` = mobility spine; `Large` ≈ major arterial; `Medium` ≈ minor arterial / collector; `Small` = local street. `Bus`/`Bicycle` flag dedicated lanes; `Tram`/`Subway`/`Train` are transit rights-of-way; pipes/cables are utilities, not roads. |
| `Volume` ÷ `Capacity` | **v/c ratio = congestion.** <0.6 free-flow; 0.6–0.85 stable but busy; 0.85–1.0 approaching capacity (LOS E); ≥1.0 over capacity (LOS F, jams). Rank segments by this to find the real bottlenecks. |
| `Load` | Utilization; corroborates v/c. |
| `Lane`,`Width` | Cross-section. A `Highway` with 2 lanes is under-built; a local street with 6 lanes is over-built (stroad — see road-network-design). |
| `Limit` | Speed limit — should rise with class (local→arterial→highway). Mismatches (fast local streets, slow arterials) signal a hierarchy problem. |
| `Direction` | One-way vs two-way; one-way pairs boost capacity but hurt access. |
| `Length` | Sum by `Category` to see the hierarchy mix (see recipe). |
| `Elevation` | >0 → bridge/embankment/tunnel; flags grade separation and terrain conflict. |

## Reading buildings & zoning (`Building`, `Zoning`, `Area`)

| Field | Planner reading |
|---|---|
| `Zone`/`Zoning` | Land use: Residential / Commercial / Industrial / Office. Check the **mix** and **adjacency** (industry next to housing = conflict). |
| `Density` | `Generic`/`Low`/`Medium`/`High`. Density should **step down** from center/transit outward (gradient), not scatter randomly. |
| `Height`,`Storey`,`Level` | Development intensity; low `Level` + old `Age` in a high-value area = redevelopment opportunity. |
| `Household`,`Resident` | Population loaded on the parcel/district. |
| `Employee`,`Labor`,`Company`,`Wage` | Jobs. Compare district `Resident` vs `Employee` for **jobs–housing balance** (near 1.0 within a commute-shed reduces cross-town traffic). |
| `Value` | Desirability proxy; rises with parks/services, falls with pollution/noise. Low value near amenities = a fixable problem. |
| `Category` | Service/building type (police, fire, health, education, power, water, sewage, park, parking, admin, extractor, farmland…). Use for coverage checks. |
| `Age` | Redevelopment candidates; abandonment risk if paired with low value. |
| `Area` (district) | Denominator for densities (residents/ha, jobs/ha). |

## Reading transit (`Route`)

| Field | Planner reading |
|---|---|
| `Transport` | Mode: Bus/Tram/Subway/Train/Ferry/Ship/Airplane/Taxi/Helicopter. Mode should match corridor demand (see transit-planning bands). |
| `Passenger` | Ridership. Rank lines; near-empty lines waste service, packed lines need more capacity or a mode upgrade. |
| `Usage` | Utilization (load vs capacity). High + high `Passenger` = upgrade mode; low = re-route or thin frequency. |
| `Stop` | Stop count; with `Length` gives **stop spacing** = Length ÷ (Stop−1). Too tight → slow; too wide → poor access (see transit norms). |
| `Length` | Line length (m). |
| `Vehicle`,`Weight` | Fleet assigned / crowding. |

## Reading POIs (`POI`)

`Category` + `Address` + `Location` geometry → **coverage analysis**: for each
service type, is every populated area within its effective range? Gaps are where
to place the next station (see services-and-goods).

## Cross-referencing rasters

All rasters share the grid, so you can ask combined questions: high `Volume`
roads over steep `Elevation` (grade conflict), low building `Value` co-located
with a pollution raster, dense `Zoning` in a `Depth`>0 flood band. When you need
this, run `terrain_stats.py` for the raster side and `geojson_summary.py` (or a
direct read) for the vector side, then reason across the two by coordinate.
