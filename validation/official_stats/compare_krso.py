"""Compare the crop map's wheat + barley area in the Kurdistan Region with KRSO's official areas.

python compare_krso.py --stats stats.json [--csv data/krso_wheat_barley_1970_2024.csv]

KRSO's areas are in Iraqi donum (2,500 m2), converted to hectares (/4). KRSO does not say whether "area" (رووبەر) is
sown or harvested area; its yields and production are per this area. KRSO counts what the Kurdistan Regional
Government administers, so its lines are not the map's (geoBoundaries): its Duhok and Erbil include areas the map
puts in Nineveh (Al-Shikhan, Aqra), and its Garmiyan administration lies partly in the map's Sulaymaniyah (Kalar) and
partly in the map's Diyala (Kifri, Khanaqin). Raparin, Soran and Zakho (separate only in 2023-24) belong to
Sulaymaniyah, Erbil and Duhok. So two map figures are given: the governorates as drawn, and with the districts
listed in WIDE added whole, which counts more than KRSO does (the KRG administers only part of them).
"""
import argparse, csv, json, os, statistics

HERE = os.path.dirname(os.path.abspath(__file__))
p = argparse.ArgumentParser()
p.add_argument("--stats", required=True)
p.add_argument("--csv", default=os.path.join(HERE, "data", "krso_wheat_barley_1970_2024.csv"))
a = p.parse_args()

YEARS = range(2019, 2025)                       # harvest years 2019-2024: Halabja and Garmiyan reported throughout
GROUP = {"Erbil": "Erbil", "Soran": "Erbil", "Duhok": "Duhok", "Zakho": "Duhok", "Halabja": "Halabja",
         "Sulaymaniyah": "Sulaymaniyah + Garmiyan", "Raparin": "Sulaymaniyah + Garmiyan",
         "Garmiyan": "Sulaymaniyah + Garmiyan"}
MAPGOV = {"Erbil": ["Erbil"], "Duhok": ["Duhok"], "Halabja": ["Halabja"], "Sulaymaniyah + Garmiyan": ["Sulaymaniyah"]}
WIDE = {"Duhok": ["Al-Shikhan", "Aqra"], "Sulaymaniyah + Garmiyan": ["Kifri", "Khanaqin"]}   # Makhmour is already Erbil

off = {}                                        # (year, group) -> wheat + barley, ha; group "Region" = Region rows
for r in csv.DictReader(open(a.csv, encoding="utf-8")):
    y = int(r["harvest_year"])
    if y not in YEARS or not r["area_donum"]:
        continue
    g = "Region" if r["area"] == "Kurdistan Region" else GROUP[r["area"]]
    off[(y, g)] = off.get((y, g), 0) + float(r["area_donum"]) / 4

S = json.load(open(a.stats, encoding="utf-8"))
G = {g["name"]: g for g in S["governorates"]}
D = {d["name"]: d for d in S["districts"]}
conf = lambda x: x["classes"]["wheat"].get("ha_cereal70", 0) + x["classes"]["barley"].get("ha_cereal70", 0)
allp = lambda x: x["classes"]["wheat"]["ha"] + x["classes"]["barley"]["ha"]
def mapped(grp, f, wide):
    v = sum(f(G[g]) for g in MAPGOV[grp])
    return v + (sum(f(D[d]) for d in WIDE.get(grp, [])) if wide else 0)

k = lambda x: f"{x / 1e3:,.0f}"
print(f"Map: season {S['season']}, generated {S['generated_utc']}, {S['tiles_finished']} of {S['tiles_planned']} tiles")
print(f"\n1. KRSO, Kurdistan Region, wheat + barley, thousand ha (Region rows; parts in brackets where they differ)")
for y in YEARS:
    parts = sum(v for (yy, g), v in off.items() if yy == y and g != "Region")
    note = "" if abs(parts - off[(y, 'Region')]) < 1 else f"  (parts {k(parts)})"
    print(f"   {y - 1}-{str(y)[2:]}: {k(off[(y, 'Region')]):>6}{note}")

print(f"\n2. KRSO {YEARS[0] - 1}-{str(YEARS[0])[2:]} to {YEARS[-1] - 1}-{str(YEARS[-1])[2:]} (min, median, max) and the map,"
      " thousand ha; map = confident (>= 70%) / all wheat + barley pixels")
print(f"   {'':24}{'min':>6}{'median':>8}{'max':>6}   {'map as drawn':>14}   {'map, wide':>12}")
rows = list(MAPGOV) + ["Region"]
for grp in rows:
    v = [off[(y, grp)] for y in YEARS]
    gs = list(MAPGOV) if grp == "Region" else [grp]
    m = [sum(mapped(g, f, w) for g in gs) for w in (False, True) for f in (conf, allp)]
    name = "Kurdistan Region" if grp == "Region" else grp
    print(f"   {name:24}{k(min(v)):>6}{k(statistics.median(v)):>8}{k(max(v)):>6}   {k(m[0]):>6} / {k(m[1]):<5}"
          f"   {k(m[2]):>5} / {k(m[3]):<5}")
print("   wide = plus " + "; ".join(f"{g}: {', '.join(d)}" for g, d in WIDE.items()) + " (whole districts)")
med = statistics.median(off[(y, "Region")] for y in YEARS)
c = sum(mapped(g, conf, False) for g in MAPGOV); f = sum(mapped(g, allp, False) for g in MAPGOV)
print(f"\n   Region, map as drawn / KRSO median: confident {c / med:.2f}, all wheat + barley pixels {f / med:.2f}")
