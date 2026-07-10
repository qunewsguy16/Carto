# Public space patterns

Design patterns for parks, plazas, waterfronts, greenways, streets, and civic
space — with the proportions and coverage logic that make them work.

## Park hierarchy & coverage

Provide a **graduated system**, each tier serving a different catchment. A common
target: **everyone within a ~5-minute walk (~400 m) of some green space.**

| Tier | Size (rough) | Catchment | Role |
|---|---|---|---|
| **Pocket park / plaza** | tiny | 1–2 blocks | Everyday respite, corner greening, dense-area relief |
| **Neighborhood park** | small | ~400–800 m walk | Playgrounds, lawns, the local everyday park |
| **District / community park** | medium | 1–3 km / a few neighborhoods | Sports fields, larger recreation, events |
| **Regional / signature park** | large | whole city + visitors | Destination green, nature, tourism, identity |
| **Greenbelt / natural preserve** | linear/large | edges & steep/flood land | Frame growth, protect nature, recreation trails |

Distribute for **coverage** (fill the gaps population bins show), and add a few
**signature** spaces for identity. Steep and flood-prone land (from
terrain_stats.py) is ideal park land — poor to build, great to preserve.

## Plazas & squares (proportions matter)

- **Enclosure:** a square feels good when buildings frame it; a rough guide is a
  height-to-width ratio around **1:3 to 1:6** — too open feels empty, too tight
  feels like a shaft.
- **Size:** intimate squares ~ tens of meters across; grand civic plazas larger
  but still **enclosed and active-edged**. Human perception of faces/activity
  fades past ~25 m width for intimacy, ~100 m for a grand space.
- **Active edges:** line plazas with cafés, shops, civic entrances — a plaza with
  blank walls or parking around it dies. "Eyes on the square."
- **Terminate a vista** on the plaza or a landmark (grand-manner move).

## Waterfronts

Water is the highest-value edge in a city — use it for **public life**, not for
backs of buildings or industry (except a deliberate working waterfront).
- **Promenade** along the water; development faces it across a street/path.
- Mix uses along it (café, park, housing, culture) for all-day activity.
- Step back / elevate above the flood band (terrain-responsive-layout); keep the
  water's edge public and continuous.
- Working waterfront (port/industry) is legitimate — just concentrate and buffer
  it, and give the rest of the shore to people.

## Greenways & pedestrian networks

- **Link** parks, schools, transit stops, and centers with continuous greenways /
  trails / tree-lined paths — the public realm should be a **network**.
- Use **river/stream corridors and old rail alignments** as greenway spines (also
  drainage and flood buffers).
- Ensure a fine-grained **pedestrian network** (short blocks, mid-block paths,
  crossings) so walking is direct and pleasant; connect to `Pathway`/`Bicycle`
  networks.

## Streetscape & walkability

Streets are most of a city's public space. Make them work:
- **Human scale & short blocks** → more corners, more walking, more retail
  frontage.
- **Active ground floors** (shops, stoops, entrances) → "eyes on the street,"
  safety, life.
- **Complete streets**: sidewalks, street trees, crossings, transit stops, bike
  lanes — not just car lanes. (Coordinate with road-network-design so this fits
  the class — main streets, not arterials/freeways.)
- **Trees and greening** raise value and comfort and soften hard grids.

## Civic & landmark siting

- Place **landmarks and civic buildings at focal points**: axis terminations,
  plaza edges, hilltops, waterfront prows, the ends of grand-manner boulevards.
- Give important buildings **space and a vista** — a monument at the end of a
  straight boulevard, a cathedral on the main square, a capitol on a rise.
- Cluster civic uses into a legible **civic district** (city hall, courts,
  library, museum) with generous public space between them.

## Value check (from Carto)

Public space is measurable: compare `Building.Value` near amenities vs the city
mean, and re-check after adding a park/promenade. Rising value + happiness near new
public space confirms the move; flat value suggests wrong location, poor
connection, or an unaddressed nuisance (pollution/noise) nearby.
