"""Coverage figure for the 2025-26 crop map (publish of 3 Dec 2026).

Input: coverage_2026-12-03_data.json, exported in the browser from the live data:
  - tiles: index.json -> processed (237 footprints, with their run)
  - adm:   geoBoundaries IRQ ADM1 (simplified to 0.01 deg for drawing)
  - farm:  FTW field-confidence (prue_v1, ~460 m) >= 0.22 inside Iraq, counted per 4x4-pixel block (RLE, A=0 .. Q=16)
  - gap:   FTW farmland pixels (>= 0.22) in no processed tile (row, col on the 460 m grid)
"""
import json, re
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon as MPoly, Patch
from matplotlib.lines import Line2D

d = json.load(open("coverage_2026-12-03_data.json"))
g = d["grid"]
X0, Y0, res, F, cw, ch = g["X0"], g["Y0"], g["res"], g["F"], g["cw"], g["ch"]

# farmland density (coarse grid)
vals = []
for n, c in re.findall(r"(\d*)([A-Q])", d["farm"]):
    vals += [ord(c) - 65] * (int(n) if n else 1)
farm = np.array(vals, float).reshape(ch, cw) / 16.0
assert farm.size == cw * ch

RUNS = [  # run, label, face, edge
    ("iraq_winter2026", "Main run (WorldCereal calendar season)", "#d7e3ef", "#5b7fa6"),
    ("iraq_winter2026_north", "North run (1 Nov 2025 – 30 Jun 2026 or later)", "#d9ece6", "#3f8f7a"),
    ("iraq_pilot_season_jun", "Season pilot (north season)", "#e6dcef", "#7a5a9e"),
    ("iraq_winter2026_extra", "Extra tiles from the coverage review (Dec 2026)", "#fbe0c8", "#c8641e"),
]
count = {r: sum(t["r"] == r for t in d["tiles"]) for r, *_ in RUNS}

lat0 = 33.3
fig, ax = plt.subplots(figsize=(9.2, 9.6), dpi=160)
ax.set_aspect(1 / np.cos(np.radians(lat0)))

# tiles: main/north/pilot first, extras on top
for run, label, face, edge in RUNS:
    for t in d["tiles"]:
        if t["r"] != run:
            continue
        ax.add_patch(MPoly(t["g"], closed=True, facecolor=face, edgecolor=edge,
                           lw=0.9 if run.endswith("extra") else 0.45, alpha=0.95,
                           zorder=3 if run.endswith("extra") else 2))

# farmland density on top of tile fills
ext = [X0, X0 + cw * F * res, Y0 - ch * F * res, Y0]
rgba = np.zeros((ch, cw, 4))
rgba[..., :3] = np.array([0.23, 0.48, 0.20])
rgba[..., 3] = np.clip(farm * 1.15, 0, 0.85)
ax.imshow(rgba, extent=ext, origin="upper", interpolation="nearest", zorder=4)

# governorates and national outline
for a in d["adm"]:
    for poly in a["p"]:
        for ring in poly:
            xs, ys = zip(*ring)
            ax.plot(xs, ys, color="#7d7468", lw=0.5, zorder=5)

# farmland in no tile
if d["gap"]:
    gp = np.array(d["gap"], float)
    ax.scatter(X0 + (gp[:, 1] + 0.5) * res, Y0 - (gp[:, 0] + 0.5) * res, s=2.2, c="#c62828",
               lw=0, zorder=6)

ax.set_xlim(38.6, 48.8)
ax.set_ylim(28.9, 37.55)
ax.set_xticks(range(39, 49)); ax.set_yticks(range(29, 38))
ax.set_xticklabels([f"{x}°E" for x in range(39, 49)], fontsize=7, color="#555")
ax.set_yticklabels([f"{y}°N" for y in range(29, 38)], fontsize=7, color="#555")
ax.tick_params(length=2, color="#999")
for s in ax.spines.values():
    s.set_color("#bbb")
ax.axhline(34.8, color="#3f8f7a", lw=0.6, ls=(0, (4, 3)), zorder=1)
ax.text(38.7, 34.83, "34.8°N", fontsize=6.5, color="#3f8f7a", va="bottom")

total_tiles = len(d["tiles"])
handles = [Patch(facecolor=f, edgecolor=e, lw=0.8, label=f"{lab}: {count[r]} tiles") for r, lab, f, e in RUNS]
handles += [Patch(facecolor=(0.23, 0.48, 0.20, 0.6), edgecolor="none",
                  label="Farmland (Fields of the World, confidence ≥ 0.22)"),
            Line2D([], [], marker="o", ls="", ms=3.5, mfc="#c62828", mec="none",
                   label="Farmland in no processed tile: 395 km² (0.3%)")]
ax.legend(handles=handles, loc="lower left", fontsize=7.4, frameon=True, framealpha=0.94,
          edgecolor="#ccc", borderpad=0.8)

ax.set_title("Iraq crop map 2025-26: processed WorldCereal tiles", fontsize=12.5, loc="left", pad=22,
             color="#14261B", fontweight="bold")
ax.text(0, 1.012, f"{total_tiles} tiles, published 3 Dec 2026. 99.7% of Iraq's farmland (FTW) lies inside a processed tile.",
        transform=ax.transAxes, fontsize=8.2, color="#444", va="bottom")
ax.text(0, -0.045,
         "Tiles: data.iraqfarmshealth.com/crops/2026/index.json (footprints; overlapping tiles are counted once). "
         "Farmland: Fields of the World field-confidence map (~460 m).\n"
         "Boundaries: geoBoundaries IRQ ADM1. Check method: validation/coverage/README.md. iraqfarmshealth.com",
         fontsize=6.3, color="#666", va="top", transform=ax.transAxes)
fig.savefig("coverage_2026-12-03.png", bbox_inches="tight", facecolor="white")
print("ok", count)
