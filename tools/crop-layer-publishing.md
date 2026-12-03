# Crop layer publishing (WorldCereal 2025-26)

## Pipeline
1. `worldcereal_iraq.ipynb` (Colab): runs ESA WorldCereal's default model (2.8.1, with WorldCereal's own majority-vote smoothing: 5×5 for crop type, 3×3 for cropland) tile by tile on CDSE. Results go to Drive at `iraq-farms-health/worldcereal/iraq_winter2026/`.
   - At the end of each batch, the raw tiles are compacted and deleted.
   - Compact bands: class, class_confidence, p_wheat, p_barley. From batch 2 on, also p_rye and p_oats; bands 1–4 keep the same order.
2. `worldcereal_publish.ipynb` (Colab, read-only on the run): turns finished tiles into `publish/2026/` in Drive, plus a zip.
   - Safe to re-run at any time; the numbers are provisional until every planned tile is done.
   - Re-running wipes the Drive `publish/2026/` folder, including any `compare_2021.json`.
3. `worldcereal_compare_2021.ipynb` (Colab, run straight after publish): compares our map with ESA's official WorldCereal 2021 on a ~16 m grid.
   - 2021 layers: winter cereals and temporary crops, read from the Terrascope WMTS.
   - Uses only tiles in the published `index.json`. Tiles that finished after publish are skipped and reported in the log.
   - Rules: top_crop, p50, p70_all, p70 (the default).
   - In `compare_2021.json` the fields without a rule name (`wc26`, `wc_both`, `wc_f1`, `wc_ratio_2026_to_2021`, `wc_*_also_*`) are the **top_crop** rule; the default is in `wc26_p70` / `rule_p70`. Since `docs-2026.11.29-a` the file says so in its `read_me` field and the notebook prints both. Details for readers: `crops/DATA.md`.
4. Run `tools/r2_upload.ipynb` (Colab): it copies `publish/2026/` from Drive to the R2 bucket `ifh-data`, served at `https://data.iraqfarmshealth.com/crops/2026/`. Run it once with `GO = False` to preview, then with `GO = True`; it ends with "ALL FILES MATCH". Do **not** upload the cells to the repo. The page `crops/index.html` + `crops/crop-layer.js` (iraqfarmshealth.com/crops/) and the app's debug crop layer stream the map from R2.

## Decision: "confident cereal" = wheat + barley ≥ 70% (2026-10-29)
- A pixel counts as confident cereal when all three hold:
  - it is a cereal class (wheat, barley, rye or oats)
  - P(wheat)+P(barley) ≥ 70%
  - it sits in an 8-connected patch of at least 0.1 ha (`MIN_PATCH_HA`)
- Why wheat + barley only:
  - Batch 1's raw files were deleted and its compact copies have no rye or oats probabilities.
  - The earlier four-cereal sum silently became wheat + barley once tiles were compacted.
  - Using wheat + barley everywhere gives the same result for raw and compact tiles; this was tested.
- Effect: the four-cereal and wheat + barley rules differ a lot near the threshold, mainly in the rain-fed north, where the model spreads probability over rye and oats. One Duhok hill cell went from 10.7% to 0.3%.
- Everything else classed as cereal gets code +200 ("doubtful cereal"):
  - hidden on the map by default, with a legend checkbox to show it
  - kept in downloads
- Statistics use `ha_cereal70`. WorldCereal's top-crop total is shown as a secondary line.
- The Check tab and the difference map use rule p70 by default. A legend switch selects the top-crop map.
- The speck filter moves only ~1% of confident cereal to doubtful (nothing is deleted), because WorldCereal already smooths with a 5×5 majority vote. 0.1 ha is kept; a larger threshold would push real smallholder plots into doubtful, for example around Hilla.
- The threshold may need revisiting visually (Erbil, Hilla) now that it is stricter.

## Runs and season (updated 12 Nov 2026)
- **Main run** `iraq_winter2026`: WorldCereal's own crop calendar, so 206 of 218 tiles have the season 1 Dec 2025 – 31 May 2026 (data window Jun 2025 – May 2026); 12 tiles on the northern border and in the far east run to June–August. FAO/GEOGLAM puts Iraq's wheat end of season at 1 July, so the calendar cuts the season about a month early for late fields.
- **Season pilot** `iraq_pilot_season_jun` (4 tiles, 1 Nov 2025 – 30 Jun 2026; results in `validation/season_pilot/`): the later season helped in the north (7 of 18 wrong fields became right) but did not pass the pre-agreed rule; the south was unchanged. Decision (2 Nov): re-run every tile centred at or north of 34.8°N with the later season. Published as `crops/2026p/`.
- **North run** `iraq_winter2026_north` (`RUN_MODE = "north"`): 65 tiles (the 68 northern tiles minus the 3 northern pilot tiles), season 1 Nov 2025 – 30 Jun 2026, or later where WorldCereal's calendar ends later (8 tiles end 31 Jul or 31 Aug; `NORTH_SEASON_END = "later"`). Done 21 Nov 2026: 65 of 65 tiles, on November and CDSE research credits. 17 of these tiles had already been finished by the main run and were replaced.
- **Extra run** `iraq_winter2026_extra` (`RUN_MODE = "extra"`, Dec 2026): 19 top-up tiles (names end `_x`) for farmland the coverage review found outside every planned tile (`validation/coverage/`). The rectangles are in `validation/coverage/extra_tiles_2026.geojson` (5,311 km², ~1,070 credits before correction); step 1 downloads that file. Tiles centred at or north of 34.8°N take the north run's season, the others WorldCereal's calendar.
- **Publishing merges the runs**: north > pilot > main for each tile, then the extra run **under** all of them (`--extra`): an extra pixel inside any published main/north/pilot tile is dropped, in the cells and in the statistics (there clipped to that tile's UTM zone, the part the tile counts itself). Extra tiles add area only; no existing pixel changes, nothing is counted twice. `sources.json` records which run each tile came from (`"extra": true` for top-up tiles); the 2021 comparison reads extra tiles last for the same reason.

## Status
- **Published 3 Dec 2026** (generated 01:24 UTC, on R2; the first complete map, kept as the release `crops-2026-complete`): 237 of 237 tiles (150 main, 65 north, 3 pilot, 19 extra), 115 cells, plus `iraq_crops_10m.tif` and the 2021 comparison. 135 of the 237 tiles are assessed (south on the 7 Nov map, north on the 27 Nov map); the 83 southern tiles finished after 7 Nov and the 19 extra tiles are not.
  - Checked 3 Dec: the crop page's "Season windows" lists 154 tiles on 1 Dec – 31 May, 75 on 1 Nov – 30 Jun, 5 on 1 Nov – 31 Aug and 3 on 1 Nov – 31 Jul. `index.json`, `legend.csv`, `iraq_crops.qml` and the colour tables of `overview.tif`, the cells and `iraq_crops_10m.tif` hold the same colours. A 10 m download of the current view (492 × 576 px) is identical to the same window of `iraq_crops_10m.tif`, and its colour table is the same.
  - Summer-only labels: 10,113 ha in the whole map (0.13% of cropland). Inside boxes round the lakes: Mosul Dam 193 ha, Dukan 8 ha, Darbandikhan 12 ha, against 377 ha at Lake Hamrin. The largest clusters, about 150–390 ha per 10 km square, are along the Lesser Zab (near Altun Kupri, 35.74°N 44.19°E, and at 35.45°N 43.84°E), at Lake Hamrin and at the Hawizeh marshes: river and lake ground, as before. Tobacco is 77,810 ha in the whole map, most of it in Nineveh (34,578 ha), Erbil (13,177 ha) and Duhok (10,473 ha, 7.2% of Duhok's cropland); 6,247 ha of it is in the Mosul Dam box. The crop page and the app show tobacco as "other crop" (label often wrong) and summer-only labels as "not a winter crop".
  - GeoLibre still draws `overview.tif` with a viridis-like colour ramp at first load instead of the file's own palette (its bug, see 8 Nov); the workaround is unchanged.
- **Published 27 Nov 2026** (the map assessed in `validation/accuracy_north_2026/`, kept as the release `crops-2026-north-assessed`): 213 of 218 tiles.
- **Published 7 Nov 2026** (generated 12:54 UTC, repo commit `969b4aa` at 14:41 UTC, an id from before the 28 Nov history clean-up; the map assessed in `validation/accuracy_south_2026/`, kept as the release `crops-2026-assessed` with the zip attached): 87 of 218 tiles, 84 from the main run and 3 from the pilot. 67 cells, 178 MB.
  - The 84 main-run tiles are the 67 southern tiles that were assessed plus 17 northern tiles finished before northern tiles were held back.
  - Southern tiles not yet in the published layer: 83 of the 150 planned south of 34.8°N (main run; to be confirmed against the run folder's status).
- 8 Nov: `overview.tif` rewritten with nodata 0 and a colour table (same pixels); `iraq_crops.qml` labels escaped (`&lt;`), so QGIS loads it.
- 8 Nov: labels that can't be right in a winter map are shown differently on the crop page and in the app (the data keep WorldCereal's codes): summer-only crops (rice, maize, sorghum, sunflower, cotton and others, ~3,200 ha) as "not a winter crop"; tobacco and rapeseed as "other crop" (label often wrong). See `METHODOLOGY.md` §8.
- 26–27 Nov: new crop colours, based on the USDA NASS Cropland Data Layer: wheat gold `#F0B000`, barley magenta `#E2007F`, rye and oats purple, cropland with no crop khaki, minor classes muted greens. They are `PALETTE` in `worldcereal_publish.ipynb`, which writes them into `index.json`, `iraq_crops.qml`, `legend.csv` and the colour table of `overview.tif` and every cell. The crop page drew them from its own list (`CROP_COLORS`) until the 3 Dec map carried them; since `crops-2026.12.03-a` it takes them from `index.json` only. The season pilot `crops/2026p/` keeps the old colours.
- The 2025-26 layer is **not shown to the public in the app** (debug mode only) until Rawaz says go (to-do item 23).
- Earlier: 26 Oct overview bug fixed (MODE resampling includes 0); 27 Oct zoom-hint bug fixed; 28 Oct first publish (37 tiles); 29 Oct switch to the wheat + barley probability.

## Credits (CDSE openEO)
- A standard Copernicus General account gets 10,000 openEO credits on the 1st of every month. The balance is in the Billing tab of the openEO Algorithm Plaza.
- A 40 km tile costs ~205 credits (estimate × 0.96 after 45 tiles). Failed jobs are charged too; refused jobs (402) are not.
- The north run is expected to take ~13,300 credits: all of December's 10,000 and ~3,300 in January.
- `CREDIT_BUDGET` should be ~9,500, below the monthly balance.
- Options if more are needed: an account upgrade to 20,000 per month, if eligible, or buying credits through CREODIAS.
- The batch tool counts only jobs that ran and failed (error, canceled) as attempts, so refusals keep a tile's retries. A batch where no job could start is renamed `batch_NN_nostart_*` and the tool stops (NO_START).
- Compute usage per job (credits, CPU, memory, job time, data read, input pixels, result sizes): `tools/worldcereal_usage.ipynb`, read-only, run once per login (client credentials, then personal) and then its report step. It writes `usage.csv` and `usage_summary.json` to `worldcereal/usage/` in Drive. CDSE keeps job results 90 days after a job ends, so run it before the oldest jobs (October pilot) pass that point.

## Early comparison with WorldCereal 2021 (37 tiles, 5.94 Mha processed, 2026-10-28)
- An early agreement check, not an accuracy figure. The accuracy assessment of the 67 southern tiles is in `validation/accuracy_south_2026/`; its headline: where the map says confident cereal, a winter crop grew 96% of the time (95% CI 92–99%), and the map catches 71% (65–77%) of the winter-crop area.
- Cropland extent: 2.43 Mha in 2021 against 2.45 Mha in 2025-26 (F1 0.61).
- Change against 2021 under each rule:

  | Rule | All processed | Other governorates | Kurdistan Region |
  |---|---|---|---|
  | top_crop | ×1.44 | ×1.31 | ×2.23 |
  | p50 (wheat + barley) | ×1.23 | ×1.13 | ×1.78 |
  | p70_all (wheat + barley) | ×0.87 | ×0.83 | ×1.14 |
  | p70 (default) | ×0.86 | ×0.82 | ×1.12 |

- The Kurdistan Region / other gap depends on the rule: ~×1.7 under top_crop, ~×1.37 under p70 (wheat + barley). Earlier claims that it was stable held only for the four-cereal sum.
- Context: 2021 was a drought year; 2025-26 had above-normal rain.
- Irrigated governorates come out below 2021 even under top_crop (Wasit, Diyala, Qadisiyah, Babil). There is a large coherent "2021 only" block north-east of Hilla. Possibly less irrigation water; check against the Ministry of Agriculture's winter plan.
- Weakest agreement: Sulaymaniyah (F1 0.27) and Babil (0.38). Best: Najaf (F1 0.82).
- Barley is likely over-mapped against COSIT; the wheat/barley split is unvalidated.

## Research-grade path
- **Done for the south (8 Nov 2026):** stratified random sample of 575 pixels, labelled blind from each pixel's Sentinel-2 history under a written protocol, Olofsson et al. (2014) estimators with 95% confidence intervals. Method, data and scripts in `validation/accuracy_south_2026/`.
- **Still needed:** the same for the north after the north run; an independent second labeller for the borderline curves; cereal vs other winter crops, and wheat vs barley, on a subsample (very high-resolution imagery or farmer answers).
- Farmer reports via Iraq Farms Health would help only if the fields are chosen at random, with farmers reporting on them. Volunteered reports are supporting evidence only. Rules: don't show the map's answer first, keep reports anonymous and separate from subsidies, ask for consent.
- Prior work: Gibson et al. 2015 (MODIS cropland), Qader/Dash/Atkinson (MODIS crop area and production; WorldPop with the University of Sulaimani and the KRG Ministry of Agriculture), conflict studies (Eklund 2017, Jaafar & Woertz 2016). No national 10 m crop-type map of Iraq with validation was found.
- Likely venue: a data paper (ESSD, Scientific Data).

## Data format
- `cells/z9_<x>_<y>.tif`: EPSG:3857 COGs. Each file is one web-map z9 tile (≈78 km), 6656 px at 11.76 m, DEFLATE, MODE overviews that include 0.
  - Cells published on 7 Nov carry no nodata tag and no colour table. From the next publish, `write_cog()` builds the overviews first, then sets nodata 0 and the colour table (`cog_colormap()`, the QML's colours), so GIS programs show the classes in colour without the QML.
- Pixel codes (also in `index.json` → `codes`):
  - 0 = not cropland / not processed
  - 1 + WorldCereal class index (1 wheat, 2 barley … 24 no_crop)
  - +100 "less sure": the winning class's probability is below 60%. A label only: there is no minimum probability, and every class keeps all its pixels.
  - +200 = doubtful cereal (wheat + barley probability below 70%, or a speck under 0.1 ha)
- `overview.tif` (national, 76 m; nodata 0 and colour table since 8 Nov), `iraq_crops_10m.tif` (national, 10 m, one COG with the cells' own zoomed-out levels and colour table; made by `national_cog.py` in the publish notebook since 28 Nov, about 300 MB and 6 min; every tile written, empty ones too, because GeoLibre stops drawing at a tile stored as empty (sparse); main map only, `cog_10m` in `index.json`; left out of the publish zip), `iraq_crops.vrt` + `iraq_crops_ovr1..5.vrt`, `iraq_crops.qml` (labels written with `quoteattr`), `legend.csv`, `index.json`, `compare_2021.json`, `stats*.json/csv`, `boundaries.geojson`, `sources.json`.

## Statistics
- Counted at native 10 m in UTM from each tile, masked to its own UTM zone, and summed by district (geoBoundaries gbOpen IRQ ADM2) → governorate → region.
- Per class: `ha` (all tiers, doubtful included), `ha_sure` (code without +100/+200) and, for cereals, `ha_cereal70` (confident cereal: the figure to quote). Since `docs-2026.11.29-a`, `stats.json` explains its fields in `read_me`. Reader's guide: `crops/DATA.md`.
- District → governorate: the ADM1 unit each district overlaps most, plus overrides for Baghdad's outer districts, Hindiya → Karbala, and Halabcha → Halabja.
- Kurdistan Region = Duhok, Erbil, Sulaymaniyah, Halabja.

## Hosting
- **Since 28 Nov 2026: Cloudflare R2**, bucket `ifh-data` (location hint Eastern Europe), custom domain `data.iraqfarmshealth.com` (min TLS 1.2; the r2.dev address is off). The map is at `https://data.iraqfarmshealth.com/crops/2026/`, laid out exactly as `publish/2026/`.
  - CORS: any origin may GET/HEAD; `Range` and the `If-` headers allowed; `ETag`, `Content-Range`, `Content-Length`, `Accept-Ranges`, `Last-Modified` exposed. So the page, QGIS, GeoLibre and other web tools stream the COGs directly.
  - Cloudflare's cache is bypassed for `data.iraqfarmshealth.com` (Cache Rule "data: no cache"), because every republish reuses the same file names.
  - Uploads: `tools/r2_upload.ipynb` with an Account API token limited to Object Read & Write on `ifh-data`, kept in Colab Secrets (`R2_ACCESS_KEY_ID`, `R2_SECRET_ACCESS_KEY`, `R2_ENDPOINT`). Free tier: 10 GB storage, no egress fees.
  - R2 keeps no old versions: every assessed map is also attached to a GitHub release (`crops-2026-assessed`, `crops-2026-north-assessed`), and so is the first complete publish (`crops-2026-complete`, 3 Dec 2026, with the 2021 comparison and `iraq_crops_10m.tif`, of which this is the only frozen copy). Releases and checksums: `crops/releases/README.md`.
- Before 28 Nov the map was in this repo, `crops/2026/`, served by GitHub Pages. Each publish added a full copy of the cells to the git history (about 400 MB by 28 Nov). On 28 Nov 2026 the folder was removed from the repository and from its whole history (`history-cleanup-2026.11.28-a`: git filter-repo, every commit kept; repository about 400 MB to about 18 MB). Every commit id changed then, so ids quoted in notes written before that date refer to the old history; the release tags were moved to the rewritten commits and their zip files are unchanged.
- The season pilot `crops/2026p/` stays in the repo (`?data=2026p/` on the crop page, `?crops=2026p` in the app's debug mode).
- The page loads `crop-layer.js?v=…`; bump `?v=` in `crops/index.html` whenever `crop-layer.js` changes.

## Pending
- Class names for `iraq_crops_10m.tif` in QGIS: a Raster Attribute Table sidecar (`iraq_crops_10m.tif.aux.xml`) made by `national_cog.py` and uploaded by `r2_upload.ipynb`.
- Assess the 102 tiles not yet assessed (83 southern finished after 7 Nov, 19 extra) on the 3 Dec map; then revisit the 70% rule.
- Iraq Farms Health shows the 2025-26 layer to the public only after that, and only on Rawaz's go (debug-only until then).
- Arabic and Kurdish strings on the crop page: native check (Kurdish by Rawaz).
