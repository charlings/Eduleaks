# Dashboard

`index.html` is the source of the interactive dashboard published at
https://claude.ai/artifact/SEHE9foz7TyEgRKGSTWCr5.

It reads six data files built by `scripts/build.py` (in `data/processed/`):

| Id on the page | File |
|---|---|
| `countries` | `countries.json` (the Leak Index table) |
| `oos` | `oos_regions.json` |
| `history` | `history.json` |
| `lays_income` | `lays_income.json` |
| `gender_regions` | `gender_regions.json` |
| `map` | `map.json` |

Headline figures, group counts and the 2030 outlook are worked out on the page itself (the `dash.calc` blocks at the top of the first script), so anyone can check them.

**Changing it:** edit `index.html` in a PR (CI checks that every script still parses). After merging, Charles republishes the live dashboard from this file and uploads any changed data files.
