# External data

## nigeria_uis.csv

Nigeria's enrolment figures for the Nigeria spotlight on the dashboard, from the UNESCO Institute for Statistics (UIS). `scripts/build.py` turns them into `data/processed/nigeria_spotlight.json`.

- `use = score` rows are the inputs: 2020 out-of-school rates for primary, lower-secondary and upper-secondary age, from the UIS and GEM Report out-of-school model (published on VIEW, https://education-estimates.org/).
- `use = check` rows are cross-checks: the newer UIS modelled primary rate and the 2021 MICS household-survey rates.

Method:

- Primary enrolment = 100 − primary out-of-school rate (the UIS definition).
- Secondary enrolment = 100 − the average of the lower- and upper-secondary rates (each level lasts three years in Nigeria).
- Learning-adjusted years (5.04, 2020) come from `data/raw/learning_adjusted_years.csv`.
- Each leak is scaled with the same minimum and maximum as the Leak Index.

The source has no split by sex, so Nigeria has no gender flag.
