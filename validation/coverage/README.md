# Coverage: farmland outside the processed tiles (7 Nov 2026)

## Question
How much of Iraq's farmland falls outside the 40 km tiles that the crop map processes? Farmland in no tile can't appear on the map at all.

## Method
- Notebook: `tools/worldcereal_coverage_gaps.ipynb`.
- Farmland is taken from Fields of the World (FTW) polygons with confidence ≥ 0.22, clipped to Iraq.
- Each polygon is checked against the planned tiles of run `iraq_winter2026`, with each tile clipped to its UTM zone.
- Results are reported by governorate, and separately within about 10 km of the 42°E and 48°E zone boundaries, where tiles meet.
- The notebook was first tested on synthetic data with a known answer: it reported 50% untiled for a case built to be 50% untiled.

## Result
| | km² | share |
|---|---|---|
| FTW farmland in Iraq | 117,018 | |
| inside planned tiles | 116,572 | 99.6% |
| in no tile | 446 | 0.4% |
| of which within ~10 km of 42°E / 48°E | 52 | (of 1,058 km² of farmland there) |

| Governorate | Farmland (km²) | In no tile (km²) | Share |
|---|---|---|---|
| Al-Anbar | 5,382 | 240 | 4.5% |
| Al-Muthanna | 2,810 | 58 | 2.1% |
| Maysan | 7,669 | 40 | 0.5% |
| Al-Basrah | 1,636 | 36 | 2.2% |
| Ninawa | 12,807 | 35 | 0.3% |
| An-Najaf | 1,656 | 15 | 0.9% |
| Dhi Qar | 7,512 | 9 | 0.1% |
| Salah al-Din | 9,650 | 6 | 0.1% |
| Dohuk | 3,460 | 3 | 0.1% |
| Wasit | 9,797 | 1 | 0.0% |
| Diyala | 11,533 | 1 | 0.0% |
| Erbil, Karbala, Babil, Baghdad, Al-Qadisiyah, Kirkuk, Al-Sulaimaniyah | | 0 | 0.0% |

The map (`gaps_map.png`) shows farmland inside a tile in green and farmland in no tile in red.

## Reading
- The untiled farmland is scattered in small patches. Most of it lies across the western desert of Al-Anbar, with smaller patches in the far south-east and the far south.
- There is no single cluster that one or two extra tiles would capture.
- The tile seams are not a significant source of gaps.
- FTW at confidence ≥ 0.22 includes some land that isn't farmed, so 446 km² is an upper bound on the farmland missed.

**Decision (7 Nov):** no extra tiles. *(Revisited 1 Dec with the interactive check below: 19 top-up tiles.)* The crop map's totals leave out up to 0.4% of FTW farmland nationally. In Al-Anbar that rises to 4.5%, and in Al-Basrah and Al-Muthanna to about 2%. Governorate figures for those three should be read with this in mind. *(Superseded by the recheck of 3 Dec at the end of this page: 0.3%, Al-Anbar 4.2%.)*

Since 8 Nov 2026 the crop page's governorate table marks these three with † and gives the shares in a note under the table (English, Arabic, Kurdish). Since 3 Dec it gives the rechecked shares.

## Interactive check on the published map (1 Dec 2026)

[`coverage_map.html`](coverage_map.html), served at `iraqfarmshealth.com/validation/coverage/coverage_map.html` (not linked from the site, not indexed). It has to run on the site itself, because the FTW file on `tiles.iraqfarmshealth.com` answers only pages of iraqfarmshealth.com.

- **Layers:** EOxCloudless 2025 picture, the processed footprints of the published map (`index.json` → `processed`; each tile shrunk to its farmland's bounding box + 1 km), planned tiles not yet in the publish (dashed yellow), FTW 2025 field outlines, ESA WorldCereal 2021 temporary crops, governorates. Click a point for the tile under it, with links to the app (debug), the crop page and Google satellite view.
- **Plan file (optional):** dropping in `plan/grid_all.geojson` from the main run folder in Drive adds every planned tile that is not in the publish.
- **Gap scan:** all of Iraq at web-map zoom 11 (~60–70 m). Farmland = FTW 2025 fields (optionally FTW 2024 and WorldCereal 2021). A pixel counts as a gap when it is inside Iraq, outside every footprint and pending tile, and the published `overview.tif` has no code there. Gaps are grouped by the 40 km tile (same naming as the run) that would hold them, largest first.

**First result (publish of 27 Nov 2026; pending: irq_38N_E0320_N3560_40k re-downloaded 1 Dec, Najaf irq_38N_E0400_N3520_40k running):** FTW 2025 finds 66,024 ha of field area outside the footprints, 0.77% of its field area in Iraq, in 110 blocks of 10 ha or more. With FTW 2024 the figure is about 148,000 ha; with WorldCereal 2021 alone about 10,800 ha (0.2%). The largest block, 15,890 ha around 30.70°N 46.68°E, is the edge of the Hammar marsh (water, reeds and a salt flat on the EOX picture), not cropland. The next ones (5,800 ha near Haditha, 4,600 ha at 33.24°N 41.91°E, 4,000 ha at 29.26°N 46.68°E, 3,000 ha at 32.16°N 39.27°E) are still to be looked at; some western blocks may lie in planned tiles not yet run. **Spring 2026 greenness added (1 Dec, Rawaz's idea):** a third source, the highest Sentinel-2 NDVI from 1 Mar to 30 Apr 2026 (Planetary Computer mosaic, scenes ≤ 20% cloud, +1000 offset removed), shown as a green layer and counted at NDVI ≥ 0.50 (adjustable). It sees what grew this season, which FTW and the 2025 picture cannot. FTW 2025 or NDVI: 105,934 ha outside the footprints (0.98%), 141 blocks of 10 ha or more. NDVI finds blocks FTW misses, mostly in the north-western Jazira (35.62°N 41.70°E 6,000 ha; 35.25°N 42.81°E 5,500 ha): on the map these are green wadi beds and scattered steppe patches with no field shapes, i.e. spring growth in a wet year rather than fields. Rawaz's three pivot samples are real gaps but small per would-be tile: 32.23°N 42.21°E 1,335 ha, 29.85°N 44.16°E 641 ha, 31.55°N 43.24°E 276 ha. Peak NDVI marks anything green, so every block needs a look before a tile is added.

**Review and areas (1 Dec):** each gap row has ✓ needed / ✗ not needed; the last scan, the marks and the drawn areas are kept in the browser (localStorage, keys `ifhcov-*`), so a review can continue later. "Draw area" takes clicks on the map (click the first corner again or press Finish to close). "Download" saves `coverage_areas_<date>.geojson`: one polygon per area with its name, hectares, the 40 km run tiles it touches and any processed footprint it overlaps, plus the marks and the scan settings. That file is the input for any extra tiles.

A tile is worth adding only for real cropland of about 2,000 ha or more (the planner's own threshold was 20 km² of FTW farmland).

## Extra tiles (decision 1 Dec 2026)

Rawaz reviewed the gap scan on the map (12 rows marked needed) and drew 10 areas around the farmland worth adding: [`review_areas_2026-12-01.geojson`](review_areas_2026-12-01.geojson) (the file the tool downloaded, with the marks and scan settings). About 410,600 ha of them lie outside the processed footprints (publish of 27 Nov plus the two pending tiles).

The areas were drawn roughly, and a WorldCereal job is a rectangle, so they were turned into job rectangles by a fixed rule, per 40 km grid square and UTM zone:

1. Take the drawn area minus every processed footprint.
2. Take its UTM bounding box, add 1,000 m on each side (the planner's own buffer), round outwards to 10 m.
3. Clip to the grid square. Pieces under 50 ha are dropped; pieces of two areas in one square share one rectangle.

Result: [`extra_tiles_2026.geojson`](extra_tiles_2026.geojson), 19 tiles, 5,311 km², of which 219 km² lie inside existing footprints (dropped again at publishing). The rectangles cover about 30% more than the drawn areas: triangles (Areas 4 and 9) roughly double, and Areas 2 and 3 share the whole square `irq_37N_E0720_N3920_40k_x` (1,600 km²; one rectangle per area would save only ~200 km²). Rawaz looked at them over his areas on this map and approved them on 1 Dec. Shrinking each rectangle to the FTW or NDVI farmland inside the areas was offered and not chosen.

Each tile keeps its grid square's name with `_x` (e.g. `irq_38N_E0240_N3920_40k_x`), so it can never be mistaken for a main-plan tile. Every feature carries its exact UTM extent (`epsg_utm`, `utm_extent_m`), the areas it serves, the drawn hectares outside the footprints and a season hint (the season itself is set in Colab: north season at or north of 34.8°N, WorldCereal's calendar south of it; 15 and 4 tiles). The file can be dropped into this map's **Plan** box to see the tiles dashed yellow.

Run and publish: `RUN_MODE = "extra"` in `tools/worldcereal_iraq.ipynb`; `tools/worldcereal_publish.ipynb` lays the extra run under all other runs (see `tools/crop-layer-publishing.md`). The publish change was tested on synthetic runs with a known answer (hectares and cells matched to 0.1 ha; without an extra run the output is byte-identical to the previous script).

## Recheck on the published map (3 Dec 2026)

![Processed tiles of the 3 Dec 2026 publish, by run, with FTW farmland and the farmland in no tile](coverage_2026-12-03.png)

The 7 Nov check was repeated on the map published on 3 Dec 2026 (237 tiles: main 150, north 65, pilot 3, extra 19). The method is the same, with one change: the tiles are the published footprints (`index.json` → `processed`, the 19 extra tiles included) instead of the main run's plan. `tools/worldcereal_coverage_gaps.ipynb` now does this by default (`FOOTPRINTS`).

The computation was run in the browser against the live data, with the same FTW confidence map (~460 m), the same geoBoundaries ADM1 and the same pixel-centre rule. As a control, it was first run with the footprints of the main-run tiles only, and it reproduced the 7 Nov table exactly: 446 km² in no tile, Al-Anbar 240 km² (4.5%), Al-Muthanna 58, Maysan 40, Al-Basrah 36, Ninawa 35, and 52 of 1,058 km² near the seams.

| | 7 Nov (plan) | 3 Dec (published footprints) |
|---|---|---|
| FTW farmland in Iraq | 117,018 km² | 117,018 km² |
| in no tile | 446 km² (0.4%) | **395 km² (0.3%)** |
| of which within ~10 km of 42°E / 48°E | 52 km² | 41 km² |

| Governorate | Farmland (km²) | In no tile, 7 Nov | In no tile, 3 Dec | Share, 3 Dec |
|---|---|---|---|---|
| Al-Anbar | 5,382 | 240 | 225 | **4.2%** |
| Al-Muthanna | 2,811 | 58 | 58 | **2.1%** |
| Al-Basrah | 1,636 | 36 | 36 | **2.2%** |
| Maysan | 7,669 | 40 | 28 | 0.4% |
| Ninawa | 12,807 | 35 | 16 | 0.1% |
| An-Najaf | 1,656 | 15 | 15 | 0.9% |
| Dhi Qar | 7,512 | 9 | 9 | 0.1% |
| Salah al-Din | 9,650 | 6 | 2 | 0.0% |
| Dohuk | 3,460 | 3 | 3 | 0.1% |
| Wasit, Diyala, Erbil | | 3 | 3 | 0.0% |
| Karbala, Babil, Baghdad, Al-Qadisiyah, Kirkuk, Al-Sulaimaniyah | | 0 | 0 | 0.0% |

**Reading.** The extra tiles closed only 51 km² of this gap (289 farmland pixels now inside an extra tile). That is expected. The planner already drew each tile around the farmland this map shows, so what it left out are the scattered patches of the western desert, the far south and the border strips, none of them big enough for a tile. The extra tiles target something else: the fields that the review found on FTW 2025 outlines and on spring-2026 greenness (about 4,100 km² in the drawn areas), which this coarser map mostly rates below 0.22. So the two checks measure different things, and both stay upper bounds.

The crop page's footnote now gives these figures: Anbar 4.2%, Basra 2.2%, Muthanna 2.1%; Iraq as a whole 0.3%.

**Figure.** `coverage_2026-12-03.png` is drawn by `coverage_figure.py` from `coverage_2026-12-03_data.json`, the inputs exported from the live data on 3 Dec: the 237 footprints with their run, ADM1 simplified to 0.01° for drawing, FTW farmland per 4×4 block, and the 2,192 farmland pixels in no tile. Running the script again gives the same image byte for byte.
