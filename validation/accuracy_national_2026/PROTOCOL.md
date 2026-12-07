# National accuracy assessment of the 2025-26 crop map: protocol

**Status: DRAFT 3, 7 Dec 2026 (draft 2 3 Dec, draft 1 the same evening). Not yet registered. No point has been drawn and nothing has been labelled.** Draft 3 follows an external reviewer's comments; the changes are listed in section 11.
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

**The reference is human.** Every accuracy and area estimate is computed from labels made by independent human researchers (Assessment B, section 5). Labels made with AI assistance (Assessment A) are reported only as a comparison with the human labels, never as reference data.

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

**Size of the full sample:** about **1,800 points**. It is the frame from which the human reference subsample is drawn (below), and it leaves room to label more points by hand if more researchers join (section 5); if all 1,800 were human-labelled, the 95% interval would be about ±5% of the national winter-crop-on-farmland area. Allocation is close to Neyman allocation, using the two regional assessments for the expected shares, with at least 50 points in every stratum. Planning numbers (to be recomputed exactly from the map by `strata_area.py` before drawing, and fixed in `design.json`):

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

**The human-labelled subsample (Assessment B) is stratified too.** From the full sample, **400 points** are drawn by stratified random sampling (seed 20261206) over the same 18 strata: at least **15 points in every region-stratum** (270 points), and the other 130 by Neyman allocation using the same planning shares. Within each stratum the 400 are a simple random draw from that stratum's sample points, so they are themselves a stratified random sample with known inclusion probabilities, and every region gets about 130 points or more. The exact numbers are computed by `draw_sample.py` from `strata_area.json` and fixed in `design.json` before drawing. Planning precision for B: about ±11% on the national winter-crop-on-farmland area, about ±8 percentage points on the user's accuracy of confident cereal, and about ±20% on each region's area.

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

**Assessment B (independent researchers): the reference, on the 400-point stratified subsample (section 3).**
- **Two researchers**, each labelling **all 400 points** independently, with no contact with each other or with Claude about the points. At 1–2 minutes a point that is about 7–13 hours each, which can be spread over several weeks.
- They get a package: the labelling page (works in any browser; imagery loads from the web, including dated Google Earth imagery through its link), the criteria, 20 practice points with worked answers (drawn outside the sample), and a CSV template. They return the CSV to Rawaz.
- They are not told the map's classes, the share of each class in the sample, or Assessment A's labels. Their names, background and time spent are recorded (with their consent) for the paper.
- **Stage 1, independent labels.** Each researcher's 400 labels are frozen as returned and their SHA-256 posted. Agreement between the two researchers is computed on these frozen labels: percentage agreement and Cohen's kappa, for Q1, Q2 and the reference class, overall and by region and stratum.
- **Stage 2, blind reconciliation.** Every point where the two disagree is re-examined by the two researchers together, with both first answers, notes and decisive sources in front of them, but still without the map class or any other information about the stratum. They agree a label, or record the point as *unresolved* with a note. Changes are logged point by point.
- **Stage 3, third expert.** Unresolved points go to a third expert in remote sensing of Iraqi agriculture who did not label the subsample, under the same blindness. The adjudicator picks a label (including *unsure*) and writes a one-line reason.
- **B's final label** = the agreed Stage 1 answer, else the Stage 2 answer, else the Stage 3 answer. Claude never settles a disagreement.
- If a third researcher joins later, the protocol is amended before any B label is returned: each point is then labelled by two of the three in rotation, so B covers more points with the same work per person.

**Assessment A (Claude): every point of the full sample, comparison only.**
- Labelled by Claude from the material in section 4, in a shuffled order (seed 20261205), blind to the map key. The curve rules of the regional assessments are run first as a guide (kept in the output), but every point gets a judged label for Q1 and Q2.
- When all points are labelled, the label file is frozen and its SHA-256 posted (commit and project notes) **before** the key is opened and before any B label is seen.
- **A is not reference data.** It does not meet the standard that reference data must be more accurate than the map: Claude works on this project, so A is not independent, and Claude cannot use Google Earth's dated historical imagery. A is used only to measure how far AI-assisted labelling agrees with the human reference on the 400 common points (kappa, and the error pattern by stratum). Estimates computed from A on the full sample may appear in a supplementary table, labelled as not reference-based; they are never the headline and never replace B.

## 6. Estimation

- Olofsson et al. (2014) stratified estimators: area-weighted error matrix from the stratum weights, overall accuracy, user's and producer's accuracy, error-adjusted area with 95% intervals; regions and governorates as domain estimates.
- B's stratified subsample is analysed with its own stratum weights (stratum areas from `strata_area.json`, sample counts from `design.json`).
- *Unsure* final labels are left out of the headline and reported both ways (all yes / all no) as bounds.
- **Headline results (all from B's final labels):**
  - error matrix, overall, user's and producer's accuracy, and error-adjusted winter-crop-on-farmland area with 95% intervals, nationally and for the three regions.
- **Reported with them:**
  - **Inter-rater agreement** before reconciliation (Stage 1): percentage agreement and Cohen's kappa between the two researchers, overall and by region and stratum (kappa known to about ±0.05 with 400 points); how many points were settled in Stage 2 and Stage 3.
  - **Sensitivity to reconciliation:** the headline estimates recomputed with each researcher's Stage 1 labels alone, and with Stage 1 disagreements left as unsure.
  - **AI-assisted labels:** agreement of A with B's final labels on the 400 common points (kappa, by stratum).
  - **By decisive source:** agreement and the reference class split by the source that decided each answer.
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
7. Researchers' CSVs collected and frozen (Stage 1, SHA-256 posted); agreement computed; blind reconciliation (Stage 2); third expert for unresolved points (Stage 3); B's final labels frozen.
8. Key opened; estimates, agreement and the comparison with official statistics; results README.

## 9. Changes from the regional assessments, and why

- **One national sample on the published, frozen map**, instead of two samples on two earlier maps with 102 tiles never sampled.
- **Land use is part of the reference from the start** (Q1). In the north the curve labels alone counted spring grassland as crop, and land use had to be added after the key was opened (`../accuracy_north_2026`, section 7). Here it is in the protocol before any point exists.
- **In-season Sentinel-2 true-colour images and EOX 2025** are shown, not only undated very-high-resolution imagery, and the source that decided each answer is recorded.
- **Independent human labellers** (Assessment B) on a probability subsample, because the manual look at curves proved poorly repeatable (54% agreement on re-review in the south).
- **Not cropland split by FTW farmland**, because that is where the missed farmland was.
- **Registered before the sample exists.**
- **The reference is human and reconciled.** Earlier assessments used Claude's labels as the reference, with one person spot-checking a subset; here independent researchers make the reference, with a reconciliation procedure fixed in advance.

## 10. Assumptions in this draft (to confirm or change)

- **Labellers:** Assessment B (the reference) by two researchers on a 400-point stratified subsample, each labelling all 400, plus a third expert for unresolved points (to be confirmed once the researchers say how much time they can give). Assessment A by Claude on all points, as a comparison only.
- **Sample size:** a full sample of about 1,800 points, of which 400 (stratified) are labelled by the researchers: about ±11% on the national winter-crop-on-farmland area from the human reference.
- **Registration:** on Zenodo before drawing.
- **Seeds:** 20261204 (sample), 20261205 (A's labelling order), 20261206 (B's stratified subsample).

## 11. Use of the reference points, and changes in draft 3

**Kept apart from model training.** The sample points and their labels are used only to assess the map. They are never used to train, tune or select a classification model. Any later machine-learning work (for example a local model on Sentinel-2 time series, benchmarked against WorldCereal, separating rain-fed cereals from spring grassland in the north, or separating wheat from barley) uses separate labelled data, such as ground records and points drawn outside this sample, and is assessed against this reference only as an independent test set.

**Changes from draft 2 (7 Dec 2026), after an external reviewer's comments:**
1. **Reference data:** the human labels (Assessment B) are now the only reference for every estimate. Claude's labels (Assessment A) were the "precise estimate" in draft 2; they are now a comparison only, because reference data must be more accurate than the map (Olofsson et al. 2014) and A has neither independence nor dated Google Earth imagery.
2. **Disagreements:** draft 2 left points where the two researchers disagreed as *unsure*. Draft 3 computes kappa on the frozen independent labels first, then resolves disagreements by blind reconciliation and, if needed, a third expert.
3. **Subsample:** draft 2 drew the 400 human points as a simple random subsample of the full sample, which could leave some region-strata with very few points. Draft 3 draws them by stratified sampling with at least 15 points in every region-stratum.
4. **New:** the rule above that the reference points are never used for model training.
