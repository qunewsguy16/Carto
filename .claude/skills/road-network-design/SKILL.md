---
name: road-network-design
description: >-
  Expert road and highway planning for a Cities: Skylines II city: highway and
  arterial layout, road design, road hierarchy and functional classification, and
  US DOT / FHWA / AASHTO standards (lane widths, design speed, access management,
  intersection and interchange spacing and type). Use for questions about road
  types and hierarchy, grid vs arterial-collector-local structure, traffic flow,
  capacity and level of service, highway routing, on/off-ramps and interchanges,
  roundabouts, one-way pairs, stroads, or interpreting Carto Network exports
  (Category, Lane, Width, Capacity, Volume, Limit, Direction, Elevation). The
  go-to skill for "how should I lay out my roads" and "fix my traffic".
---

# Road network design

Expert road/highway planning grounded in FHWA functional classification and
AASHTO geometric design, translated for Cities: Skylines II. The single most
important idea, applied everywhere below:

> **Every road does one of two jobs — mobility (moving through) or access
> (reaching destinations) — and doing both at once is what creates traffic.**
> The hierarchy exists to separate those jobs. A *stroad* (fast + many
> driveways/junctions) fails at both and is the #1 cause of CS2 (and real)
> traffic misery.

## The hierarchy in one screen

| Class | Job | Mobility ↔ Access | Spacing (rough) | CS2 `Category` ≈ |
|---|---|---|---|---|
| **Freeway / Highway** | Pure mobility, grade-separated, no direct access | 100% mobility | 3–8 km apart | `Highway` |
| **Arterial** | Move traffic *between* districts; limited access | mostly mobility | ~1.5 km grid | `Large` |
| **Collector** | Gather local traffic → arterials | balanced | ~0.4–0.8 km | `Medium` |
| **Local** | Direct property access; low speed | 100% access | every block | `Small` |

Rules of thumb:
- Traffic should step **up** the hierarchy (local→collector→arterial→freeway) and
  back **down**, never skip levels or jump straight from freeway to local.
- **Connectivity, not width.** Congestion is usually too few *parallel* routes,
  not too few lanes. Add a parallel arterial before adding lanes.
- Freeways carry the region; arterials carry the city; collectors feed
  neighborhoods; locals serve doors. Keep through-traffic *off* locals.
- Aim for a mostly-local network with a **thin** arterial skeleton and a *little*
  freeway (see the length-mix check in carto-data-analysis recipe 3).

## Workflow

1. **Have data?** Run **carto-data-analysis** on `*Network*.json`:
   `length_by_category` (hierarchy mix) and `congestion` (v/c). This tells you
   whether the problem is hierarchy, connectivity, or a specific bottleneck.
2. **Lay the skeleton to the terrain first** (see terrain-responsive-layout):
   freeways/arterials follow valleys and contours within their grade limits.
3. **Design the cross-section and junctions** to standard (references below).
4. **Deliver in-game actions**: which CS2 road tool to use where, where to place
   interchanges/roundabouts, which segments to upgrade/downgrade, keyed to real
   coordinates from the export.

## References

- `references/functional-classification.md` — FHWA classes, the mobility/access
  tradeoff, network patterns (grid, radial, superblock), how much of each.
- `references/geometric-design.md` — AASHTO cross-sections: lane/shoulder widths,
  design speed, sight distance, grades, curves, medians.
- `references/intersections-interchanges.md` — access management & spacing, signal
  vs roundabout vs stop, interchange forms (diamond, cloverleaf, SPUI, trumpet,
  stack) and when each fits.
- `references/csii-network-mapping.md` — translate all of the above into CS2 road
  assets and read Carto `Direction`/`Capacity`/`Volume` for level of service.

## Common diagnoses (from Carto data)

- **Locals/collectors with high `Volume`** → through-traffic on access roads =
  hierarchy failure. Build/upgrade a parallel arterial; break the rat-run.
- **One arterial at v/c ≥ 1.0, parallels empty** → connectivity/distribution
  problem; add crossings, fix a missing link, or balance with a one-way pair.
- **`Highway` jammed at a junction** → interchange type/ramp spacing problem, not
  a mainline problem (see interchanges).
- **6-lane road with driveways and signals every block** → classic stroad;
  either make it a limited-access arterial (remove access, add frontage/collector)
  or a low-speed main street (narrow it, add a parallel bypass).
