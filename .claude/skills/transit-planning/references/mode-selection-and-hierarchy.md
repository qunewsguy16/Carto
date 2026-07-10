# Mode selection & hierarchy

Pick the transit mode whose **capacity** and **right-of-way** match the corridor's
demand and the land you can give it. Under-mode a busy corridor and it crowds;
over-mode a quiet one and it wastes money. Modes form a hierarchy from flexible/
low-capacity to fixed/high-capacity.

## Capacity & right-of-way bands

Approximate one-direction peak capacities (real-world orders of magnitude; use for
*relative* sizing, not exact CS2 numbers):

| Mode | Right-of-way | Peak capacity (pax/hr/dir) | Best corridor |
|---|---|---|---|
| **Local bus** | Mixed traffic | ~1,000–4,000 | Coverage, low-medium demand, feeders, everywhere as the base layer |
| **BRT / bus lanes** | Dedicated median lane | ~4,000–8,000+ | Busy arterials where rail isn't yet justified; upgradeable |
| **Tram / streetcar (LRT)** | Median tracks / semi-segregated | ~4,000–12,000 | Dense urban corridors, main streets, medium-high demand |
| **Metro / subway** | Fully grade-separated | ~15,000–40,000+ | The busiest urban corridors, downtown trunk, high density/TOD |
| **Commuter / regional rail** | Own rail corridor | Very high, long stops | Suburb↔city, long distances, regional spine, freight-shared corridors |
| **Ferry** | Water | Low-moderate | Across water where a bridge/tunnel is costly; scenic edge routes |
| **Monorail/cable/other** | Elevated/special | Niche | Special terrain, connectors, spectacle |

CS2 `Transport` categories you'll see in Carto `Route` exports: Bus, Tram,
Subway, Train, Ferry, Ship, Airplane, Taxi, Helicopter.

## The upgrade ladder

Demand grows into modes. A healthy progression:
`local bus (coverage) → bus lanes/BRT (corridor firms up) → tram (dense corridor)
→ metro (trunk overwhelmed)`, with **commuter rail** spanning the region and
**ferries** filling water gaps. Signs it's time to upgrade (from Carto):
a line's `Usage` is high and `Passenger` is capped/crowded → move up a rung.

## Choosing by demand & land

1. **Estimate corridor demand** — density × mix at both ends, and how jammed the
   parallel road is (road v/c). High both → high mode.
2. **Check the land** — grade-separated metro is expensive but needs little
   surface land; trams need median space; BRT needs a lane; rail needs a corridor.
   Terrain and existing right-of-way often decide.
3. **Match the band** — smallest mode that comfortably carries peak demand with
   headroom to grow. Leave room to upgrade (reserve the median, the alignment).
4. **Layer, don't replace** — buses feed rail; keep the base coverage layer under
   the trunk lines.

## Intermodal & regional

- **Hubs** where modes meet (rail ↔ metro ↔ bus ↔ ferry) multiply the network's
  reach — one good interchange beats several disconnected lines.
- **Airports/harbors/cargo** are transit and freight anchors; connect them by
  rail/metro, not just road.
- **Park-and-ride** at outer rail stations captures suburban car trips before they
  reach the core.

## Reading it from Carto

- `Transport` per `Route` → is the mode appropriate to that corridor's demand?
- `Passenger` (ridership) + `Usage` (load factor): high/high → upgrade mode;
  low/low → wrong mode/corridor. Rank all lines to prioritize.
- `Stop`, `Length` → spacing and reach (see network-and-service-design).
- Compare with road `Network` v/c on the parallel corridor: a saturated road
  beside a weak/absent transit line is the prime place to add/upgrade a mode.
