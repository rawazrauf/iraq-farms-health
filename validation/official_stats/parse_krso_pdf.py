"""Read KRSO's wheat and barley tables (area, yield, production) from the text of its summary report.

python parse_krso_pdf.py krso.txt > data/krso_wheat_barley_1970_2024.csv      (krso.txt = pdftotext -layout of the PDF)

Report: پوختەی داتای بەروبوومە کشتوکاڵییەکان 2024-1969 (Summary of agricultural crop data), Kurdistan Region
Statistics Office (KRSO), Agriculture and Environment Statistics, February 2026. Link and SHA-256 in sources_krso.csv.

Each table is one crop for one area: the Kurdistan Region, a governorate (Erbil, Sulaymaniyah, Duhok, Halabja) or an
administration (Garmiyan, Raparin, Soran, Zakho). Rows are seasons, written "1970-1969" (= season 1969-70, harvest
1970); a few seasons are split into rain-fed (دێمی) and irrigated (ئاوی) rows. Read right to left, each row is season,
area (donum), yield (kg/donum), production (t); pdftotext prints it left to right. Halabja's header has two column
names swapped, but its numbers are in the same order as everywhere else (area x yield = production confirms it).

Checks, written to stderr (they do not change the CSV):
  * area x yield against production (more than 2% apart is listed);
  * the governorates and administrations against the Region row, where the Region row exists;
  * a row repeated word for word is kept once; a season with two different rows stops the script;
  * rows that repeat the previous season's area (or area and production), and rows whose production equals the area
    (likely copying or typing slips in the report; the CSV keeps them as printed);
  * two areas with the same numbers in the same season.
"""
import csv, re, sys

CROPS = {"گهنم": "wheat", "جۆ": "barley"}
STOP = ("نۆك", "نيسك")                       # chickpea and lentil tables follow barley: not read
UNITS = [("ههرێمى كوردستان", "Kurdistan Region", "region"), ("ههولێر", "Erbil", "governorate"),
         ("سلێمانى", "Sulaymaniyah", "governorate"), ("دهۆك", "Duhok", "governorate"),
         ("ههڵهبجه", "Halabja", "governorate"), ("گهرميان", "Garmiyan", "administration"),
         ("ڕاپهرين", "Raparin", "administration"), ("سۆران", "Soran", "administration"),
         ("زاخۆ", "Zakho", "administration")]
TITLE = re.compile(r"بهرههمى\s+(\S+)\s+له\s+(.+?)(?:\s+له\s+وهرزى|\s+بۆ\s+وهرزى|$)")
ROW = re.compile(r"^\s*([\d,]+|-)\s+([\d.,]+|-)\s+([\d,]+|-)\s+\(?\s*(\d{4})\s*-\s*(\d{4})(.*)$")
WATER = {"": "all", "گهنمى دێمى": "rainfed", "جۆى دێمى": "rainfed", "گهنمى ئاوى": "irrigated", "جۆى ئاوى": "irrigated"}

def num(s):
    return None if s == "-" else float(s.replace(",", ""))

text = re.sub("[‎‏‪-‮]", "", open(sys.argv[1], encoding="utf-8").read())
rows, crop, unit = {}, None, None
for line in text.splitlines():
    t = TITLE.search(line)
    if t:
        if t.group(1) in STOP:
            break
        crop = CROPS.get(t.group(1))
        unit = next((u for u in UNITS if u[0] in t.group(2)), None)
        if crop and not unit:
            sys.exit(f"unknown area in title: {line.strip()}")
        continue
    m = ROW.match(line)
    if not (m and crop):
        continue
    # the water label sits glued to the year ("2017-2016گهنمى دێمى"): take whatever follows the second year
    tail = m.group(6).strip(" ()")
    water = WATER.get(re.sub(r"\s+", " ", tail))
    if water is None:
        sys.exit(f"unknown row label {tail!r}: {line.strip()}")
    hi, lo = int(m.group(4)), int(m.group(5))
    if hi != lo + 1:
        sys.exit(f"season not one year: {line.strip()}")
    prod, yld, area = num(m.group(1)), num(m.group(2)), num(m.group(3))
    key = (hi, crop, unit[1], water)
    r = dict(harvest_year=hi, season=f"{lo}-{str(hi)[2:]}", crop=crop, area=unit[1], area_type=unit[2],
             water=water, area_donum=area, yield_kg_per_donum=yld, production_t=prod)
    if key in rows:
        if rows[key] != r:
            sys.exit(f"two different rows for {key}")
        print(f"repeated row kept once: {key}", file=sys.stderr)
        continue
    rows[key] = r

out = csv.DictWriter(sys.stdout, ["harvest_year", "season", "crop", "area", "area_type", "water",
                                  "area_donum", "yield_kg_per_donum", "production_t"], lineterminator="\n")
out.writeheader()
fmt = lambda v: "" if v is None else (f"{v:g}" if v != int(v) else str(int(v)))
for k in sorted(rows, key=lambda k: (k[1] != "wheat", [u[1] for u in UNITS].index(k[2]), k[0], k[3])):
    out.writerow({f: fmt(v) if isinstance(v, float) else v for f, v in rows[k].items()})

print(f"{len(rows)} rows", file=sys.stderr)
for k, r in rows.items():                                     # area x yield against production
    if None in (r["area_donum"], r["yield_kg_per_donum"], r["production_t"]):
        continue
    calc = r["area_donum"] * r["yield_kg_per_donum"] / 1000
    if abs(calc - r["production_t"]) > 0.02 * max(r["production_t"], 1):
        print(f"area x yield = {calc:,.0f} t, table says {r['production_t']:,.0f} t: {k}", file=sys.stderr)
tot = {}                                                      # parts against the Region row
for (y, c, a, w), r in rows.items():
    if a != "Kurdistan Region" and r["area_donum"] is not None:
        # a part split into rain-fed and irrigated is also counted, summed, against a Region row that is not split
        tot.setdefault((y, c, w), []).append((a, r["area_donum"]))
        if w != "all" and (y, c, "Kurdistan Region", "all") in rows:
            tot.setdefault((y, c, "all"), []).append((a + " (" + w + ")", r["area_donum"]))
for (y, c, w), parts in sorted(tot.items()):
    reg = rows.get((y, c, "Kurdistan Region", w))
    if reg is None:
        if (y, c, "Kurdistan Region", "all") in rows:
            continue                                          # compared above as one "all" row
        print(f"no Region row for {y} {c} {w}: parts {', '.join(a for a, _ in parts)}", file=sys.stderr)
        continue
    s = sum(v for _, v in parts)
    flag = "OK" if abs(s - reg["area_donum"]) < 1 else f"DIFF {s - reg['area_donum']:+,.0f}"
    print(f"{y} {c:6} {w:9} Region {reg['area_donum']:>12,.0f}  parts {s:>12,.0f}  {flag}  ({', '.join(a for a, _ in parts)})",
          file=sys.stderr)

for (y, c, a, w), r in sorted(rows.items()):                 # likely slips
    p = rows.get((y - 1, c, a, w))
    if p and r["area_donum"] and r["area_donum"] == p["area_donum"]:
        same = "area, yield and production" if r["production_t"] == p["production_t"] else "area"
        print(f"same {same} as the season before: {y} {c} {a} {w}", file=sys.stderr)
    if r["area_donum"] and r["area_donum"] == r["production_t"]:
        print(f"production (t) equals area (donum): {y} {c} {a} {w}", file=sys.stderr)
seen = {}
for (y, c, a, w), r in rows.items():
    if a != "Kurdistan Region" and r["area_donum"]:
        sig = (y, c, w, r["area_donum"], r["yield_kg_per_donum"], r["production_t"])
        if sig in seen:
            print(f"same numbers for {seen[sig]} and {a}: {y} {c} {w}", file=sys.stderr)
        seen[sig] = a
