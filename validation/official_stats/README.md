# Official wheat and barley statistics (IHSA), 2016–2025

How the map's wheat and barley area compares with the official survey figures of Iraq's statistics authority, the Iraqi Statistics and Geographic Information Systems Authority (IHSA, هيأة الإحصاء ونظم المعلومات الجغرافية, Ministry of Planning). Its Directorate of Agricultural Statistics publishes one report a year, *إنتاج الحنطة والشعير* (Wheat and Barley Production), with planted, harvested and damaged area and production by governorate.

**This is context, not an accuracy assessment.** The survey and the map count different things in different ways (below), and so far no report covers the season the map shows. The accuracy of the map is measured in [`accuracy_south_2026`](../accuracy_south_2026) and [`accuracy_north_2026`](../accuracy_north_2026).

## Sources
- The ten reports, harvest years 2016–2025, are PDFs from IHSA's site, listed with their links, sizes and SHA-256 in [`sources.csv`](sources.csv) (index page: <https://ihsa.gov.iq/ar/DynamicPage/Menu/62>, downloaded 28 Nov 2026 by Rawaz Rauf). The reports themselves are not copied into this repository.
- The site also offers Excel versions of the 2017, 2019 and 2021 reports. Every governorate cell of the 2019 and 2021 wheat and barley tables (270 cells) matches the figures read from the PDFs.
- **Year = harvest year.** The 2025 report is the season sown in autumn 2024 and harvested in 2025. The map's 2025-26 season corresponds to a **2026** report, which was not yet published on 28 Nov 2026.

## What the survey covers
- **Not the Kurdistan Region** (Duhok, Erbil, Sulaymaniyah, Halabja): none of these reports includes it, so the map's 0.55 Mha of confident cereal there has no counterpart in them. The Region has official figures of its own: the Kurdistan Region Statistics Office (KRSO, KRG Ministry of Planning) publishes planted areas from the KRG Ministry of Agriculture and Water Resources, for example 4,409,376 donums of wheat (1.10 Mha) and 509,405 donums of barley in 2022-23 ([KRSO agriculture indicators](https://krso.gov.krd/en/indicator/agriculture/agriculture), read 29 Nov 2026), and earlier winter-crop surveys (2012-13, 2016-17). They are not in this folder yet and use their own boundaries (for example the Garmiyan administration).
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

## Next
- Add the Kurdistan Region's own series (KRSO / KRG Ministry of Agriculture) for the four Kurdistan governorates, with links and checksums as for IHSA.
- Add the **2026 report** when IHSA publishes it: the first same-season comparison for the map. One line in `sources.csv`, then the two commands above.
- Then compare by district where the survey's governorate and the map's differ (Kirkuk, Salah ad-Din, Nineveh, Diyala).
