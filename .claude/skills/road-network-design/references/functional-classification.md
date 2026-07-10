# Functional classification (FHWA)

The FHWA functional classification system organizes roads by the balance of two
competing services: **mobility** (moving vehicles efficiently) and **access**
(reaching adjacent land). They trade off — you cannot maximize both on one road.
Classifying every road and building the network so traffic flows *through* the
hierarchy is the foundation of a working city.

## The classes

**Principal arterials — Interstates & freeways (mobility ≈ 100%)**
- Fully access-controlled, grade-separated, no driveways, no at-grade crossings.
- Serve regional/inter-city trips and the longest urban trips.
- Highest design speed (100–130 km/h). Interchanges only.
- ~1–3% of road-miles, but carry 20–40% of travel.

**Other principal / minor arterials (mobility-dominant)**
- Connect districts and route between arterials; partial access control.
- Signalized major intersections; some median-divided.
- ~5–15% of miles, high share of travel. In CS2 these are your `Large` roads.

**Collectors (balanced)**
- Gather traffic from local streets and deliver it to arterials; distribute
  within neighborhoods, commercial districts, industrial parks.
- Moderate speed, some direct access. Split into *major* and *minor* collectors.
- CS2 `Medium` roads.

**Local streets (access ≈ 100%)**
- Direct property access; discourage through-traffic; low speed.
- The large majority of road-miles, small share of total travel.
- CS2 `Small` roads.

## The mobility–access curve

```
mobility  high │ Freeway
               │   \
               │    Arterial
               │        \
               │       Collector
               │            \
          low  │            Local
               └────────────────────  access → high
```
A road sitting in the middle-and-high on *both* axes is a **stroad** — the
failure mode. Fix by pushing it to one end: make it a limited-access arterial
(strip the driveways, add frontage roads/collectors for access) **or** a
low-speed access street (narrow, calm, add a parallel through-route).

## Trip chaining: step through the hierarchy

A well-formed trip climbs and descends the ladder:
`driveway → local → collector → arterial → freeway → arterial → collector →
local → destination.`
Design so this is the natural path. Two anti-patterns to avoid:
- **Level-skipping:** a local street dumping straight onto a freeway, or a
  freeway ramp feeding a residential street. Insert the missing collector/arterial.
- **Overloaded locals:** if locals carry arterial volumes (visible as high
  `Volume` on `Small` roads in Carto), the arterial grid is too sparse — add one.

## Network patterns (pick by terrain, era, and goal)

| Pattern | Strengths | Weaknesses | Best when |
|---|---|---|---|
| **Grid** | Max connectivity, many parallel routes, resilient, legible, easy transit | Monotonous, needs flat land, many intersections | Flat terrain, dense mixed-use, downtowns |
| **Radial + ring** | Strong center access, ring distributes/bypasses | Center overloads without rings; hard on hills | Big monocentric cities; add ring roads early |
| **Superblock / hierarchical (SLD)** | Calm interiors, clear hierarchy | Poor connectivity, cul-de-sac traffic dumps onto few collectors, transit-hostile | Suburbs; use sparingly, keep some through-links |
| **Organic / contour** | Fits terrain, realistic, scenic | Low legibility, harder capacity | Hills, valleys, old-town character |
| **Fused grid / hybrid** | Grid connectivity + calmed locals | Requires deliberate design | Modern best practice — grid of arterials, permeable-but-calm interiors |

**Spacing targets:** arterials on roughly a 1.5 km grid; collectors every
0.4–0.8 km; freeways 3–8 km apart. Denser cores tighten these; rural/industrial
edges loosen them.

## Connectivity beats capacity

The most common CS2 mistake is widening a jammed road. A dense grid of modest
roads outperforms a sparse set of huge roads because it offers **many parallel
paths** and distributes load. Before adding lanes: add a parallel route, complete
a missing link, or add an intersection. Reserve width for true arterials/freeways.
