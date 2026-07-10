# Geometric design (AASHTO / US DOT)

Cross-section and alignment standards from the AASHTO *Green Book* (A Policy on
Geometric Design of Highways and Streets) and FHWA guidance, at the level of
detail useful for laying out a realistic CS2 city. Design flows from **design
speed** and **functional class**; everything else follows.

## Design speed → geometry

Pick a design speed appropriate to the class, then size geometry for it. Higher
speed ⇒ wider lanes, bigger curves, longer sight lines, flatter grades, more
separation.

| Class | Typical design speed |
|---|---|
| Local | 30–40 km/h (20–25 mph) |
| Collector | 40–60 km/h (30–40 mph) |
| Arterial | 60–80 km/h (40–50 mph) |
| Freeway | 100–130 km/h (60–80 mph) |

## Lane & shoulder widths

| Element | Local | Collector | Arterial | Freeway |
|---|---|---|---|---|
| Through lane | 3.0–3.3 m | 3.3 m | 3.3–3.6 m | 3.6 m |
| Shoulder | 0–0.6 m | 0.6–1.5 m | 1.5–2.4 m (or curb) | 3.0 m (R) / 1.2 m (L) |
| Parking lane | 2.4–2.7 m | opt. | rarely | none |

- **Wider isn't safer in town.** 3.0–3.3 m lanes calm local streets; save 3.6 m
  for high-speed arterials/freeways. Overwide local lanes invite speeding (and in
  CS2 waste footprint).
- Add **turn lanes** at busy junctions instead of widening the whole road — it
  keeps through-capacity without the stroad penalty.

## Medians & cross-section

- **Undivided** for local/collector and light arterials.
- **Two-way left-turn lane (TWLTL / "chicken lane")** for commercial arterials
  with many driveways — concentrates turns, cuts crashes.
- **Raised median / divided** for major arterials and all freeways — controls
  access, allows higher speed, provides pedestrian refuge, hosts transit.
- **Median width** doubles as space for future transit (BRT/LRT) — reserve it.

## Grades (max longitudinal slope)

Freight and transit suffer most on grades; keep them gentle.

| Class | Desirable | Max |
|---|---|---|
| Freeway | 3–4% | 6% |
| Arterial | 5–6% | 8% |
| Collector | 7–8% | 10% |
| Local | 8–10% | 12–15% (short) |
| Rail | 2–3% | 4% |

When terrain forces steeper, **follow contours** (lengthen the road to reduce
grade), **switchback**, **bench/cut-fill**, or **tunnel/bridge**. Cross-reference
`terrain_stats.py` slope along the alignment (see terrain-responsive-layout).

## Horizontal alignment (curves)

- Curve radius scales with design speed and superelevation (bank). Fast roads
  need **large, gentle** curves; tight curves force slow speeds.
- **Superelevation** (banking) up to ~6–8% lets curves carry higher speed
  comfortably.
- Avoid **broken-back** curves (two same-direction curves with a short tangent)
  and sudden radius changes — use spiral/transition curves for realism and flow.
- **Sight distance:** drivers must see far enough to stop (stopping sight
  distance) — don't hide curves behind crests or in cuts.

## Vertical alignment

- **Crest curves** must preserve stopping sight distance; **sag curves** must be
  comfortable and (at night) lit by headlights.
- Combine horizontal + vertical smoothly; avoid a sharp horizontal curve at a
  crest (drivers can't see it).

## Access management (the capacity multiplier)

Every driveway and unsignalized junction on an arterial is a conflict point that
sheds capacity and safety. To preserve arterial mobility:
- Limit and consolidate driveways; use **frontage/service roads** or rear access.
- Maintain **corner clearance** (keep driveways away from intersections).
- Space signals for **progression** (green-wave) — see intersection spacing.
- Provide **left-turn lanes** and, ideally, medians that restrict left turns to
  managed locations.

This single discipline — controlling access on arterials — often does more for
traffic than any amount of widening.

## CS2 translation

CS2 road assets bundle these choices (lane count, width, speed, median, parking,
transit lanes are pre-set per asset). You mainly choose the **right asset for the
class** and place **turn lanes/medians/one-ways** where the standards call for
them. See `csii-network-mapping.md`.
