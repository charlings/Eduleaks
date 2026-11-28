# Sensitivity: does the priority list survive different weights and thresholds?

Owner: @JaOnwude · Script: `scripts/sensitivity.py` · Outputs: `data/processed/sensitivity.csv`, `data/processed/sensitivity_top20.csv`

## Headline for the pitch

> **Whichever way we weight the three leaks, the same countries come out on top.** In seven alternative weightings and an outlier-proof scaling, 16–19 of today's top 20 stay in the top 20, and the full ranking correlates at 0.97 or more with the baseline. Across 1,000 random weightings, every one of today's top 20 stays in the top 20 in most runs. Central African Republic, Niger, Chad, Angola, Mauritania, Burkina Faso, Guinea and Tanzania do so in at least 99.8% of runs.

## What we tested

1. **Weights.** The baseline gives each leak a third. We tried learning-heavy, retention-heavy and access-heavy weightings (0.5 on one leak, 0.25 on the others), and dropped each leak in turn.
2. **Scaling.** Min-max scaling lets one extreme country (South Sudan's 64.8-point access leak) stretch the scale. Percentile ranks remove that effect.
3. **Random weights.** 1,000 weightings drawn uniformly over all possible combinations (Dirichlet(1,1,1), seed 2026). Some put almost all the weight on a single leak, so the "worst 5%" row is a deliberately harsh test.
4. **Group thresholds.** "Losing children" cut at 20, 25 or 30 percentage points; "low learning" cut at LAYS below 6, 7 or 8 years.

For each test we report:
- how many of the baseline top 20 stay in the top 20;
- the Spearman rank correlation with the baseline (1 = identical order);
- the largest rank change for any country;
- how many countries change group.

## Results

| Scenario | Top 20 kept | Spearman | Largest rank shift |
|---|---|---|---|
| Baseline: equal weights | 20 | 1.000 | 0 |
| Learning-heavy (0.25 / 0.25 / 0.50) | 19 | 0.998 | 7 |
| Retention-heavy (0.25 / 0.50 / 0.25) | 18 | 0.992 | 9 |
| Access-heavy (0.50 / 0.25 / 0.25) | 19 | 0.991 | 14 |
| Learning + retention only | 17 | 0.982 | 18 |
| Drop learning | 19 | 0.972 | 29 |
| Drop retention | 16 | 0.970 | 24 |
| Percentile-rank scaling | 17 | 0.985 | 20 |
| 1,000 random weightings: median | 18 | 0.985 | – |
| 1,000 random weightings: worst 5% | 14 | 0.916 | – |

| Threshold (losing children / low learning) | Countries changing group | Double-leak countries |
|---|---|---|
| ≥ 25 pp / LAYS < 7 (baseline) | 0 | 37 |
| ≥ 20 pp / LAYS < 7 | 4 | 41 |
| ≥ 30 pp / LAYS < 7 | 5 | 34 |
| ≥ 25 pp / LAYS < 6 | 15 | 28 |
| ≥ 25 pp / LAYS < 8 | 10 | 39 |
| ≥ 20 pp / LAYS < 6 · ≥ 30 pp / LAYS < 6 | 15 · 19 | 28 · 26 |
| ≥ 20 pp / LAYS < 8 · ≥ 30 pp / LAYS < 8 | 14 · 14 | 43 · 35 |

## Interpretation (honest version)

- **The ranking is robust; the weights are not doing the work.** Fixed alternatives never drop Spearman below 0.97, and the top 20 is almost unchanged. The three leaks largely move together (the drop-off and LAYS correlation is −0.81), so any sensible weighting finds the same countries.
- **Some individual ranks do move.** Removing one leak can move a mid-table country up to 29 places. Present the index as a ranking to prioritise from, not as a precise score.
- **The group labels depend mostly on the learning cut.** Moving the enrolment cut from 25 to 20 or 30 pp re-labels only 4–5 countries. Moving the LAYS cut from 7 to 6 re-labels 15, because 15 scored countries sit between 6 and 7 years (e.g. Guatemala 6.30, Honduras 6.13, Laos 6.25, Myanmar 6.79). We keep 7 because it is close to the lower-middle-income average (6.88 in 2020). The dashboard should say that countries just above or below 7 are borderline.
- **Sub-Saharan Africa dominates either way.** 19 of the baseline top 20 are in Sub-Saharan Africa; the other one is Pakistan.

## Limits

This tests choices *we* made (weights, scaling, cut-offs). It can't test the data's own gaps: 64 countries with LAYS can't be scored because they lack an enrolment pair (see `validation.md`).
