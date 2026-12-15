# Riverina HGT datasets

## V3 existing outputs (not yet uploaded)

The generated V3 package comprises **11** SRTM1 tiles:

```text
S38E136.hgt  S38E137.hgt  S38E138.hgt  S38E139.hgt
S39E136.hgt  S39E137.hgt  S39E138.hgt  S39E139.hgt
S40E136.hgt  S40E137.hgt  S40E138.hgt
```

Tiles are 3,601 × 3,601 samples, signed 16-bit big-endian, 25,934,402 bytes each, with the conventional HGT filename/coverage convention. NoData is −32768. The local V3 archive is around 20.4 MB compressed. It has **not been copied to this repository**.

The viewer is committed in `viewer/index.html` and mirrored to `index.html`. Download the HTML and open it locally; select extracted `.hgt` tiles to display them.

The original OpenGeoFiction administrative polygon can be retrieved from [relation 267001](https://opengeofiction.net/api/0.6/relation/267001/full). Riverina-only clipping was intended, but precise coastline and every peak require verification. These are experimental fictional elevations; do not submit them as completed OGF elevation imports without checks.

## Expected layout when HGT data is uploaded

```text
/data/hgt/v3/S38E136.hgt
/data/hgt/v3/S38E137.hgt
...etc
```

The original OSM relation and the V3 tile set must be validated together before changing any production map.
