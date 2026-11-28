"""Tally the re-check of the northern field checks on the 27 Nov 2026 map.

Reads recheck_north_20261127.csv (one row per northern field of field_checks_log.md),
re-applies the scoring rule of README.md to the 27 Nov readings, checks that the
stored verdicts match, and prints the before/after tables.

    python recheck_north.py
"""
import csv
from collections import Counter
from pathlib import Path

ROWS = list(csv.DictReader(open(Path(__file__).with_name("recheck_north_20261127.csv"), newline="")))


def score(reality, conf, top):
    """README rule: cereal field Yes if confident >= 50%, Partly if top crop >= 50%, else No;
    not-cereal field Yes if confident < 50%."""
    if reality == "cereal":
        return "Yes" if conf >= 50 else ("Partly" if top >= 50 else "No")
    return "Yes" if conf < 50 else "No"


print("Northern fields in the log:", len(ROWS))
for cat, n in Counter(r["category"] for r in ROWS).most_common():
    print(f"  {cat}: {n}")

cmp_rows = [r for r in ROWS if r["category"] == "compared"]
for r in cmp_rows:
    assert score(r["reality"], float(r["confident_27nov_pct"]), float(r["topcrop_27nov_pct"])) == r["verdict_27nov_map"], r["field"]
print("Stored 27 Nov verdicts reproduce from the stored percentages:", len(cmp_rows))

order = ["Yes", "Partly", "No"]
for s in ("random", "late"):
    for reality in ("cereal", "not cereal"):
        T = [r for r in cmp_rows if r["set"] == s and r["reality"] == reality]
        if not T:
            continue
        old, new = Counter(r["verdict_7nov_map"] for r in T), Counter(r["verdict_27nov_map"] for r in T)
        print(f"\n{s} fields, {reality} ({len(T)}):")
        print("  7 Nov map : " + " · ".join(f"{k} {old[k]}" for k in order if k in old or reality == "cereal"))
        print("  27 Nov map: " + " · ".join(f"{k} {new[k]}" for k in order if k in new or reality == "cereal"))
        moves = Counter((r["verdict_7nov_map"], r["verdict_27nov_map"]) for r in T if r["verdict_7nov_map"] != r["verdict_27nov_map"])
        if moves:
            print("  changed   : " + " · ".join(f"{a}→{b} {n}" for (a, b), n in sorted(moves.items())))
