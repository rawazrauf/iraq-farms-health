# Official wheat and barley statistics (IHSA 2016–2025, KRSO 1970–2024)

How the map's wheat and barley area compares with the official survey figures of Iraq's statistics authority, the Iraqi Statistics and Geographic Information Systems Authority (IHSA, هيأة الإحصاء ونظم المعلومات الجغرافية, Ministry of Planning). Its Directorate of Agricultural Statistics publishes one report a year, *إنتاج الحنطة والشعير* (Wheat and Barley Production), with planted, harvested and damaged area and production by governorate.

The Kurdistan Region, which IHSA does not cover, is compared with the Kurdistan Region Statistics Office's own series in [the KRSO section](#kurdistan-region-krso-19702024) below.

**This is context, not an accuracy assessment.** The survey and the map count different things in different ways (below), and so far no report covers the season the map shows. The accuracy of the map is measured in [`accuracy_south_2026`](../accuracy_south_2026) and [`accuracy_north_2026`](../accuracy_north_2026).

## Sources
- The ten reports, harvest years 2016–2025, are PDFs from IHSA's site, listed with their links, sizes and SHA-256 in [`sources.csv`](sources.csv) (index page: <https://ihsa.gov.iq/ar/DynamicPage/Menu/62>, downloaded 28 Nov 2026 by Rawaz Rauf). The reports themselves are not copied into this repository.
- The site also offers Excel versions of the 2017, 2019 and 2021 reports. Every governorate cell of the 2019 and 2021 wheat and barley tables (270 cells) matches the figures read from the PDFs.
- **Year = harvest year.** The 2025 report is the season sown in autumn 2024 and harvested in 2025. The map's 2025-26 season corresponds to a **2026** report, which was not yet published on 28 Nov 2026.

## What the survey covers
- **Not the Kurdistan Region** (Duhok, Erbil, Sulaymaniyah, Halabja): none of these reports includes it, so the map's 0.55 Mha of confident cereal there has no counterpart in them. The Region has official figures of its own: the Kurdistan Region Statistics Office (KRSO, KRG Ministry of Planning) publishes planted areas from the KRG Ministry of Agriculture and Water Resources, for example 4,409,376 donums of wheat (1.10 Mha) and 509,405 donums of barley in 2022-23 ([KRSO agriculture indicators](https://krso.gov.krd/en/indicator/agriculture/agriculture), read 29 Nov 2026), and earlier winter-crop surveys (2012-13, 2016-17). They are now in this folder (see [the KRSO section](#kurdistan-region-krso-19702024)).
- **2016–2018 also leave out Nineveh, Salah ad-Din and Anbar** (and in 2016–2018 Hawija district of Kirkuk and some villages of Diyala), so their totals are not comparable with later years. **2019–2025 leave out "some villages"** in Nineveh, Kirkuk, Diyala, Anbar and Salah ad-Din (footnote to Table 1 of each report).
- The governorate tables are labelled *private sector* (القطاع الخاص).
- **Units:** the Iraqi donum, 2,500 m² (0.25 ha); production in tonnes. `compare_map.py` converts to hectares.
- **Planted vs harvested:** "planted" (المساحة المزروعة) includes area later recorded as damaged (المتضررة, mostly drought on rain-fed land) and, for barley, cut green as fodder (العلف الأخضر). In dry years the gap is large: in 2021, 3.14 Mha planted, 1.77 Mha harvested.
- Governorate boundaries are the survey's own. The map uses geoBoundaries (see `stats.json` → `boundaries`), so disputed districts can be counted in a different governorate. The map's district table lets readers regroup them.

## Files
| File | What it is |
|---|---|
| `sources.csv` | The ten PDF reports: harvest year, link, pages, bytes, SHA-256 |
| `data/ihsa_wheat_barley_2016_2025.csv` | One row per year, crop and governorate: planted, harvested, damaged and green-fodder area (donum), production (t). Barley's fodder column is empty where a report has none. |
| `parse_ihsa_pdf.py` | Reads Tables "by governorate" (wheat and barley) from each report's text and checks every column against its Total row |
| `compare_map.py` | The comparison below, from the CSV and the map's `stats.json` (and `compare_2021.json` for the 2021 part) |
| `expected_output.txt` | Output of `compare_map.py` for the publish of 27 Nov 2026 |

## Reproduce
```bash
# 1. The CSV from the reports (links in sources.csv; check the SHA-256 after downloading)
for y in 2016 2017 ... 2025; do pdftotext -layout report_$y.pdf report_$y.txt; done
python parse_ihsa_pdf.py 2016 report_2016.txt 2017 report_2017.txt ... 2025 report_2025.txt > data/ihsa_wheat_barley_2016_2025.csv

# 2. The comparison. The map's statistics: stats.json in the release crops-2026-north-assessed
#    (crops_2026_20261127_0717.zip, folder 2026/); compare_2021.json from the same publish on data.iraqfarmshealth.com
python compare_map.py --stats 2026/stats.json --compare compare_2021.json      # = expected_output.txt
```
`expected_output.txt` was made with `stats.json` SHA-256 `4d4a971eb1e36b04…` (in `../accuracy_north_2026/data/assessed_map_sha256.txt`) and `compare_2021.json` SHA-256 `6ba03a090ec43f17…`. Later publishes change the map's side of the comparison.

## Results (publish of 27 Nov 2026; wheat + barley; 15 governorates outside the Kurdistan Region)
1. **The national figure is within the official range.** The map's confident wheat + barley, 2.88 Mha, lies inside the area planted in 2019–2025 (1.83–3.28 Mha; median 2.51 Mha). The most recent report, 2025, is the lowest of these years (1.83 Mha planted, 1.43 Mha harvested; barley collapsed to 0.07 Mha). The northern assessment found 2025-26 a wet year, with natural grassland greening widely.
2. **Kirkuk and Salah ad-Din are far above every official year:** 377 and 465 thousand ha against at most 187 and 247 (2.0 and 1.9 times the highest year). Possible causes, not separated yet: governorate lines (disputed districts such as Hawija, Makhmour and Tuz Khurmatu), the northern map's commission error (in the north, confident cereal is a winter crop on farmland 76% of the time), and a wetter season. The district table and a same-season report would tell these apart.
3. **Nineveh and Qadisiyah are at or below the official range** (Nineveh 0.58 Mha against a median of 1.42 Mha planted). In Nineveh the official planted area includes large rain-fed areas later recorded as damaged; the harvested area there ranged from 0.12 to 1.58 Mha.
4. **The rest are within or somewhat above the range** (0.8–1.4 times the highest year), against medians that the map exceeds by 1.2–2.4 times. With only one season of map, this says little either way.
5. **Same season, 2021 (ESA WorldCereal 2021 against IHSA 2021):** ESA's map is closer to harvested than to planted area. In drought-hit Nineveh it found 0.22 Mha against 0.26 Mha harvested and 1.52 Mha planted. Elsewhere ESA is 0.9–2.8 times the harvested area, highest in Basra, Maysan, Kirkuk and Diyala. This is a check of the 2021 layer that the crop page's Check tab compares against, not of our map.

## Kurdistan Region (KRSO), 1970–2024

### Source
- KRSO's *پوختەی داتای بەروبوومە کشتوکاڵییەکان 2024-1969* (Summary of agricultural crop data, 1969–2024), Agriculture and Environment Statistics section, Kurdistan Region Statistics Office (KRG Ministry of Planning), February 2026. A 39-page PDF in Sorani Kurdish; link, size and SHA-256 in [`sources_krso.csv`](sources_krso.csv) (downloaded 4 Dec 2026 by Rawaz Rauf). It is not copied into this repository.
- For wheat and barley it gives **area (donum), yield (kg/donum) and production (t)** for the Region and for each governorate and administration, one season a row: the Region, Erbil, Sulaymaniyah and Duhok from 1969-70 (barley from 1980-81), Garmiyan from 2012-13, Halabja from 2016-17, and Raparin, Soran and Zakho for 2023-24 only. 2016-17 is split into rain-fed and irrigated rows, as are Erbil and Duhok in 2019-20.
- It also has chickpea, lentil, rice, maize, potato, summer vegetables and plastic greenhouses. These are not read here.
- **The report does not say whether "area" (رووبەر) is sown or harvested.** It has no damaged area and, unlike IHSA, no separate harvested column.
- **Year = harvest year** in the CSV, as for IHSA: the report's "2024-2023" is season 2023-24, `harvest_year` 2024. The latest season, 2023-24, is two seasons before the map's.

### Checks (`parse_krso_pdf.py`; the CSV keeps every figure as printed)
- All 458 table rows are read; two are exact repeats (Garmiyan and Halabja barley 2023-24) and kept once, giving 456 rows.
- **The parts add up to the Region row** in every season, except 2023-24 barley (parts 4,450 donum more) and three 2016-17 rows that differ by 1 donum (rounding).
- **Some rows look like copying or typing slips:**
  - Erbil wheat 2023-24: production equals the area (1,816,589), at a round 1,000 kg/donum. This makes the Region's 2023-24 production and yield too high.
  - Garmiyan 2022-23 repeats 2021-22 exactly (wheat and barley); Sulaymaniyah barley 2018-19 repeats 2017-18; Halabja's 2023-24 areas repeat 2022-23; Soran and Zakho barley 2023-24 are identical.
  - Area × yield is more than 2% off the production in 19 rows, by up to ten times (for example Erbil wheat 2020-21, Garmiyan wheat and barley 2020-21).
- Many recent yields are round numbers (750, 600, 400 kg/donum), which suggests estimates rather than crop cuts. **Use the areas; treat the yields and production with care.**

### Comparison with the map (`compare_krso.py`, map of 3 Dec 2026, 237 of 237 tiles)
Wheat + barley, thousand ha; KRSO = the six seasons 2018-19 to 2023-24; map = confident cereal (≥ 70%) / all wheat and barley pixels.

| | KRSO min | median | max | map, governorates as drawn | map, wide |
|---|---:|---:|---:|---:|---:|
| Erbil (+ Soran) | 314 | 441 | 486 | 290 / 470 | 290 / 470 |
| Duhok (+ Zakho) | 220 | 257 | 288 | 39 / 90 | 130 / 245 |
| Halabja | 14 | 17 | 20 | 27 / 39 | 27 / 39 |
| Sulaymaniyah + Garmiyan (+ Raparin) | 404 | 500 | 572 | 191 / 369 | 331 / 597 |
| **Kurdistan Region** | **991** | **1,241** | **1,261** | **547 / 968** | **778 / 1,351** |

"Wide" adds whole districts that the map puts in other governorates but KRSO counts at least in part: Al-Shikhan and Aqra (map: Nineveh) to Duhok, and Kifri and Khanaqin (map: Diyala) to Sulaymaniyah + Garmiyan. The KRG administers only parts of these, so "wide" counts more than KRSO's area does. Makhmour is already in the map's Erbil.

1. **In the Kurdistan Region the map's confident cereal is well below the official area:** 0.55 Mha against a median of 1.24 Mha (0.44 times), the reverse of the 15 other governorates, whose total (map of 27 Nov) lies inside IHSA's range. All wheat and barley pixels together, 0.97 Mha, are 0.78 times the median.
2. This fits the [northern assessment](../accuracy_north_2026), which found that the default map misses about half of the northern winter crop (producer's accuracy 0.52), mostly into doubtful cereal and other crop.
3. **Duhok is the largest gap.** The map's Duhok as drawn holds only 39 thousand ha of confident cereal. With Al-Shikhan and Aqra it reaches 130 (all pixels 245, close to KRSO's 257). So boundaries explain much of Duhok's gap, and the confidence threshold the rest.
4. **Halabja is above KRSO** (27 against at most 20). The map's Halabja is geoBoundaries' Halabcha district, which may not match the governorate's lines (for example around the Sharazur plain); not checked.
5. Different seasons (2025-26 against up to 2023-24), unknown sown/harvested meaning and different boundaries: like the IHSA comparison, this is context, not accuracy.

### Files and reproduce
| File | What it is |
|---|---|
| `sources_krso.csv` | The KRSO report: link, pages, bytes, SHA-256, download date |
| `data/krso_wheat_barley_1970_2024.csv` | One row per harvest year, crop, area (Region, governorate or administration) and water (all, rainfed, irrigated): area (donum), yield (kg/donum), production (t), as printed |
| `parse_krso_pdf.py` | Reads the wheat and barley tables from the report's text; checks listed above go to stderr |
| `compare_krso.py` | The comparison above, from the CSV and the map's `stats.json` |
| `expected_output_krso.txt` | Output of `compare_krso.py` for the map of 3 Dec 2026 |

```bash
pdftotext -layout krso_2024.pdf krso.txt                     # check the SHA-256 in sources_krso.csv first
python parse_krso_pdf.py krso.txt > data/krso_wheat_barley_1970_2024.csv
# stats.json: release crops-2026-complete, crops_2026_20261203_0140.zip, folder 2026/
python compare_krso.py --stats 2026/stats.json            # = expected_output_krso.txt
```
`expected_output_krso.txt` was made with `stats.json` SHA-256 `c4d6438ba484b033…` (listed in `../../crops/releases/crops-2026-complete/map_sha256.txt`).

## Next
- Add the **2026 report** when IHSA publishes it: the first same-season comparison for the map. One line in `sources.csv`, then the two commands above.
- Then compare by district where the survey's governorate and the map's differ (Kirkuk, Salah ad-Din, Nineveh, Diyala).
