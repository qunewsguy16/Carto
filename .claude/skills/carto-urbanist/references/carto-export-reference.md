# Carto export reference

Everything you need to locate, identify, and interpret Carto's exported files.
This is the shared vocabulary the whole skill suite uses.

## Where the files are

Carto writes to:

```
C:\Users\<name>\AppData\LocalLow\Colossal Order\Cities Skylines II\ModsData\Carto
```

On this machine the user will usually have copied the exports into the working
directory. Search both the cwd and (if reachable) the path above.

## Filenames

The user picks a base output name that contains a `{Feature}` token. Carto
replaces the token, so **only the feature part of the name is predictable** —
glob loosely on it:

- **Vectors:** token → `{System}_{VectorKind}`, extension `.json` (GeoJSON) or
  `.shp` + sidecars (Shapefile).
  - `System` ∈ Building, Network, Zoning, Area, Route, POI.
  - `VectorKind` ∈ Boundary, Centerline, Footprint, Location.
  - Typical: `*Network_Centerline*.json`, `*Building_Footprint*.json` (or
    `*Building_Boundary*`), `*Zoning_Boundary*.json`, `*Area_Boundary*.json`,
    `*Route_Centerline*.json`, `*POI_Location*.json`.
- **Rasters:** token → `{RasterKind}`, extension `.tif` (GeoTIFF).
  - `RasterKind` ∈ Elevation, Depth, LandValue, AirPollution, GroundPollution,
    NoisePollution, FertileDeposit, FishDeposit, FlowDirection, FlowSpeed,
    GroundWater*, OilDeposit, OreDeposit, and `World`-prefixed variants that
    include the out-of-playable surroundings.
  - The two that matter most for layout: `*Elevation*.tif`, `*Depth*.tif`.

**Robust globs:** `*Elevation*.tif`, `*Depth*.tif`, `*Network*.json`,
`*Building*.json`, `*Zoning*.json`, `*Area*.json`, `*Route*.json`, `*POI*.json`.

## Coordinate reference system

Exports are georeferenced — WGS84, UTM (EPSG 326xx/327xx), or a custom Transverse
Mercator. **Coordinates are real meters**, so lengths and areas in the files are
directly measurable and comparable to real-world standards (lane widths, block
sizes, service radii, stop spacing). Don't assume game-tile units.

## Field catalog (GeoJSON `properties`)

GeoJSON output is a standard `FeatureCollection`; each feature's `properties`
holds the attributes the user enabled in Carto's **Properties** tab. Field keys
match Carto's property names. Types below are authoritative (from
`IO/IO.cs` `PropertyTypeTable`).

### Network (roads, rail, pipes, cables) — the road skeleton
| Field | Type | Meaning / planner use |
|---|---|---|
| `Category` | string | Road/network class: `Small`/`Medium`/`Large`/`Highway`, plus `Bicycle`,`Bus`,`Tram`,`Subway`,`Train`,`Pathway`,`Taxiway`,`Runway`,`Waterway`,`LowCable`/`HighCable`,`WaterPipe`/`SewagePipe`/`StormPipe`,`Fence`,`RoadBuilder`. **This is your functional-classification proxy.** |
| `Form` | string | Geometry role (e.g. roundabout/segment). |
| `Direction` | string | One-way vs two-way. |
| `Lane` | int | Lane count. |
| `Width` | float (m) | Cross-section width. |
| `Length` | float (m) | Segment length. |
| `Limit` | float | Speed limit. |
| `Capacity` | float | Designed throughput. |
| `Volume` | float | Actual traffic. **`Volume/Capacity` = congestion (v/c).** |
| `Load` | float | Utilization. |
| `Elevation` | float (m) | Height above terrain (bridges/tunnels/grade). |

### Building
| Field | Type | Meaning |
|---|---|---|
| `Zone` / `Zoning` | string | Zoning category (Residential/Commercial/Industrial/Office) and its density signal. |
| `Category` | string | Building/service type (see BuildingCategory: transport, police, fire, health, education, power, water, sewage, park, parking, admin, extractor, farmland, etc.). |
| `Height` | float (m) / `Storey`,`Level` | int | Bulk & development intensity. |
| `Household` / `Resident` | int | Population loaded on that parcel. |
| `Employee` / `Labor` / `Wage` | int/float | Jobs & labor. |
| `Value` | float | Land/property value — proxy for desirability, responds to parks/noise. |
| `Age` | float | Redevelopment candidate signal. |
| `Elevation` | float (m) | Ground height at the building. |
| `Address` | object[] | District / street / number (composite). |

### Zoning (cells)
`Zoning`/`Zone` (Residential/Commercial/Industrial/Office), `Density`
(`Generic`/`Low`/`Medium`/`High`), `Theme`, `Color`. Use for land-use mix and
density-gradient checks.

### Area (districts)
`Area` (m²), `Household`,`Resident`,`Employee`,`Company`,`Profit`,`Wage`,
`SexRatio`,`Age`. District-level aggregates for jobs-housing balance and health.

### Route (transit lines)
`Transport` (Bus/Tram/Subway/Train/Ferry/Ship/Airplane/Taxi/Helicopter),
`Passenger` (int, ridership), `Usage` (float, utilization), `Stop` (int, count),
`Route`, `Length` (m), `Vehicle` (int), `Color`, `Weight`. Find over/under-served
lines and TOD candidates near stops.

### POI
`Category` (service/amenity type), `Address`. Use for coverage-gap analysis
(is there a hospital/school/fire station within range of each neighborhood?).

### Raster
`*Elevation*.tif` = terrain height (meters). `*Depth*.tif` = water depth (>0 =
water/flood). `*LandValue*.tif`, pollution rasters, resource deposits — all
single-band GeoTIFFs on the same grid, so they can be cross-referenced by cell.

## Gotchas

- **Shapefile truncates field names** to ≤10 chars (e.g. `Addr_dist`,
  `Rsdt_fmle`). Prefer GeoJSON when you can; the keys are full-length there.
- **Composite fields**: `Address` → district/street/number; `Resident` may split
  female/male. Handle arrays, not scalars.
- A field only appears if the user enabled it in the **Properties** tab. Missing
  field ≠ zero — it means "not exported."

## Asking the user to (re-)export

If a needed file/field is absent, give exact steps:

1. Options → **Carto** → **Feature** tab: enable the data type (e.g. *Network*,
   *Zoning*, *Route*, or *Elevation*/*Depth* raster).
2. **Properties** tab: enable the attribute you need (e.g. *Volume* + *Capacity*
   for congestion, *Passenger* for ridership).
3. Prefer **GeoJSON** format (General tab) for full field names.
4. Click **Export Files**; files land in `…\ModsData\Carto`.
