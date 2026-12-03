# Release text for `crops-2026-complete`

- **Tag:** `crops-2026-complete`, on commit `00d3a1b` (made before this folder was committed; the three attached files, not the tag, are the frozen copy)
- **Title:** 2025-26 crop map, all 237 tiles (publish of 3 Dec 2026)
- **Files to attach:** `crops_2026_20261203_0140.zip`, `compare_2021_20261203_0302.zip`, `iraq_crops_10m.tif`
- **Not a pre-release**; marked as latest
- **Checked 3 Dec 2026:** the three files were downloaded back from the release; all match `assets_sha256.txt`, and every file inside the zips matches `map_sha256.txt` and `compare_2021_sha256.txt`

Everything below the line is the release body.

---

Frozen copy of the 2025-26 winter crop map of Iraq (ESA WorldCereal, run by Iraq Farms Health on Copernicus Data Space), as published on 3 Dec 2026 at 01:24 UTC. It is the first publish with all 237 planned tiles. The live map at `data.iraqfarmshealth.com/crops/2026/` is overwritten by each publish; this copy is not.

**Files**

- `crops_2026_20261203_0140.zip` (320.7 MB): the map, folder `2026/` with 131 files: 115 cells, `overview.tif`, `index.json`, `stats.json` and the per-governorate and per-district tables, the VRTs, a QGIS style and `legend.csv`.
- `compare_2021_20261203_0302.zip` (18.8 MB): the comparison with WorldCereal 2021: `compare_2021.json`, `compare_2021_governorates.csv` and the difference images.
- `iraq_crops_10m.tif` (320.5 MB): the whole country as one Cloud Optimized GeoTIFF (EPSG:3857), the same codes as the cells.

**Read before quoting a number:** [`crops/DATA.md`](https://github.com/rawazrauf/iraq-farms-health/blob/main/crops/DATA.md). Quote confident cereal (`ha_cereal70`), not `ha`.

**Not an assessed map.** 135 of the 237 tiles were assessed for accuracy, on the releases `crops-2026-assessed` (south) and `crops-2026-north-assessed` (north). The 83 southern tiles finished after 7 Nov and the 19 extra tiles have not been assessed yet. For accuracy figures, use those releases and their READMEs in `validation/`.

**Check the download:** SHA-256 of the three files and of every file inside the zips are in [`crops/releases/crops-2026-complete/`](https://github.com/rawazrauf/iraq-farms-health/tree/main/crops/releases/crops-2026-complete), with the commands in [`crops/releases/README.md`](https://github.com/rawazrauf/iraq-farms-health/blob/main/crops/releases/README.md).

| File | SHA-256 |
|---|---|
| `crops_2026_20261203_0140.zip` | `bfd54478104425d6d22c192d08483d6540c4d3a4c4822d71a7ea6cd89894aa9e` |
| `compare_2021_20261203_0302.zip` | `e54e4b042913e61754089a71ee1f68397ffea5524a814cd2d611e02539b97ae0` |
| `iraq_crops_10m.tif` | `e0f4904131595e056c3553404566cf6c0b9aee0d5086edf1ec00c3a76a640144` |

License CC BY 4.0. Crop types: ESA WorldCereal system, run by Iraq Farms Health on Copernicus Data Space. Contains modified Copernicus Sentinel data 2025.
