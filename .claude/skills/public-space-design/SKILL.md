---
name: public-space-design
description: >-
  Expert public and civic space design for a Cities: Skylines II city: parks,
  plazas, squares, waterfronts, promenades, greenways and trails, the
  street-level pedestrian realm, walkability, and civic/landmark siting. Use for
  questions about making the city livable, walkable, and attractive, where to
  place parks and public spaces, park/green coverage and its land-value effect,
  or designing downtowns, waterfronts, and civic districts. Pairs with
  city-planning-fundamentals (land value), terrain-responsive-layout (water,
  slopes, views), and transit-planning (plazas at stops).
---

# Public space design

The public realm — parks, plazas, waterfronts, greenways, and the streets
between buildings — is what makes a city **livable and desirable**, not just
functional. Good public space raises land `Value`, draws people, and gives the
city identity. Design it as a **connected hierarchy**, place it where people and
nature are, and treat streets as public space too.

## Principles

- **Hierarchy & distribution.** From pocket parks to regional parks and civic
  plazas — every neighborhood needs everyday green within a short walk, and the
  city needs a few signature spaces. Distribute for coverage, don't clump.
- **Value follows amenity.** Parks, water, and plazas lift nearby land `Value`
  and happiness; use them deliberately to upgrade neighborhoods and frame
  premium density. (Cross-check Carto `Building.Value` before/after.)
- **Put it where the good stuff is.** Waterfronts, ridgelines with views, river
  corridors, and steep-but-scenic land (poor for building, great for parks) — let
  terrain-responsive-layout point you to them.
- **Streets are public space.** Walkable, human-scaled, active-edged streets
  matter more than any single park. Complete streets, short blocks, "eyes on the
  street."
- **Connect everything.** Link parks and destinations with greenways and
  pedestrian networks so the public realm is a system, not islands.

## Workflow

1. **Have data?** Use **carto-data-analysis**: park/amenity `POI` and `Building`
   `Category` coverage vs population bins (gaps = where to add parks); low
   `Building.Value` near existing amenities (under-performing) or with none nearby
   (opportunity); terrain (`terrain_stats.py`) for water edges, steep scenic land,
   and view ridges.
2. **Map coverage & opportunity** — which neighborhoods lack everyday green; which
   edges (water/ridge) are wasted.
3. **Design the hierarchy** — pocket → neighborhood → district → regional +
   civic set-pieces, connected by greenways.
4. **Deliver in-game actions** — where to place each park/plaza/promenade and
   which streets to make walkable, keyed to real coordinates.

## Reference

- `references/public-space-patterns.md` — the park hierarchy and coverage targets,
  plaza/square proportions, waterfront and greenway design, streetscape and
  walkability, and civic/landmark siting.

## Common moves

- **Low-value neighborhood** → insert a well-placed neighborhood park + street
  trees; re-check `Value`.
- **Dead waterfront** (housing/industry backing onto water) → turn the edge into a
  promenade/park with development facing it; huge value + identity gain.
- **Steep unbuildable land** → make it the park/greenbelt instead of forcing
  houses onto it (realistic and cheap).
- **New transit stop** → pair it with a plaza/public space (TOD placemaking).
- **Monotonous downtown** → add a central square and axial vistas to landmarks
  (see grand-manner form in city-form-history).
