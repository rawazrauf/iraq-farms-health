# Field checks (fields 10–212)

These are field-by-field checks of the 2025-26 crop map. Each field's own Sentinel-2 greenness curve and monthly images were read in Iraq Farms Health's debug mode (`https://iraqfarmshealth.com/?debug=1`). They were done between 29 Oct and 1 Nov 2026.

They are **qualitative evidence**. They are not an accuracy figure. For that, see [`../accuracy_south_2026`](../accuracy_south_2026).

**NDVI scale.** The greenness values in the log were read with app builds before 2026.11.07-b, which did not remove Sentinel-2's +1000 offset, so they are about 0.2–0.3 lower on green crops than Copernicus Browser or the current app (see [`../ndvi_offset`](../ndvi_offset)). They are consistent with each other, and the judgements rest on the shape and timing of each curve, which the offset doesn't change.

## Files
- `field_checks_log.md`: the full log, one row per field. Each row gives:
  - coordinates;
  - what was really there, and how that was judged (greenness curve, month images);
  - how confident the judgement is;
  - what the 2025-26 map said (confident-cereal share, WorldCereal top crop);
  - the ESA 2021 map;
  - the verdict.

  Notes and lessons from the checks follow the table.
- `browser_scripts.md`: the JavaScript used to pick and read fields in the debug page. It needs IFH build 2026.10.30-k or later. The `rc` reader at the end was used for the re-check below.
- `recheck_north_20261127.csv`, `recheck_north.py`: the re-check of the northern fields on the 27 Nov 2026 map (see the last section).

## How a field was chosen
- **Random draws (most fields):**
  1. A random cropland pixel was drawn from the processed tiles of `crops/2026/iraq_crops.vrt` (the map in this repository at the time; the folder was removed on 28 Nov 2026, and the 7 Nov publish is kept in the release `crops-2026-assessed`).
  2. The app was opened at that point (`?lat=…&lon=…&z=16&debug=1`).
  3. The field under the point was read. If there was none, a random field of 1–500 ha in view was read instead.
- **Picked by hand:** a few early fields (11, 14).
- **Targeted late-field tests (188–211):** fields were screened for April NDVI ≥ 0.35, May ≥ 0.30 and July ≤ 0.20 before the map was read. These test one hypothesis (late fields are missed) and are reported separately.

These draws are biased toward larger fields, and they never sample pixels the map calls not cropland. That's why they give no accuracy figure.

## How a field was scored
- **Cereal field:**
  - Yes if confident cereal ≥ 50% of the field.
  - Partly if confident < 50% but WorldCereal's top crop is ≥ 50% cereal.
  - No otherwise.
- **Not-cereal field:** Yes if confident cereal < 50%.
- **Not scored** when the curve can't decide. That covers weak growth (thin cereal vs grass), mixed tree cover, merged polygons, and a green-up that only starts in March (late cereal vs spring crop).

## Tally (as logged)
| | Yes | Partly | No | Not scored | Pending |
|---|---|---|---|---|---|
| Random and hand-picked (10–187) | 106 | 33 | 11 | 26 | 2 |
| Targeted late fields (188–211) | 6 | 10 | 4 | 4 | 0 |

Field 212 (8 Nov 2026) is a single case, not part of either set: the "rice" near Lake Hamrin, which turned out to be lake shore flooded in April. It is the evidence for showing summer-crop labels as "not a winter crop" on the crop page.

Scored random and hand-picked fields by region (34.8°N):

| Region | Yes | Partly | No |
|---|---|---|---|
| North | 54 | 28 | 11 |
| South | 52 | 5 | 0 |

## Main findings
- Irrigated cereal in the centre and south is reliably mapped.
- In the rain-fed north:
  - The 70% confidence rule often leaves a clear cereal field below 50% confident ("Partly").
  - Some cereal-shaped crops are read as vegetables, pulses or not cropland ("No").
- Late northern fields are wrong more often: 27 of 36 against 26 of 61 earlier northern cereal fields (Fisher's exact test, p ≈ 0.003). This led to the season pilot ([`../season_pilot`](../season_pilot)).
- Data-quality issues found along the way (bad scenes, sliver scenes, giant FTW polygons) are listed under "Data-quality notes" in the log. They were fixed in later app builds.

## Re-check of the northern fields on the 27 Nov 2026 map (28 Nov 2026)
The fields above were scored on the map of 7 Nov 2026. The northern tiles were then run again with a later season end (the north run, 17–21 Nov), and the whole map was republished on 27 Nov (213 of 218 tiles; it is the map in the release `crops-2026-north-assessed`). This re-check asks how the same northern fields score on the new map.

**What was kept and what was read again.** What really grew on each field ("Reality", judged from its own curve and month images) is taken from the log unchanged; nothing was looked at again. Only the map's reading was redone: for each northern field (latitude ≥ 34.8°, 134 rows) the live app was opened at the logged coordinates at zoom 16 in debug mode, the whole field outline under that point was taken as the app stitches it, and the 27 Nov map's pixels inside it were counted the same way as the app's crop check (confident cereal = sure or less-sure wheat, barley, rye or oats; top crop = any cereal class). The field was then scored with the same rule as before.

**Only fields with the same outline are compared.** Since 14 Nov 2026 (build 14-o) the app reads FTW's Iraq-only file, whose most detailed tiles are at zoom 13 (built with tippecanoe `-z13 --drop-densest-as-needed`). The checks in the log were read from FTW's global file at zoom 15. For most fields the outline is the same, but for some it now comes out larger or differently shaped; the change of file and zoom is the likely reason, not proven field by field (at field 31, for one, the global file's zoom-15 tile no longer shows the 13.9 ha outline either). A field is compared only when the outline under its coordinates today has the logged size (within 15%). The others are counted, not scored:

| Northern rows in the log | 134 |
|---|---|
| Compared (same outline, scored before) | **87** |
| Outline changed (size differs by more than 15%) | 21 |
| Not scored before (unclear, mixed, pending) | 9 |
| No outline under the logged coordinates (they are the centre of the field's bounding box, which can fall outside an irregular field) | 9 |
| Outline over the 500 ha cap | 2 |
| Outside Iraq (fields 143, 193, 201, 202, 204, 206: picked in view near the Syrian and Turkish borders, where the map's tiles extend past the border) | 6 |

**Result** (`python recheck_north.py`):

| | Fields | 7 Nov map | 27 Nov map | Changes |
|---|---|---|---|---|
| Random and hand-picked, cereal | 58 | Yes 30 · Partly 18 · No 10 | **Yes 42 · Partly 16 · No 0** | Partly→Yes 10, No→Partly 8, No→Yes 2 |
| Random and hand-picked, not cereal | 12 | Yes 12 | Yes 12 | none |
| Targeted late fields, cereal | 16 | Yes 4 · Partly 9 · No 3 | Yes 8 · Partly 5 · No 3 | Partly→Yes 4, No→Partly 1, Partly→No 1 |
| Targeted late fields, not cereal | 1 | Yes 1 | Yes 1 | none |

**Reading.**
- The north run fixed the "No" cases: none of the 10 northern cereal fields the 7 Nov map called something else (vegetables, pulses, not cropland) is called that now. 2 became Yes, 8 became Partly (cereal on the top-crop map, but less than half confident).
- No field got a worse verdict in the random set. Confident cereal on these fields went from a median of 53% to 70%.
- Not-cereal fields stay right (12 of 12). Their confident-cereal share rose a little on three fields (fields 20, 117, 133: up to 33%), still below 50%.
- **Partly is now the main gap:** 16 of 58 cereal fields (28%) are below 50% confident. That is the 70% rule (to-do item 22), as in the northern accuracy assessment, where most missed winter crop is in doubtful cereal.
- Late fields improved less: 8 of 16 Yes (was 4). One got worse: field 199 (pulses 54%, top-crop cereal 46%, was 63%). Field 188's confident share fell from 39% to 16% (still Partly).
- This is qualitative evidence, like the rest of the log: the same biases apply (larger fields more likely, never a pixel the map calls not cropland), and Reality was judged when the 7 Nov map was already known. The accuracy figures for the north are in [`../accuracy_north_2026`](../accuracy_north_2026).

