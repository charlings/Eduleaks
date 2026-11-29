# Ja's tasks and prompts (@JaOnwude)

Each task is also a GitHub issue assigned to you (see the Issues tab, filtered by your name). The prompts below are the same as in the issues.

## Validate the pipeline against the raw data
*M2 · Analysis & evidence · Validation, sensitivity, tests, evidence (16:00 WAT).* · branch `ja/validate-pipeline`

Prove the numbers are right before anyone presents them.

```text
I'm on team 3Pods, building EduLeaks, in the 10Alytics Global Data Hackathon 2026 (Education Track, SDG 4 and SDG 12).
The brief: analyse basic-education access, learning quality (Learning-Adjusted Years of Schooling, LAYS), out-of-school
populations and gender parity, and build insights or decision-support tools that cut educational resource waste,
improve primary-to-secondary retention, and show where sustainability curricula and reusable learning materials
would have the most impact for SDG 12 (responsible consumption and production).

Our solution is the Leak Index. For 110 countries we measure three leaks:
- access leak = 100 - primary net enrolment rate (percentage points)
- retention leak = primary - secondary net enrolment rate (percentage points)
- learning leak = best country's LAYS (Singapore, 12.81 in 2020) - the country's LAYS (years)
Each is scaled 0-100 across countries; the index is their equal-weighted mean. Countries fall into four groups:
Double leak (retention or access leak >= 25 pp AND LAYS < 7), Learning leak (LAYS < 7 only),
Enrolment leak (losing children only), On track. 37 countries are Double leak, mostly in Sub-Saharan Africa.
Key facts: 257.0M children out of school in 2019 (-31.5% vs 2000); Sub-Saharan Africa holds 39.8% and added 14.6M
since 2010; drop-off and LAYS correlate at -0.81; LAYS 4.31 (low income) vs 10.81 (high income).

Repo: github.com/charlings/eduleaks. Pipeline: scripts/build.py (reads data/raw/*.csv, writes data/processed/).
Country table: data/processed/leak_index_countries.csv. Notebook: notebooks/eduleaks.ipynb. Tests: tests/.

My task:
Help me design and run a validation of our pipeline. Give me Python (pandas) that, for 10 countries I name, recomputes primary and secondary net enrolment, LAYS and the three leaks directly from the raw CSVs (out_of_school_children.csv, learning_adjusted_years.csv, gender_edu_gap.csv, basic_edu_share.csv) and compares them with leak_index_countries.csv, printing any difference over 0.1. Then help me structure docs/analysis/validation.md: method, results table, mismatches and their causes, data-quality caveats.

Rules for your answer: AI help is allowed, but originality is scored, so give me material I can rewrite in my own
words, flag anything you are unsure of, and never invent numbers or sources: every figure must come from our data
or from a source with a working link that I can open and check.
```

## Sensitivity analysis: does the priority list survive different weights and thresholds?
*M2 · Analysis & evidence · Validation, sensitivity, tests, evidence (16:00 WAT).* · branch `ja/sensitivity`

Answer the judges' obvious question: *why these weights and thresholds?* Show the ranking is robust.

```text
I'm on team 3Pods, building EduLeaks, in the 10Alytics Global Data Hackathon 2026 (Education Track, SDG 4 and SDG 12).
The brief: analyse basic-education access, learning quality (Learning-Adjusted Years of Schooling, LAYS), out-of-school
populations and gender parity, and build insights or decision-support tools that cut educational resource waste,
improve primary-to-secondary retention, and show where sustainability curricula and reusable learning materials
would have the most impact for SDG 12 (responsible consumption and production).

Our solution is the Leak Index. For 110 countries we measure three leaks:
- access leak = 100 - primary net enrolment rate (percentage points)
- retention leak = primary - secondary net enrolment rate (percentage points)
- learning leak = best country's LAYS (Singapore, 12.81 in 2020) - the country's LAYS (years)
Each is scaled 0-100 across countries; the index is their equal-weighted mean. Countries fall into four groups:
Double leak (retention or access leak >= 25 pp AND LAYS < 7), Learning leak (LAYS < 7 only),
Enrolment leak (losing children only), On track. 37 countries are Double leak, mostly in Sub-Saharan Africa.
Key facts: 257.0M children out of school in 2019 (-31.5% vs 2000); Sub-Saharan Africa holds 39.8% and added 14.6M
since 2010; drop-off and LAYS correlate at -0.81; LAYS 4.31 (low income) vs 10.81 (high income).

Repo: github.com/charlings/eduleaks. Pipeline: scripts/build.py (reads data/raw/*.csv, writes data/processed/).
Country table: data/processed/leak_index_countries.csv. Notebook: notebooks/eduleaks.ipynb. Tests: tests/.

My task:
Help me write scripts/sensitivity.py. It should load data/processed/leak_index_countries.csv, rebuild the 0-100 leak scores (access_leak, retention_leak, learning_leak are columns; scale each by min-max across countries), recompute the index under several weightings and the group rules under several thresholds, and report for each scenario: top-20 overlap with the baseline ranking, Spearman rank correlation, and number of countries that change group. Then help me write a short, honest interpretation for docs/analysis/sensitivity.md.

Rules for your answer: AI help is allowed, but originality is scored, so give me material I can rewrite in my own
words, flag anything you are unsure of, and never invent numbers or sources: every figure must come from our data
or from a source with a working link that I can open and check.
```

## Add tests for the Leak Index
*M2 · Analysis & evidence · Validation, sensitivity, tests, evidence (16:00 WAT).* · branch `ja/tests`

Make CI catch a broken number before it reaches the dashboard or the deck.

```text
I'm on team 3Pods, building EduLeaks, in the 10Alytics Global Data Hackathon 2026 (Education Track, SDG 4 and SDG 12).
The brief: analyse basic-education access, learning quality (Learning-Adjusted Years of Schooling, LAYS), out-of-school
populations and gender parity, and build insights or decision-support tools that cut educational resource waste,
improve primary-to-secondary retention, and show where sustainability curricula and reusable learning materials
would have the most impact for SDG 12 (responsible consumption and production).

Our solution is the Leak Index. For 110 countries we measure three leaks:
- access leak = 100 - primary net enrolment rate (percentage points)
- retention leak = primary - secondary net enrolment rate (percentage points)
- learning leak = best country's LAYS (Singapore, 12.81 in 2020) - the country's LAYS (years)
Each is scaled 0-100 across countries; the index is their equal-weighted mean. Countries fall into four groups:
Double leak (retention or access leak >= 25 pp AND LAYS < 7), Learning leak (LAYS < 7 only),
Enrolment leak (losing children only), On track. 37 countries are Double leak, mostly in Sub-Saharan Africa.
Key facts: 257.0M children out of school in 2019 (-31.5% vs 2000); Sub-Saharan Africa holds 39.8% and added 14.6M
since 2010; drop-off and LAYS correlate at -0.81; LAYS 4.31 (low income) vs 10.81 (high income).

Repo: github.com/charlings/eduleaks. Pipeline: scripts/build.py (reads data/raw/*.csv, writes data/processed/).
Country table: data/processed/leak_index_countries.csv. Notebook: notebooks/eduleaks.ipynb. Tests: tests/.

My task:
Suggest at least 8 pytest tests for our pipeline (scripts/build.py builds data/processed/countries.json with columns rank, country, code, region, group, leak_index, access_leak, retention_leak, learning_leak, lays, ...). Focus on tests that would catch a real mistake in the method or the data, explain what each protects against, and write them in the style of tests/test_pipeline.py.

Rules for your answer: AI help is allowed, but originality is scored, so give me material I can rewrite in my own
words, flag anything you are unsure of, and never invent numbers or sources: every figure must come from our data
or from a source with a working link that I can open and check.
```

## Fact-check every number in the deck and dashboard
*M3 · Deliverables · Dashboard v1.1, deck, case studies, QA, docs (20:00 WAT).* · branch `review only`

No wrong number reaches the judges.

```text
I'm on team 3Pods, building EduLeaks, in the 10Alytics Global Data Hackathon 2026 (Education Track, SDG 4 and SDG 12).
The brief: analyse basic-education access, learning quality (Learning-Adjusted Years of Schooling, LAYS), out-of-school
populations and gender parity, and build insights or decision-support tools that cut educational resource waste,
improve primary-to-secondary retention, and show where sustainability curricula and reusable learning materials
would have the most impact for SDG 12 (responsible consumption and production).

Our solution is the Leak Index. For 110 countries we measure three leaks:
- access leak = 100 - primary net enrolment rate (percentage points)
- retention leak = primary - secondary net enrolment rate (percentage points)
- learning leak = best country's LAYS (Singapore, 12.81 in 2020) - the country's LAYS (years)
Each is scaled 0-100 across countries; the index is their equal-weighted mean. Countries fall into four groups:
Double leak (retention or access leak >= 25 pp AND LAYS < 7), Learning leak (LAYS < 7 only),
Enrolment leak (losing children only), On track. 37 countries are Double leak, mostly in Sub-Saharan Africa.
Key facts: 257.0M children out of school in 2019 (-31.5% vs 2000); Sub-Saharan Africa holds 39.8% and added 14.6M
since 2010; drop-off and LAYS correlate at -0.81; LAYS 4.31 (low income) vs 10.81 (high income).

Repo: github.com/charlings/eduleaks. Pipeline: scripts/build.py (reads data/raw/*.csv, writes data/processed/).
Country table: data/processed/leak_index_countries.csv. Notebook: notebooks/eduleaks.ipynb. Tests: tests/.

My task:
Here is the text of our pitch deck / case study: {paste}. List every number and claim in it as a checklist so I can verify each one against our data (leak_index_countries.csv, oos_regions.json) or its cited source.

Rules for your answer: AI help is allowed, but originality is scored, so give me material I can rewrite in my own
words, flag anything you are unsure of, and never invent numbers or sources: every figure must come from our data
or from a source with a working link that I can open and check.
```

## Pitch rehearsal and Q&A prep (if shortlisted)
*M5 · Pitch (finalists) · Rehearsed 3-speaker pitch for 6 Dec, 7-9 PM WAT.* · branch `none`

If we make the top 10/12, deliver a sharp 3-speaker pitch on 6 Dec (7-9 PM).

```text
I'm on team 3Pods, building EduLeaks, in the 10Alytics Global Data Hackathon 2026 (Education Track, SDG 4 and SDG 12).
The brief: analyse basic-education access, learning quality (Learning-Adjusted Years of Schooling, LAYS), out-of-school
populations and gender parity, and build insights or decision-support tools that cut educational resource waste,
improve primary-to-secondary retention, and show where sustainability curricula and reusable learning materials
would have the most impact for SDG 12 (responsible consumption and production).

Our solution is the Leak Index. For 110 countries we measure three leaks:
- access leak = 100 - primary net enrolment rate (percentage points)
- retention leak = primary - secondary net enrolment rate (percentage points)
- learning leak = best country's LAYS (Singapore, 12.81 in 2020) - the country's LAYS (years)
Each is scaled 0-100 across countries; the index is their equal-weighted mean. Countries fall into four groups:
Double leak (retention or access leak >= 25 pp AND LAYS < 7), Learning leak (LAYS < 7 only),
Enrolment leak (losing children only), On track. 37 countries are Double leak, mostly in Sub-Saharan Africa.
Key facts: 257.0M children out of school in 2019 (-31.5% vs 2000); Sub-Saharan Africa holds 39.8% and added 14.6M
since 2010; drop-off and LAYS correlate at -0.81; LAYS 4.31 (low income) vs 10.81 (high income).

Repo: github.com/charlings/eduleaks. Pipeline: scripts/build.py (reads data/raw/*.csv, writes data/processed/).
Country table: data/processed/leak_index_countries.csv. Notebook: notebooks/eduleaks.ipynb. Tests: tests/.

My task:
List the 10 toughest questions hackathon judges could ask about EduLeaks (method, data gaps such as Nigeria missing, thresholds, feasibility, SDG 12 link, impact), and draft a concise, honest answer to each.

Rules for your answer: AI help is allowed, but originality is scored, so give me material I can rewrite in my own
words, flag anything you are unsure of, and never invent numbers or sources: every figure must come from our data
or from a source with a working link that I can open and check.
```
