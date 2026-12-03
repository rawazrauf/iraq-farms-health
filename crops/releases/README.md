# Frozen copies of the 2025-26 crop map

The live map at `https://data.iraqfarmshealth.com/crops/2026/` is overwritten by every publish, and R2 keeps no old versions. Each copy below is attached to a GitHub release and never changes. Quote a release, not the live map, when a number must stay checkable.

| Release | Publish (`generated_utc`) | Tiles | What it is for | Checksums |
|---|---|---|---|---|
| [`crops-2026-assessed`](https://github.com/rawazrauf/iraq-farms-health/releases/tag/crops-2026-assessed) | 7 Nov 2026, 12:54 | 87 of 218 | The map of the southern accuracy assessment | `validation/accuracy_south_2026/data/assessed_map_sha256.txt` (84 files) |
| [`crops-2026-north-assessed`](https://github.com/rawazrauf/iraq-farms-health/releases/tag/crops-2026-north-assessed) | 27 Nov 2026, 07:17 | 213 of 218 | The map of the northern accuracy assessment | `validation/accuracy_north_2026/data/assessed_map_sha256.txt` (128 files) |
| [`crops-2026-complete`](https://github.com/rawazrauf/iraq-farms-health/releases/tag/crops-2026-complete) | 3 Dec 2026, 01:24 | 237 of 237 | The first publish with every planned tile, its comparison with 2021, and the national 10 m file | `crops-2026-complete/` (this folder) |

## `crops-2026-complete`

Three files are attached to the release:

| File | Bytes | Contents |
|---|---|---|
| `crops_2026_20261203_0140.zip` | 320,687,425 | The map: folder `2026/`, 131 files (`index.json`, `stats.json`, 115 cells, `overview.tif`, `iraq_crops.vrt`, `iraq_crops.qml`, `boundaries.geojson` and the rest) |
| `compare_2021_20261203_0302.zip` | 18,761,214 | The comparison with WorldCereal 2021: `compare_2021.json`, `compare_2021_governorates.csv` and `diff/` (116 files), 118 files |
| `iraq_crops_10m.tif` | 320,512,579 | The whole country in one Cloud Optimized GeoTIFF (EPSG:3857, about 11.76 m pixels, same codes as the cells) |

- Tiles: 150 main run, 65 north, 3 pilot, 19 extra (`tiles_by_run` in `index.json`). Extra tiles sit under all the others.
- Comparison (`compare_2021.json`, default rule `p70`): 3,564,779 ha of confident cereal against 2,995,494 ha in 2021 (×1.19). See `crops/DATA.md`, item 8, before quoting it.
- **This is not an assessed map.** 135 of the 237 tiles were assessed, on the two earlier releases; the 83 southern tiles finished after 7 Nov and the 19 extra tiles have not been assessed. For accuracy and accuracy-adjusted areas, use the assessed releases and their READMEs in `validation/`.
- The tag sits on commit `00d3a1b`, made before this folder was committed; the attached files, not the tag, are the frozen copy. After publishing, the three files were downloaded back from the release and checked with the commands below: all OK.
- All three files were checked against the live copies on 3 Dec 2026: every one of the 131 map files, `compare_2021.json` and `iraq_crops_10m.tif` match the MD5 that R2 reports for them (R2's ETag). 12 of the 115 cells, drawn at random, are identical pixel for pixel to the same window of `iraq_crops_10m.tif`.

Files in this folder:

| File | What it lists |
|---|---|
| `assets_sha256.txt` | SHA-256 of the three files attached to the release |
| `map_sha256.txt` | SHA-256 of each of the 131 files in the map zip, paths relative to `2026/` |
| `compare_2021_sha256.txt` | SHA-256 of each of the 118 files in the comparison zip |
| `release_notes.md` | The text of the release on GitHub |

### Check a download

Run from the root of a clone of this repository:

```bash
R=https://github.com/rawazrauf/iraq-farms-health/releases/download/crops-2026-complete
C=crops/releases/crops-2026-complete            # this folder
curl -LO $R/crops_2026_20261203_0140.zip -LO $R/compare_2021_20261203_0302.zip -LO $R/iraq_crops_10m.tif
sha256sum -c $C/assets_sha256.txt               # on macOS: shasum -a 256 -c
unzip -q crops_2026_20261203_0140.zip           # makes 2026/
(cd 2026 && sha256sum -c ../$C/map_sha256.txt)
unzip -q -d compare_2021 compare_2021_20261203_0302.zip
(cd compare_2021 && sha256sum -c ../$C/compare_2021_sha256.txt)
```

Every line should end in `OK`.
