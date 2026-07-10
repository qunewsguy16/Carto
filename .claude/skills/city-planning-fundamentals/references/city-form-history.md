# City form & development history

Real cities look the way they do because of how and when they grew. Borrowing
these morphologies makes a CS2 city read as *real* rather than gamey, and each
comes with a coherent package of block size, street pattern, and density. Pick an
era/pattern (or layer several as the city "ages") and let it drive the details.

## The historical layers (oldest → newest)

**Organic / medieval (pre-1800)**
- Grew by foot and cart around a core (market, church, castle, harbor, ford).
- **Irregular, curving streets**, small varied blocks, a dense mixed-use core, a
  central square, city walls → later ring roads/boulevards.
- Use for: old-town cores, hill towns, anything on rough terrain. Streets follow
  contours and property lines, not a grid.

**Grid (antiquity, and 1800s New World)**
- Roman *castrum* and later the American grid: **rectilinear blocks**, fast to
  survey and sell, maximally connected, transit- and wayfinding-friendly.
- Block size sets character: small blocks (Portland ~60 m) = walkable, permeable;
  large blocks = car-oriented, fewer intersections.
- Use for: flat land, downtowns, rapid expansion, dense mixed-use.

**Grand-manner / Baroque / City Beautiful (Haussmann, L'Enfant, 1850–1920)**
- **Diagonal boulevards and axes** cut across the grid linking monuments,
  stations, parks; grand civic set-pieces, roundabout plazas, uniform frontages.
- Use for: capital/monumental districts, dramatic vistas, civic cores. Place a
  landmark at the end of every axis.

**Garden City / streetcar suburb (1890–1930)**
- Reaction to industrial density: **green, moderate-density neighborhoods** strung
  along streetcar/rail lines, each a walkable node around a stop with local
  retail; greenbelts between.
- Use for: early transit-oriented suburbs; naturally TOD. Curvilinear but
  connected streets, generous parks.

**Auto-oriented suburb / sprawl (1945–1990)**
- Built for the car: **hierarchical cul-de-sac subdivisions**, separated
  single-use pods (housing here, shopping there, offices elsewhere), arterials and
  freeways, big blocks, low density.
- Realistic but **traffic-generating and transit-hostile**. Use deliberately for
  outer rings; keep some through-connections or it strangles itself.

**New Urbanism / TOD / modern (1990–now)**
- Deliberate return to **walkable, mixed-use, connected** neighborhoods; density
  and mix concentrated at transit; complete streets; fused-grid connectivity.
- Use for: modern infill, transit corridors, the "good practice" default.

## Layering for realism

A believable large city shows its rings of growth:
`dense organic/grid core → grand civic axes → streetcar/garden inner suburbs →
auto-oriented outer suburbs → modern TOD infill along new transit.`
Vary block size, street geometry, and density by ring. Let the **oldest, densest,
most mixed** fabric sit at the historic origin (harbor/river crossing/rail
junction) and relax outward.

## What each pattern implies (quick table)

| Pattern | Streets | Blocks | Density | Transit fit | Traffic |
|---|---|---|---|---|---|
| Organic | curving, irregular | small, varied | high core | walk/tram | low-speed, calm |
| Grid | rectilinear | uniform | flexible | excellent | distributes well |
| Grand-manner | diagonals + grid | large civic | high | good at nodes | boulevards carry it |
| Garden/streetcar | curvilinear, connected | medium | medium | excellent (built for it) | low |
| Auto-suburb | cul-de-sac hierarchy | large | low | poor | concentrates on few roads |
| New Urbanism | fused grid | small-medium | medium-high at transit | excellent | low, walkable |

## Matching form to terrain & origin

- **Why is the city here?** Give it a founding logic — harbor, river crossing,
  rail junction, resource, defensible hill. Put the oldest core there.
- **Terrain drives the old fabric**: organic/contour on hills; grid on flats;
  boulevards where a flat basin allows grandeur. Coordinate with
  terrain-responsive-layout so the historical pattern respects the land.
