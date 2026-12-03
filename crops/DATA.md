# The 2025-26 crop map: what the files and numbers mean

Read this before quoting any number from the crop map. It explains the pixel codes, the three area figures each class has, which figure to quote, and the traps that have already caught readers (people and AI tools alike).

- **The map:** `https://data.iraqfarmshealth.com/crops/2026/` (Cloudflare R2; overwritten by each publish).
- **Frozen, assessed copies:** GitHub releases `crops-2026-assessed` (southern assessment, publish of 7 Nov 2026) and `crops-2026-north-assessed` (northern assessment, publish of 27 Nov 2026); `crops-2026-complete` (publish of 3 Dec 2026, all 237 tiles, not assessed as a whole) with the 2021 comparison and the national 10 m file. Quote a release when a number must stay checkable. List and checksums: `crops/releases/`.
- **The crop page** (`iraqfarmshealth.com/crops/`) shows the same files.
- How the map was made: `METHODOLOGY.md` §8 and `tools/crop-layer-publishing.md`. How it was checked: `validation/`.

## Common misreadings

1. **There is no 60% minimum.** A pixel gets a class whenever that class is WorldCereal's most likely crop, whatever its probability. 60% only separates "sure" from "less sure" (+100). The full area of a class (`ha`) includes all of its pixels, the doubtful ones too.
2. **Specks are not removed.** Cereal pixels in a patch under 0.1 ha become "doubtful cereal" (+200). They stay in the file and in `ha`.
3. **"Sure" is not "the highest-confidence wheat".** It is the pixels that pass both tests: the 70% cereal test and the 60% test for the winning crop (code 1 for wheat). Wheat at P(wheat) 55% + P(barley) 40% is confident cereal but "less sure" (101).
4. **Quote confident cereal (`ha_cereal70`), not `ha`.** Confident cereal is the map's default and the measure the accuracy assessments test. `ha` includes doubtful cereal, which was right only about half the time in the assessments.
5. **The accuracy-adjusted areas do not cover the whole country, so don't add them up as a national total.** The southern assessment covers the 67 southern tiles of the 7 Nov publish. The northern assessment covers the 68 northern tiles. That is 135 of the 213 tiles in the 27 Nov publish, and their winter-crop estimates are not a national total. The 78 southern tiles finished after 7 Nov (about 0.3 Mha of confident cereal in the 27 Nov publish) have not been assessed yet.
6. **Missed crop sits mostly in doubtful cereal, not in "no crop".** Of the winter crop the default map misses, doubtful cereal holds the largest part in both assessments (south 0.31 of 0.56 Mha, north 0.63 of 1.20 Mha), then "not cropland" and "other crop" (south 0.14 and 0.09 Mha, north 0.24 and 0.29 Mha). "No crop" holds 0.02 and 0.04 Mha: of the sampled points the map calls "no crop", 6% (south) and 5% (north) had a winter crop.
7. **The northern curve-label figures are not results.** The first block of `validation/accuracy_north_2026/expected_output.txt` (for example 5.47 Mha, PA 0.30, "not cropland 56% winter crop") counts spring grassland as crop. The README keeps it only to show why the reference was amended. Quote the amendment 2 figures.
8. **In `compare_2021.json`, the fields without a rule name are the top-crop rule, not the default.** `wc26`, `wc_both`, `wc_f1`, `wc_ratio_2026_to_2021` and the two `…_also_…` shares count every pixel whose top crop is a cereal, doubtful included. The page's default is `p70` (`default_rule`): use `wc26_p70` / `wc_both_p70`, or `rule_p70` in `total` and `regions`. 27 Nov publish: p70 3.51 Mha against 2.98 Mha in 2021 (×1.18); top crop 5.80 Mha (×1.95). 3 Dec publish (237 tiles): p70 3.56 Mha against 3.00 Mha (×1.19); top crop 5.88 Mha (×1.96).
9. **Tile counts (213 of 218 on 27 Nov, 237 of 237 since 3 Dec) are counts of tiles, not a share of farmland.** For area, use `processed_km2` / `planned_km2` (whole tile area, not farmland) per governorate. Separately, up to 0.3% of FTW farmland lies outside every processed tile (Al-Anbar 4.2%; `validation/coverage`, recheck of 3 Dec).
10. **The map is not made from Planetary Computer data.** WorldCereal reads Sentinel-2, Sentinel-1 and weather data on the Copernicus Data Space Ecosystem. Planetary Computer serves only the app's field readings and the validation curves.
11. **The Kurdistan Region is not without official figures.** IHSA's yearly wheat and barley reports leave it out. The Kurdistan Region Statistics Office publishes the Region's own planted areas (see `validation/official_stats`).

## Pixel codes

One band, `uint8`, 0 = not cropland or not processed. Each pixel carries WorldCereal's most likely class (code 1–24 in `legend.csv`: 1 wheat, 2 barley, 3 rye, 4 oats … 24 no_crop), plus:

| Code | Meaning | Test |
|---|---|---|
| class | sure | the winning class's probability ≥ 60%, and for a cereal also confident (below) |
| class + 100 | less sure | the winning class's probability < 60% (for a cereal: still confident) |
| class + 200 | doubtful cereal (cereals only) | a cereal class with P(wheat) + P(barley) < 70%, or in an 8-connected patch of confident cereal under 0.1 ha |

- **Confident cereal** = a cereal class with code below 200 (wheat 1/101, barley 2/102, rye 3/103, oats 4/104).
- The 70% test uses wheat + barley only (batch 1's compact files keep no rye or oats probabilities). Rye and oats are therefore almost always doubtful.
- A doubtful code (2xx) does not record whether the pixel was also "less sure".
- Non-cereal classes have only two tiers (class, class + 100). "no_crop" (24) is cropland with no crop detected: fallow, or a crop the model missed.

## Area figures (`stats.json`, `stats_*.csv`)

Counted at 10 m in each tile's own UTM projection, so every pixel is 100 m² on the ground. Summed to district (geoBoundaries ADM2) → governorate → region. The governorates add up to the two regions exactly. Cropland that falls outside Iraq's boundary is in `outside_boundaries_ha`.

| Field | Codes counted | What it is |
|---|---|---|
| `ha` | class + class+100 + class+200 | everything whose top crop is this class; no probability minimum; includes doubtful cereal |
| `ha_cereal70` (cereals only) | class + class+100 | **confident cereal: the map's default and the measure to quote** |
| `ha_sure` | class only | confident cereal whose winning class is also ≥ 60% (non-cereals: winning class ≥ 60%) |
| `cropland_ha` | every non-zero code | all classes, "no crop" included |
| `processed_km2`, `planned_km2` | — | area of processed and planned tiles in the unit (not farmland) |

In the CSV files these are `wheat_ha`, `wheat_ha_cereal70`, `wheat_ha_sure` and so on. `rye_oats_ha` is the full `ha` of both.

**Example, national, publish of 27 Nov 2026 (wheat):** `ha` 3.45 Mha, `ha_cereal70` 2.25 Mha, `ha_sure` 1.46 Mha; doubtful = `ha` − `ha_cereal70` = 1.20 Mha. Confident cereal, wheat + barley: 3.42 Mha.

**Which number to quote:**
- Mapped area: `ha_cereal70`, with the publish date (or release) and the region.
- Best estimate of the true area: the accuracy assessment's winter-crop area for the tiles it covers, with its interval (south 1.91 Mha, 1.75–2.06; north 2.50 Mha, 2.24–2.75). It is "winter crop", not wheat and not cereal, and it covers only the assessed tiles (misreading 5).
- `ha` only as an upper bound with its doubtful share stated. Never `ha_sure` as "the confident area".

## Map cells and the national file

- `cells/z9_<x>_<y>.tif`: one web-map z9 tile each, EPSG:3857 (Web Mercator), 6656 px at 11.76 m. On the ground a pixel is 11.76 × cos(latitude) m wide, about 9.3–10.3 m across Iraq (29–37.4°N), so its area is 11.76² × cos²(latitude) m².
- `iraq_crops_10m.tif`: the same pixels as one national COG. `iraq_crops_10m.tif.aux.xml` beside it names every code (class, less sure / doubtful, a note on summer-crop and often-wrong labels) for QGIS and GDAL. `overview.tif`: 76 m, for whole-country viewing. `iraq_crops.vrt`: virtual mosaic of the cells.
- A pixel count from these files must be corrected by cos²(latitude) row by row. Even then it will differ slightly from `stats.json`, which is counted on the original 10 m UTM grid.
- `index.json` lists the cells with their size in MB to two decimals, not their exact bytes. The release zips come with per-file SHA-256 (`validation/accuracy_*_2026/data/assessed_map_sha256.txt`; `crops/releases/crops-2026-complete/` for the 3 Dec release).

## Comparison with WorldCereal 2021 (`compare_2021.json`)

- Made by `tools/worldcereal_compare_2021.ipynb` on a ~16 m grid (web-map zoom 13), only inside the processed tiles, against ESA WorldCereal 2021 (a yes/no winter-cereal map; 2021 was a drought year).
- `rules`: four ways of counting 2025-26 cereal. `p70` is the default (confident cereal, as on the map). `p70_all` is the same with specks kept. `p50` is P(wheat) + P(barley) ≥ 50%. `top_crop` is any pixel whose top crop is a cereal, doubtful included.
- Per rule: `wc26_<rule>` (2025-26 cereal, ha) and `wc_both_<rule>` (cereal in both years). In `total` and `regions` also `rule_<rule>` with `wc26`, `wc_both`, `ratio` and `f1`.
- **Fields without a rule name are `top_crop`** (misreading 8): `wc26`, `wc_both`, `wc_f1`, `wc_ratio_2026_to_2021`, `wc_2026_also_2021`, `wc_2021_also_2026`.
- `wheat26` and `barley26` are top-crop wheat and barley in every tier. `crop26` is cropland without "no crop", `crop26_incl_fallow` with it. `wc21` and `crop21` are 2021 winter cereals and temporary crops.
- The comparison measures agreement between two maps of different years, made by different model versions with different season windows. It is neither an accuracy figure nor a measure of change on the ground.

## Seasons

The map was made by three runs (`tiles_by_run`, per tile in `sources.json`):
- **Main run** (`iraq_winter2026`, southern tiles): WorldCereal's own crop calendar, 1 Dec 2025 – 31 May 2026 for most tiles.
- **North run** (`iraq_winter2026_north`, 65 tiles centred at or north of 34.8°N) and **season pilot** (`iraq_pilot_season_jun`, 3 tiles): 1 Nov 2025 – 30 Jun 2026; 8 far-northern and eastern tiles keep a later calendar end (July or August).

## Regions and boundaries

- Kurdistan Region = the Duhok, Erbil, Sulaymaniyah and Halabja governorates as drawn by geoBoundaries ADM1. Disputed districts follow that file (for example Makhmour is counted in Erbil, Aqra and Al-Shikhan in Nineveh). `district_pinned` and `district_overrides` list the choices. The district rows let readers regroup.
- IHSA's survey uses its own governorate lines, so governorate comparisons with it can differ for boundary reasons alone.

## Licence

CC BY 4.0. Credit: "Crop types: ESA WorldCereal system, run by Iraq Farms Health on Copernicus Data Space. Contains modified Copernicus Sentinel data 2025–2026."
