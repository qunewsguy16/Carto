# Intersections & interchanges

Junctions are where capacity is won or lost. Choose control and form by the
volumes and the classes meeting. Most CS2 traffic failures are junction-design
failures, not mainline-capacity failures.

## At-grade intersection control

| Control | Best for | Notes |
|---|---|---|
| **Uncontrolled / yield** | Very low-volume local–local | Fine in quiet neighborhoods. |
| **All-way stop** | Low-volume, balanced local/collector | Simple; breaks down above ~a few hundred veh/h/approach. |
| **Roundabout** | Moderate volumes, balanced flows, arterial/collector | High throughput, no signal delay, fewer severe conflict points, self-metering; **struggles with very heavy or very unbalanced flows** and pedestrians at high volume. Great default in CS2 for 2–4 leg moderate junctions. |
| **Signal** | High volumes, heavy turns, pedestrian-heavy, coordinated corridors | Enables progression/green-wave; adds delay; needs turn lanes to perform. |
| **Grade separation / interchange** | Freeway anything, or very high arterial–arterial | The only way to keep freeway mobility; see below. |

Roundabout vs signal quick call: **balanced + moderate → roundabout; heavy,
directional, or coordinated corridor → signal.** Don't put a roundabout on a
saturated arterial with a dominant movement — it locks up.

## Intersection spacing & signal progression

- **Signal spacing** on arterials should be regular (e.g. ~400 m / ¼-mile) so
  signals can be **coordinated** into a green wave at the design speed. Irregular
  spacing kills progression and creates stop-and-go.
- **Corner clearance:** keep driveways and minor junctions away from major
  intersections (they block turn pockets and queues).
- Fewer, well-designed intersections on an arterial beat many minor ones —
  consolidate access to collectors that meet the arterial at proper junctions.

## Turn treatment

- Add **dedicated left-turn lanes** (and rights where needed) at busy junctions —
  removing turners from the through lane is the cheapest big capacity gain.
- **Protected left phases** for heavy left turns; **channelized right turns** /
  slip lanes for high right volumes.
- Consider **restricting lefts** on major arterials (median + downstream U-turn /
  displaced left) to protect through-flow.

## Freeway interchanges — pick by context

| Form | Footprint | Capacity | Use when |
|---|---|---|---|
| **Diamond** | Small | Moderate | Freeway × arterial in normal urban/suburban settings. The default. |
| **Diverging Diamond (DDI)** | Small | High for heavy lefts | Diamond that's failing on left-turn volume; cheap capacity, no new land. |
| **SPUI** (single-point urban) | Small–med | High | Constrained urban site needing more than a diamond; one big signal. |
| **Partial cloverleaf (parclo)** | Medium | Good | Freeway × arterial where you can put loops in 2 quadrants; avoids full-clover weaving. |
| **Cloverleaf** | Large | Moderate (weaving-limited) | Freeway × freeway with space but modest volumes; **weaving** limits it — add collector-distributor roads. |
| **Stack / turbine** | Very large | Highest, free-flow | Freeway × freeway, high volumes, no weaving; expensive and land-hungry. |
| **Trumpet** | Medium | Good | **T** junction / freeway terminus / toll plaza (three legs). |
| **Directional T** | Large | High | High-volume 3-leg freeway junction needing free-flow. |

## Ramps, weaving & spacing

- **Ramp spacing:** leave enough distance between successive on/off ramps for
  merging and signing; ramps too close create **weaving** (crossing traffic
  streams) that jams the mainline. If ramps must be close, add a
  **collector–distributor (C-D) road** to move weaving off the through lanes.
- **Merge/diverge geometry:** provide acceleration/deceleration lengths; abrupt
  merges back up the mainline.
- **Left-side ramps are bad** — keep entries/exits on the right.
- **Ramp metering** (signal on the on-ramp) protects mainline flow in heavy
  demand.

## Reading it from Carto

- `Highway` segment at v/c ≥ 1 immediately upstream of a junction, with `Volume`
  dropping after → a junction/weaving bottleneck; upgrade the interchange form or
  fix ramp spacing, don't widen the mainline.
- Heavy left-turn demand at a diamond (arterial backing up) → DDI or SPUI.
- Two freeways meeting at a cloverleaf with high `Volume` → weaving-limited; add
  C-D roads or rebuild as a stack.
- Repeated jams at a roundabout on an arterial with a dominant direction →
  replace with a signal or grade-separate.
