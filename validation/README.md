# Validation of the Iraq Farms Health crop map

This folder holds how the 2025-26 winter-cereal map (published at `https://data.iraqfarmshealth.com/crops/2026/`; each assessed version is attached to a GitHub release) was checked, the data behind each check, and the scripts to repeat them. Anyone following the same steps on the same inputs should get the same numbers. Where that isn't fully possible (for example, if Planetary Computer reprocesses scenes), the folder says so and includes a script that measures the difference.

| Study | What it answers | Kind of evidence |
|---|---|---|
| [`accuracy_south_2026`](accuracy_south_2026) | How accurate is the map in the 67 finished southern tiles, and how much winter-crop area is there? | Stratified random sample, 575 pixels (375 + a 200-point top-up of "not cropland"), Olofsson et al. (2014) estimators |
| [`accuracy_north_2026`](accuracy_north_2026) | The same for the 68 northern tiles (north re-run with the later season) | Stratified random sample, 570 pixels from the frozen 27 Nov publish; protocol fixed before any curve was fetched; reference amended with a land-use check after the key was opened (provisional) |
| [`accuracy_national_2026`](accuracy_national_2026/PROTOCOL.md) | **Planned:** one national assessment of the published 3 Dec map (all 237 tiles), replacing the two regional ones | **Draft protocol (draft 3), open for comment, not yet registered; nothing drawn or labelled.** A stratified random sample of 400 points labelled from imagery (farmed land, winter crop) by two independent researchers, the reference, with blind reconciliation and a third expert for disagreements; AI-assisted labels on a larger 1,800-point sample as a comparison only |
| [`field_checks`](field_checks) | Where and how does the map go wrong, field by field? | 203 fields read from their Sentinel-2 curves and monthly images (202 in two sets, plus field 212 as a single case); northern fields re-scored on the 27 Nov map (87 comparable: cereal No 10 → 0) |
| [`season_pilot`](season_pilot) | Does a later season window (to 30 June) fix the northern errors? | Same fields, before and after, against pre-agreed pass rules |
| [`coverage`](coverage) | How much farmland falls outside the processed tiles? | FTW farmland checked against the tile plan: 99.6% covered |
| [`official_stats`](official_stats) | How does the map's wheat + barley area compare with the official statistics (IHSA; KRSO for the Kurdistan Region), by governorate? | IHSA's yearly wheat and barley reports 2016–2025 (planted, harvested, damaged area); KRSO's 1970–2024 summary for the Kurdistan Region, which IHSA leaves out (area, yield, production; there the map's confident cereal is 0.44 times the official area); context, not accuracy: no report covers the map's season yet |
| [`ndvi_offset`](ndvi_offset) | Does the app's NDVI need the Sentinel-2 +1000 offset removed? | Yes: Copernicus Browser matched the corrected formula on 140 of 140 dates; fixed in build 2026.11.07-b |

**Related tools elsewhere in the repo:**
- `tools/worldcereal_compare_2021.ipynb`: agreement with ESA WorldCereal 2021, by governorate.
- `tools/worldcereal_coverage_gaps.ipynb`: the notebook behind [`coverage`](coverage).
- `METHODOLOGY.md`: how the map and the app's field readings are made.

## Before quoting these results
- **Quote the "confident cereal" figures** (the map's default) and say which part of the country they cover. The accuracy figures belong to that map product, not to the "confident + doubtful" map and not to the full area of a class (`ha` in `stats.json`). Codes and area fields: [`../crops/DATA.md`](../crops/DATA.md).
- **The two assessments cover 135 of the 237 tiles** of the 3 Dec 2026 publish (213 on 27 Nov): 67 southern tiles (publish of 7 Nov) and 68 northern tiles. The 83 southern tiles finished after 7 Nov and the 19 extra tiles from the coverage review are not assessed yet. The two winter-crop estimates (1.91 and 2.50 Mha) do not add up to a national total.
- **The reference is "winter crop", not cereal and not wheat.** User's accuracy and area are upper bounds for cereal.
- **North: quote the amended figures only** (amendment 2, the headline of [`accuracy_north_2026`](accuracy_north_2026)). The first block of its `expected_output.txt` (curve labels before the amendments: 5.47 Mha, PA 0.30, 56% of "not cropland" points with a winter crop) counts spring grassland as crop and is kept only to show why the reference was amended.
- **Missed crop:** of the winter crop the default map misses, "doubtful cereal" holds the largest part in both assessments (south 0.31 of 0.56 Mha, north 0.63 of 1.20 Mha), then "not cropland" and "other crop". "No crop" holds little: of the sampled points the map calls "no crop", 6% (south) and 5% (north) had a winter crop.
- **The second labeller in the north is not independent** (the project owner, who had seen the overall results). His check suggests the reference is conservative; it is not an independent accuracy assessment.
- **Official statistics are context, not accuracy** ([`official_stats`](official_stats)).

## Main results so far (27 Nov 2026)
- **South (accuracy assessment, 575 points).** Where the default map says "confident cereal", a winter crop grew 96% of the time (95% CI 92–99%). The map catches 71% (65–77%) of the winter-crop area. The winter-crop area in the southern tiles is 1.91 Mha (1.75–2.06), against 1.41 Mha mapped. A 200-point top-up of the "not cropland" class (8 Nov) narrowed the intervals by about a third without moving the estimates. More than half of the missing area is in the "doubtful cereal" class (the 70% confidence rule); the rest mostly in "not cropland" and "other crop".
- **North (accuracy assessment, 570 points, provisional).** NDVI curves alone could not tell rain-fed crops from the spring green-up of natural grassland, so winter crop is counted only on farmed land, judged from imagery and Fields of the World outlines. Where the default map says confident cereal, a winter crop grew on farmland 76% of the time (67–84%); the map catches 52% (47–57%) of the about 2.5 Mha of winter crop on farmland, against 1.71 Mha mapped. A second labeller found more winter crop on farmland than Claude did on a 57-point subset (UA 0.80, 2.64 Mha with his answers), so these figures are probably conservative; he is not an independent labeller (project owner). As in the south, the largest part of the missed area is in doubtful cereal (0.63 of 1.20 Mha), then other crop (0.29) and not cropland (0.24). Details and caveats in [`accuracy_north_2026`](accuracy_north_2026).
- **North (field checks).** Rain-fed cereal was often under-confident or confused with vegetables or pulses, and late fields were missed more often. The later season (north run, done 21 Nov) helped: re-scored on the 27 Nov map, random cereal fields went from Yes 30 / Partly 18 / No 10 to Yes 42 / Partly 16 / No 0 ([`field_checks`](field_checks)).

## Order of events
The order matters for judging the results:
1. Field checks first (29 Oct – 1 Nov 2026). They found the error patterns and led to the season pilot.
2. The accuracy protocol was written before the sample was labelled (7 Nov 2026). The sample was labelled blind to the map, and the map key was only opened for the estimates.
3. North: the protocol was written and the sample drawn on 27 Nov 2026, before any northern reference curve was fetched. The map assessed is the publish of 27 Nov 2026, frozen by checksum.
4. North: when the key was opened the curve labels proved unable to separate crops from grassland, so the reference was amended twice (land use from imagery, then Fields of the World outlines). Both amendments were written down before they were applied, but after the key was opened; the original figures are kept for comparison.

## Data sources
- **Sentinel-2 L2A:** Copernicus/ESA, via Microsoft Planetary Computer.
- **Crop map:** ESA WorldCereal 2.8.1 models, run on CDSE openEO (input imagery read there, not from Planetary Computer).
- **Field boundaries:** Fields of the World.

Attribution terms are listed in the repo's main `README.md`.
