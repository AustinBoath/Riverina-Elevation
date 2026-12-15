# Riverina Elevation

Synthetic elevation terrain for Riverina, Deodeca, OpenGeoFiction (boundary relation 267001).

## Dataset

V3 contains eleven SRTM1 `.hgt` tiles (3601 × 3601, signed 16-bit big-endian, elevations in metres; NoData = -32768). The 11-tile ZIP is around 20 MB. This is **fictional, experimentally generated terrain**, not a surveyed DEM, and is **not yet approved or validated for the OpenGeoFiction production topographic layer**.

### Terrain targets
- Mount Pretty summit ~2,670 m (current sampled high ~2,632 m)
- Mount Hefty ~912 m
- Mullumbidgee: the sole intended below-sea-level basin, ~−10 m
- Western coastal plains: above sea level

The administrative boundary is treated as a mask. The coastline is approximate and requires independent verification; external areas are NoData, not sea level.

## Files
- `viewer/index.html` — standalone HGT viewer; open in your browser and select tile files.
- `data/riverina_boundary.geojson` — original administrative clipping boundary.
- `previews/v3.png` — V3 model preview.
- `data/README.md` — tile layout and limitations.

## Getting the HGT files
The V3 HGT ZIP was generated locally but is not yet committed to this GitHub repository. Avoid mistaking the source viewer and preview for the full dataset until a downloadable archive or release asset appears.

## Why no giant raw files in the git tree?
Each uncompressed HGT file occupies 25,934,402 bytes. Together the eleven tiles need around 285 MB of repository storage; a ZIP/archive or GitHub Release is more appropriate than committing every raw tile. 
