"""
Where Education Leaks — analysis pipeline (10Alytics Global Data Hackathon 2026, Education Track)

Inputs (the four hackathon datasets):
  out_of_school_children.csv, learning_adjusted_years.csv,
  gender_edu_gap.csv, basic_edu_share.csv  (+ world110m.geojson for the map)

Outputs (JSON, {rows, meta}) used by the dashboard:
  countries.json   one row per country: access / retention / learning leaks, Leak Index, group, gender flag
  oos_regions.json out-of-school children by World Bank region, 1970-2019
  history.json     share of population with no formal education, World + OECD regions, 1820-2020
  lays_income.json learning-adjusted years of school by income group
  gender_regions.json secondary net enrolment by sex, World Bank regions
  map.json         country shapes keyed by ISO3
  nigeria_spotlight.json  Nigeria scored from UIS estimates on the same scales (outside the index;
                   see data/external/README.md)

Method (all choices explained so judges can audit them):
  access_leak    = 100 - primary net enrolment rate (avg of girls & boys)          [pp]
  retention_leak = primary NER - secondary NER (floored at 0)                     [pp]
  learning_leak  = frontier LAYS (best country, 2020) - country LAYS              [years]
  Each leak is min-max scaled to 0-100 across the countries that have all three;
  Leak Index = simple mean of the three scaled leaks (equal weights).
  Groups: "losing children" = retention leak >= 25 pp OR access leak >= 25 pp;
          "low learning" = LAYS < 7 years
          (7 ~ the lower-middle-income average of 6.9 years).
  Gender flag on secondary NER gap (boys - girls): > +5 girls behind, < -5 boys behind.
"""
import json
import os
import sys

import pandas as pd
import pycountry
import pycountry_convert as pc

DATA = sys.argv[1] if len(sys.argv) > 1 else "data/raw"
OUT = sys.argv[2] if len(sys.argv) > 2 else "data/processed"
os.makedirs(OUT, exist_ok=True)
CODE = open(os.path.abspath(__file__)).read()

def meta(inputs):
    return [{"label": "build.py", "value": CODE, "type": "code", "lang": "python"},
            {"label": "Input", "value": inputs}]

def dump(name, rows, inputs):
    rows = json.loads(pd.DataFrame(rows).to_json(orient="records"))  # NaN -> null
    json.dump({"rows": rows, "meta": meta(inputs)}, open(os.path.join(OUT, name), "w"),
              separators=(",", ":"))
    print(f"{name}: {len(rows)} rows")

# ---------- load ----------
oos = pd.read_csv(f"{DATA}/out_of_school_children.csv")
oos.columns = ["entity", "code", "year", "oos_male", "oos_female"]
lays = pd.read_csv(f"{DATA}/learning_adjusted_years.csv")
lays.columns = ["entity", "code", "year", "lays"]
gen = pd.read_csv(f"{DATA}/gender_edu_gap.csv")
gen.columns = ["entity", "code", "year", "ter_f", "ter_m", "sec_m", "sec_f", "pri_f", "pri_m"]
edu = pd.read_csv(f"{DATA}/basic_edu_share.csv")
edu.columns = ["entity", "code", "year", "no_edu", "some_edu"]

def is_country(code):
    return isinstance(code, str) and (len(code) == 3 or code == "OWID_KOS")

NORTH_AFRICA = {"DZA", "EGY", "LBY", "MAR", "TUN", "ESH"}
def region(code):
    if code == "OWID_KOS":
        return "Europe"
    if code == "TLS":
        return "Asia"
    try:
        cont = pc.country_alpha2_to_continent_code(pc.country_alpha3_to_country_alpha2(code))
    except Exception:
        return "Other"
    if cont == "AF":
        return "North Africa" if code in NORTH_AFRICA else "Sub-Saharan Africa"
    return {"AS": "Asia", "EU": "Europe", "NA": "North America & Caribbean",
            "SA": "South America", "OC": "Oceania"}.get(cont, "Other")

# ---------- country panel ----------
g = gen[gen.code.apply(is_country)].dropna(subset=["pri_f", "pri_m", "sec_f", "sec_m"])
g = g[g.year >= 2010].sort_values("year").groupby("code").tail(1).copy()
g["primary_ner"] = (g.pri_f + g.pri_m) / 2
g["secondary_ner"] = (g.sec_f + g.sec_m) / 2
g["sec_gap_boys_minus_girls"] = g.sec_m - g.sec_f
g["pri_gap_boys_minus_girls"] = g.pri_m - g.pri_f
g = g.rename(columns={"year": "enrol_year", "sec_f": "secondary_ner_girls", "sec_m": "secondary_ner_boys"})
g = g[["entity", "code", "enrol_year", "primary_ner", "secondary_ner", "secondary_ner_girls",
       "secondary_ner_boys", "sec_gap_boys_minus_girls", "pri_gap_boys_minus_girls"]]

lc = lays[lays.code.apply(is_country)]
lp = lc.pivot_table(index="code", columns="year", values="lays")
lat = lc.sort_values("year").groupby("code").tail(1)[["code", "year", "lays"]].rename(columns={"year": "lays_year"})
lat["lays_2018_eq_2020"] = lat.code.map(lambda c: bool(2018 in lp.columns and 2020 in lp.columns
                                         and lp.loc[c, 2018] == lp.loc[c, 2020]))
frontier = float(lc[lc.year == 2020].lays.max())
frontier_country = lc[(lc.year == 2020)].sort_values("lays").iloc[-1].entity

oc = oos[oos.code.apply(is_country) & (oos.year >= 2010)].dropna(subset=["oos_male", "oos_female"])
oc = oc.sort_values("year").groupby("code").tail(1).copy()
oc["out_of_school"] = oc.oos_male + oc.oos_female
oc["oos_girls_share"] = oc.oos_female / oc.out_of_school * 100
oc = oc.rename(columns={"year": "oos_year"})[["code", "oos_year", "out_of_school", "oos_girls_share"]]

ec = edu[edu.code.apply(is_country) & (edu.year == 2020)][["code", "no_edu"]].rename(columns={"no_edu": "no_formal_edu_2020"})

c = g.merge(lat, on="code", how="left").merge(oc, on="code", how="left").merge(ec, on="code", how="left")
c["region"] = c.code.map(region)
c["access_leak"] = (100 - c.primary_ner).clip(lower=0)
c["retention_leak"] = (c.primary_ner - c.secondary_ner).clip(lower=0)
c["learning_leak"] = (frontier - c.lays).clip(lower=0)

full = c.dropna(subset=["access_leak", "retention_leak", "learning_leak"]).copy()
for k in ["access_leak", "retention_leak", "learning_leak"]:
    lo, hi = full[k].min(), full[k].max()
    full[k + "_score"] = (full[k] - lo) / (hi - lo) * 100
full["leak_index"] = full[["access_leak_score", "retention_leak_score", "learning_leak_score"]].mean(axis=1)
full["rank"] = full.leak_index.rank(ascending=False, method="min").astype(int)

def group(r):
    losing = (r.retention_leak >= 25) or (r.access_leak >= 25)
    lo_learn = r.lays < 7
    if losing and lo_learn:
        return "Double leak"
    if lo_learn:
        return "Learning leak"
    if losing:
        return "Enrolment leak"
    return "On track"
full["group"] = full.apply(group, axis=1)

def gflag(x):
    return "Girls behind" if x > 5 else ("Boys behind" if x < -5 else "Near parity")
full["gender_flag"] = full.sec_gap_boys_minus_girls.map(gflag)

# ---------- Nigeria spotlight (outside the index) ----------
# Nigeria has no secondary and no recent primary enrolment in the hackathon data. It is scored from
# UIS out-of-school estimates (data/external/nigeria_uis.csv, see its README) on the 110 countries' scales,
# and written to its own file. It never enters `full`, so no published figure changes.
EXT = os.path.join(os.path.dirname(os.path.abspath(DATA)), "external", "nigeria_uis.csv")
ng = None
if os.path.exists(EXT):
    ext = pd.read_csv(EXT)
    sc = ext[ext.use == "score"].set_index("level")
    ng_lays = lat.set_index("code").loc["NGA"]
    ng = pd.Series({"country": "Nigeria", "code": "NGA", "region": region("NGA"),
                    "enrol_year": int(sc.loc["primary", "year"]),
                    "primary_ner": 100 - sc.loc["primary", "value"],
                    "secondary_ner": 100 - (sc.loc["lower_secondary", "value"] + sc.loc["upper_secondary", "value"]) / 2,
                    "lays": float(ng_lays.lays), "lays_year": int(ng_lays.lays_year),
                    "lays_2018_eq_2020": bool(ng_lays.lays_2018_eq_2020)})
    ng["access_leak"] = max(0.0, 100 - ng.primary_ner)
    ng["retention_leak"] = max(0.0, ng.primary_ner - ng.secondary_ner)
    ng["learning_leak"] = max(0.0, frontier - ng.lays)
    for k in ["access_leak", "retention_leak", "learning_leak"]:
        lo, hi = full[k].min(), full[k].max()
        ng[k + "_score"] = min(100.0, max(0.0, (ng[k] - lo) / (hi - lo) * 100))
    ng["leak_index"] = (ng.access_leak_score + ng.retention_leak_score + ng.learning_leak_score) / 3
    ng["would_rank"] = int((full.leak_index > ng.leak_index).sum()) + 1
    ng["n_with_nigeria"] = len(full) + 1
    ng["group"] = group(ng)
    ng["lead"] = "access" if ng.access_leak > ng.retention_leak else "retention"
    ng["primary_oos_rate"] = float(sc.loc["primary", "value"])
    ng["lower_secondary_oos_rate"] = float(sc.loc["lower_secondary", "value"])
    ng["upper_secondary_oos_rate"] = float(sc.loc["upper_secondary", "value"])
    ng["source"] = sc.loc["primary", "source"]
full = full.sort_values("rank")
for k in ["primary_ner", "secondary_ner", "secondary_ner_girls", "secondary_ner_boys", "sec_gap_boys_minus_girls",
          "pri_gap_boys_minus_girls", "access_leak", "retention_leak", "learning_leak", "access_leak_score",
          "retention_leak_score", "learning_leak_score", "leak_index", "oos_girls_share"]:
    full[k] = full[k].round(1)
full["lays"] = full["lays"].round(2)
full = full.rename(columns={"entity": "country"})
cols = ["rank", "country", "code", "region", "group", "gender_flag", "leak_index", "access_leak", "retention_leak",
        "learning_leak", "access_leak_score", "retention_leak_score", "learning_leak_score", "primary_ner",
        "secondary_ner", "secondary_ner_girls", "secondary_ner_boys", "sec_gap_boys_minus_girls", "enrol_year",
        "lays", "lays_year", "lays_2018_eq_2020", "out_of_school", "oos_girls_share", "oos_year", "no_formal_edu_2020"]
dump("countries.json", full[cols], "gender_edu_gap.csv, learning_adjusted_years.csv, out_of_school_children.csv, "
     f"basic_edu_share.csv. Learning frontier = {frontier_country} {frontier:.2f} years (2020).")
print(full.group.value_counts().to_dict(), full.gender_flag.value_counts().to_dict())
if ng is not None:
    for k in ["primary_ner", "secondary_ner", "access_leak", "retention_leak", "learning_leak", "access_leak_score",
              "retention_leak_score", "learning_leak_score", "leak_index"]:
        ng[k] = round(float(ng[k]), 1)
    ng["lays"] = round(float(ng["lays"]), 2)
    dump("nigeria_spotlight.json", [ng.to_dict()],
         "data/external/nigeria_uis.csv (UIS out-of-school estimates, 2020) and learning_adjusted_years.csv; "
         "scaled on the 110-country ranges. Not part of the Leak Index.")

# ---------- out-of-school by region ----------
REG = {"World": "World", "Sub-Saharan Africa (WB)": "Sub-Saharan Africa", "South Asia (WB)": "South Asia",
       "East Asia and the Pacific (WB)": "East Asia & Pacific", "Middle East and North Africa (WB)": "Middle East & N. Africa",
       "Latin America and Caribbean (WB)": "Latin America & Caribbean", "Europe and Central Asia (WB)": "Europe & Central Asia",
       "North America (WB)": "North America"}
r = oos[oos.entity.isin(REG)].copy()
r["region"] = r.entity.map(REG)
r["out_of_school"] = r.oos_male + r.oos_female
r = r[["region", "year", "out_of_school", "oos_male", "oos_female"]].sort_values(["region", "year"])
dump("oos_regions.json", r, "out_of_school_children.csv (World Bank regional aggregates + World)")

# ---------- history of basic education ----------
h = edu[edu.code.isna() | (edu.entity == "World")].copy()
h["entity"] = h.entity.str.replace(" (OECD)", "", regex=False)
h["series_break"] = (h.entity == "World") & (h.year >= 2015)
dump("history.json", h[["entity", "year", "no_edu", "some_edu", "series_break"]].sort_values(["entity", "year"]),
     "basic_edu_share.csv (World 1820-2020; OECD regional series 1870-2010)")

# ---------- LAYS by income group ----------
li = lays[lays.entity.str.contains("income")][["entity", "year", "lays"]].copy()
li["lays"] = li.lays.round(2)
dump("lays_income.json", li, "learning_adjusted_years.csv (income-group aggregates)")

# ---------- gender, regions ----------
GR = {k: v for k, v in REG.items() if k != "World"}
gr = gen[gen.entity.isin(GR) & (gen.year >= 1990)].dropna(subset=["sec_f", "sec_m"]).copy()
gr["region"] = gr.entity.map(GR)
gr = gr[["region", "year", "sec_f", "sec_m"]].rename(columns={"sec_f": "girls", "sec_m": "boys"}).round(2)
dump("gender_regions.json", gr, "gender_edu_gap.csv (World Bank regional aggregates)")

# ---------- map ----------
geo = json.load(open(f"{DATA}/world110m.geojson"))
feats = []
for f in geo["features"]:
    pid = f["properties"]["id"]
    try:
        iso3 = pycountry.countries.get(numeric=str(pid).zfill(3)).alpha_3 if pid else None
    except Exception:
        iso3 = None
    if f["properties"]["name"] == "Kosovo":
        iso3 = "OWID_KOS"
    if f["properties"]["name"] == "Antarctica":
        continue
    feats.append({"type": "Feature", "properties": {"code": iso3, "name": f["properties"]["name"]}, "geometry": f["geometry"]})
json.dump({"type": "FeatureCollection", "features": feats}, open(f"{OUT}/map.json", "w"), separators=(",", ":"))
print("map.json:", len(feats), "shapes")
