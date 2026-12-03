# National accuracy assessment of the 2025-26 crop map: protocol

**Status: DRAFT 2, 3 Dec 2026 (draft 1 the same evening). Not yet registered. No point has been drawn and nothing has been labelled.**
This draft is public so that researchers can comment on it before it is fixed. Comments and suggestions are welcome: open an issue on this repository or write to Iraq Farms Health (iraqfarmshealth.com).
Once Rawaz approves it, this file, the sampling scripts and the seed are deposited on Zenodo (time-stamped, with a DOI) **before** the sample is drawn. From then on nothing in sections 1–8 changes; any later change is added as a dated amendment at the end and reported both ways.

This replaces the two regional assessments (`../accuracy_south_2026`, `../accuracy_north_2026`) as the assessment of the published map. Those stay as they are: they assessed earlier maps (7 Nov and 27 Nov) and taught the lessons built in here (section 9).

---

## 1. What is assessed and what is claimed

**Map:** the publish of 3 Dec 2026, `generated_utc` "2026-12-03 01:24", 237 tiles, 115 cells. It is the GitHub release [`crops-2026-complete`](https://github.com/rawazrauf/iraq-farms-health/releases/tag/crops-2026-complete): `crops_2026_20261203_0140.zip` (SHA-256 `bfd54478104425d6d22c192d08483d6540c4d3a4c4822d71a7ea6cd89894aa9e`) and `iraq_crops_10m.tif` (SHA-256 `e0f4904131595e056c3553404566cf6c0b9aee0d5086edf1ec00c3a76a640144`). The scripts read `iraq_crops_10m.tif` and refuse any other file.

**Population:** every pixel of `iraq_crops_10m.tif` inside the processed footprint of the 237 tiles (`index.json` `processed` rings) and inside Iraq's boundary (`boundaries.geojson`). About 30 Mha.

**Questions answered:**
1. **Cropland:** where the map says cropland (any code > 0), was the land farmed in the 2025-26 season? And how much farmed land does the map leave out?
2. **Winter crop on farmland:** how much land carried a winter crop in 2025-26 (sown roughly Oct–Feb, harvested by July), with a 95% confidence interval, nationally and for three regions.
3. **The map's cereal classes against it:** user's and producer's accuracy of *confident cereal* (the map's default) and of *confident + doubtful cereal*, for "winter crop on farmland".

**Not answered here:** wheat versus barley, and cereal versus other winter crops (pulses, vegetables, fodder). Imagery cannot separate them reliably. They get their own protocol, based on farmers' own reports through a feedback tool in the app (to be built later). So the cereal figures here are **upper bounds**: user's accuracy against winter crop is at least the user's accuracy for cereal, and the winter-crop area is at least the cereal area.

## 2. Reporting units

- **National**, and three **regions**, which are also sampling strata: Kurdistan Region (Duhok, Erbil, Sulaymaniyah, Halabja); federal Iraq north (tile centre at or north of 34.8°N); federal Iraq south. These match the season windows of the map.
- Governorates are reported as domains where they hold at least 50 sample points, with their (wider) intervals. They are not strata.

## 3. Strata and sample size

**Map strata (5):**

| Stratum | Pixel codes |
|---|---|
| confident cereal | wheat, barley, rye, oats; code < 200 |
| doubtful cereal | wheat, barley, rye, oats; code > 200 |
| other crop | any other crop class except `no_crop` |
| no crop | `no_crop` |
| not cropland | 0 |

**Not cropland is split in two** using Fields of the World 2025 (`FTW prue_v1` confidence ≥ 0.22, the same layer and threshold as the coverage check in `../coverage`): *inside FTW farmland* and *outside*. The two regional assessments found most of the farmland the map leaves out in "not cropland", and nearly all of it next to fields; splitting it this way puts points where the omission is, without changing what is estimated (stratification only changes efficiency, not the estimand). FTW is used only to draw the sample; labellers never see it.

That gives 6 strata × 3 regions = **18 strata**.

**Size:** about **1,800 points**, for a 95% interval of about ±5% of the national winter-crop-on-farmland area. Allocation is close to Neyman allocation, using the two regional assessments for the expected shares, with at least 50 points in every stratum. Planning numbers (to be recomputed exactly from the map by `strata_area.py` before drawing, and fixed in `design.json`):

| | Area (Mha, planning) | Expected winter crop | Points |
|---|---|---|---|
| confident cereal | 3.48 | 85% | ~420 |
| doubtful cereal | 2.27 | 45% | ~380 |
| other crop | 0.78 | 45% | ~130 |
| no crop | 1.37 | 7% | ~120 |
| not cropland, inside FTW farmland | ~1 (to compute) | ~30% | ~160 |
| not cropland, outside | ~23 | ~0.5% | ~550 |
| **total** | ~31 | | **~1,800** |

Each row is split across the three regions in proportion to its Neyman share, with at least 50 points per region-stratum.

**Drawing:** within each stratum, points go to the map cells by a multinomial draw weighted by the stratum's ground area in each cell, then to uniform random pixels of that stratum (as in both regional assessments). Seed **20261204**, fixed in this protocol. Points are shuffled and numbered P0001–P1800, so the number says nothing about the class. Re-running the scripts reproduces every file byte for byte.

**Files:** `points.csv` (id, lat, lon: the only file labellers or labelling steps read); `map_key.csv` (id, stratum, region, pixel code: SHA-256 published at registration, **not opened until all labels of both assessments are final**); `design.json`, `strata_area.json`.

## 4. The reference: what is labelled

**Unit:** the 10 m Sentinel-2 pixel that contains the point. Where the point sits on a field edge, the label describes what covers most of that 10 m pixel.

**Two questions per point, both about the 2025-26 season:**
- **Q1, land use:** *farmed* (a field that was sown, ploughed or harvested in 2025-26, including fallow inside a farmed field pattern), *not farmed* (rangeland, desert, marsh, water, built-up, orchard or palm grove), or *unsure*.
- **Q2, winter crop:** *yes* (a crop grew in the season: green-up after September, peak between December and May, dry-down or harvest by July), *no*, or *unsure*.
- Plus a confidence (1 low – 3 high) and a one-line note.

**Reference class "winter crop on farmland" = Q1 farmed and Q2 yes.** Orchards, palms and perennial fodder are not farmland for this purpose (they are not what the map measures).

**Allowed sources.** Every labeller has the same sources, on one labelling page. The page shows no map class, no FTW layer and no other labeller's answer.

| Source | What it is | Mainly helps with |
|---|---|---|
| Sentinel-2 monthly NDVI curve, Sep 2025 – Aug 2026 | The point's own 10 m pixel; clearest valid scene per month; offset-corrected NDVI, as in both regional assessments; values shown | Q2 (season, green-up, dry-down) |
| Sentinel-2 true colour, 2 km around the point, Dec 2025, Feb, Apr, Jun 2026 | Clearest scene in each month | Q2 and Q1 (fields green in season) |
| Esri World Imagery, two zooms | Very high resolution; acquisition date not shown and often several years old | Q1 (field pattern, small fields) |
| EOX Sentinel-2 cloudless 2025 | 10 m, cloud-free mosaic of 2025 dates (mostly before the 2025-26 sowing); CC BY-NC-SA 4.0, credited | Q1 (recent land use, consistent across Iraq) |
| Google Earth (link) | Dated very-high-resolution imagery, where it exists for the area | Q1, sometimes Q2 |
| Google Maps (link) | Context: villages, roads, names | Q1 |

Anything else a labeller uses is recorded as *other*, with a note saying what it was.

**Written criteria with worked examples**, including the traps found earlier: spring grassland in the north looks like a rain-fed crop on the curve alone; flooded lake and marsh shores green up after the water falls; irrigated summer crops peak after June; Esri imagery may predate a field's abandonment or creation.

**What is recorded for each point and labeller:**
- the answers to Q1 and Q2, the confidence and the note;
- **decisive source** (required): which source decided the answer: curve, season images, Esri, EOX, Google Earth, Google Maps, or other;
- **automatic log** kept by the page: which background layers were switched on, whether the Google Earth and Google Maps links were clicked, and the time spent on the point. A click shows that a link was opened, not what was seen there.

These records allow the results to be split by source (for example, agreement on points decided with dated Google Earth imagery against points decided with Esri alone) as a sensitivity check.

## 5. Two assessments of the same sample

**Assessment A (Claude): every point.**
- Labelled by Claude from the material in section 4, in a shuffled order (seed 20261205), blind to the map key.
- The curve rules of the regional assessments are run first as a guide (kept in the output), but every point gets a judged label for Q1 and Q2.
- When all 1,800 are labelled, the label file is frozen and its SHA-256 posted (commit and project notes) **before** the key is opened.
- Limitations, stated in the results: Claude works on this project, so A is not independent. And Claude can use the curve, the Sentinel-2 images, Esri and EOX, but not Google Earth's dated historical imagery, so A's records will show that source as unused while the researchers have it.

**Assessment B (independent researchers): a random subset.**
- A simple random subsample of **400 points** of the full sample (seed 20261206). Because it is a random part of a probability sample, it is itself a probability sample with known weights, so B gives its own, independent estimate. Its interval is about √(1800/400) ≈ 2.1 times wider than A's: about ±11% on the national winter-crop-on-farmland area, and about ±7 percentage points on the user's accuracy of confident cereal (about 90 confident-cereal points).
- **Two researchers** recruited by Rawaz, each labelling **all 400 points** independently, with no contact with each other or with Claude about the points. At 1–2 minutes a point that is about 7–13 hours each.
- They get a package: the labelling page (works in any browser; imagery loads from the web), the criteria, 20 practice points with worked answers (drawn outside the sample), and a CSV template. They return the CSV to Rawaz.
- They are not told the map's classes, the share of each class in the sample, or Assessment A's labels. Their names, background and time spent are recorded (with their consent) for the paper.
- **B's consensus label:** where the two researchers agree, their answer. Where they disagree, the point is *unsure* in B's estimate (reported both ways, as a bound). Claude does not settle disagreements. The disagreements are reported as such and are part of the result.
- If a third researcher joins later, the protocol is amended before any B label is returned: each point is then labelled by two of the three in rotation, so B covers more points with the same work per person.

## 6. Estimation

- Olofsson et al. (2014) stratified estimators: area-weighted error matrix from the stratum weights, overall accuracy, user's and producer's accuracy, error-adjusted area with 95% intervals; regions and governorates as domain estimates.
- *Unsure* points are left out of the headline and reported both ways (all yes / all no) as bounds.
- **Headline results:**
  - **B consensus** on the 400-point subsample: the independent estimate.
  - **A** on the full 1,800 points: the precise estimate.
  - **Agreement**: researcher 1 against researcher 2, and each researcher and B's consensus against A (percentage agreement and Cohen's kappa, for Q1, Q2 and the reference class, overall and by stratum). With 400 points kappa is known to about ±0.05. If A and B differ beyond their intervals, B is preferred and the difference is reported.
  - **By decisive source**: agreement and the reference class split by the source that decided each answer.
- Checks: estimates re-run from the saved label files in a separate step; bootstrap intervals compared with the analytic ones; a random 10% of A's labels re-examined by Claude blind to its first answer (repeatability).

## 7. Outside comparison (not accuracy)

- Winter-crop and cereal areas set against IHSA (federal Iraq, 2026 report when published) and KRSO (Kurdistan Region) official planted areas, by governorate. Reported as a comparison, with the differences in season and definitions stated.

## 8. Order of work

1. Rawaz approves this protocol (and any changes).
2. Registration: this file, `strata_area.py`, `draw_sample.py`, `requirements.txt` and the release's SHA-256 deposited on Zenodo (DOI), and committed.
3. `strata_area.py` computes the exact stratum areas; `draw_sample.py` draws the sample; SHA-256 of `map_key.csv` added to the Zenodo record as a new version.
4. Curves and Sentinel-2 images fetched for all points (Colab, Planetary Computer).
5. Labelling page and researcher package built and tested; package sent to the researchers (Assessment B starts).
6. Assessment A labelled; label file frozen and its SHA-256 posted.
7. Researchers' CSVs collected; B consensus built.
8. Key opened; estimates, agreement and the comparison with official statistics; results README.

## 9. Changes from the regional assessments, and why

- **One national sample on the published, frozen map**, instead of two samples on two earlier maps with 102 tiles never sampled.
- **Land use is part of the reference from the start** (Q1). In the north the curve labels alone counted spring grassland as crop, and land use had to be added after the key was opened (`../accuracy_north_2026`, section 7). Here it is in the protocol before any point exists.
- **In-season Sentinel-2 true-colour images and EOX 2025** are shown, not only undated very-high-resolution imagery, and the source that decided each answer is recorded.
- **Independent human labellers** (Assessment B) on a probability subsample, because the manual look at curves proved poorly repeatable (54% agreement on re-review in the south).
- **Not cropland split by FTW farmland**, because that is where the missed farmland was.
- **Registered before the sample exists.**

## 10. Assumptions in this draft (to confirm or change)

- **Labellers:** Assessment A by Claude on all points; Assessment B by two researchers on a 400-point subset, each labelling all 400 (to be confirmed once the researchers say how much time they can give).
- **Sample size:** about 1,800 points, targeting about ±5% on the national winter-crop-on-farmland area.
- **Registration:** on Zenodo before drawing.
- **Seeds:** 20261204 (sample), 20261205 (A's labelling order), 20261206 (B subset).
