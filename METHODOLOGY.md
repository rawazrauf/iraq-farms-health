# Methodology

This document explains how **Iraq Farms Health** derives the numbers it shows, and — just as importantly — what those numbers *cannot* tell you. The tool is meant to be trustworthy and verifiable, so this is written to be honest about both its methods and its limits.

If you only read one thing: **the health readings are estimates from satellite imagery, not ground truth. They are a useful signal, not a measurement of your specific crop. Every reading can and should be checked against the source (see [Verification](#verification)).**

---

## 1. What "vegetation health" means here

The tool measures **NDVI** — the Normalized Difference Vegetation Index. NDVI is a long-established, widely used indicator of how much live green vegetation is present in an area. It is calculated from two bands of satellite imagery:

```
NDVI = (NIR − Red) / (NIR + Red)
```

where **NIR** is near-infrared light and **Red** is visible red light. Healthy, dense vegetation strongly reflects near-infrared and absorbs red, producing a high NDVI. Bare soil, water, and stressed or sparse vegetation produce low NDVI.

**The Sentinel-2 offset.** Since ESA's processing baseline 04.00 (January 2022), every Sentinel-2 L2A band is stored with an added offset of 1,000: reflectance = (value − 1000) / 10,000. Planetary Computer, where the tool reads its data, serves the values with the offset still in; Copernicus Browser removes it. The offset does not cancel out in NDVI, so the tool removes it from each band first, as ESA and Microsoft describe:

```
NDVI = (NIR′ − Red′) / (NIR′ + Red′)    where  band′ = band − 1000  (0 if the band is below 1000)
```

The same is done for NDMI. Before build 2026.11.07-b the tool did not remove the offset, so its NDVI read about 0.2–0.3 too low on green crops. The correction was checked against Copernicus Browser's own statistics on two fields: on 140 clear dates between September 2024 and September 2026, the corrected values were typically within 0.001 of Copernicus Browser's, and never more than 0.026 away. The evidence is in [`validation/ndvi_offset/`](validation/ndvi_offset/README.md).

NDVI ranges from **−1 to +1** in theory. In practice:

- **Below ~0.3** — bare soil, water, built-up land, or very sparse/stressed vegetation.
- **~0.3 to ~0.6** — moderate vegetation (early growth, partial cover, or some stress).
- **Above ~0.6** — dense, healthy vegetation.

The tool maps these to three plain-language bands shown to the user:

| NDVI | Health band | Colour |
|------|-------------|--------|
| < 0.30 | **Poor** | clay / red |
| 0.30 – 0.60 | **Fair** | wheat / yellow |
| ≥ 0.60 | **Good** | green |

These thresholds are on the same scale as Copernicus Browser. (Until build 2026.11.07-b the tool used 0.20 and 0.45 on its old, uncorrected scale.)

> **Important:** these thresholds are general defaults, not calibrated to specific Iraqi crops, growth stages, or seasons. A "Poor" reading in mid-summer may simply mean the field is between plantings, not that anything is wrong. NDVI reflects *greenness*, which is related to but not the same as crop *health* or *yield*.

### Moisture — NDMI

Alongside vegetation greenness, the tool reads a field's **NDMI** — the Normalized Difference Moisture Index — as a separate indicator of how much water is present in the crop canopy:

```
NDMI = (NIR − SWIR) / (NIR + SWIR)
```

where **SWIR** is short-wave infrared light, which water strongly absorbs. A wetter canopy produces a higher NDMI; a dry or sparse canopy produces a lower one. The tool shows moisture as a plain-language band (roughly: NDMI ≥ 0.3 "good moisture", ≥ 0.0 "moderate", below "low / dry canopy") and, where it can, compares the field's moisture to nearby fields ("wetter" / "drier than most nearby fields"). The same comparison is made for greenness. **Nearby** means fields within about 2 km whose readings the tool has fetched; it needs at least five of them, and if the field is within 0.05 of their median it says "about average" — small differences between similar fields are noise, not a finding.

> **Important:** NDMI is an *index of canopy moisture as seen from space*, not a soil-moisture probe or an irrigation gauge. It is affected by how much vegetation is present (a bare field and a wet field can both read low for different reasons), and like NDVI it is a signal, not a measurement. Treat it as a rough comparison, not an instruction to irrigate.

---

## 2. Data sources

### Satellite imagery — Sentinel-2

Imagery comes from the **Copernicus Sentinel-2** mission (European Space Agency), which images all of Iraq roughly every five days at 10-metre resolution. The tool accesses Sentinel-2 **Level-2A** (surface reflectance) scenes through **Microsoft's Planetary Computer**.

For each field reading, the tool searches recent Sentinel-2 scenes over that field, preferring scenes with low cloud cover, and computes NDVI (and NDMI) statistics for the field's exact boundary.

### Field boundaries — Fields of the World (FTW)

Field outlines come from **Fields of the World (FTW)**, an open, machine-learning-derived dataset of agricultural field boundaries covering many countries including all of Iraq. Boundaries are served efficiently to the browser as **PMTiles**.

> **Important:** FTW boundaries are *predictions* from a model, not an official cadastre. Some real fields are missed; some detected "fields" may not be cultivated; and boundaries may not perfectly match a field's true edges — especially in dense, irregular, or small-plot areas. If your field is not outlined, the tool cannot read it. Field outlines are only shown at close zoom (zoom level 13 and above) to avoid clutter and misleading detections over towns.

### Country-wide greenness (low zoom) — NASA MODIS

When you are zoomed out too far to see individual fields, the map shows where land is green right now across Iraq, so the country doesn't look empty. This is NASA's **MODIS Terra 8-day NDVI** composite (about 250 m pixels), served by NASA's free GIBS tile service. The tool picks the newest composite NASA has published, which is usually one to three weeks old. It fades out as you zoom in, and the tappable field outlines with their own Sentinel-2 readings take over; the two are never on screen together. NASA's colour scale paints bare land a pale beige rather than leaving it empty; the tool keeps only the green (vegetated) pixels of each tile and makes the rest transparent, so desert, bare soil and towns show the chosen satellite picture unchanged.

> **Important:** this layer is a regional picture of greenness, not a reading of any field — a 250 m pixel can cover several fields, roads and villages at once. Field readings always come from Sentinel-2 at 10 m (§3). The **Health map** button turns this layer and the per-field colours on and off together.

### Rainfall — ERA5 via Open-Meteo

Rainfall comes from the free [Open-Meteo](https://open-meteo.com/) historical weather archive (CC BY 4.0). By default it combines ECMWF's **ERA5** and **ERA5-Land** reanalyses (Copernicus Climate Change Service) with ECMWF's **IFS** model, on grids of about 9–25 km. So the figure describes the field's area, not the field itself; rain varies smoothly enough for that to be useful. See §3 for how it is used.

### Winter cereals in 2021 — ESA WorldCereal

The 🌾 **Crops** button and the line "Wheat or barley grew here in 2021" use the European Space Agency's **WorldCereal 2021 winter-cereals** map (10 m, CC BY 4.0), served as map tiles by VITO's Terrascope. It is a record of the 2020-21 season, not this one, and it does not separate wheat from barley. It is separate from the 2025-26 crop map in §8, which is still being checked and is not shown in the app yet.

### Surface water — JRC Global Surface Water

Rivers, lakes, marshes and reservoirs are shown from the **JRC Global Surface Water** occurrence layer (EU Joint Research Centre / Google): each 30 m pixel is coloured by how often it was water between 1984 and 2021, from pale pink (rarely) to blue (always). It is always on, for orientation; it is not a reading of any field.

### Base map — EOxCloudless 2025; reference layers — Esri

The satellite picture under everything is **EOxCloudless 2025** (EOX IT Services GmbH; contains modified Copernicus Sentinel data 2025; CC BY-NC-SA 4.0): a cloud-free Sentinel-2 mosaic of one recent year at 10 m. It is the same satellite the health readings come from, so what a farmer sees under a field matches the year being read. It is blurry at field zoom (a 1 ha field is 10 × 10 pixels; native detail ends at zoom 14 and the map enlarges it beyond), which is enough to recognise fields, canals and villages.

It comes from EOX's free EOX::Maps service, which is rate-limited and has no service guarantee. A tile the service turns away is requested again up to three times (after 0.6, 1.5 and 3.5 s), skipping the browser's cache, always from the same 2025 mosaic, so the picture is never mixed with another source or year. If all tries fail the tile stays empty.

Until build 2026.11.17-f the default picture was **Esri World Imagery** (sub-metre in many places, but captured on different, often older dates), with EOX as an option under Layers. It was dropped because EOX matches present conditions on the ground better and 10 m is enough for farm-scale use.

The roads / place-name / boundary reference layers on top of the picture are **Esri reference services**. The same reference layers are also composited into the shareable field report so the small map there carries geographic context. The Report never draws the background picture.

---

## 3. How a field reading is computed

When you tap a field:

1. The field's **boundary polygon** (from FTW) is used as the exact area of interest. Field boundaries are delivered in map tiles, so a large field can arrive cut into pieces at tile edges; the tool joins those pieces back into one field first, so the reading, the size and the field ID cover the whole field. Only the part of a field drawn on the screen can be read: if a field runs off the edge of the screen, the reading covers its visible part and the size is shown with "≥" (at least). Move or zoom the map to see the whole field, then tap it again.
2. The tool asks Planetary Computer's statistics service for NDVI over that polygon, for a recent time window, across candidate Sentinel-2 scenes (least-cloudy first). A scene is used only if it covers at least 60% of the field and Sentinel-2's own scene classification marks no more than 25% of the field as cloud, cloud shadow or no data; otherwise the next scene is tried. This matters for fields on the edge of a Sentinel-2 tile, which one tile's image may show only as a thin sliver, and for clouds that sit over the field even when the scene as a whole is mostly clear. If no scene passes, the month is left empty rather than filled from a poor image.
3. It reads the **median** NDVI of all the pixels inside the field for the chosen scene.

**Why the median and not the average?** A field can contain a few anomalous pixels — a shadow, a building, a patch of water, or a sensor artefact — that would distort a simple average. The median (the middle value) is robust to those outliers and better represents the typical condition of the field. Any value that falls outside the physically possible NDVI range of −1 to +1 is rejected as invalid, and the tool tries the next available scene.

The moisture reading (NDMI) is computed the same way — median over the field's pixels, from a recent clear scene — when a field is opened. Like the map colour (§4), it comes from the current calendar month, or from last month if the current month has no clear scene yet.

### The two-year history

The month-by-month chart repeats this process for each of the past 24 months, building a picture of how the field's vegetation rises and falls with the seasons. Months with no clear (cloud-free) imagery are left blank rather than guessed.

### Watching the field month by month

Under the chart, **Watch month by month** plays the field's history on the map. For each month it shows the field's own NDVI image — pixel by pixel, clipped to the field outline — from **the same Sentinel-2 scene that month's number came from**. The picture and the number are one scene, so they cannot disagree; the image simply shows *where* inside the field the greenness is, which a single median cannot.

- **One real image per month.** Months with no clear scene are skipped, not filled in. The line under the controls shows the actual date of the image being shown.
- **No invented frames.** The short cross-fade between months is a visual transition only; nothing is interpolated between satellite passes.
- **Same colours as everywhere else.** Rust is Poor (below 0.3), ochre is Fair (0.3–0.6), green is Good (0.6 and above), with deeper green for higher values. The image is smoothed for display, so it looks finer than the 10 m pixels it is made from.
- **A short preview plays by itself.** When a field's data has loaded, its last 12 months play once on the map (about 5 seconds), with the month named in a small label on the map and marked on the chart; it then fades back to the field's current health colour. It uses the 12 images already fetched for the Report. There is no preview for people whose device asks for reduced motion, during the guide, or a second time for the same field in one visit. Tap the month label to stop it. When the preview ends, the Report button flashes green three times and stays green while an invitation is shown. On phones it takes the label's place for 8 seconds ("Every month, rain and more, in one picture · Report"). On computers it is a card beside the field card, pointing at the Report button, with a thumbnail of this field's own Report, a list of what it holds and a Download button; it stays 12 seconds, or while the mouse is over it, and has a close button. Tapping either makes the Report. It appears after every preview and after every full "Watch month by month", except during the guide, and only if the Report is ready within 4 seconds.
- **The full two years are fetched only when you press play** — up to 24 small images in all, kept for the rest of the visit.

### Rainfall

When a field is opened, one request fetches the daily rainfall at the field's centre for the same 24 months as the chart, and adds it up by month. The last nine days are left out, because the archive takes about a week to fill in.

- The card compares the **last 12 months with the 12 before**: "this year … mm · last year … mm", then "wetter", "drier" or "about the same" (within 15 mm). It is shown only if both years have at least 11 months of data.
- The Report adds **monthly rainfall as numbers**: two rows, this year (the last 12 months) and last year (the 12 before), the same windows as the text line, with each month's millimetres shaded darker blue for more rain, each row's total beside it, and a third row with each month's change.
- Because the grid is 9–25 km, neighbouring fields usually get the same figure. It describes the area's rain, not irrigation.

### Wheat or barley in 2021

When a field is opened, the tool reads the WorldCereal 2021 winter-cereals tiles over it (at map zoom 14, about 8 m per pixel, close to the map's own 10 m) at up to about 40 × 40 points inside the field, and counts how many fall on mapped winter cereal.

- **50% or more:** "Wheat or barley grew here in 2021".
- **15% to 50%:** "Part of this field was wheat or barley in 2021".
- **Under 15%: nothing is shown.** A field missing from the 2021 map could be another crop, an orchard, fallow, a crop the map does not cover, or simply missed, so "not wheat" would read as a finding when it is only a silence.

The **🌾 Crops** button draws the same 2021 map over the satellite picture, in magenta (a colour the health colours do not use), with its own key under the health key.

### The year-on-year comparison

To compare this year with last year, the tool computes the **area under the NDVI curve** for the most recent 12 months and for the 12 months before that — essentially, the total "greenness over time" of each year — and compares them. This is more meaningful than comparing a single month to the same month a year earlier, because it captures the whole season rather than one snapshot.

- The comparison is only shown when both years have enough clear months of data to be trustworthy.
- A **percentage change** is shown only when last year's baseline was high enough (mean NDVI ≥ 0.30, i.e. at least Fair) for a percentage to be meaningful, and the result is capped at ±300%. On a nearly-bare field, a tiny change can produce an enormous, misleading percentage — so in those cases the tool shows the absolute NDVI change instead. This is a deliberate guard against nonsense figures.

### Field size

The tool reports each field's area in **donums** (1 donum = 2,500 m²). The area is calculated directly from the field's boundary polygon using a geodesic (spherical-excess) formula, which is accurate at Iraq's latitude — a simple flat calculation on raw longitude/latitude degrees would be substantially wrong. Interior holes in a boundary are subtracted.

> **Important:** the size is only as accurate as the FTW boundary it is measured from. Because those boundaries are model predictions (see §2), a field whose outline is slightly too large or too small will produce a correspondingly off size. Treat it as a close estimate, not a survey.

### The Report

**Report** makes one picture of the field to keep or send (a download on a computer, the share sheet on a phone). It is laid out like a certificate, in the reader's language, from top to bottom:

- **Title and QR code.** The QR code opens this field on the map, in the same language. It holds only the field's link, nothing else.
- **The field's facts:** its code, location, size and the date of the newest reading.
- **A small map** of the field and its neighbours, coloured by health, beside the **verdict**: the current reading, Good, Fair or Poor, what that means, the change over the year, and this year's rain.
- **Greenness and rain, month by month:** this year (the last 12 months), last year (the 12 before) and the change, as numbers in coloured cells. A month without a reading shows "–", never an estimate. The change is worked out from the numbers as printed, so it always matches them.
- **The month images** behind the readings, the same ones the preview plays.
- **A table of the measures** with this year, last year and a status: greenness now and at its peak, rain, moisture (with how it compares with nearby fields), how green the field is next to its neighbours, and wheat or barley in 2021. Everything the field card leaves out is here, so the Report is the field's full record.
- **The sources** and a stamp with the date of the reading.

A reading **below zero** is open water, bare ground or a building, not a failing crop. The Report shows it in grey as "Water or bare" rather than as Poor. (The map and the field card still show it as Poor.)

The month grids and images run left to right in every language, as a timeline; the rest of the page runs right to left in Arabic and Kurdish. Text is at least about 20 px on the 1080 px image, because a phone shows the image at about a third of that.

---

## 4. The health map overlay

The **Health map** colours whole fields at once. The same button also controls the country-wide greenness layer shown when zoomed out (§2); switched off, the map shows the plain satellite picture at every zoom. When it is on, the tool samples NDVI for the fields visible on screen (largest first, up to a capped number to limit load) and fills each field polygon with its health colour. It uses the current calendar month; if the current month has no clear scene yet, which is common in the first week or two of a month, it uses last month instead. That is the same reading the field's card shows as current. Nothing older than last month is used for the colour.

Colours appear **only inside detected fields** — never over rivers, roads, towns, or bare land. This is deliberate: it means green outside a field is just the satellite image, not a health reading, and it makes the tappable fields obvious. Fields colour in progressively as their readings return; very small fields, or fields with no recent clear imagery, may remain uncoloured (this is honest — the tool does not guess).

---

## 5. Verification

**You do not have to take the tool's word for anything.** Each reading links out to the **[Copernicus Browser](https://dataspace.copernicus.eu/browser/)** — the European Space Agency's own free tool — opened on the same location. There you can view the raw Sentinel-2 imagery, switch to the NDVI layer, draw the same field, and read the official statistics yourself.

The tool's readings were cross-checked against Copernicus Browser's own NDVI statistics on 7 November 2026, on two fields and 140 clear dates; they agree to within a few thousandths (see §1, "The Sentinel-2 offset"). This kind of independent verification is the recommended way to use any satellite-derived figure: treat the tool as a fast first look, and confirm anything important against the source.

---

## 6. Known limitations

Being clear about limitations is part of being trustworthy. In summary:

- **NDVI is greenness, not yield or crop health directly.** It correlates with vegetation vigour but does not measure crop type, water stress specifics, disease, or harvest quantity.
- **NDMI is canopy moisture as seen from space**, not soil moisture or an irrigation gauge. It is influenced by how much vegetation is present, so read it as a rough comparison, not a measurement.
- **Thresholds are generic**, not calibrated to Iraqi crops or growth calendars. Interpret Poor/Fair/Good (and the moisture bands) as rough guidance.
- **Field boundaries are model predictions.** Fields can be missed, mis-drawn, or falsely detected. If a field isn't outlined, it can't be read — and its reported size inherits any error in the outline.
- **The zoomed-out greenness layer is coarse and a little behind.** It is a 250 m, 8-day MODIS composite, typically one to three weeks old, and shows regional greenness, not individual fields.
- **Clouds create gaps.** Sentinel-2 is optical and cannot see through cloud. Cloudy periods leave blanks in the history, and "current" always means the latest *clear* image, which may be several days old.
- **"Current" is not live.** Satellites revisit every few days, and cloud-free imagery may be older still. Readings reflect the most recent usable pass, not today.
- **The month-by-month images show clouds as they are.** The clearest scene of the month is used, but a patch of thin cloud or shadow over the field shows up as a low-NDVI blotch — the same pixels that pull that month's number down.
- **Resolution is 10 metres.** Very small plots may be represented by few pixels, making their readings noisier and less reliable.
- **Rainfall is regional.** It comes from a grid of about 9–25 km, so it describes the area's rain, not the field's, and says nothing about irrigation.
- **The crop record is from 2021.** "Wheat or barley grew here in 2021" describes the 2020-21 season, a drought year; crops rotate, so it says little about what grows there now.
- **Mixed pixels at edges.** Pixels along a field's boundary may include roads, canals, or neighbouring fields, slightly affecting the statistics.

None of these make the tool useless — they define the conditions under which its signal is strong (clear skies, larger fields, seasonal trends) versus weak (cloudy days, tiny plots, single-day precision). Used with that understanding, and verified against the source, it is a genuinely useful window on how Iraq's farmland is doing.

---

## 7. Reproducibility

The entire tool is a single, commented HTML file. Anyone can read exactly how every number is produced — the NDVI and NDMI expressions, the median selection, the range checks, the year-on-year integral, the geodesic area formula, and the thresholds are all in the source, not hidden behind a server. There is no proprietary processing step. Combined with the verification links, this means every figure the tool shows can be traced, reproduced, and independently checked.

---

## 8. The crop map and its validation

The 2025-26 winter-cereal map (`https://data.iraqfarmshealth.com/crops/2026/`) is a separate product from the field health readings. It was made with the ESA WorldCereal crop-type models, run tile by tile on the Copernicus Data Space Ecosystem; the notebooks are in `tools/`. Every cropland pixel keeps WorldCereal's most likely crop, whatever its probability; there is no minimum. By default the map shows a pixel as cereal only when the model gives wheat plus barley a probability of at least 70% and the pixel lies in a patch of at least 0.1 ha ("confident cereal"). Cereal pixels that fail either test are kept as "doubtful cereal": nothing is deleted. Separately, a pixel whose most likely crop has a probability below 60% is marked "less sure"; that is a label, not a cut-off. Each class therefore has three area figures (all pixels, confident cereal, and "sure"), explained with the pixel codes in [`crops/DATA.md`](crops/DATA.md). The figure to quote is confident cereal. Some of WorldCereal's 24 crop names do not fit a winter map of Iraq. Crops grown here only in summer (rice, maize, sorghum, sunflower, cotton and others, about 3,200 ha in all) are shown as "not a winter crop" rather than by name; the "rice" at Lake Hamrin, for example, was lake shore flooded in April 2026. Tobacco and rapeseed are shown as "other crop", because the field checks found those names on winter cereal. The data files keep WorldCereal's original codes.

The map was checked in these ways, all described in full in **[validation/](validation/README.md)**:

- **Field checks.** About 200 fields, each read from its own Sentinel-2 greenness curve and monthly images. These showed where and how the map goes wrong, but they are not an accuracy figure, because the fields were not a strict random sample.
- **A statistical accuracy assessment** of the 67 southern tiles, following Olofsson et al. (2014): 575 randomly drawn pixels across all map classes (375, then a declared top-up of 200 in the large "not cropland" class), each labelled from its own Sentinel-2 history without looking at the map. Where the map says confident cereal, a winter crop grew 96% of the time (95% CI 92–99%); the map catches 71% (65–77%) of the winter-crop area, which is about 1.91 Mha (1.75–2.06). The reference can say "winter crop" but not "cereal", so these are upper bounds for cereal. Counting the "doubtful cereal" pixels as well, the map catches 87% of the winter-crop area, but then a winter crop grew on only 79% of what it marks: the 70% rule is a choice between the two kinds of error. The reference labels are read from the same satellite the map is made from, so they are not fully independent of it and agreement may be somewhat overstated. A first check against very-high-resolution imagery (undated, so a land-use check only) and a comparison with Iraq's official wheat and barley statistics are in `validation/`; imagery dated in the 2025-26 season is still to come.
- **A second accuracy assessment** of the 68 northern tiles, the same way (570 points), provisional. In the north an NDVI curve cannot tell a rain-fed crop from natural grassland greening in spring, so the reference counts winter crop only on land that is farmed, judged from imagery and field outlines; this was decided after the map key was opened and is reported both ways. Where the map says confident cereal, a winter crop grew on farmland 76% of the time (67–84%); the map catches 52% (47–57%) of about 2.5 Mha (2.24–2.75).

The two assessments cover 135 of the 237 tiles in the publish of 3 Dec 2026 (213 on 27 Nov). The southern tiles finished after 7 Nov (83 tiles) and the 19 extra tiles added in December are not assessed yet, so the two winter-crop estimates do not add up to a national figure.

**Why the crop map and the field curves do not replace each other.** A field's own curve could also say whether a winter crop grew, and a test version of that reading exists in the app's debug mode. A check on 104 of the validation points (13 Nov 2026) showed its limits. 48 of the 104 points have no field outline under them, so only a pixel map can cover them. Where there is an outline of up to 30 ha, the field's monthly median gave the same answer as the point's own curve for 19 of 23 winter-crop points. Above 30 ha it did so for 5 of 10: these outlines are often whole blocks of cropped and fallow land, and the median describes the block (winter peak 0.64 at the point, 0.44 for the outline). Summer crops are often a small part of an outline, and the median found them on 3 of 10 fields. Using a higher percentile of the field in place of the median brought the large outlines back but called 5 of 11 summer-only points a winter crop. The sample is small. The crop map answers "what grew at this pixel"; the field curve answers "how did this outline as a whole behave".

The northern tiles were re-run with a later season window, after a pilot showed it helps there (done 21 Nov 2026). The north run's season is 1 Nov 2025 to 30 Jun 2026 (the southern tiles keep WorldCereal's own calendar, 1 Dec 2025 to 31 May 2026 for most); where WorldCereal's own crop calendar ends a tile's season later (8 far-northern and eastern tiles, ending in July or August), the tile keeps that later end. The sample, labels and scripts are published, so the assessment can be repeated independently.

---

*Questions, corrections, or improvements to this methodology are welcome — accuracy and honesty about limitations are the point.*
