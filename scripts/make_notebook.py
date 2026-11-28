"""Builds and executes notebooks/eduleaks.ipynb from the pipeline in build.py.

Usage: python scripts/make_notebook.py scripts/build.py notebooks/eduleaks.ipynb notebooks
"""
import re
import sys

import nbformat
from nbclient import NotebookClient

src = open(sys.argv[1]).read()          # build.py
out = sys.argv[2]                        # notebook path
workdir = sys.argv[3]                    # folder holding data/ and out/

parts = re.split(r"\n# ---------- (.+?) ----------\n", src)
header, sections = parts[0], list(zip(parts[1::2], parts[2::2]))
doc = re.search(r'"""(.*?)"""', header, re.S).group(1).strip()
imports = re.search(r"import json.*?import pycountry_convert as pc\n", header, re.S).group(0)

md, code = nbformat.v4.new_markdown_cell, nbformat.v4.new_code_cell
cells = [
    md("# EduLeaks: where education leaks\n**10Alytics Global Data Hackathon 2026 · Education Track (SDG 4 & SDG 12)**\n\n"
       "This notebook rebuilds every number in the dashboard from the four hackathon datasets.\n\n```\n" + doc + "\n```"),
    code(imports + "import numpy as np\nimport matplotlib.pyplot as plt\n\n"
         "DATA, OUT = '../data/raw', '../data/processed'\nos.makedirs(OUT, exist_ok=True)\n"
         "CODE = '(see notebook)'\n" + re.search(r"def meta.*?print\(f\"\{name\}: \{len\(rows\)\} rows\"\)\n", header, re.S).group(0)),
]
for title, body in sections:
    cells.append(md(f"## {title[0].upper() + title[1:]}"))
    cells.append(code(body.strip()))

cells += [
    md("## Headline findings"),
    code("""w = r[r.region == 'World'].set_index('year').out_of_school / 1e6
ssa = r[r.region == 'Sub-Saharan Africa'].set_index('year').out_of_school / 1e6
sa = r[r.region == 'South Asia'].set_index('year').out_of_school / 1e6
low = li[(li.entity == 'Low-income countries') & (li.year == 2020)].lays.item()
high = li[(li.entity == 'High-income countries') & (li.year == 2020)].lays.item()
corr = full[['retention_leak', 'lays']].corr().iloc[0, 1]
print(f"Out of school, world 2019: {w[2019]:.1f}M ({(w[2019] / w[2000] - 1) * 100:+.1f}% vs 2000)")
print(f"Sub-Saharan Africa 2019: {ssa[2019]:.1f}M = {ssa[2019] / w[2019] * 100:.1f}% of world; +{ssa[2019] - ssa[2010]:.1f}M since 2010")
print(f"South Asia cut: {sa[2000] - sa[2019]:.1f}M since 2000 ({(1 - (sa[2019] / sa[2000]) ** (1 / 19)) * 100:.1f}% a year)")
print(f"LAYS 2020: low income {low:.2f} vs high income {high:.2f} -> gap {high - low:.1f} years")
print(f"Correlation, primary-to-secondary drop-off vs LAYS across {len(full)} countries: {corr:.2f}")
print(full.group.value_counts().to_string())"""),
    md("## The double leak: drop-off vs learning"),
    code("""colors = {'Double leak': '#c0392b', 'Learning leak': '#e69f00', 'Enrolment leak': '#0072b2', 'On track': '#009e73'}
fig, ax = plt.subplots(figsize=(8, 5.5))
for gname, d in full.groupby('group'):
    ax.scatter(d.retention_leak, d.lays, s=40, alpha=.85, label=gname, color=colors[gname])
for _, row in full.nsmallest(6, 'rank').iterrows():
    ax.annotate(row.country, (row.retention_leak, row.lays), fontsize=8, xytext=(4, 3), textcoords='offset points')
ax.axvline(25, ls='--', c='grey', lw=.8); ax.axhline(7, ls='--', c='grey', lw=.8)
ax.set_xlabel('Drop-off, primary to secondary net enrolment (pp)'); ax.set_ylabel('Learning-adjusted years of school')
ax.set_title(f'Where children drop out, those who stay learn less (r = {corr:.2f})'); ax.legend(frameon=False)
plt.show()"""),
    md("## Out-of-school children by region"),
    code("""fig, ax = plt.subplots(figsize=(8, 4.5))
for reg, d in r[r.region != 'World'].groupby('region'):
    ax.plot(d.year, d.out_of_school / 1e6, lw=3 if reg == 'Sub-Saharan Africa' else 1.4, label=reg)
ax.set_ylabel('Millions'); ax.set_title('Out-of-school children and youth, 1970-2019'); ax.legend(fontsize=8, frameon=False)
plt.show()"""),
    md("## 2030 outlook for Sub-Saharan Africa\nTrend = straight line fitted to 2010-2019, continued from the 2019 level. "
       "Scenario = the 2019 level cut by a constant yearly rate (South Asia's 2000-2019 pace)."),
    code("""fit = ssa.loc[2010:2019]
slope = np.polyfit(fit.index, fit.values, 1)[0]
rate = 1 - (sa[2019] / sa[2000]) ** (1 / 19)
years = np.arange(2019, 2031)
baseline = ssa[2019] + slope * (years - 2019)
scenario = ssa[2019] * (1 - rate) ** (years - 2019)
print(f"Trend slope: +{slope:.2f}M a year -> 2030: {baseline[-1]:.1f}M")
print(f"At South Asia's pace ({rate * 100:.1f}%/yr) -> 2030: {scenario[-1]:.1f}M; difference {baseline[-1] - scenario[-1]:.1f}M children")
fig, ax = plt.subplots(figsize=(8, 4.5))
ax.plot(ssa.loc[2000:].index, ssa.loc[2000:].values, lw=2.5, label='Actual')
ax.plot(years, baseline, ls='--', c='#c0392b', label='Trend continues')
ax.plot(years, scenario, c='#009e73', lw=2.5, label="At South Asia's pace")
ax.set_ylabel('Millions out of school'); ax.legend(frameon=False); plt.show()"""),
    md("## Priority list (top 20)"),
    code("full[['rank', 'country', 'region', 'group', 'gender_flag', 'leak_index', 'access_leak', 'retention_leak', 'lays']].head(20)"),
    md("## Export cleaned data"),
    code("full[cols].to_csv(f'{OUT}/leak_index_countries.csv', index=False)\nprint('saved leak_index_countries.csv')"),
]
nb = nbformat.v4.new_notebook(cells=cells, metadata={"kernelspec": {"name": "python3", "display_name": "Python 3", "language": "python"}})
NotebookClient(nb, timeout=180, resources={"metadata": {"path": workdir}}).execute()
nbformat.write(nb, out)
print("wrote", out)
