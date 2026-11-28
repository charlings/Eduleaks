# Validation: do the published numbers match the raw data?

Owner: @JaOnwude · Script: `scripts/validate.py` · Run: `python scripts/validate.py`

## Method

`scripts/validate.py` recomputes the Leak Index from the four raw CSVs without reusing any code from `scripts/build.py`. It reads the raw rows with Python's `csv` module, applies the documented rules again, and compares the results with `data/processed/leak_index_countries.csv`. The rules it reapplies:

- latest year from 2010 on with all four primary/secondary net enrolment rates;
- latest LAYS;
- frontier = highest 2020 LAYS;
- the three leaks, min-max scaling, the equal-weight mean, and the group rules.

A value counts as a mismatch if it differs by more than 0.1, because the processed file is rounded to one decimal place (LAYS to two).

Ten countries were picked to cover the regions and all four groups:

| Region | Countries |
|---|---|
| Sub-Saharan Africa | South Sudan, Niger, Ethiopia, Ghana, South Africa |
| Asia | Pakistan, India |
| Latin America | Guatemala, Brazil, Paraguay |

## Results: the 10 countries (recomputed / published)

| Country | Primary NER | Secondary NER | LAYS | Access leak | Retention leak | Learning leak | Leak Index | Group |
|---|---|---|---|---|---|---|---|---|
| South Sudan | 35.15 / 35.2 | 5.47 / 5.5 | 2.51 / 2.51 | 64.85 / 64.8 | 29.68 / 29.7 | 10.30 / 10.3 | 79.29 / 79.3 | Double leak ✓ |
| Niger | 65.05 / 65.0 | 20.01 / 20.0 | 2.68 / 2.68 | 34.95 / 35.0 | 45.03 / 45.0 | 10.13 / 10.1 | 70.39 / 70.4 | Double leak ✓ |
| Ethiopia | 84.59 / 84.6 | 30.81 / 30.8 | 4.35 / 4.35 | 15.41 / 15.4 | 53.78 / 53.8 | 8.46 / 8.5 | 58.53 / 58.5 | Double leak ✓ |
| Ghana | 86.17 / 86.2 | 57.26 / 57.3 | 5.96 / 5.96 | 13.83 / 13.8 | 28.91 / 28.9 | 6.85 / 6.9 | 40.62 / 40.6 | Double leak ✓ |
| South Africa | 87.01 / 87.0 | 71.97 / 72.0 | 5.60 / 5.60 | 12.99 / 13.0 | 15.04 / 15.0 | 7.21 / 7.2 | 35.02 / 35.0 | Learning leak ✓ |
| Pakistan | 67.37 / 67.4 | 37.28 / 37.3 | 5.08 / 5.08 | 32.63 / 32.6 | 30.09 / 30.1 | 7.73 / 7.7 | 53.92 / 53.9 | Double leak ✓ |
| India | 92.30 / 92.3 | 61.67 / 61.7 | 7.10 / 7.10 | 7.70 / 7.7 | 30.62 / 30.6 | 5.71 / 5.7 | 34.25 / 34.3 | Enrolment leak ✓ |
| Guatemala | 86.89 / 86.9 | 43.76 / 43.8 | 6.30 / 6.30 | 13.11 / 13.1 | 43.13 / 43.1 | 6.52 / 6.5 | 45.62 / 45.6 | Double leak ✓ |
| Brazil | 94.73 / 94.7 | 81.73 / 81.7 | 7.87 / 7.87 | 5.27 / 5.3 | 13.00 / 13.0 | 4.94 / 4.9 | 22.17 / 22.2 | On track ✓ |
| Paraguay | 87.20 / 87.2 | 65.89 / 65.9 | 6.98 / 6.98 | 12.80 / 12.8 | 21.31 / 21.3 | 5.84 / 5.8 | 33.02 / 33.0 | Learning leak ✓ |

**All 10 match.** The script also checks all 110 countries: the same 110 countries come out, with **0 values differing by more than 0.1** and **0 group differences**. The frontier is Singapore at 12.81 (2020). No country's LAYS is above it, so the `clip(lower=0)` on the learning leak never triggers.

## Headline numbers checked

| Claim | Check | Result |
|---|---|---|
| 257.0M out of school in 2019 | World, `oos_regions.json` | ✓ 257.04M |
| −31.5% vs 2000 | 375.36M → 257.04M | ✓ −31.5% |
| Sub-Saharan Africa holds 39.8% | 102.40 / 257.04 | ✓ |
| Sub-Saharan Africa +14.6M since 2010 | 87.8M → 102.4M | ✓ |
| Regions add up to the World total | sum of 7 WB regions, 2019 | ✓ 257.04M |
| Drop-off vs LAYS correlation −0.81 | `retention_leak` vs `lays`, 110 countries | ✓ −0.813 |
| LAYS 4.31 low income vs 10.81 high income | 2020 income groups | ✓ |
| 7-year cut ≈ lower-middle-income average | 2020 LMIC LAYS | ✓ 6.88 |
| 37 / 7 / 3 / 63 countries by group | `countries.json` | ✓ |

## Issues found (no bugs in `build.py`; three are wording or coverage risks)

1. **"The only region where the number is rising again" needs a time frame.** Sub-Saharan Africa is the only region that rose between 2010 and 2019 (+14.6M). But from 2018 to 2019, South Asia (92.79M → 93.45M), North America (0.71M → 0.81M) and the World total (256.72M → 257.04M) also ticked up. Suggested wording for the README and dashboard: *"the only region where the number rose between 2010 and 2019."*
2. **The index leaves out many low-learning countries, not just Nigeria.** 64 countries have LAYS but no primary-and-secondary enrolment pair from 2010 on, so they can't be scored. 24 of them have 2020 LAYS below 7, including Nigeria, DR Congo, Uganda, Bangladesh, Egypt, Malawi, Zambia, Madagascar, Afghanistan and Haiti. The 37 "Double leak" countries are therefore a lower bound. Say so in the pitch before a judge asks.
3. **Nigeria:** `gender_edu_gap.csv` has primary enrolment only up to 2010 and no secondary enrolment for any year, and `out_of_school_children.csv` has no Nigeria rows at all. Its 2020 LAYS (5.04) is a copy of 2018.
4. **Data years differ.** Every scored country uses 2020 LAYS, but enrolment years run from 2010 to 2019, and 13 countries rely on 2010–2012 enrolment (e.g. Angola 2010, Myanmar 2010, Nicaragua 2010, Sudan 2011, CAR 2012). Out-of-school figures are missing for Tanzania, Senegal and Pakistan. That doesn't affect the index, but those countries show no headcount on the dashboard.

5. **Two display quirks caused by rounding (dashboard, for Charles).** Labels and ranks are computed from unrounded values but shown rounded. Iran shows a secondary gender gap of 5.0 yet is labelled "Girls behind" (the rule is "> 5"), and Marshall Islands shows −5.0 labelled "Boys behind". Honduras and Lesotho both show a Leak Index of 46.5 but rank 27 and 28 (also Dominican Republic and Nauru at 32.0, Colombia and Malaysia at 21.6). Either show one more decimal place or add a note that ties are broken on unrounded values.

## Data-quality flags

- **LAYS carried forward:** 20 countries in the raw file have 2020 LAYS equal to 2018: Angola, Congo, Cyprus, DR Congo, Eswatini, Gabon, Guyana, Haiti, Honduras, Iran, Lesotho, Liberia, Madagascar, Nicaragua, Nigeria, Paraguay, South Sudan, Trinidad and Tobago, Yemen and Zimbabwe. 11 of them are in the scored panel (`lays_2018_eq_2020 = True`). Treat their "2020" learning as 2018 learning.
- **Retention leak is a snapshot, not a cohort.** Primary minus secondary net enrolment in the same year compares two different age groups. It approximates drop-off but doesn't track the same children.
- **Region labels:** Central America (e.g. Guatemala, Honduras) sits under "North America & Caribbean", and Turkey, Cyprus and the Caucasus under "Asia". That follows the continent mapping in `build.py`, so say "Latin America" carefully in the deck.
