# Network & service design

Once modes are chosen, design the **network shape**, **stop spacing**,
**frequency**, and **transfers** so the system is both reachable and fast — the
two goals that trade off.

## Coverage vs directness (the core tension)

- **More stops / winding routes** → more people within walking distance
  (coverage) but slower, less reliable service.
- **Fewer stops / straight routes** → faster, more ridership per vehicle
  (ridership/speed) but longer walks.
Agencies choose a blend by context: **coverage** in low-density areas (a lifeline
service), **ridership** on dense corridors (fast, frequent, straight). Decide
per line which goal it serves; don't make every line do both badly.

## Stop spacing

Spacing = `Length ÷ (Stop − 1)` (compute from Carto `Route`). Targets:

| Mode | Typical stop spacing |
|---|---|
| Local bus | 200–400 m (dense) up to 800 m (suburban) |
| Tram / BRT | 400–800 m |
| Metro | 800–1,200 m |
| Commuter rail | 1.5–5+ km |

Too tight → the vehicle never reaches speed (slow, bunching). Too wide → poor
access, low ridership. Space stops at **demand nodes** (centers, dense blocks,
transfer points, big destinations), not evenly for its own sake.

## Frequency / headway

**Frequency is freedom.** A route people can use without a timetable (≈ every
10 min or better) carries far more than an infrequent one, even on the same
alignment. Priorities:
- Run the **trunk** lines frequently; let **feeders** time to meet them.
- Concentrate service where demand is (from `Passenger`/`Usage`) rather than
  spreading vehicles thin across many weak lines.
- A crowded line (`Usage` high) needs **more vehicles/frequency** or a **bigger
  mode**, not more stops.

## Network shapes

| Shape | How it works | Strengths | Watch out |
|---|---|---|---|
| **Radial (hub-and-spoke)** | All lines to the center | Great for monocentric cities; simple | Center overloads; cross-town trips force a downtown transfer |
| **Grid** | Frequent lines on a grid, transfer at crossings | Anywhere-to-anywhere with one transfer; scales | Needs high frequency to make transfers painless |
| **Trunk-and-feeder** | High-capacity trunk + buses feeding stations | Efficient: rail does the heavy lifting, buses gather | Requires good transfer hubs & timed feeders |
| **Radial + circumferential** | Spokes + ring line(s) | Ring relieves the center, links spokes | Ring needs enough demand to justify |

Most good systems are **hybrids**: a rail trunk (radial or a few crossing lines),
a bus grid/feeders, and a ring or crosstown once the city is big.

## Transfers & hubs

- Put **interchange hubs** where lines cross or modes meet; co-locate stops so
  transfers are short. One strong hub can knit the whole network.
- **Timed transfers** at feeders (bus meets train) prevent long waits.
- Anchor hubs at big trip generators: downtown, university, stadium, airport,
  harbor.

## Transit-oriented development (TOD)

Ridership is manufactured by land use. Around each rail/BRT stop:
- Zone the **highest density and mix within a short walk**, tapering outward.
- Add walkable streets and public space to the stop (public-space-design).
- Do this **before or with** the line, not after — coordinate with
  city-planning-fundamentals. Density at stops is what makes the expensive mode
  pay off.

## Reducing car traffic (the usual goal)

To actually pull trips off the road:
1. Find the **saturated corridor** (road v/c ≥ 1 from Carto Network).
2. Give it a **separated, frequent** transit line of the right mode (parallel or
   on it, in dedicated ROW so it's faster than the jam).
3. Put **density/parking-light TOD** at its stops so there's demand.
4. Add **feeders/park-and-ride** so suburban trips can reach it.
A frequent metro/tram in dedicated ROW beside a jammed arterial will out-carry any
number of added lanes — that's the whole point of mass transit.

## Reading Carto Route data (recap)

`Transport` (mode fit), `Passenger` (ridership rank), `Usage` (load → upgrade?),
`Stop`+`Length` (spacing), `Route`, `Vehicle`/`Weight` (fleet/crowding). Combine
with density (`Building`) at stops and road v/c on the corridor to prioritize.
