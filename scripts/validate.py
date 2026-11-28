"""Independent check of scripts/build.py (issue: Validate the pipeline against the raw data).

Recomputes every Leak Index input from data/raw/*.csv with separately written code (plain loops over the
raw rows, no shared helpers with build.py) and compares the result with data/processed/leak_index_countries.csv.

Usage:  python scripts/validate.py [raw_dir] [processed_csv]
Prints the 10 hand-picked countries in full, then a mismatch count over all 110 countries.
Exit code 1 if any value differs by more than TOL.
"""
import csv
import sys
from collections import defaultdict

RAW = sys.argv[1] if len(sys.argv) > 1 else "data/raw"
PROCESSED = sys.argv[2] if len(sys.argv) > 2 else "data/processed/leak_index_countries.csv"
TOL = 0.1  # processed values are rounded to 1 decimal place (LAYS to 2)

SAMPLE = ["South Sudan", "Niger", "Ethiopia", "Ghana", "South Africa",  # Sub-Saharan Africa
          "Pakistan", "India",                                          # Asia
          "Guatemala", "Brazil", "Paraguay"]                            # Latin America


def num(x):
    return float(x) if x not in ("", None) else None


def read(name):
    with open(f"{RAW}/{name}", newline="", encoding="utf-8") as f:
        r = csv.reader(f)
        next(r)
        return [row for row in r]


def country_code(code):
    return len(code) == 3 or code == "OWID_KOS"


# --- enrolment: latest year >= 2010 with all four primary/secondary rates present ---
# columns: Entity, Code, Year, ter_f, ter_m, sec_m, sec_f, pri_f, pri_m
enrol = {}
for ent, code, year, _tf, _tm, sec_m, sec_f, pri_f, pri_m in read("gender_edu_gap.csv"):
    vals = [num(v) for v in (pri_f, pri_m, sec_f, sec_m)]
    if not country_code(code) or int(year) < 2010 or None in vals:
        continue
    if code not in enrol or int(year) > enrol[code]["year"]:
        enrol[code] = {"country": ent, "year": int(year), "pri": (vals[0] + vals[1]) / 2, "sec": (vals[2] + vals[3]) / 2}

# --- LAYS: latest available year; frontier = highest 2020 value ---
lays_by_year = defaultdict(dict)
for ent, code, year, v in read("learning_adjusted_years.csv"):
    if country_code(code):
        lays_by_year[code][int(year)] = float(v)
lays_latest = {c: d[max(d)] for c, d in lays_by_year.items()}
frontier = max(d[2020] for d in lays_by_year.values() if 2020 in d)

# --- leaks for every country that has both enrolment and LAYS ---
rec = {}
for code, e in enrol.items():
    if code not in lays_latest:
        continue
    rec[code] = {"country": e["country"], "primary_ner": e["pri"], "secondary_ner": e["sec"],
                 "access_leak": max(0.0, 100 - e["pri"]), "retention_leak": max(0.0, e["pri"] - e["sec"]),
                 "learning_leak": max(0.0, frontier - lays_latest[code]), "lays": lays_latest[code]}

for k in ("access_leak", "retention_leak", "learning_leak"):
    lo, hi = min(r[k] for r in rec.values()), max(r[k] for r in rec.values())
    for r in rec.values():
        r[k + "_score"] = (r[k] - lo) / (hi - lo) * 100
for r in rec.values():
    r["leak_index"] = (r["access_leak_score"] + r["retention_leak_score"] + r["learning_leak_score"]) / 3
    losing = r["retention_leak"] >= 25 or r["access_leak"] >= 25
    low = r["lays"] < 7
    r["group"] = "Double leak" if losing and low else "Learning leak" if low else "Enrolment leak" if losing else "On track"

# --- compare ---
with open(PROCESSED, newline="", encoding="utf-8") as f:
    published = {row["code"]: row for row in csv.DictReader(f)}

FIELDS = ["primary_ner", "secondary_ner", "lays", "access_leak", "retention_leak", "learning_leak", "leak_index"]
mismatches = []
missing = sorted(set(rec) ^ set(published))
for code, r in rec.items():
    p = published.get(code)
    if p is None:
        continue
    for k in FIELDS:
        if abs(r[k] - float(p[k])) > TOL:
            mismatches.append((r["country"], k, round(r[k], 3), p[k]))
    if r["group"] != p["group"]:
        mismatches.append((r["country"], "group", r["group"], p["group"]))

by_name = {r["country"]: r for r in rec.values()}
print(f"Frontier LAYS (2020): {frontier:.2f}")
print("country           | " + " | ".join(f"{k:>14}" for k in FIELDS) + " | group (ours / published)")
for name in SAMPLE:
    r = by_name[name]
    p = next(v for v in published.values() if v["country"] == name)
    cells = [f"{r[k]:6.2f} / {float(p[k]):5.2f}" for k in FIELDS]
    print(f"{name:17} | " + " | ".join(cells) + f" | {r['group']} / {p['group']}")

print(f"\nCountries recomputed: {len(rec)}; published: {len(published)}; in one list only: {missing or 'none'}")
print(f"Values differing by more than {TOL}: {len(mismatches)}")
for m in mismatches:
    print("  ", m)
sys.exit(1 if mismatches or missing else 0)
