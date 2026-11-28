"""Sensitivity analysis for the Leak Index (issue: does the priority list survive different weights and thresholds?).

Reads data/processed/countries.json (the pipeline output, raw leaks in pp / years), rebuilds the 0-100 scores and re-ranks
countries under alternative weightings, an alternative scaling and 1,000 random weightings, and re-assigns groups
under alternative thresholds. Compares each scenario with the published baseline.

Usage:  python scripts/sensitivity.py [processed_dir]
Writes: <processed_dir>/sensitivity.csv            one row per scenario
        <processed_dir>/sensitivity_top20.csv      how often each country stays in the top 20 under random weights
"""
import json
import os
import sys

import numpy as np
import pandas as pd

OUT = sys.argv[1] if len(sys.argv) > 1 else "data/processed"
LEAKS = ["access_leak", "retention_leak", "learning_leak"]
TOP = 20
SEED = 2026
N_RANDOM = 1000

with open(os.path.join(OUT, "countries.json"), encoding="utf-8") as f:
    c = pd.DataFrame(json.load(f)["rows"]).set_index("country")
minmax = (c[LEAKS] - c[LEAKS].min()) / (c[LEAKS].max() - c[LEAKS].min()) * 100
pctrank = c[LEAKS].rank(pct=True) * 100  # alternative scaling: percentile rank, insensitive to outliers


def index(scores, w):
    w = np.asarray(w, dtype=float)
    return scores.values @ (w / w.sum())


def spearman(a, b):
    """Spearman rank correlation = Pearson correlation of average ranks (no scipy needed)."""
    return a.rank().corr(b.rank())


def ranks(values):
    return pd.Series(values, index=c.index).rank(ascending=False, method="min")


def group(retention_pp=25, access_pp=25, lays_years=7):
    losing = (c.retention_leak >= retention_pp) | (c.access_leak >= access_pp)
    low = c.lays < lays_years
    return pd.Series(np.select([losing & low, low, losing], ["Double leak", "Learning leak", "Enrolment leak"], "On track"),
                     index=c.index)


base_rank = ranks(index(minmax, [1, 1, 1]))
base_top = set(base_rank[base_rank <= TOP].index)
base_group = group()


def compare_rank(name, kind, r):
    top = set(r[r <= TOP].index)
    return {"scenario": name, "kind": kind, "top20_kept": len(top & base_top),
            "spearman": round(spearman(base_rank, r), 3),
            "max_rank_shift": int((r - base_rank).abs().max()), "groups_changed": 0,
            "double_leak_n": int((base_group == "Double leak").sum())}


rows = []
WEIGHTS = {
    "Baseline: equal weights (1/3 each)": [1, 1, 1],
    "Learning-heavy (0.25 / 0.25 / 0.50)": [0.25, 0.25, 0.5],
    "Retention-heavy (0.25 / 0.50 / 0.25)": [0.25, 0.5, 0.25],
    "Access-heavy (0.50 / 0.25 / 0.25)": [0.5, 0.25, 0.25],
    "Learning + retention only (0 / 0.5 / 0.5)": [0, 1, 1],
    "Drop learning (0.5 / 0.5 / 0)": [1, 1, 0],
    "Drop retention (0.5 / 0 / 0.5)": [1, 0, 1],
}
for name, w in WEIGHTS.items():
    rows.append(compare_rank(name, "weights (access / retention / learning)", ranks(index(minmax, w))))
rows.append(compare_rank("Percentile-rank scaling, equal weights", "scaling", ranks(index(pctrank, [1, 1, 1]))))

rng = np.random.default_rng(SEED)
in_top = pd.Series(0, index=c.index)
kept, rhos = [], []
for w in rng.dirichlet([1, 1, 1], N_RANDOM):
    r = ranks(index(minmax, w))
    top = r <= TOP
    in_top += top
    kept.append(len(set(r[top].index) & base_top))
    rhos.append(spearman(base_rank, r))
rows.append({"scenario": f"{N_RANDOM} random weightings (median)", "kind": "random weights",
             "top20_kept": int(np.median(kept)), "spearman": round(float(np.median(rhos)), 3),
             "max_rank_shift": None, "groups_changed": 0, "double_leak_n": int((base_group == "Double leak").sum())})
rows.append({"scenario": f"{N_RANDOM} random weightings (worst 5%)", "kind": "random weights",
             "top20_kept": int(np.percentile(kept, 5)), "spearman": round(float(np.percentile(rhos, 5)), 3),
             "max_rank_shift": None, "groups_changed": 0, "double_leak_n": int((base_group == "Double leak").sum())})

for pp in (20, 25, 30):
    for yrs in (6, 7, 8):
        g = group(pp, pp, yrs)
        rows.append({"scenario": f"Thresholds: leak >= {pp} pp, LAYS < {yrs}", "kind": "group thresholds",
                     "top20_kept": None, "spearman": None, "max_rank_shift": None,
                     "groups_changed": int((g != base_group).sum()), "double_leak_n": int((g == "Double leak").sum())})

res = pd.DataFrame(rows)
res.to_csv(os.path.join(OUT, "sensitivity.csv"), index=False)

stay = pd.DataFrame({"country": c.index, "baseline_rank": base_rank.astype(int).values,
                     "share_of_runs_in_top20": (in_top / N_RANDOM).round(3).values})
stay = stay.sort_values(["share_of_runs_in_top20", "baseline_rank"], ascending=[False, True])
stay = stay[(stay.share_of_runs_in_top20 > 0) | (stay.baseline_rank <= TOP)]
stay.to_csv(os.path.join(OUT, "sensitivity_top20.csv"), index=False)

pd.set_option("display.width", 200)
print(res.to_string(index=False))
always = stay[stay.share_of_runs_in_top20 >= 0.95]
print(f"\nIn the top 20 in at least 95% of random weightings: {len(always)} countries")
print(", ".join(always.country))
