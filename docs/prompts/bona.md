# Bona's tasks and prompts (@DevBonavee)

Each task is also a GitHub issue assigned to you (see the Issues tab, filtered by your name). The prompts below are the same as in the issues.

## Evidence for each group's SDG 12 recommendations
*M2 · Analysis & evidence · Validation, sensitivity, tests, evidence (16:00 WAT).* · branch `bona/evidence`

Turn 'we suggest' into 'this has worked in X': back every recommendation with credible sources.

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
Help me find evidence for these interventions, grouped by our four groups: (1) Double leak: retention support at the end of primary (bursaries, school meals, girls'/boys' retention programmes), textbook-lending libraries and shared reusable classroom kits, foundational literacy with sustainability content; (2) Learning leak: structured lesson plans and teacher coaching, shared refurbished devices; (3) Enrolment leak: secondary places near home, transition support, second-chance/accelerated programmes; (4) On track: whole-school sustainability programmes. For each, list real studies or reports (organisation, year, finding, link) and say how strong the evidence is.

Rules for your answer: AI help is allowed, but originality is scored, so give me material I can rewrite in my own
words, flag anything you are unsure of, and never invent numbers or sources: every figure must come from our data
or from a source with a working link that I can open and check.
```

## Two country case studies: Chad and Lesotho
*M3 · Deliverables · Dashboard v1.1, deck, case studies, QA, docs (20:00 WAT).* · branch `bona/case-studies`

Give the pitch two human stories behind the charts.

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
Help me write a one-page case study for {country} for our pitch. From our data: {paste the country's row from data/processed/leak_index_countries.csv here}. Explain in plain language what the three leaks mean for children there, find 2-3 credible sources on why children leave school or learn little in {country} (with links), and describe what our group's recommended action would look like locally.

Rules for your answer: AI help is allowed, but originality is scored, so give me material I can rewrite in my own
words, flag anything you are unsure of, and never invent numbers or sources: every figure must come from our data
or from a source with a working link that I can open and check.
```

## Test the dashboard like a judge (laptop and phone)
*M3 · Deliverables · Dashboard v1.1, deck, case studies, QA, docs (20:00 WAT).* · branch `none (file bug issues)`

Find every problem before the judges do.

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
I'm testing a data dashboard like a hackathon judge would. Give me a test checklist for a single-page dashboard with: headline figures, two line charts, a scatter plot, a world map, a sortable priority table with a region filter, a country profile with a dropdown, a diverging bar chart, and a forecast chart with a slider. Cover laptop and phone, accessibility basics, and 'would a first-time reader understand this?'.

Rules for your answer: AI help is allowed, but originality is scored, so give me material I can rewrite in my own
words, flag anything you are unsure of, and never invent numbers or sources: every figure must come from our data
or from a source with a working link that I can open and check.
```

## Voting campaign kit (public voting opens 30 Nov)
*M4 · Submit · Everything merged, release v1.0, entry submitted (23:00 WAT).* · branch `bona/voting-kit`

Voting affects the ranking. Have everything ready to post the moment voting opens.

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
Write a voting campaign kit for our hackathon entry: LinkedIn post (long and short), 3 X posts, a WhatsApp/Telegram message, a 60-word explainer and 3 key-fact card texts. Tone: confident, warm, Nigerian/pan-African audience, no hype words. Leave [VOTING LINK] as a placeholder. Use only the key facts in the context.

Rules for your answer: AI help is allowed, but originality is scored, so give me material I can rewrite in my own
words, flag anything you are unsure of, and never invent numbers or sources: every figure must come from our data
or from a source with a working link that I can open and check.
```

## Polish the README and docs
*M3 · Deliverables · Dashboard v1.1, deck, case studies, QA, docs (20:00 WAT).* · branch `bona/docs`

A judge who opens the repo should understand the project in 60 seconds.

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
Help me rewrite the top of our README so a busy judge understands the project in 60 seconds: problem, key insight, solution (Leak Index and four groups), impact, links. Keep it under 250 words, plain English, no jargon.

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
