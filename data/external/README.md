# External data

Data from outside the four hackathon datasets. None of it feeds the 110-country Leak Index, its groups or any published figure.

## nigeria_uis.csv: Nigeria spotlight

Nigeria has no secondary enrolment and no primary enrolment after 2010 in the hackathon data, so it is not in the 110-country index. `scripts/build.py` scores it separately into `data/processed/nigeria_spotlight.json`, using UNESCO Institute for Statistics (UIS) estimates:

- `use = score` rows are the inputs: the 2020 out-of-school rates for primary, lower-secondary and upper-secondary age from the UIS and GEM Report out-of-school model (2022 release, published on VIEW, https://education-estimates.org/).
- `use = check` rows are cross-checks only: the newer modelled primary rate and the 2021 MICS household-survey rates from the UIS SDG 4 country profile.

How the inputs map onto the index:

- UIS defines the out-of-school rate as the share of school-age children not enrolled at any level, so primary enrolment is taken as 100 minus the primary out-of-school rate.
- Secondary enrolment is 100 minus the average of the lower- and upper-secondary rates (each level lasts three years in Nigeria). This counts secondary-age children still in primary school as enrolled, so it can only make Nigeria's retention leak look smaller, never larger.
- Learning-adjusted years (5.04, 2020) come from the hackathon dataset as for every other country.
- Each leak is scaled with the same minimum and maximum as the 110 countries, so Nigeria's score is directly comparable and no other country's score or rank changes.

There is no sex breakdown in the source, so Nigeria has no gender flag.
