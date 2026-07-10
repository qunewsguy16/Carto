---
name: city-planning-fundamentals
description: >-
  Expert city-planning guidance for a Cities: Skylines II city: land use and
  zoning strategy, density gradients, mixed use, neighborhood structure, the
  goods and services a functioning city needs (utilities, food, health,
  education, safety, jobs, retail, industry and supply chains), jobs-housing
  balance, and lessons from real city development history and urban morphology.
  Use for high-level "how should I plan, grow, zone, or balance my city"
  questions, "why is my city failing / not growing / losing money", picking a
  city style or era, or analysis of Carto Zoning, Building, Area/District, and POI
  exports.
---

# City planning fundamentals

Expert planning for the whole organism of a city — land use, density, the balance
of jobs/housing/services, the supply chains that keep it fed and supplied, and the
historical patterns that make a city feel real. Roads (road-network-design),
transit (transit-planning), public space (public-space-design), and terrain
(terrain-responsive-layout) are the other four legs; this skill sets the land-use
program they serve.

## The core frame

A city works when four things are in balance:

1. **Land use** — the right *mix* (residential / commercial / industrial /
   office) and the right *adjacency* (compatible uses together, conflicting uses
   buffered).
2. **Density gradient** — intensity **highest at the center / on transit** and
   **stepping down outward**. Random density scatter causes traffic and service
   strain; a gradient concentrates demand where infrastructure can serve it.
3. **Jobs–housing balance** — enough jobs near enough homes that not everyone
   commutes across the city at once. Check district `Employee` vs `Resident`.
4. **Services & supply** — every home within reach of the services it needs, and
   every industry connected to its inputs and markets (see services-and-goods).

## Workflow

1. **Have data?** Run **carto-data-analysis** on `*Zoning*.json`, `*Building*.json`,
   `*Area*.json`, `*POI*.json`. Read: zoning/density mix, jobs–housing (Area
   `Employee` vs `Resident`), coverage gaps (POI vs population bins), low-`Value`
   or high-`Age` areas (redevelopment / decline).
2. **Diagnose against the four balances** above.
3. **Choose a form/era** if the user wants character (city-form-history) and let
   it guide block size, density, and street pattern.
4. **Deliver a staged land-use plan**: what to zone where, at what density, with
   which services, in what order — keyed to real districts/coordinates.

## References

- `references/land-use-and-zoning.md` — zoning types, adjacency & buffering,
  density gradients, mixed use, TOD, industrial siting; reading Carto zoning data.
- `references/city-form-history.md` — development-history patterns (organic,
  grid, Haussmann/City Beautiful, Garden City, streetcar suburb, auto sprawl, New
  Urbanism/TOD) and what each implies for your layout.
- `references/services-and-goods.md` — the full checklist of goods & services a
  city needs, service coverage radii, and industrial supply chains
  (extractor → processing → commerce → export).

## Common diagnoses

- **Not growing / high vacancy** → demand imbalance: too much of one zone, or
  missing services/jobs. Check the zoning mix and unmet residential/commercial
  demand; add the scarce use, not more of the abundant one.
- **Traffic despite good roads** → jobs and housing are segregated across the
  city (everyone commutes). Mix uses; add local jobs/retail near housing.
- **Losing money** → over-servicing (services far exceeding coverage need) or
  under-taxed low-value land; fix coverage efficiency and the value gradient.
- **Pollution / abandonment** → conflicting adjacency (industry beside housing);
  buffer or relocate, and separate heavy industry downwind/downstream.
