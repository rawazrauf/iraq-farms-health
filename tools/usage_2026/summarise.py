"""Totals of the 2025-26 WorldCereal runs from usage.csv (no network, standard library only).

python summarise.py [usage.csv] [sources.json]

usage.csv: one row per openEO job, written by tools/worldcereal_usage.ipynb (3 Dec 2026).
sources.json (optional): the published map's tile list (crops/2026/sources.json on R2, or in the
release zip crops_2026_20261203_0140.zip). With it, the finished jobs are split into the tiles in the
map and the tiles another run replaced.
Prints the tables of README.md.
"""
import csv
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "usage.csv"))))
src = json.load(open(sys.argv[2])) if len(sys.argv) > 2 else None


def num(r, col):
    try:
        return float(r[col])
    except (KeyError, ValueError):
        return 0.0


def totals(sel):
    return {"jobs": len(sel),
            "finished": sum(r["status"] == "finished" for r in sel),
            "failed": sum(r["status"] == "error" for r in sel),
            "credits": sum(num(r, "credits") for r in sel),
            "cpu_h": sum(num(r, "cpu [cpu-seconds]") for r in sel) / 3600,
            "mem_gbh": sum(num(r, "memory [mb-seconds]") for r in sel) / 1024 / 3600,
            "job_h": sum(num(r, "duration [seconds]") for r in sel) / 3600,
            "read_tb": sum(num(r, "network_received [b]") for r in sel) / 1e12,
            "in_gpx": sum(num(r, "input_pixel [mega-pixel]") for r in sel) / 1e3,
            "s1_gpx": sum(num(r, "orfeo_backscatter_input_pixels [count]") for r in sel) / 1e9,
            "compact_gb": sum(num(r, "compact_bytes") for r in sel) / 1e9,
            "first": min((r["created"] for r in sel), default=""),
            "last": max((r["updated"] for r in sel if r["updated"]), default="")}


def line(name, t):
    return (f"| {name} | {t['jobs']} | {t['finished']} | {t['failed']} | {t['credits']:,.0f} | {t['cpu_h']:,.0f} | "
            f"{t['mem_gbh']:,.0f} | {t['job_h']:,.0f} | {t['read_tb']:.1f} | {t['in_gpx']:,.0f} | {t['s1_gpx']:,.0f} | "
            f"{t['compact_gb']:.2f} | {t['first'][:10]} – {t['last'][:10]} |")


ran = [r for r in rows if r["status"] in ("finished", "error")]
never = [r for r in rows if r["status"] not in ("finished", "error")]
print(f"{len(rows)} jobs in usage.csv: {len(ran)} ran (finished or failed), {len(never)} never started "
      f"({sum(num(r, 'credits') for r in never):.0f} credits).\n")
print("| Run | Jobs that ran | Finished | Failed | Credits | CPU-hours | Memory GB-hours | Job hours | Data received (TB) | "
      "Input gigapixels | Sentinel-1 gigapixels | Compact GB | Dates (UTC) |")
print("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|")
for run in ("iraq_winter2026", "iraq_winter2026_north", "iraq_pilot_season_jun", "iraq_winter2026_extra"):
    sel = [r for r in ran if r["run"] == run]
    if sel:
        print(line(f"`{run}`", totals(sel)))
print(line("**All**", totals(ran)))

fin = [r for r in ran if r["status"] == "finished"]
if src:
    pub = {(v["run"], t) for t, v in src.items()}
    inmap = [r for r in fin if (r["run"], r["tile"]) in pub]
    replaced = [r for r in fin if (r["run"], r["tile"]) not in pub]
    failed = [r for r in ran if r["status"] == "error"]
    print("\n| Part | Jobs | Credits | CPU-hours | Data received (TB) | Input gigapixels | Compact GB |")
    print("|---|---:|---:|---:|---:|---:|---:|")
    for name, sel in (("Tiles in the published map", inmap), ("Finished, replaced by another run", replaced),
                      ("Failed jobs", failed)):
        t = totals(sel)
        print(f"| {name} | {t['jobs']} | {t['credits']:,.0f} | {t['cpu_h']:,.0f} | {t['read_tb']:.1f} | "
              f"{t['in_gpx']:,.0f} | {t['compact_gb']:.2f} |")


def med(xs):
    xs = sorted(xs)
    n = len(xs)
    return (xs[n // 2] + xs[(n - 1) // 2]) / 2 if n else float("nan")


print(f"\nPer finished job (median, min–max): credits {med([num(r, 'credits') for r in fin]):.0f} "
      f"({min(num(r, 'credits') for r in fin):.0f}–{max(num(r, 'credits') for r in fin):.0f}); "
      f"CPU-hours {med([num(r, 'cpu [cpu-seconds]') / 3600 for r in fin]):.1f}; "
      f"job hours {med([num(r, 'duration [seconds]') / 3600 for r in fin]):.1f} "
      f"(max {max(num(r, 'duration [seconds]') for r in fin) / 3600:.1f}); "
      f"received {med([num(r, 'network_received [b]') / 1e9 for r in fin]):.0f} GB; "
      f"CDSE cpu_utilization_ratio {med([num(r, 'cpu_utilization_ratio [fraction]') for r in fin]):.2f}; "
      f"largest executor {max(num(r, 'max_executor_memory [gb]') for r in fin):.1f} GB.")
t = totals(ran)
print(f"Credits per CPU-hour: {t['credits'] / t['cpu_h']:.2f}. Memory used / requested: "
      f"{t['mem_gbh'] / (sum(num(r, 'memory_requested [mb-seconds]') for r in ran) / 1024 / 3600):.2f}. "
      f"Stage failures {sum(num(r, 'total_stage_failures [count]') for r in ran):.0f}, "
      f"task failures {sum(num(r, 'total_task_failures [count]') for r in ran):.0f} (retried by Spark).")
