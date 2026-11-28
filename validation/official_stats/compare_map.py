"""Compare the crop map's wheat + barley area with IHSA's official planted and harvested areas, by governorate.

python compare_map.py --stats stats.json [--compare compare_2021.json] [--csv data/ihsa_wheat_barley_2016_2025.csv]

stats.json        the published map's statistics (confident cereal: probability >= 70%, no specks under 0.1 ha)
compare_2021.json optional: adds ESA WorldCereal 2021 (same season as IHSA's 2021 report) next to IHSA 2021
Official areas are in Iraqi donum (2,500 m2) and converted to hectares (/4). IHSA never covers the Kurdistan
Region, so only the 15 other governorates are compared, and the map's governorate lines (geoBoundaries) need not
match the survey's: disputed districts may be counted in a different governorate.
"""
import argparse, csv, json, os, statistics

HERE = os.path.dirname(os.path.abspath(__file__))
p = argparse.ArgumentParser()
p.add_argument("--stats", required=True)
p.add_argument("--compare")
p.add_argument("--csv", default=os.path.join(HERE, "data", "ihsa_wheat_barley_2016_2025.csv"))
a = p.parse_args()

off = {}                                   # (year, governorate, field) -> wheat + barley, hectares
for r in csv.DictReader(open(a.csv, encoding="utf-8")):
    for k in ("planted", "harvested"):
        key = (int(r["season_year"]), r["governorate"], k)
        off[key] = off.get(key, 0) + int(r[k + "_donum"]) / 4
years = sorted({y for y, _, _ in off})
full = [y for y in years if y >= 2019]     # 2016-2018 leave out Nineveh, Salah ad-Din and Anbar
govs = sorted({g for y, g, _ in off if y == years[-1]})

S = json.load(open(a.stats, encoding="utf-8"))
M = {g["name"]: g for g in S["governorates"]}
cer = lambda g: g["classes"]["wheat"].get("ha_cereal70", g["classes"]["wheat"]["ha"]) + \
                g["classes"]["barley"].get("ha_cereal70", g["classes"]["barley"]["ha"])
mapped = {g: cer(M[g]) / 1e3 for g in govs}
C = None
if a.compare:
    C = {g["name"]: g for g in json.load(open(a.compare, encoding="utf-8"))["governorates"]}

k = lambda x: f"{x:,.0f}"
print(f"Map: season {S['season']}, generated {S['generated_utc']}, {S['tiles_finished']} of {S['tiles_planned']} tiles")
print("\n1. IHSA national totals, wheat + barley, thousand ha (planted / harvested; 2016-2018 without Nineveh, Salah ad-Din, Anbar)")
for y in years:
    gs = {g for yy, g, _ in off if yy == y}
    pl = sum(off[(y, g, "planted")] for g in gs) / 1e3; hv = sum(off[(y, g, "harvested")] for g in gs) / 1e3
    print(f"   {y}: {k(pl):>6} / {k(hv):>6}   ({len(gs)} governorates)")

print(f"\n2. By governorate, thousand ha: IHSA planted {full[0]}-{full[-1]} (min, median, max) and the map")
print(f"   {'governorate':14}{'min':>6}{'median':>8}{'max':>6}{'map':>7}{'map/max':>9}{'map/median':>12}")
T = {"min": 0, "med": 0, "max": 0}
for g in sorted(govs, key=lambda g: -mapped[g]):
    v = [off[(y, g, "planted")] / 1e3 for y in full]
    print(f"   {g:14}{k(min(v)):>6}{k(statistics.median(v)):>8}{k(max(v)):>6}{k(mapped[g]):>7}"
          f"{mapped[g] / max(v):9.2f}{mapped[g] / statistics.median(v):12.2f}")
tot = [sum(off[(y, g, "planted")] for g in govs) / 1e3 for y in full]
mt = sum(mapped.values())
print(f"   {'15 together':14}{k(min(tot)):>6}{k(statistics.median(tot)):>8}{k(max(tot)):>6}{k(mt):>7}"
      f"{mt / max(tot):9.2f}{mt / statistics.median(tot):12.2f}")
print(f"   Kurdistan Region (not surveyed by IHSA), map: {k(sum(cer(M[g]) for g in M if M[g].get('region') == 'Kurdistan Region') / 1e3)}")

if C:
    print("\n3. Same season, 2021: ESA WorldCereal 2021 winter cereals (inside the processed tiles) against IHSA 2021, thousand ha")
    print(f"   {'governorate':14}{'planted':>9}{'harvested':>11}{'ESA 2021':>10}{'ESA/harv':>10}")
    te = th = tp = 0
    for g in sorted(govs, key=lambda g: -off[(2021, g, "planted")]):
        e = C[g]["wc21"] / 1e3; h = off[(2021, g, "harvested")] / 1e3; pl = off[(2021, g, "planted")] / 1e3
        te += e; th += h; tp += pl
        print(f"   {g:14}{k(pl):>9}{k(h):>11}{k(e):>10}{e / h:10.2f}")
    print(f"   {'15 together':14}{k(tp):>9}{k(th):>11}{k(te):>10}{te / th:10.2f}")
