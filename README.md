<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/brand/eduleaks-wordmark.svg">
  <img alt="EduLeaks" src="docs/brand/eduleaks-wordmark-light-bg.svg" height="56">
</picture>

# EduLeaks

**Where education resources leak, and how to stop it.**
10Alytics Global Data Hackathon 2026 · Education Track · SDG 4 & SDG 12

[![CI](https://github.com/charlings/Eduleaks/actions/workflows/ci.yml/badge.svg)](https://github.com/charlings/Eduleaks/actions/workflows/ci.yml)
[![Publish report](https://github.com/charlings/Eduleaks/actions/workflows/pages.yml/badge.svg)](https://github.com/charlings/Eduleaks/actions/workflows/pages.yml)

| | |
|---|---|
| **Interactive dashboard** | https://charlings.github.io/Eduleaks/dashboard/ (opens for anyone, no sign-in) |
| **Report (notebook)** | https://charlings.github.io/Eduleaks/ |
| **Pitch deck** | PDF: [docs/pitch/eduleaks-deck.pdf](docs/pitch/eduleaks-deck.pdf) · script: [docs/pitch/script.md](docs/pitch/script.md) |

## In one minute

**The problem.** In 2019, 257.0M children and youth were out of school. Sub-Saharan Africa holds 39.8% of them and is the only region where the number rose between 2010 and 2019, by 14.6M. Many children in school learn little: 4.31 learning-adjusted years of school in low-income countries, against 10.81 in high-income ones. Classrooms, books and devices are wasted when children leave early or sit in class without learning.

**The insight.** Across 110 countries, the drop between primary and secondary enrolment correlates at **−0.81** with learning-adjusted years of school. The places losing children are the places where the children who stay learn least, so they lose education spending twice.

**The solution.** The Leak Index scores each country on three leaks (children who never enrol, children lost before secondary, and learning lost against the best performer) and sorts it into one of four groups, each with its own SDG 12 response. 37 countries are Double leaks, mostly in Sub-Saharan Africa. Every response is backed by sources in [docs/research/evidence.md](docs/research/evidence.md).

**The impact.** If Sub-Saharan Africa's 2010–2019 trend continues, about 122M children there will be out of school in 2030. If it cut its total each year as fast as South Asia did from 2000 to 2019, it would be about 77M, roughly 45M more children in school. The ranking holds when we change the weights and thresholds ([docs/analysis/sensitivity.md](docs/analysis/sensitivity.md)).

Two stories behind the numbers: [Chad](docs/case-studies/chad.md), where girls never reach secondary school, and [Lesotho](docs/case-studies/lesotho.md), where boys leave to herd.

## The Leak Index

| Leak | Measures | Formula |
|---|---|---|
| Access | Children who never enrol | 100 − primary net enrolment |
| Retention | Children lost before secondary | primary − secondary net enrolment |
| Learning | Children in school who learn little | best country's LAYS − country's LAYS |

Each leak is scaled 0–100; the index is their equal-weighted mean. Countries fall into four groups, each with its own SDG 12 response:

- **Double leak** (37 countries): fix retention first (or, in the 6 where more children never enrol than drop out, such as South Sudan and Liberia, get them into primary first); shared, reusable materials; sustainability inside foundational literacy
- **Learning leak** (7): teacher coaching, refurbished shared devices, circular-economy topics in core subjects
- **Enrolment leak** (3): secondary places, transition support, second-chance programmes
- **On track** (63): scale full sustainability curricula; send surplus materials to the worst leaks

## Team

| Member | Role |
|---|---|
| [@charlings](https://github.com/charlings) (Charles) | Lead engineer and pitch lead: repo, CI/CD, dashboard, deck, presentation |
| [@JaOnwude](https://github.com/JaOnwude) | Data analyst: validation, sensitivity analysis, tests, fact-checking |
| [@DevBonavee](https://github.com/DevBonavee) | Research, testing and outreach lead: evidence, case studies, QA, voting campaign, docs |

How we work: [CONTRIBUTING.md](CONTRIBUTING.md) · Roles and milestones: [docs/team.md](docs/team.md)

## Repository

```
data/raw/            the four hackathon datasets + world map shapes
data/processed/      pipeline outputs: leak_index_countries.csv and the dashboard's JSON files
scripts/build.py     the pipeline (every number in the dashboard comes from here)
notebooks/           eduleaks.ipynb: rebuilds everything with charts (published as the report)
dashboard/           source of the interactive dashboard
tests/               pytest checks run on every pull request
docs/                team plan, prompts, analysis, research, case studies, outreach, pitch
```

## Run it

```bash
pip install -r requirements.txt
python scripts/build.py            # rebuild data/processed from data/raw
pytest -q                          # check the numbers
jupyter notebook notebooks/eduleaks.ipynb
```

## Limitations

- Nigeria has no out-of-school or secondary enrolment figures in these datasets, so it is not in the index. The dashboard scores it separately from UNESCO (UIS) estimates on the same scales: 41.2, would rank 34th of 111, Double leak. See `data/external/README.md`.
- 20 countries' 2020 LAYS equal their 2018 values (11 of the 110 we score), suggesting they were carried forward.
- The no-formal-education series changes source after 2010.
- Enrolment years differ by country (2010–2019); out-of-school data ends in 2019, so COVID-19 is not covered.
- Thresholds (25 points, 7 years, 5-point gender gap) are judgement calls, tested in `docs/analysis/sensitivity.md`.

Map shapes: Natural Earth 1:110m via the `world-atlas` package (public domain).
