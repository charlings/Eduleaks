# EduLeaks

**Where education resources leak, and how to stop it.**
10Alytics Global Data Hackathon 2026 · Education Track · SDG 4 & SDG 12

[![CI](https://github.com/charlings/eduleaks/actions/workflows/ci.yml/badge.svg)](https://github.com/charlings/eduleaks/actions/workflows/ci.yml)
[![Publish report](https://github.com/charlings/eduleaks/actions/workflows/pages.yml/badge.svg)](https://github.com/charlings/eduleaks/actions/workflows/pages.yml)

| | |
|---|---|
| **Interactive dashboard** | https://claude.ai/artifact/SEHE9foz7TyEgRKGSTWCr5 |
| **Report (notebook)** | https://charlings.github.io/eduleaks/ |
| **Pitch deck** | https://claude.ai/artifact/8ZojAdBK2a6EWfYdQSQUx9 · script: [docs/pitch/script.md](docs/pitch/script.md) |

## The problem

257.0M children and youth were out of school in 2019. Sub-Saharan Africa holds 39.8% of them and is the only region where the number is rising again (+14.6M since 2010). Many children who are in school learn little: 4.31 learning-adjusted years of school in low-income countries against 10.81 in high-income ones. Money spent on classrooms, textbooks and devices is wasted when children leave before secondary school or attend without learning.

## The insight

Drop-off and poor learning happen in the same places: across 110 countries, the primary-to-secondary drop-off correlates at **−0.81** with learning-adjusted years of school. Those countries lose education resources twice.

## The solution: the Leak Index

| Leak | Measures | Formula |
|---|---|---|
| Access | Children who never enrol | 100 − primary net enrolment |
| Retention | Children lost before secondary | primary − secondary net enrolment |
| Learning | Children in school who learn little | best country's LAYS − country's LAYS |

Each leak is scaled 0–100; the index is their equal-weighted mean. Countries fall into four groups, each with its own SDG 12 response:

- **Double leak** (37 countries): fix retention first; shared, reusable materials; sustainability inside foundational literacy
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

- Nigeria has no out-of-school or secondary enrolment figures in these datasets, so it cannot be scored.
- 20 countries' 2020 LAYS equal their 2018 values, suggesting they were carried forward.
- The no-formal-education series changes source after 2010.
- Enrolment years differ by country (2010–2021); out-of-school data ends in 2019, so COVID-19 is not covered.
- Thresholds (25 points, 7 years, 5-point gender gap) are judgement calls, tested in `docs/analysis/sensitivity.md`.

Map shapes: Natural Earth 1:110m via the `world-atlas` package (public domain).
