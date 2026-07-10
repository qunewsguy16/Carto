# Land use & zoning

How to assign and arrange the city's uses. CS2 zones map to four categories —
**Residential, Commercial, Industrial, Office** — each with a **density**
(Low/Medium/High). The art is the mix, the gradient, and the adjacencies.

## The four uses (and what they need)

- **Residential** — where people live. Wants: quiet, services nearby (school,
  health, parks, shops), transit/road access to jobs, good land value (views,
  low pollution/noise). Split Low (houses) / Medium / High (apartments).
- **Commercial** — retail & services selling to residents and tourists. Wants:
  visibility, foot/vehicle traffic, proximity to housing (customers) and to goods
  (industry/import for stock). Lines arterials and centers.
- **Industrial** — makes/extracts/processes goods; hires lower-education labor.
  Wants: freight access (highway/rail/port), buffering from housing, its input
  resources; produces pollution. Keep downwind/downstream and on the edge.
- **Office** — tertiary/knowledge jobs; hires educated labor; low pollution.
  Wants: central/transit locations, can sit near/among housing and commercial.
  The clean job source for a mature city.

## Density gradient (the master rule)

Intensity should be **highest at the center and along transit corridors**, and
**decline outward**:

```
High density  ── downtown core, major transit stops
Medium        ── inner neighborhoods, arterial corridors, secondary centers
Low           ── outer neighborhoods, edges
```
Why: concentrating demand where roads/transit/utilities are strongest lets
infrastructure serve it efficiently; scattering `High` density into the fringe
strands it in traffic and expensive service extensions. In Carto, read
`categories.Density` and the spatial bins — `High` should cluster centrally / near
`Route` stops, not randomly.

## Adjacency & buffering

- **Compatible together:** residential ↔ office ↔ commercial can interleave
  (mixed use). Neighborhood retail *inside* residential is good.
- **Buffer / separate:** industry ↔ residential. Use offices, commercial,
  parks/greenbelts, or arterials/rail as buffers. Put heavy industry **downwind
  and downstream** (cross-reference pollution rasters and terrain flow direction).
- **Edges matter:** the transition between uses is where value and conflict are
  decided; grade it (high→medium→low) rather than slamming towers against houses.

## Mixed use & the 15-minute idea

Cities where daily needs (shops, school, work, park, transit) are within a short
walk generate far less traffic and higher value. Practically:
- Seed each neighborhood with **local commercial** and some **office/jobs** so not
  every trip is cross-town.
- Cluster density and mix at **transit stops** (see TOD below).
- Avoid single-use monocultures — a giant residential-only district guarantees
  rush-hour gridlock (visible as jobs–housing imbalance in Area stats).

## Transit-oriented development (TOD)

Put the **highest density and mix within walking distance of rail/BRT stops**,
tapering with distance. This aligns demand with the highest-capacity
infrastructure, boosts ridership, and raises land value. Coordinate with
transit-planning: zone `High` around `Subway`/`Train`/`Tram` stops before running
the line's frequency up.

## Industrial siting & supply chains

Industry is a network, not a blob (full detail in services-and-goods):
- Place **extractors** (farm/forest/ore/oil) on their resource deposits (resource
  rasters) at the edge, with freight links.
- Place **processing industry** between extractors and the city, on
  highway/rail/port access.
- Let **commercial** sit near housing to sell finished goods.
- Give the whole chain **freight routes that avoid residential streets** (dedicated
  industry road/rail access — coordinate with road-network-design).

## Jobs–housing balance

Aim for roughly enough jobs near enough homes that commuting is distributed, not
all one-directional. From Carto `Area`/district data, compare `Employee` to
`Resident`. A residential monoculture (Employee ≪ Resident) exports all its
workers each morning → gridlock. Fix by adding office/commercial/industry within
the district or an easy transit ride away.

## Reading Carto zoning/building data

- `categories.Zoning`/`Zone` + `Density` → mix and gradient check.
- `Building.Value` low near amenities → mis-zoned or wrong density.
- `Building.Age` high + low `Level`/`Value` → decline/redevelopment candidate;
  consider up-zoning near transit.
- Area `Employee` vs `Resident`, `Profit`, `Wage` → economic health & balance.
- POI `Category` coverage vs population bins → missing services suppressing
  growth/value (hand to services-and-goods).
