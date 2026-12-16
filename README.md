# Iraq Farms Health

**A free, trilingual satellite tool that shows the vegetation health of farm fields across Iraq — designed for smallholder farmers to use on a phone.**

🌐 Live at **[iraqfarmshealth.com](https://iraqfarmshealth.com)**

Tap any field on the map to see how healthy its crops are right now, view a two-year trend, and compare this season to last year. Works in **English**, **Arabic (العربية)**, and **Kurdish (کوردی)**. Every reading can be independently verified against the European Space Agency's Copernicus Browser.

<p align="center">
  <img src="media/app-playback.gif" width="720" alt="Watch month by month on one field south of Baghdad: the field turns green in late winter, peaks in March, and is bare after harvest, while the card's chart follows each month over two years.">
  <br><sub>Watch month by month: two years of Sentinel-2 images of one field, with its greenness chart (<a href="media/app-playback.mp4">video</a>).</sub>
</p>

| A field's card | The shareable field report |
|---|---|
| <img src="media/app-field-card.jpg" width="440" alt="The card for field FTW-1NQUSP: greenness 0.15, about the same as a year ago, wheat or barley in 2021, 449 mm of rain this year against 288 mm last year, and a two-year chart."> | <img src="media/app-field-report.jpg" width="200" alt="The field report: monthly greenness and rainfall for two years, twelve monthly images of the field, and a comparison with nearby fields."> |

---

## What it does

- **Find my location.** Don't know your field's coordinates? Tap the location button and the map jumps to where you're standing, so you can find your own field on the map.
- **Tap a field, see its health.** Field boundaries come from the open [Fields of the World](https://fieldsofthe.world/) dataset. Tap any field and the tool reads recent Sentinel-2 satellite imagery to calculate its NDVI (a standard measure of plant health).
- **Two-year history.** A month-by-month chart shows how the field's vegetation has changed over the past two years.
- **Year-on-year comparison.** See at a glance whether this season is greener or drier than the last.
- **Moisture reading.** Alongside vegetation health, the tool reads the field's canopy moisture (NDMI) and tells you whether it's wetter or drier than nearby fields.
- **Field size.** Each field's area is shown in donums.
- **Watch it grow.** When a field's data has loaded, its last 12 months play once on the map by themselves (about 5 seconds), ending on today. **Watch month by month** plays the full two years, with pause and a chart you can drag along. Each frame is the field coloured by its NDVI (greenness) in that month's satellite image, from the same scene as that month's reading.
- **Rainfall.** The field's rainfall over the last 12 months against the 12 before, from Open-Meteo's weather archive, with a month-by-month strip in the report.
- **Health map overlay.** Colour every visible field by its current health at once — green for healthy, red for stressed — to spot problems across a whole area.
- **See where it's green, country-wide.** Zoomed out, a NASA MODIS greenness layer shows where vegetation is growing across Iraq right now; zoom in and individual fields take over. The Health map button switches both on and off.
- **Where wheat or barley grew (🌾 Crops).** Shows the European Space Agency's WorldCereal 2021 map of winter cereals in magenta, and a field's card says whether wheat or barley grew there in 2021. It is a past record, not this season.
- **Rivers, lakes and marshes.** A water layer shows how often each place has been under water since 1984 (EU Joint Research Centre), for orientation.
- **Save & rank your fields.** Bookmark fields you care about, and see which of your fields improved most since last year.
- **Share a field.** On a phone, Share opens the phone's share sheet (WhatsApp, Messages…); on a computer it copies a link to the field.
- **Shareable field report.** One image with everything about the field — health, two-year chart, monthly readings, the last 12 months' images, rainfall, moisture, size, how it compares with nearby fields, and a small map with roads and place names. On a phone it opens the share sheet (Save Image, WhatsApp…); on a computer it downloads.
- **Verify anything.** Each reading links out to the free Copernicus Browser, opened on the same field and date, so you can check the numbers yourself.

## Who it's for

Smallholder farmers, agronomists, agricultural suppliers, researchers, and journalists who want a quick, trustworthy read on crop health anywhere in Iraq — with no login, no cost, and nothing to install.

---

## How it works (in brief)

The app is a **single, self-contained HTML file**. It runs entirely in the browser — there is no backend server and no database. Your saved fields and history are stored only on your own device.

- **Base map:** **EOxCloudless 2025** by EOX: a cloud-free Sentinel-2 picture of one recent year at 10 m (the same satellite as the health readings), with Esri reference layers for roads, place names, and boundaries on top. Until build 2026.11.17-f the background was Esri World Imagery, with EOX as an option.
- **Field boundaries:** Fields of the World (FTW) 2025 field polygons, from FTW's Iraq-only [PMTiles](https://protomaps.com/docs/pmtiles) file on [source.coop](https://source.coop/ftw/global-data), copied unchanged to Cloudflare R2 and served from `tiles.iraqfarmshealth.com` (the outlines appear in under a second instead of 6–7 s from the 2.1 TB global file). To refresh it, upload a new `Iraq.pmtiles` to the `ifh-tiles` bucket as `fields/Iraq.pmtiles`.
- **Vegetation & moisture data:** Sentinel-2 L2A imagery via Microsoft's [Planetary Computer](https://planetarycomputer.microsoft.com/), which computes NDVI and NDMI statistics per field.
- **Country-wide greenness (low zoom):** NASA MODIS Terra 8-day NDVI via NASA GIBS, shown until individual fields appear.
- **Rainfall:** [Open-Meteo](https://open-meteo.com/)'s historical weather archive (ECMWF's ERA5 and ERA5-Land reanalyses and IFS model, grids of about 9–25 km), one request per field.
- **Winter cereals 2021 (🌾 Crops):** ESA WorldCereal 2021 winter-cereals product, served as map tiles by VITO's Terrascope.
- **Surface water:** JRC Global Surface Water occurrence tiles (EU Joint Research Centre / Google).
- **Village and town names:** [OpenStreetMap](https://www.openstreetmap.org/) place names (about 12,700 cities, towns, villages, hamlets and suburbs) in the visitor's language: Arabic, Sorani Kurdish where tagged (otherwise the local name), or English. Built by `tools/places_build.py` into `places/iraq_places.pmtiles` (1.8 MB; a phone fetches only the tiles in view). Cities from zoom 6–7, towns 8–9, villages 10, hamlets 11.
- **Place search:** the search box suggests villages, towns and neighbourhoods as you type, from the same OpenStreetMap extract: `tools/places_search_build.py` writes `places/iraq_places_search.json` (0.96 MB, about 300 KB compressed), loaded the first time someone uses the search box. Arabic, Sorani and Latin spellings are matched to each other. Only when nothing matches and Enter is pressed is the text sent to OpenStreetMap's [Nominatim](https://nominatim.org/) search, once per search, within its [usage policy](https://operations.osmfoundation.org/policies/nominatim/).
- **Map rendering:** [MapLibre GL JS](https://maplibre.org/).

For a full description of the data sources, the NDVI calculation, and the tool's limitations, see **[METHODOLOGY.md](METHODOLOGY.md)**.

---

## Crop map and how it was checked

The site also shows a 2025-26 winter-cereal map of Iraq (served from `https://data.iraqfarmshealth.com/crops/2026/`), made with the ESA WorldCereal models at 10 m resolution. **Before quoting a number from it, read [`crops/DATA.md`](crops/DATA.md):** it explains the pixel codes, the three area figures each class has (`ha`, `ha_cereal70`, `ha_sure`), which one to quote, and the misreadings that have already happened.

| Whole country | Kirkuk, at 10 m | Centre pivots, Ain Al Tamur |
|---|---|---|
| <img src="media/crop-map-national.jpg" alt="The 2025-26 crop map of Iraq with national and regional totals in hectares."> | <img src="media/crop-map-kirkuk-10m.jpg" alt="Fields in Kirkuk governorate at 10 m: wheat in gold, barley in magenta, cropland with no winter crop in khaki."> | <img src="media/crop-map-ain-al-tamur-pivots.jpg" alt="Centre-pivot fields in the desert at Ain Al Tamur, Karbala, classed as wheat or barley."> |

The pictures are explained, with their credits, in [`media/`](media/README.md).

Its accuracy has been checked against each location's own Sentinel-2 history, for the "confident cereal" map (the default):

- **Southern tiles (67 tiles, 10.5 Mha), stratified random sample of 575 points:** where the map says "confident cereal", a winter crop grew 96% of the time (95% CI 92–99%). The map catches 71% (65–77%) of the winter-crop area. Winter-crop area 1.91 Mha (1.75–2.06), against 1.41 Mha mapped.
- **Northern tiles (68 tiles, 8.35 Mha), 570 points, provisional:** a winter crop grew on farmland 76% of the time (67–84%). The map catches 52% (47–57%). Winter crop on farmland 2.50 Mha (2.24–2.75), against 1.71 Mha mapped.
- **Not yet assessed:** the southern tiles finished after 7 Nov 2026 (83 tiles) and the 19 extra tiles from the coverage review, 102 of the 237 tiles in the publish of 3 Dec. Coverage of the processed tiles: [`validation/coverage`](validation/coverage) (figure and recheck of 3 Dec). The two assessed areas are not the whole country, so their estimates do not add up to a national total.

Details, limits and the order in which things were done: [`validation/`](validation/README.md).

**Crop colours.** The crop page's colours are based on the USDA NASS Cropland Data Layer, the US national crop map: barley magenta, rye and oats purple, cropland with no crop khaki. Wheat is a brighter gold than CDL's brown, which was hard to see over Iraq's dry soil, and the minor classes are muted greens so that wheat and barley stand out. Summer-crop labels stay one blue. Since the 3 Dec 2026 publish the same colours are in every published file (`index.json`, the QGIS style `iraq_crops.qml`, `legend.csv` and the colour table of every COG), and the crop page reads them from `index.json`.

**Reading pixels.** On a computer, pointing at the crop page's map (zoom 11 or closer) shows a small label for the 10 m pixel under the mouse, with the governorate and the coordinates. Each view explains its own colours: "2025-26 crops" gives the 2025-26 class, "2021 cereals (ESA)" gives only the 2021 answer, and "2021 vs 2025-26" gives the comparison colour (cereal in both years, 2025-26 only, 2021 only, neither, or outside the processed area) and then each year. Clicking (or tapping on a phone) shows the same in a popup.

**GIS links.** The crop page's Download & GIS tab offers two levels of detail, each one Cloud-Optimised GeoTIFF that QGIS, GeoLibre and other COG viewers stream (they read only what is on screen): 10 m for the whole country in one file (`iraq_crops_10m.tif`, about 300 MB, since 28 Nov 2026) or 76 m (`overview.tif`, small). The GDAL commands use the 10 m file. Beside it, `iraq_crops_10m.tif.aux.xml` holds the class names (a raster attribute table, which GDAL finds by name, also over the web): QGIS 3.30 or later then names each class in its legend and in Identify, without the style file. The 10 m blocks (`cells/`) and the virtual mosaic `iraq_crops.vrt` stay published for older links; a publish without the one 10 m file (the season pilot) falls back to them, with the blocks for the chosen area or the current map view.

**Sharing a view.** The crop page's address follows what is on screen, so a copied link opens the same place and settings, for example `https://iraqfarmshealth.com/crops/?lang=en&lat=36.18&lon=43.95&z=11.5&view=diff&gov=Erbil`. Parameters (defaults are left out): `lat`, `lon`, `z` (map centre and zoom); `lang` (`en`, `ar`, `ku`); `view` (`y2021` or `diff`); `hide` (crop classes switched off: `wheat`, `barley`, `other`, `offseason`, `nocrop`); `fade=0`; `doubt=1`; `rule=top`; `op` (opacity, 0.2–1); `tab` (`dl`, `check`, `about`); `gov` (governorate outlined, and used as the download area); `area` (download box `w,s,e,n`).

The method, data and scripts are in **[validation/](validation/README.md)**, so anyone can repeat the checks and get the same results.

---

## Running it yourself

Because it's a single static file, hosting is trivial:

1. Download `index.html`.
2. Serve it over HTTPS (GitHub Pages, Netlify, or any static host). Opening the file directly from disk (`file://`) will not work reliably, because browsers restrict the network requests the tool depends on. (In particular, the "Find my location" button requires HTTPS.)

This repository is deployed via **GitHub Pages** with a custom domain.

### Files

| File | Purpose |
|------|---------|
| `index.html` | The entire application — commented source and what the site serves. |
| `robots.txt`, `sitemap.xml` | Search-engine crawler files. |
| `favicon.svg` | Site icon. |
| `preview.jpg` | The picture shown when a link to the site is shared (WhatsApp, Facebook, X). |
| `CNAME` | The custom domain for GitHub Pages (iraqfarmshealth.com). |
| `LICENSE` | MIT licence for the code. |
| `README.md` | This file. |
| `METHODOLOGY.md` | How the data is derived, and its limitations. |
| `crops/` | The crop page, its map code, the season pilot layer (`2026p/`) and [`DATA.md`](crops/DATA.md), the guide to the crop map's codes and numbers. The 2025-26 map itself is on R2. |
| `tools/` | Notebooks that build and publish the crop map (WorldCereal on CDSE openEO). |
| `validation/` | How the crop map was checked: method, data, scripts and results. |
| `media/` | Screenshots and a screen recording of the site, used in this README and in write-ups (CC BY-NC-SA 4.0, because of the EOX background). |

The map library (MapLibre GL JS) and PMTiles are loaded from a public CDN (jsDelivr), pinned to specific versions for stability, so they are not committed to this repo.

---

## Data sources & credits

- **Satellite imagery (field readings and validation curves):** [Copernicus Sentinel-2](https://sentinel.esa.int/web/sentinel/missions/sentinel-2) (European Space Agency), accessed via [Microsoft Planetary Computer](https://planetarycomputer.microsoft.com/). Contains modified Copernicus Sentinel data 2024–2026. The crop map is not made from this copy; see the next lines.
- **Field boundaries:** [Fields of the World](https://fieldsofthe.world/) (FTW).
- **Crop map 2025-26:** [ESA WorldCereal](https://esa-worldcereal.org/) models (2.8.1), run on the [Copernicus Data Space Ecosystem](https://dataspace.copernicus.eu/) (openEO); the models read Sentinel-2, Sentinel-1 and weather data through openEO there, not from Planetary Computer.
- **Winter cereals 2021 (🌾 Crops):** [ESA WorldCereal 2021](https://esa-worldcereal.org/) products (CC BY 4.0), served by [VITO Terrascope](https://terrascope.be/).
- **Rainfall:** [Open-Meteo](https://open-meteo.com/) historical weather API (CC BY 4.0), built on ECMWF's ERA5 / ERA5-Land reanalyses and IFS model. Generated using Copernicus Climate Change Service information.
- **Surface water:** [JRC Global Surface Water](https://global-surface-water.appspot.com/) (EC Joint Research Centre / Google).
- **Country-wide greenness:** NASA MODIS Terra NDVI via [NASA GIBS](https://www.earthdata.nasa.gov/engage/open-data-services-software/earthdata-developer-portal/gibs-api).
- **Base imagery:** [EOxCloudless](https://cloudless.eox.at) 2025 by EOX IT Services GmbH (contains modified Copernicus Sentinel data 2025), [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/), from EOX's free EOX::Maps service.
- **Reference layers (roads, place names, boundaries):** Esri reference services.
- **Village and town names:** © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright) (ODbL 1.0). Extract of 13 Nov 2026; `places/iraq_places.pmtiles` and `places/iraq_places_search.json` are available under the same licence. Search fallback: [Nominatim](https://nominatim.openstreetmap.org/) (OpenStreetMap Foundation).
- **District boundaries (crop page statistics):** [geoBoundaries](https://www.geoboundaries.org/) (CC BY 4.0).
- **Independent verification:** [Copernicus Browser](https://dataspace.copernicus.eu/browser/) (ESA / Copernicus Data Space Ecosystem).
- **Mapping:** [MapLibre GL JS](https://maplibre.org/), [PMTiles](https://protomaps.com/docs/pmtiles).

The map lists the credits for what is on screen under its ⓘ button, and the field report names its sources in its footer.

## Privacy

- **No account, no personal details.** The tool has no login and asks for no name, phone number or email.
- **On your device.** Saved fields, your ranking list and your language choice are kept in your browser's local storage, on your device only.
- **"My location"** is used only to move the map to where you are. It is not stored or sent anywhere by the tool, but, like any position on the map, it ends up in the page address (see below).
- **What the data services see.** To read a field, the browser sends that field's outline to Microsoft Planetary Computer (satellite readings), its centre point to Open-Meteo (rainfall), and asks Terrascope for the 2021 crop-map tiles around it. Map pictures come from Esri, NASA and Google (and EOX, if the Sentinel-2 2025 background is chosen); fonts from Google; the map library from jsDelivr. These services see the request and your internet address, as with any website.
- **Usage counts.** The site uses [GoatCounter](https://www.goatcounter.com/) (since 14 Nov 2026, replacing Microsoft Clarity): no cookies, no recordings. It counts each visit as `/` (the map position and field in the page address are not sent), with the referring site, device and browser type, screen size and country, and a few actions by name only (`field-open`, `fields-in-visit-N` when a visit reaches 1, 2, 3, 5, 10 and 20 different fields, `random-farm`, `watch-months`, `save-field`, `share`, `report`, `my-location`, the guide, the language, and the kind of search and whether it found anything). It never receives which field was opened, where on the map, or what was typed. The same notice in English, Arabic and Kurdish is at [iraqfarmshealth.com/privacy/](https://iraqfarmshealth.com/privacy/).

## License & use

- **Code** (`index.html`, `crops/`, `tools/`, `validation/` scripts): [MIT](LICENSE).
- **Crop map data** (`https://data.iraqfarmshealth.com/crops/2026/`, `crops/2026p/`): CC BY 4.0. Credit: "Crop types: ESA WorldCereal system, run by Iraq Farms Health on Copernicus Data Space. Contains modified Copernicus Sentinel data 2025–2026."
- **Validation data** (`validation/`): CC BY 4.0. Credit: "Iraq Farms Health".
- **Screenshots and recordings** (`media/`): CC BY-NC-SA 4.0, because they show the EOxCloudless background; credits in [`media/README.md`](media/README.md).
- **Third-party data** shown in the app (EOxCloudless, Esri reference layers, Fields of the World, WorldCereal 2021, JRC water, NASA GIBS, Open-Meteo) stays under its providers' own terms; follow the links above.

---

*Part of a portfolio of open-data civic tools for Iraq.*
