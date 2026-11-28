"""Governorate tables of the IHSA (Iraq statistics authority) wheat and barley reports, from PDF text
(pdftotext -layout). Every report 2016-2025 has the same order of governorate tables, each ending in a Total
row: wheat by governorate, wheat rain-fed, wheat irrigated, barley by governorate, barley rain-fed, barley
irrigated. Columns are read from the right, because an empty cell in the PDF drops a number on the left
(yield or %), never on the right. Areas in Iraqi donum (2,500 m2), production in tonnes.

python parse_ihsa_pdf.py <year> <text file> [<year> <text file> ...] > data/ihsa_wheat_barley.csv

Each text file is the report's PDF converted with: pdftotext -layout <report.pdf> <report.txt>
(poppler-utils; tested with pdftotext 24). The year is the harvest year in the report's title.
Every governorate table is checked against its own Total row before anything is written."""
import csv, re, sys

NAMES = {"Ninevah": "Nineveh", "Ninawa": "Nineveh", "Nineveh": "Nineveh", "Kirkuk": "Kirkuk", "Diala": "Diyala",
         "Diyala": "Diyala", "AL-Anbar": "Anbar", "Al-Anbar": "Anbar", "Anbar": "Anbar", "Baghdad": "Baghdad",
         "Babylon": "Babil", "Babil": "Babil", "Karbala": "Karbala", "Kerbala": "Karbala", "Wasit": "Wasit",
         "Salah-Aldeen": "Salah ad-Din", "Al-Najaf": "Najaf", "Najaf": "Najaf", "Al-Qadisiya": "Qadisiyah",
         "Qadisiya": "Qadisiyah", "Al-Muthnna": "Muthanna", "Al-Muthanna": "Muthanna", "Muthanna": "Muthanna",
         "Thi-Qar": "Dhi Qar", "Thi Qar": "Dhi Qar", "Dhi Qar": "Dhi Qar", "Maysan": "Maysan", "Missan": "Maysan",
         "Al-Basra": "Basra", "Basrah": "Basra", "Basra": "Basra", "Total": "Total"}
ROW = re.compile(r"\s*(" + "|".join(sorted(map(re.escape, NAMES), key=len, reverse=True)) + r")\s")


def blocks(txt):
    out, cur = [], None
    for ln in re.sub("[‪-‮]", "", txt).splitlines():
        m = ROW.match(ln)
        if not m:
            if cur: out.append(cur); cur = None
            continue
        nums = [0.0 if x == "-" else float(x.replace(",", ""))       # a lone "-" is the reports' zero
                for x in re.findall(r"-?\d[\d,]*\.?\d*|(?<!\S)-(?!\S)", ln[m.end():])]
        cur = cur or []
        cur.append((NAMES[m.group(1)], nums))
    if cur: out.append(cur)
    return [b for b in out if len(b) >= 3 and b[-1][0] == "Total"]


def parse(txt):
    b = blocks(txt)
    wheat, barley = b[0], b[3]
    fodder = len(barley[-1][1]) >= 8                   # Total row: 8 numbers with the green-fodder column, 7 without
    W = {g: {"planted": n[-1], "harvested": n[-2], "damaged": n[-3], "production_t": n[-4]} for g, n in wheat}
    B = {g: dict(planted=n[-1], harvested=n[-2], **({"damaged": n[-3], "fodder": n[-4], "production_t": n[-5]} if fodder
                                                     else {"damaged": n[-3], "production_t": n[-4]})) for g, n in barley}
    for T in (W, B):                                   # every column adds up to its Total row
        for k in T["Total"]:
            s = sum(v[k] for g, v in T.items() if g != "Total")
            assert abs(s - T["Total"][k]) <= 2, (k, s, T["Total"][k])
    return {"wheat": W, "barley": B}


COLS = ["planted", "harvested", "damaged", "fodder", "production_t"]

if __name__ == "__main__":
    a = sys.argv[1:]
    w = csv.writer(sys.stdout, lineterminator="\n")
    w.writerow(["season_year", "crop", "governorate"] + [c if c == "production_t" else c + "_donum" for c in COLS])
    for y, f in zip(a[::2], a[1::2]):
        d = parse(open(f, encoding="utf-8").read())
        for crop in ("wheat", "barley"):
            for g, v in d[crop].items():
                if g != "Total":
                    w.writerow([y, crop, g] + [("" if c not in v else int(v[c])) for c in COLS])
