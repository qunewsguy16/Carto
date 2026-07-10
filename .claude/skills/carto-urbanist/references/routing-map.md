# Routing map

How to pick the specialist sub-skill(s) for a request. The hub owns ambiguous,
multi-topic, and whole-city requests; single-topic requests may trigger a
specialist directly.

## Intent → skill

| Signals / keywords | Primary skill | Often pair with |
|---|---|---|
| road, street, highway, freeway, arterial, collector, lane, hierarchy, grid, one-way, ramp, interchange, roundabout, intersection, traffic jam, congestion, capacity, LOS, `Network` export | **road-network-design** | terrain (grades), carto-data-analysis (v/c) |
| zoning, land use, residential/commercial/industrial/office, density, mixed-use, growth, sprawl, jobs, housing, tax, services, utilities, hospital/school/police coverage, garbage, supply chain, industry, imports/exports, city style/era/history, `Zoning`/`Building`/`Area`/`POI` export | **city-planning-fundamentals** | transit (corridors), public-space (value) |
| bus, tram, streetcar, metro, subway, light rail, train, ferry, BRT, line, route, stop, headway, frequency, ridership, transfer, hub, TOD, "reduce traffic with transit", `Route` export | **transit-planning** | road (right-of-way), city-planning (density) |
| park, plaza, square, waterfront, promenade, greenway, trail, pedestrian, walkability, livable, beautify, land value, downtown feel, civic, monument, landmark placement | **public-space-design** | city-planning (value), terrain (water/slope) |
| hill, slope, grade, mountain, valley, ridge, cliff, river, lake, coast, shoreline, flood, drainage, "realistic", "follow the land", contour, where should X go on this map, `Elevation`/`Depth` raster | **terrain-responsive-layout** | road (alignment), carto-data-analysis (slope) |
| "analyze my export", "look at my data", a `.tif`/`.json` filename, "based on my city", any request for real numbers/metrics | **carto-data-analysis** | the topical skill that interprets the metrics |

## Tie-breakers

- **A file is mentioned or present** → start with **carto-data-analysis** to
  produce metrics, then hand to the topical skill for interpretation.
- **"Realistic layout on this terrain"** → **terrain-responsive-layout** leads;
  it pulls road-network-design for alignment.
- **"Fix my traffic"** → carto-data-analysis (rank roads by v/c) →
  road-network-design; consider transit-planning if a corridor is saturated
  (add capacity by mode, not just more lanes).
- **"My city is failing / not growing"** → city-planning-fundamentals (services,
  jobs-housing, land-use balance) first; check POI coverage and Area stats.
- **Two topics, equal weight** → handle in the whole-city sequence order
  (terrain → road → land use → transit → public space).

## Whole-city sequence (recap)

terrain-responsive-layout → road-network-design → city-planning-fundamentals →
transit-planning → public-space-design → synthesize one phased plan. See the hub
SKILL.md for the rationale (upstream constraints shape downstream choices).

## Data dependency

**carto-data-analysis** owns the parsing scripts (`terrain_stats.py`,
`geojson_summary.py`). Every other skill that wants real numbers routes through
it rather than parsing files itself — keeps one source of truth and avoids
fabricated figures.
