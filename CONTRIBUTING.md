# How we work

Every change reaches `main` through a pull request (PR). Nobody pushes to `main` directly, so the history shows exactly who did what.

## The loop

1. **Pick your issue.** Issues tab → filter by your name. Each issue says what to do, what to deliver, and has a prompt you can use with your AI assistant.
2. **Make a branch** named `yourname/short-topic` (the issue suggests one):
   ```bash
   git checkout main && git pull
   git checkout -b ja/sensitivity
   ```
   No terminal? On GitHub, open a file → pencil icon → edit → "Create a new branch for this commit and start a pull request".
3. **Commit small and often**, with clear messages: `Add sensitivity analysis for weights`, `Fix LAYS year for Ghana`.
4. **Open a PR** into `main`. Fill in the template and write `Closes #<issue number>` so the issue closes when it merges.
5. **Get a review.** Request one teammate. CI must be green (Lint, Tests, Notebook runs, Dashboard check).
6. **Merge** once approved. Charles merges by default; anyone can merge their own PR once it's approved and green.

## Rules of thumb

- **Review someone else's PR at least once.** Reviews count as contributions too.
- **Numbers come from data.** Every figure in the dashboard, deck or docs must trace to `data/processed/` or to a cited source with a link.
- **Changed the method?** Run `python scripts/build.py`, commit the updated `data/processed/`, update the expected values in `tests/`, and say so in the PR.
- **Ran the notebook?** It rewrites `data/processed/`. Run `python scripts/build.py` afterwards so the committed files match the pipeline (CI checks this).
- **Using AI** is allowed by the hackathon, but originality is scored: rewrite in your own words and check every claim.
- **Found a bug?** Open an issue with the *Bug report* template.

## Checks run on every PR

| Check | What it does |
|---|---|
| Lint | `ruff check scripts tests` |
| Tests | rebuilds everything from `data/raw/` and checks the headline numbers and the committed outputs |
| Notebook runs | executes `notebooks/eduleaks.ipynb` top to bottom |
| Dashboard check | every script in `dashboard/index.html` parses, and the data ids it reads are still there |

On every merge to `main`, *Publish report* rebuilds the notebook as a web page on GitHub Pages.
