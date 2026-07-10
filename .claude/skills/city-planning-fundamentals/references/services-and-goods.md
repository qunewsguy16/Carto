# Goods & services a city needs

A functioning city must **supply its people with services** (within reach) and
**move goods** through supply chains. This is the checklist and the coverage/siting
logic. Cross-reference Carto `POI`/`Building` `Category` and `Area` stats to find
gaps.

## Services checklist (with siting logic & coverage)

Coverage is about **response/access distance**: a service must be close enough to
serve its catchment. Distribute facilities so every populated area is inside range;
adding more than coverage needs just wastes money.

| Service | Why | Siting / coverage logic |
|---|---|---|
| **Water supply** | No water → no growth | Pump from clean source **upstream**; tanks for peak; keep intake above pollution/flow-direction of sewage. |
| **Sewage** | Untreated sewage poisons water | Discharge/treat **downstream & downwind** of intakes and housing; treatment plants reduce pollution. |
| **Electricity** | Powers everything | Generation on the edge (polluting types downwind); high-voltage lines to substations; renewables where terrain suits (wind on ridges, hydro on rivers, solar on flats). |
| **Garbage** | Uncollected trash tanks value/health | Collection within range of all housing; landfills/incinerators on the edge, downwind; recycling reduces load. |
| **Healthcare** | Sick/dead citizens leave | Clinics/hospitals within short response of every neighborhood; hospitals central to their catchment; **above the flood band**. |
| **Fire** | Fires spread | Stations spaced so every building is within a few minutes; more near industry/dense/wood. |
| **Police** | Crime lowers value | Stations covering all districts; more where density/crime is high. |
| **Education** | Elementary→high→university feeds the labor tiers | Schools **within walking distance** of housing (elementary especially); universities central/transit-served. Education level gates office/industry labor. |
| **Deathcare** | Cemeteries/crematoria | Within range of housing; buffered. |
| **Parks & recreation** | Raise land value & happiness | See public-space-design; distribute by hierarchy. |
| **Public transit** | Moves people without cars | See transit-planning; stops within walk of housing/jobs. |
| **Telecom / post / admin** | Modern services & happiness | Central-ish; coverage-based. |

**Coverage method (from Carto):** bin population (`Building.Household`/`Resident`
or district `Resident`) spatially; overlay each service's `POI`/`Building`
`Location`. A populated bin with no in-range facility of a type = a **coverage
gap** → place the next facility there. Over-served, low-population areas = wasted
money → stop adding there.

## The goods supply chain

Goods flow through stages; each stage needs its inputs nearby and freight access:

```
Extraction            Processing             Distribution/Retail        Consumption / Export
─────────────         ─────────────          ────────────────────       ────────────────────
Farm  (fertile land)  Food industry          Commercial (shops)         Residents buy goods
Forest(trees)         Wood/paper industry     Warehouses/logistics       Surplus → export via
Ore   (ore deposit)   Metal/manufacturing     near highway/rail/port      highway / rail / harbor /
Oil   (oil deposit)   Petro/chemical                                       airport
```

Principles:
- **Site extractors on their resource** (use Carto/game resource rasters: fertile,
  ore, oil, fish, forest). No resource → the extractor starves.
- **Processing between extraction and market**, on freight infrastructure.
- **Commercial near housing** to sell finished goods; commercial that can't get
  stock (no local industry, no import route) fails.
- **Import/export**: connect to outside via highway, rail (cargo terminal), harbor
  (cargo port), airport. A city rarely self-supplies everything — plan trade.
- **Keep freight off residential streets**: dedicated industrial road/rail access
  (coordinate with road-network-design). Freight through neighborhoods is a
  classic traffic and pollution failure.

## Self-sufficiency vs trade

- Early game: import what you lack; export your resource surplus for income.
- Mature city: build out local supply chains to capture value, but **specialize**
  around your map's actual resources rather than forcing every industry.
- Read district `Profit`/`Wage`/`Employee` (Area export) to see which sectors pay
  and employ — lean into your strengths.

## Diagnosing from data

- **Growth stalled / abandonment** → likely a missing service (no water/sewage/
  power in range) or unmet demand; find the coverage gap or the scarce zone.
- **Commercial failing** → no goods (missing industry or import route) or no
  customers (no housing nearby).
- **Industry failing** → missing input resource, no freight access, or no labor of
  the right education level.
- **Low land value** → missing amenities/services, or pollution/noise intrusion
  (fix adjacency + add parks/services).
