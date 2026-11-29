**Owner:** @charlings, @JaOnwude, @DevBonavee  
**Branch:** `none`

## Goal
If we make the top 10/12, deliver a sharp 3-speaker pitch on 6 Dec (7-9 PM).

## What to do
- [ ] Two timed rehearsals.
- [ ] Each person prepares answers to 3 likely judge questions on their part.
- [ ] Update numbers or slides if anything changed.

## Deliverable
Final slides and a Q&A sheet in `docs/pitch/qa.md`.

## Done when
Two rehearsals done; everyone can answer questions on their part.

## How to submit
Open a pull request from your branch, write `Closes #<this issue number>` in it, and request a review from a teammate (see CONTRIBUTING.md). Review at least one teammate's PR too.

## Prompt to use with your AI assistant
Copy everything in the box, fill in any `{...}` parts, then work through the answer yourself.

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
