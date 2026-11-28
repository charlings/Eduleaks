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

**Previewing it locally:** run `python scripts/preview/serve.py` and open http://localhost:8000. The page loads the files in `data/processed/` and reloads itself when you save `index.html` or rebuild the data, so you can check a change without republishing. Filters, the slider and the selected country are kept in the URL, so they survive a reload. The preview uses a small stand-in for the claude.ai runtime (`scripts/preview/runtime.js`). It is close to the live dashboard but not identical: fonts, spacing and list styling differ a little, and it can't show sign-in or sharing problems. Use `--port 9000` if 8000 is taken.

**Public copy:** the claude.ai dashboard shows no data to visitors who aren't signed in (#29). So the Pages workflow also runs `python scripts/preview/serve.py --build site/dashboard` and publishes the same page at https://charlings.github.io/Eduleaks/dashboard/, which anyone can open. It rebuilds on every merge to `main`, so it always matches this file.

**Changing it:** edit `index.html` in a PR (CI checks that every script still parses). After merging, Charles republishes the live dashboard from this file and uploads any changed data files.
