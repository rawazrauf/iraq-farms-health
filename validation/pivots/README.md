# Crop-map classes inside Iraq's centre pivots

A first check of the 2025-26 map's wheat versus barley split, using the 9,580 full-circle centre pivots in OpenStreetMap. It rests on one assumption: that nearly all of Iraq's pivots grow wheat in winter, because wheat is heavily subsidised and barley is not. Under that assumption, barley inside a pivot is a first measure of wheat that the map labels as barley.

You can explore the result on the map at [iraqfarmshealth.com/pivots/](https://iraqfarmshealth.com/pivots/).

## Result (23 Dec 2026)

10 m pixels whose centre lies within 90% of a pivot's radius (16.2 million pixels). The inner 90% leaves out edge pixels that overlap the corners and tracks around each pivot.

| Governorate | Pivots | Wheat | Barley | Doubtful cereal | Other crop | No crop | Not cropland |
|---|---:|---:|---:|---:|---:|---:|---:|
| Anbar | 3,474 | 92.1% | 5.1% | 0.7% | 0.0% | 0.5% | 1.6% |
| Salah ad-Din | 2,600 | 83.1% | 7.2% | 1.5% | 0.1% | 2.9% | 5.1% |
| Karbala | 1,730 | 87.4% | 11.5% | 0.3% | 0.0% | 0.1% | 0.7% |
| Najaf | 955 | 92.2% | 7.3% | 0.3% | 0.0% | 0.0% | 0.1% |
| Muthanna | 764 | 80.9% | 18.5% | 0.5% | 0.0% | 0.0% | 0.1% |
| 7 others | 57 | | | | | | |
| **Iraq** | **9,580** | **88.0%** | **8.4%** | **0.9%** | **0.1%** | **0.8%** | **1.9%** |

All governorates, and the count of pivots by majority class, are in `pivot_crop_shares_by_governorate.csv`. Counting each pivot once, by the class covering most of it: 8,675 wheat (91%), 601 barley (6%), 304 other (3%).

## Limits

- **The pivots were found with this crop map.** Iraq Pivot Mapper detected candidate circles on the crop map and kept only those that also show on EOxCloudless 2025. So the pivots test what the map calls a pivot's pixels, not whether it misses pivots altogether.
- **"All wheat" is an assumption, not a measurement.** Some pivots may grow barley for livestock feed, or fodder. Muthanna's 18.5% barley could be real.
- **Circles, not the mapped outlines.** Each pivot is drawn from its OSM centre and radius. The mapped ways are 32-node circles, so the difference is small.

## Reproduce

Inputs, both frozen releases:
- `iraq_crops_10m.tif` from release [`crops-2026-complete`](https://github.com/rawazrauf/iraq-farms-health/releases/tag/crops-2026-complete);
- `iraq_pivots_20261215_1823.csv` from release [`pivots-2026-first-pass`](https://github.com/rawazrauf/iraq_pivot_mapper/releases/tag/pivots-2026-first-pass) of Iraq Pivot Mapper.

```
pip install rasterio pyproj numpy
python3 pivot_crop_shares.py iraq_crops_10m.tif iraq_pivots_20261215_1823.csv . 0.9 ../../pivots
```

This writes `pivot_crop_shares_by_governorate.csv` here and `pivots_2026-12-15.json` (one row per pivot) into `pivots/` for the map page. It runs in about 25 seconds.

Pivot data © OpenStreetMap contributors, ODbL; `pivots/pivots_2026-12-15.json`, derived from it, is under ODbL too. Crop map: CC BY 4.0, Iraq Farms Health (ESA WorldCereal system).
