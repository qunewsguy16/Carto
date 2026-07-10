---
name: transit-planning
description: >-
  Expert mass-transit planning for a Cities: Skylines II city: choosing modes
  (bus, BRT, tram/streetcar, metro/subway, commuter rail, ferry), line and network
  design, stop spacing, coverage vs directness, frequency/headway, transfers and
  intermodal hubs, and transit-oriented development. Use for questions about
  public transport, ridership, reducing car traffic with transit, where to put
  lines and stops, or analyzing Carto Route exports (Transport, Passenger, Usage,
  Stop, Route, Length) and transit POIs. Pairs with road-network-design (rights of
  way) and city-planning-fundamentals (density/TOD).
---

# Transit planning

Expert mass-transit design for Cities: Skylines II. Transit's job is to move
**more people than lanes can** on the corridors that need it — a rail line can
carry the equivalent of many highway lanes on a fraction of the land. Match the
**mode to the demand**, design the **network** for both coverage and speed, and
concentrate **density at stops** (TOD) so the service is used.

## First principles

- **Capacity follows demand.** Don't run a metro on an empty corridor or a lone
  bus on a packed one. Pick the mode whose capacity band fits the corridor
  (mode-selection reference).
- **Speed comes from separation and spacing.** Dedicated right-of-way (median
  bus lanes, tram tracks, grade-separated metro) + sensible stop spacing = a
  service people choose over driving.
- **A network, not lines.** Design trunks, feeders, and transfer hubs so the
  whole system connects; isolated lines underperform.
- **Land use is half of transit.** Ridership needs density and mix at the stops;
  coordinate with city-planning-fundamentals (TOD).

## Workflow

1. **Have data?** Run **carto-data-analysis** on `*Route*.json`: rank lines by
   `Passenger`/`Usage`; compute stop spacing = `Length ÷ (Stop−1)`; check
   `Transport` mode vs demand. Cross-check road `*Network*.json` for saturated
   corridors (v/c ≥ 1) that want transit instead of lanes, and `*Building*.json`
   density near stops.
2. **Find the demand corridors** (dense origins ↔ destinations, jammed arterials).
3. **Assign modes** by corridor demand (mode band table).
4. **Design the network** — trunk lines on the strongest corridors, feeders into
   them, transfer hubs, right stop spacing and frequency.
5. **Deliver in-game actions**: which line/mode between which points, stop
   locations, where to up-zone for TOD — keyed to real coordinates.

## References

- `references/mode-selection-and-hierarchy.md` — capacity bands and right-of-way
  for bus / BRT / tram / metro / commuter rail / ferry, and when each is justified.
- `references/network-and-service-design.md` — network shape (radial, grid,
  trunk-feeder), stop spacing, frequency/headway, transfers/hubs, TOD, and reading
  Carto Route ridership.

## Common diagnoses

- **Corridor jammed no matter how many lanes** → it's a transit corridor; add the
  mode that fits the demand instead of widening (a metro ≫ a lane).
- **Line near-empty (`Passenger` low, `Usage` low)** → wrong corridor, no density
  at stops, or too indirect. Re-route to demand, add TOD, or downgrade the mode.
- **Line packed (`Usage` high, crowding)** → upgrade the mode (bus→tram→metro) or
  raise frequency; one packed bus line often signals a needed rail line.
- **Stops too close** (spacing ≪ norm) → slow service; consolidate stops. **Too
  far** → poor access; add stops or feeders.
- **No transfers** → passengers can't complete trips; add an intermodal hub where
  lines cross.
