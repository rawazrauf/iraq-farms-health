"""Crop-map classes inside Iraq's centre pivots, pixel by pixel.

Inputs (both frozen releases):
  crops.tif   iraq_crops_10m.tif from github.com/rawazrauf/iraq-farms-health release crops-2026-complete
  pivots.csv  iraq_pivots_20261215_1823.csv from github.com/rawazrauf/iraq_pivot_mapper release pivots-2026-first-pass

For each pivot, every 10 m crop-map pixel whose centre lies within RADIUS_FRAC of the pivot's radius
(default 0.9, which leaves out edge pixels that overlap corners and tracks) is counted as:
  wheat (codes 1, 101), barley (2, 102), doubtful cereal (201-204), other crop, no crop (24, 124),
  not cropland (0).

Writes:
  pivot_crop_shares_by_governorate.csv  pixel shares (%) and pivot counts by majority class, per governorate
  pivots_2026-12-15.json                one row per pivot for the /pivots/ page:
                                        [osm_id, lat, lon, radius_m, governorate, wheat %, barley %, pixels counted]

Usage: python3 pivot_crop_shares.py crops.tif pivots.csv [outdir] [radius_frac] [json_outdir]
  (the repo keeps the JSON in pivots/: python3 pivot_crop_shares.py crops.tif pivots.csv . 0.9 ../../pivots)
"""
import csv, json, math, os, sys
from collections import defaultdict
import numpy as np, rasterio
from rasterio.windows import from_bounds
from pyproj import Transformer

tif, pcsv = sys.argv[1], sys.argv[2]
outdir = sys.argv[3] if len(sys.argv) > 3 else "."
RADIUS_FRAC = float(sys.argv[4]) if len(sys.argv) > 4 else 0.9
KEYS = ["wheat", "barley", "doubtful", "other_crop", "no_crop", "not_cropland"]
GOV = lambda g: g.replace(" Governorate", "").replace("Al-", "").replace("Saladin", "Salah ad-Din")

def classify(v):
    c = {"wheat": np.isin(v, [1, 101]).sum(), "barley": np.isin(v, [2, 102]).sum(),
         "doubtful": ((v >= 201) & (v <= 204)).sum(), "no_crop": np.isin(v, [24, 124]).sum(),
         "not_cropland": (v == 0).sum()}
    c["other_crop"] = v.size - sum(c.values())
    return c

tr = Transformer.from_crs(4326, 3857, always_xy=True)
src = rasterio.open(tif)
G = defaultdict(lambda: defaultdict(int)); rows = []
for p in csv.DictReader(open(pcsv, encoding="utf-8")):
    lat, lon, r_m = float(p["lat"]), float(p["lon"]), float(p["radius_m"])
    x, y = tr.transform(lon, lat)
    R = r_m * RADIUS_FRAC / math.cos(math.radians(lat))        # metres on the ground -> Web Mercator units
    w = from_bounds(x - R, y - R, x + R, y + R, src.transform)
    a = src.read(1, window=w, boundless=True, fill_value=0)
    t = src.window_transform(w); yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    v = a[((t.c + (xx + .5) * t.a - x) ** 2 + (t.f + (yy + .5) * t.e - y) ** 2) <= R * R]
    if not v.size: continue
    c = classify(v); g = GOV(p["governorate"])
    G[g]["pivots"] += 1; G[g]["px"] += v.size; G[g]["maj_" + max(c, key=c.get)] += 1
    for k in KEYS: G[g][k] += int(c[k])
    rows.append([int(p["osm_id"]), round(lat, 6), round(lon, 6), round(r_m, 1), g,
                 round(100 * c["wheat"] / v.size, 1), round(100 * c["barley"] / v.size, 1), int(v.size)])

os.makedirs(outdir, exist_ok=True)
with open(os.path.join(outdir, "pivot_crop_shares_by_governorate.csv"), "w", newline="") as f:
    wr = csv.writer(f)
    wr.writerow(["governorate", "pivots", "pixels"] + [k + "_pct" for k in KEYS] + ["pivots_majority_" + k for k in KEYS])
    tot = defaultdict(int)
    for g, d in sorted(G.items(), key=lambda kv: -kv[1]["pivots"]):
        for k, v in d.items(): tot[k] += v
        wr.writerow([g, d["pivots"], d["px"]] + [round(100 * d[k] / d["px"], 1) for k in KEYS] + [d["maj_" + k] for k in KEYS])
    wr.writerow(["Iraq", tot["pivots"], tot["px"]] + [round(100 * tot[k] / tot["px"], 1) for k in KEYS] + [tot["maj_" + k] for k in KEYS])
json.dump({"source": {"pivots": "iraq_pivot_mapper release pivots-2026-first-pass (OSM, 2026-12-15T18:23:36Z)",
                      "crops": "iraq-farms-health release crops-2026-complete (iraq_crops_10m.tif)",
                      "radius_frac": RADIUS_FRAC},
           "fields": ["osm_id", "lat", "lon", "radius_m", "governorate", "wheat_pct", "barley_pct", "pixels"],
           "rows": rows}, open(os.path.join(sys.argv[5] if len(sys.argv) > 5 else outdir, "pivots_2026-12-15.json"), "w"), separators=(",", ":"))
print(len(rows), "pivots")
