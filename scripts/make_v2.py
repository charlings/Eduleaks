# ruff: noqa: E501  (long lines are inline CSS, SVG paths and exact-match HTML snippets)
"""Builds dashboard/v2/index.html: the EduLeaks dashboard restyled as a dark analytics app.

Same data sources, calculations, marks and wording as dashboard/index.html; only the look,
layout and navigation change. Usage: python scripts/make_v2.py .   (then commit dashboard/v2/index.html)
"""
import re
import sys
from pathlib import Path

ROOT = Path(sys.argv[1])
src = (ROOT / "dashboard/index.html").read_text()
mark = (ROOT / "docs/brand/eduleaks-mark.svg").read_text()
mark_inline = re.sub(r'<svg [^>]*>', '<svg viewBox="0 0 48 48" width="36" height="36" aria-hidden="true">', mark).replace('id="el-g"', 'id="ed-logo-g"').replace("url(#el-g)", "url(#ed-logo-g)")


def rep(s, old, new, count=1):
    assert s.count(old) == count, (old[:90], s.count(old))
    return s.replace(old, new)


def ico(path):
    return f'<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{path}</svg>'


ICONS = {
    "overview": '<rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/>',
    "trend": '<path d="M3 17l6-6 4 4 8-8"/><path d="M15 7h6v6"/>',
    "drop": '<path d="M12 3c-3.2 4.3-6 7.6-6 11a6 6 0 0 0 12 0c0-3.4-2.8-6.7-6-11z"/>',
    "list": '<path d="M8 6h13M8 12h13M8 18h13"/><circle cx="3.5" cy="6" r="1"/><circle cx="3.5" cy="12" r="1"/><circle cx="3.5" cy="18" r="1"/>',
    "flag": '<path d="M5 21V4"/><path d="M5 4h11l-2 4 2 4H5"/>',
    "pin": '<path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
    "scale": '<path d="M12 3v18M5 21h14"/><path d="M6 7l-3 7h6l-3-7zM18 7l-3 7h6l-3-7z"/><path d="M6 7h12"/>',
    "forecast": '<path d="M3 3v18h18"/><path d="M7 15l4-4 3 3 5-6"/><path d="M19 8v0"/>',
    "leaf": '<path d="M5 19c0-8 6-14 15-14 0 9-6 15-14 15"/><path d="M5 19l7-7"/>',
    "info": '<circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/>',
    "doc": '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h6"/>',
    "code": '<path d="M8 8l-4 4 4 4M16 8l4 4-4 4"/>',
    "slides": '<rect x="3" y="4" width="18" height="13" rx="2"/><path d="M8 21h8M12 17v4"/>',
    "download": '<path d="M12 4v11M7 10l5 5 5-5"/><path d="M5 20h14"/>',
    "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c.8-3.6 3.4-5.5 6.5-5.5s5.7 1.9 6.5 5.5"/><path d="M16 4.5a3.5 3.5 0 0 1 0 7M18.5 14.8c1.6.8 2.6 2.6 3 5.2"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.8 3 2.8 15 0 18M12 3c-2.8 3-2.8 15 0 18"/>',
    "book": '<path d="M3 5.5c3-1 6-1 9 1.5 3-2.5 6-2.5 9-1.5V19c-3-1-6-1-9 1.5C9 18 6 18 3 19z"/><path d="M12 7v13"/>',
    "link": '<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>',
}

CSS = """
/* ---------- EduLeaks v2: dark analytics theme ---------- */
html,body{margin:0;padding:0;background:#081028}
.ed-app{
  --ed-bg:#081028;--ed-panel:#0B1739;--ed-panel-2:#0F1E45;--ed-line:#343B4F;--ed-line-soft:#1E2A4F;
  --ed-fg:#FFFFFF;--ed-muted:#AEB9E1;--ed-dim:#7E89AC;--ed-purple:#CB3CFF;--ed-violet:#7F25FB;--ed-cyan:#00C2FF;
  --ed-green:#14CA74;--ed-red:#FF5A65;--ed-amber:#FDB52A;
  --color-bg:#0F1E45;--color-panel:var(--ed-panel);--color-fg:var(--ed-fg);--color-fg-muted:var(--ed-muted);
  --color-border-line:var(--ed-line);--color-ok:var(--ed-green);--color-warn:var(--ed-amber);--color-bad:var(--ed-red);
  --cds-text-secondary:var(--ed-muted);--cds-border:var(--ed-line);--cds-surface-popover:#0F1E45;
  --cds-shadow-popover:0 12px 32px rgba(1,5,20,.6);--cds-chart-grid:var(--ed-line-soft);--cds-chart-axis:var(--ed-line);
  --cds-chart-muted:#2B3963;--cds-chart-reference:var(--ed-dim);--cds-chart-status-critical:var(--ed-red);
  --cds-font-size-caption:12px;--cds-font-size-body:14px;--cds-font-size-heading:16px;--cds-font-size-title:24px;--cds-font-weight-medium:600;
  --cds-gap-xs:4px;--cds-gap-sm:8px;--cds-gap-md:16px;--cds-gap-lg:24px;--cds-gap-xl:32px;--cds-pad-sm:8px;--cds-pad-md:14px;--cds-pad-lg:24px;--cds-radius:12px;
  --font-anthropic-sans:'Mona Sans','Inter','Segoe UI',system-ui,sans-serif;--font-anthropic-serif:'Mona Sans','Inter','Segoe UI',system-ui,sans-serif;
  display:grid;grid-template-columns:260px minmax(0,1fr);min-height:100vh;background:var(--ed-bg);color:var(--ed-fg);
  font-family:var(--font-anthropic-sans);-webkit-font-smoothing:antialiased}
.ed-side{position:sticky;top:0;height:100vh;overflow-y:auto;scrollbar-width:thin;scrollbar-color:var(--ed-line) transparent;box-sizing:border-box;padding:22px 18px;border-right:1px solid var(--ed-line-soft);
  background:linear-gradient(180deg,#081028 0%,#0A1533 100%);display:flex;flex-direction:column;gap:6px}
.ed-brand{display:flex;align-items:center;gap:12px;text-decoration:none;color:var(--ed-fg);font-weight:700;font-size:21px;letter-spacing:-.3px;padding:0 8px 14px}
.ed-brand b{background:linear-gradient(90deg,var(--ed-purple),var(--ed-cyan));-webkit-background-clip:text;background-clip:text;color:transparent}
.ed-navh{font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:var(--ed-dim);margin:14px 10px 6px}
.ed-nav{display:flex;flex-direction:column;gap:2px}
.ed-nav a{display:flex;align-items:center;gap:12px;padding:8px 12px;border-radius:10px;color:var(--ed-muted);text-decoration:none;font-size:14px;font-weight:500;transition:background .15s,color .15s}
.ed-nav a:hover{background:rgba(203,60,255,.08);color:var(--ed-fg)}
.ed-nav a.is-active{color:var(--ed-fg);background:linear-gradient(90deg,rgba(203,60,255,.22),rgba(127,37,251,.06));box-shadow:inset 2px 0 0 var(--ed-purple)}
.ed-nav a.is-active svg{color:var(--ed-purple)}
.ed-team{margin-top:auto;padding:16px;border-radius:14px;background:var(--ed-panel);border:1px solid var(--ed-line-soft)}
.ed-team h4{margin:0 0 10px;font-size:13px;color:var(--ed-fg)}
.ed-team p{margin:0 0 8px;font-size:12px;line-height:1.4;color:var(--ed-muted)}
.ed-team p b{display:block;color:var(--ed-fg);font-weight:600}
.ed-main{min-width:0;padding:32px 40px 48px;box-sizing:border-box}
.ed-app .wel{max-width:1240px;margin:0 auto;gap:28px}
.ed-head{display:flex;justify-content:space-between;align-items:flex-end;gap:24px;flex-wrap:wrap}
.ed-app .wel .wel-kicker{color:var(--ed-dim);letter-spacing:.1em;font-size:11px;margin:0 0 8px}
.ed-app .wel h1.wel-title{font-family:var(--font-anthropic-sans);font-weight:700;font-size:30px;letter-spacing:-.5px;line-height:1.15}
.ed-app .wel .wel-sub{color:var(--ed-muted)}
.ed-head .wel-sub{margin:6px 0 0}
.ed-actions{display:flex;gap:10px;flex-wrap:wrap}
.ed-btn{display:inline-flex;align-items:center;gap:8px;padding:10px 16px;border-radius:10px;font-size:13px;font-weight:600;text-decoration:none;
  color:var(--ed-fg);background:var(--ed-panel);border:1px solid var(--ed-line)}
.ed-btn:hover{border-color:var(--ed-muted)}
.ed-btn-primary{background:linear-gradient(90deg,var(--ed-purple),var(--ed-violet));border-color:transparent;box-shadow:0 8px 24px rgba(127,37,251,.35)}
.ed-app .wel .ed-lede{font-size:16px;line-height:1.65;color:var(--ed-muted);max-width:none;margin:0;padding:18px 22px;border-radius:14px;
  background:linear-gradient(90deg,rgba(203,60,255,.10),rgba(0,194,255,.06));border:1px solid var(--ed-line-soft)}
.ed-app .wel .ed-lede b{color:var(--ed-fg)}
.ed-app .wel .wel-card{background:var(--ed-panel);border:1px solid var(--ed-line-soft);border-radius:14px;box-shadow:0 2px 12px rgba(1,5,20,.35)}
.ed-app .wel h2.wel-h2{font-family:var(--font-anthropic-sans);font-weight:700;font-size:21px;letter-spacing:-.2px}
.ed-app .wel h3.wel-h3{font-size:15px;font-weight:600}
.ed-app .wel section{scroll-margin-top:24px}
.ed-app .wel .wel-kpis{grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:18px}
.ed-kpi{display:flex;flex-direction:column;gap:10px}
.ed-kpi-top{display:flex;align-items:center;gap:10px}
.ed-ico{display:inline-grid;place-items:center;width:30px;height:30px;border-radius:9px;color:var(--ed-purple);background:rgba(203,60,255,.12)}
.ed-ico.c{color:var(--ed-cyan);background:rgba(0,194,255,.12)}
.ed-ico.r{color:var(--ed-red);background:rgba(255,90,101,.12)}
.ed-ico.g{color:var(--ed-green);background:rgba(20,202,116,.12)}
.ed-kpi .wel-cap{color:var(--ed-muted)}
.ed-kpi-row{display:flex;align-items:center;gap:10px;flex-wrap:wrap}
.ed-app .wel .ed-kpi .wel-kpi-v{font-family:var(--font-anthropic-sans);font-weight:700;font-size:30px;letter-spacing:-.6px;margin:0}
.ed-pill{display:inline-flex;align-items:center;gap:4px;padding:3px 8px;border-radius:6px;font-size:12px;font-weight:600;line-height:1.3;font-variant-numeric:tabular-nums}
.ed-pill.good{color:var(--ed-green);background:rgba(20,202,116,.16);border:1px solid rgba(20,202,116,.3)}
.ed-pill.bad{color:var(--ed-red);background:rgba(255,90,101,.16);border:1px solid rgba(255,90,101,.3)}
.ed-pill.info{color:var(--ed-cyan);background:rgba(0,194,255,.14);border:1px solid rgba(0,194,255,.3)}
.ed-app .wel .wel-legend{color:var(--ed-muted)}
.ed-app .wel .wel-table th{color:var(--ed-dim);text-transform:uppercase;letter-spacing:.06em;font-size:11px;border-bottom-color:var(--ed-line-soft)}
.ed-app .wel .wel-table td{border-bottom-color:var(--ed-line-soft)}
.ed-app .wel .wel-table tbody tr:hover td{background:#13244F}
.ed-app .wel .wel-badge{padding:3px 9px 3px 7px;border-radius:999px;font-size:12px;font-weight:600}
.ed-app .wel .wel-badge .wel-sw{width:7px;height:7px}
.ed-app .wel .dash-select,.ed-app .wel select{background-color:var(--ed-panel-2);color:var(--ed-fg);border:1px solid var(--ed-line);border-radius:10px;padding:8px 12px;font:inherit;font-size:13px}
.ed-app .wel .wel-tip{background:#0F1E45;border-color:var(--ed-line);border-radius:10px}
.ed-app .wel .wel-bar-t{background:var(--ed-line-soft)}
.ed-app .wel .wel-dl dd{color:var(--ed-fg)}
.ed-app .wel .wel-play .wel-count{font-family:var(--font-anthropic-sans);font-weight:700;font-size:34px}
.ed-app .wel a{color:var(--ed-cyan)}
.ed-app .wel input[type=range]{accent-color:var(--ed-purple)}
.ed-app .wel details.wel-details{border-top-color:var(--ed-line-soft);color:var(--ed-muted)}
.ed-app .wel .wel-details b{color:var(--ed-fg)}
.ed-bars{display:flex;flex-direction:column;gap:14px;margin-top:18px;padding-top:18px;border-top:1px solid var(--ed-line-soft)}
.ed-bar-row{display:grid;grid-template-columns:minmax(110px,1fr) auto;gap:6px 12px;align-items:center;font-size:13px}
.ed-bar-row .lab{display:flex;align-items:center;gap:8px;color:var(--ed-fg)}
.ed-bar-row .val{color:var(--ed-muted);font-variant-numeric:tabular-nums}
.ed-bar-row .trk{grid-column:1/-1;height:6px;border-radius:6px;background:var(--ed-line-soft);overflow:hidden}
.ed-bar-row .fil{height:100%;border-radius:6px}
.ed-foot{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;margin-top:8px;padding-top:20px;border-top:1px solid var(--ed-line-soft);color:var(--ed-dim);font-size:12px}
.ed-foot a{color:var(--ed-muted)}
.ed-nav a svg,.ed-btn svg,.ed-ico svg{width:18px;height:18px;display:block;flex:0 0 auto}
.ed-brand svg{width:36px;height:36px;display:block;flex:0 0 auto}
.ed-nav a{justify-content:flex-start;text-align:left}
.ed-nav a span{white-space:nowrap;text-align:left}
.ed-nav a svg{flex:0 0 auto}
.ed-actions{flex-shrink:0}
.ed-btn{white-space:nowrap}
.ed-app a.ed-btn,.ed-app .wel a.ed-btn{color:var(--ed-fg);text-decoration:none}
.ed-app .wel .wel-kpi-v{font-family:var(--font-anthropic-sans);font-weight:700;letter-spacing:-.6px}
.ed-app .wel .wel-dl dd{text-align:right}
/* short desktop windows: the footer already names the team */
@media (min-width:981px) and (max-height:860px){.ed-team{display:none}}
@media (max-width:980px){
  .ed-app{grid-template-columns:1fr}
  .ed-side{position:sticky;top:0;z-index:20;height:auto;flex-direction:row;align-items:center;gap:8px;padding:10px 14px;overflow-x:auto;scrollbar-width:none;border-right:0;border-bottom:1px solid var(--ed-line-soft)}
  .ed-side::-webkit-scrollbar{display:none}
  .ed-brand{padding:0 8px 0 0;font-size:17px}.ed-brand svg{width:28px;height:28px}
  .ed-navh,.ed-team,.ed-nav.ed-res{display:none}
  .ed-nav{flex-direction:row}.ed-nav a{white-space:nowrap;padding:8px 10px}.ed-nav a svg{display:none}
  .ed-main{padding:20px 16px 40px}
}
"""


def nav(items, cls="ed-nav"):
    links = []
    for k, (h, i, t) in enumerate(items):
        active = ' class="is-active"' if k == 0 and cls == "ed-nav" else ""
        links.append(f'<a href="{h}"{active}>{ico(ICONS[i])}<span>{t}</span></a>')
    return f'<nav class="{cls}">' + "".join(links) + "</nav>"


SIDE = (
    '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Mona+Sans:wght@400..800&amp;display=swap">\n'
    '<div class="ed-app">\n<aside class="ed-side" aria-label="Sections">\n'
    f'<a class="ed-brand" href="#top">{mark_inline}<span>Edu<b>Leaks</b></span></a>\n'
    '<p class="ed-navh">Dashboard</p>\n'
    + nav([("#top", "overview", "Overview"), ("#trend", "trend", "Trends"), ("#leaks", "drop", "Leak Index"),
           ("#priority", "list", "Priority list"), ("#profile", "flag", "Country profile"), ("#nigeria", "pin", "Nigeria spotlight"),
           ("#gender", "scale", "Gender gap"),
           ("#forecast", "forecast", "2030 outlook"), ("#playbook", "leaf", "SDG 12 playbook"), ("#method", "info", "Method")])
    + '\n<p class="ed-navh">Resources</p>\n'
    + nav([("../", "doc", "Full report"), ("https://github.com/charlings/Eduleaks/blob/main/docs/pitch/eduleaks-deck.pdf", "slides", "Pitch deck (PDF)"),
           ("https://github.com/charlings/Eduleaks", "code", "Code and data")], "ed-nav ed-res")
    + '\n<div class="ed-team"><h4>Built by 3Pods</h4>'
      '<p><b>Charles Udeh</b>Team lead, engineering</p><p><b>James Onwude</b>Data analysis</p><p><b>Bonaventure Nnamah</b>Research and testing</p></div>\n'
    '</aside>\n<main class="ed-main">\n<div class="wel">'
)

out = src
out = rep(out, "@media print{", CSS + "\n@media print{")
out = rep(out, '<div class="wel">\n', SIDE + "\n")

# header with actions
head_old = re.search(r'<header id="top">.*?</header>', out, re.S).group(0)
lede = re.search(r'<p class="wel-lede">.*?</p>', head_old, re.S).group(0)
head_new = (
    '<header id="top" class="ed-head">\n  <div>\n'
    '    <p class="wel-kicker">10Alytics Global Data Hackathon 2026 · Education Track · SDG 4 &amp; SDG 12</p>\n'
    '    <h1 class="wel-title">Where education leaks</h1>\n'
    '    <p class="wel-sub">Where education resources are wasted across 110 countries, and what stops each leak.</p>\n  </div>\n'
    '  <div class="ed-actions">\n'
    f'    <a class="ed-btn" href="https://github.com/charlings/Eduleaks/raw/main/data/processed/leak_index_countries.csv">{ico(ICONS["download"])}Export data</a>\n'
    f'    <a class="ed-btn ed-btn-primary" href="../">{ico(ICONS["doc"])}Read the report</a>\n'
    '  </div>\n</header>\n\n' + lede.replace('<p class="wel-lede">', '<p class="wel-lede ed-lede">')
)
out = rep(out, head_old, head_new)

# KPI tiles
kpi_old = re.search(r'<section id="kpis" class="wel-kpis">.*?</section>', out, re.S).group(0)
kpi_new = f'''<section id="kpis" class="wel-kpis">
  <div class="wel-card ed-kpi" id="kpi-world">
    <div class="ed-kpi-top"><span class="ed-ico">{ico(ICONS["users"])}</span><span class="wel-cap">Out of school worldwide, 2019</span></div>
    <div class="ed-kpi-row"><div class="wel-kpi-v" data-draw="kv" data-f="world_2019_m" data-u="M">—</div><span class="ed-pill good"><span data-draw="kv" data-f="world_change_pct" data-u="%s">—</span></span></div>
    <div class="wel-cap">since 2000, down from <span data-draw="kv" data-f="world_2000_m" data-u="M">—</span></div>
  </div>
  <div class="wel-card ed-kpi" id="kpi-ssa">
    <div class="ed-kpi-top"><span class="ed-ico r">{ico(ICONS["globe"])}</span><span class="wel-cap">Sub-Saharan Africa's share, 2019</span></div>
    <div class="ed-kpi-row"><div class="wel-kpi-v" data-draw="kv" data-f="ssa_share_pct" data-u="%">—</div><span class="ed-pill bad"><span data-draw="kv" data-f="ssa_added_m" data-u="+M">—</span></span></div>
    <div class="wel-cap">The only region up between 2010 and 2019</div>
  </div>
  <div class="wel-card ed-kpi" id="kpi-lays">
    <div class="ed-kpi-top"><span class="ed-ico c">{ico(ICONS["book"])}</span><span class="wel-cap">Learning gap, low vs high income, 2020</span></div>
    <div class="ed-kpi-row"><div class="wel-kpi-v"><span data-draw="kv" data-f="lays_gap" data-u="y">—</span></div><span class="ed-pill info">LAYS</span></div>
    <div class="wel-cap">Learning-adjusted years of school: <span data-draw="kv" data-f="lays_low" data-u="">—</span> vs <span data-draw="kv" data-f="lays_high" data-u="">—</span></div>
  </div>
  <div class="wel-card ed-kpi" id="kpi-corr">
    <div class="ed-kpi-top"><span class="ed-ico g">{ico(ICONS["link"])}</span><span class="wel-cap">Drop-off vs learning</span></div>
    <div class="ed-kpi-row"><div class="wel-kpi-v" data-draw="kv" data-f="corr" data-u="r">—</div><span class="ed-pill bad">strong link</span></div>
    <div class="wel-cap">Correlation across <span data-draw="kv" data-f="n_countries" data-u="">—</span> countries: more drop-off, less learning</div>
  </div>
</section>'''
out = rep(out, kpi_old, kpi_new)

# group breakdown bars under the map
out = rep(out, '<div class="wel-chart wel-map" data-draw="map" data-source="map countries"></div>',
          '<div class="wel-chart wel-map" data-draw="map" data-source="map countries"></div>\n'
          '      <div class="ed-bars" data-draw="groupBars" data-source="groups"></div>')

# close app shell + footer
out = rep(out, "</details>\n\n</div>\n\n<script>",
          '</details>\n\n<footer class="ed-foot"><span>© 2026 EduLeaks by 3Pods · Charles Udeh, James Onwude, Bonaventure Nnamah</span>'
          '<span>Data: 10Alytics Global Data Hackathon education datasets · <a href="https://github.com/charlings/Eduleaks">Code and method</a></span></footer>\n\n'
          "</div>\n</main>\n</div>\n\n<script>")

# palette for the dark theme
out = rep(out, "  const GCOL = { 'Double leak': 'var(--cds-chart-status-critical)', 'Learning leak': 'var(--color-warn)', 'Enrolment leak': dash.colors[0], 'On track': 'var(--color-ok)',\n    'Girls behind': dash.colors[1] || dash.colors[0], 'Boys behind': dash.colors[2] || dash.colors[0] };",
          "  const GCOL = { 'Double leak': '#FF5A65', 'Learning leak': '#FDB52A', 'Enrolment leak': '#00C2FF', 'On track': '#14CA74',\n    'Girls behind': '#CB3CFF', 'Boys behind': '#00C2FF' };")
out = rep(out, "const WEL_LINE = { actual: dash.colors[0], baseline: 'var(--cds-chart-status-critical)', scenario: 'var(--color-ok)' };",
          "const WEL_LINE = { actual: '#CB3CFF', baseline: '#FF5A65', scenario: '#14CA74' };")
out = rep(out, "    { name: 'No formal education', color: dash.colors[0], points: main, dots: true },\n    { name: 'Later series', color: dash.colors[0],",
          "    { name: 'No formal education', color: '#CB3CFF', points: main, dots: true, area: true },\n    { name: 'Later series', color: '#00C2FF',")
out = rep(out, "const oosColor = (r, i) => (r === 'Sub-Saharan Africa' ? 'var(--cds-chart-status-critical)' : dash.colors[(i % (dash.colors.length - 1)) + 1] || 'var(--cds-chart-muted)');",
          "const OOS_PAL = ['#CB3CFF', '#00C2FF', '#FDB52A', '#14CA74', '#7E89AC'];\nconst oosColor = (r, i) => (r === 'Sub-Saharan Africa' ? '#FF5A65' : OOS_PAL[(i - 1 + OOS_PAL.length) % OOS_PAL.length]);")
out = rep(out, "    { name: 'Actual', color: L.actual, points: pts('actual'), width: 2.5 },",
          "    { name: 'Actual', color: L.actual, points: pts('actual'), width: 2.5, area: true },")

# gradient area under a line series (dark-theme charts)
out = rep(out, "    series.forEach((s) => {\n      svg.append('path').datum(s.points)",
          "    series.forEach((s, si) => {\n"
          "      if (s.area) {\n"
          "        const gid = 'edg' + Math.random().toString(36).slice(2, 8) + si;\n"
          "        const gr = svg.append('defs').append('linearGradient').attr('id', gid).attr('x1', 0).attr('y1', 0).attr('x2', 0).attr('y2', 1);\n"
          "        gr.append('stop').attr('offset', '0%').attr('stop-color', s.color).attr('stop-opacity', 0.35);\n"
          "        gr.append('stop').attr('offset', '100%').attr('stop-color', s.color).attr('stop-opacity', 0);\n"
          "        const area = d3.area().defined((d) => d.y != null && !isNaN(d.y)).x((d) => x(d.x)).y0(y(0)).y1((d) => y(d.y));\n"
          "        svg.append('path').datum(s.points).attr('fill', `url(#${gid})`).attr('d', area);\n"
          "      }\n"
          "      svg.append('path').datum(s.points)")

# group badges as tinted pills in the table
out = rep(out, "sw.style.background = GCOL[c.group]; b.append(sw, document.createTextNode(c.group));",
          "sw.style.background = GCOL[c.group]; b.style.color = GCOL[c.group]; b.style.background = `color-mix(in srgb, ${GCOL[c.group]} 16%, transparent)`; b.append(sw, document.createTextNode(c.group));")

# new drawing: group breakdown bars, and active-section highlighting in the sidebar
extra = """
// group breakdown under the map
dash.draw('groupBars', (el) => {
  const d = dash.data('groups'); if (d.status === 'loading') return; if (d.status !== 'ok' || !d.data) return dashOut(el);
  const total = d3.sum(d.data, (r) => r.countries) || 1;
  el.replaceChildren(...d.data.map((r) => {
    const row = document.createElement('div'); row.className = 'ed-bar-row';
    const lab = document.createElement('span'); lab.className = 'lab';
    const sw = document.createElement('i'); sw.className = 'wel-sw'; sw.style.background = GCOL[r.group];
    lab.append(sw, document.createTextNode(r.group));
    const val = document.createElement('span'); val.className = 'val';
    const n = document.createElement('span'); n.dataset.source = 'groups'; n.dataset.field = 'countries'; n.dataset.where = 'group=' + wv(r.group); n.textContent = String(r.countries);
    val.append(n, document.createTextNode(` countries · ${Math.round((r.countries / total) * 100)}%`));
    const trk = document.createElement('div'); trk.className = 'trk';
    const fil = document.createElement('div'); fil.className = 'fil'; fil.style.width = (r.countries / total) * 100 + '%'; fil.style.background = GCOL[r.group];
    trk.append(fil); row.append(lab, val, trk); return row;
  }));
});

// sidebar: highlight the section in view
(() => {
  const links = [...document.querySelectorAll('.ed-nav:not(.ed-res) a[href^="#"]')];
  if (!links.length || typeof IntersectionObserver !== 'function') return;
  const byId = new Map(links.map((a) => [a.getAttribute('href').slice(1), a]));
  const io = new IntersectionObserver((entries) => {
    entries.filter((e) => e.isIntersecting).forEach((e) => {
      const a = byId.get(e.target.id); if (!a) return;
      links.forEach((l) => l.classList.toggle('is-active', l === a));
    });
  }, { root: null, rootMargin: '-30% 0px -60% 0px' });
  byId.forEach((_, id) => { const s = document.getElementById(id); if (s) io.observe(s); });
})();
</script>"""
assert out.rstrip().endswith("</script>")
out = out.rstrip()[: -len("</script>")] + extra + "\n"

(ROOT / "dashboard/v2").mkdir(exist_ok=True)
(ROOT / "dashboard/v2/index.html").write_text(out)
print("wrote dashboard/v2/index.html", len(out))
