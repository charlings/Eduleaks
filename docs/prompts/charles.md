# Charles's tasks and prompts (@charlings)

Each task is also a GitHub issue assigned to you (see the Issues tab, filtered by your name). The prompts below are the same as in the issues.

## Protect main, enable Pages and confirm CI is green
*M1 · Setup · Repo protected, Pages on, everyone assigned (13:30 WAT).* · branch `none (settings only)`

Lock down the workflow so every change reaches `main` through a reviewed, tested pull request.

## Dashboard v1.1: EduLeaks branding, robustness note, QA fixes
*M3 · Deliverables · Dashboard v1.1, deck, case studies, QA, docs (20:00 WAT).* · branch `charles/dashboard-v1-1`

Ship the final dashboard with the team's findings in it.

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
Review this dashboard page code (paste dashboard/index.html) and suggest how to add a short robustness note under the Leak Index section based on this sensitivity result: {paste Ja's headline}. Keep the existing structure.

Rules for your answer: AI help is allowed, but originality is scored, so give me material I can rewrite in my own
words, flag anything you are unsure of, and never invent numbers or sources: every figure must come from our data
or from a source with a working link that I can open and check.
```

## Pitch deck and presentation script
*M3 · Deliverables · Dashboard v1.1, deck, case studies, QA, docs (20:00 WAT).* · branch `charles/deck`

A 10-slide deck and a 5-minute script that tell the EduLeaks story.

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
Help me structure a 10-slide, 5-minute hackathon pitch for EduLeaks, split across three speakers (lead/engineer, data analyst, research lead). For each slide give a headline that states the finding, what goes on the slide, and 2-3 sentences of script.

Rules for your answer: AI help is allowed, but originality is scored, so give me material I can rewrite in my own
words, flag anything you are unsure of, and never invent numbers or sources: every figure must come from our data
or from a source with a working link that I can open and check.
```

## Final submission
*M4 · Submit · Everything merged, release v1.0, entry submitted (23:00 WAT).* · branch `charles/release`

Submit a complete, consistent entry before the deadline, with time to spare.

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
