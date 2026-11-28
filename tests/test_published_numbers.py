"""Every figure the deck, pitch script, README and case studies quote, checked against data/processed (issue #12).

If the data or method changes, a failure here names the sentence that now needs updating.
"""
import json
from pathlib import Path

import pandas as pd
import pytest

P = Path(__file__).resolve().parents[1] / "data/processed"


def rows(name):
    return pd.DataFrame(json.loads((P / name).read_text())["rows"])


@pytest.fixture(scope="module")
def c():
    return rows("countries.json")


@pytest.fixture(scope="module")
def oos():
    o = rows("oos_regions.json")
    return lambda region, year: o[(o.region == region) & (o.year == year)].out_of_school.iloc[0] / 1e6


@pytest.fixture(scope="module")
def ssa_2030(oos):
    o = rows("oos_regions.json")
    s = o[o.region == "Sub-Saharan Africa"].set_index("year").out_of_school / 1e6
    fit = s.loc[2010:2019]
    yrs = pd.Series(fit.index.astype(float), index=fit.index)
    slope = ((yrs - yrs.mean()) * (fit - fit.mean())).sum() / ((yrs - yrs.mean()) ** 2).sum()
    rate = 1 - (oos("South Asia", 2019) / oos("South Asia", 2000)) ** (1 / 19)
    return {"slope": slope, "trend": s[2019] + slope * 11, "rate": rate, "pace": s[2019] * (1 - rate) ** 11}


def test_out_of_school_headlines(oos):
    w19, w00 = oos("World", 2019), oos("World", 2000)
    assert round(w19, 1) == 257.0 and round(w00, 1) == 375.4           # deck 2, README
    assert round((w19 / w00 - 1) * 100, 1) == -31.5                     # deck 2
    assert round(oos("Sub-Saharan Africa", 2019), 1) == 102.4           # deck 3
    assert round(oos("Sub-Saharan Africa", 2019) - oos("Sub-Saharan Africa", 2010), 1) == 14.6  # deck 3, README
    assert round(oos("Sub-Saharan Africa", 2019) / w19 * 100, 1) == 39.8  # deck 3, README
    assert round(oos("South Asia", 2019), 1) == 93.5                    # deck 3
    assert round(oos("South Asia", 2000) - oos("South Asia", 2019), 1) == 59.2  # deck 3, script


def test_ssa_turned_around_in_2008():
    o = rows("oos_regions.json")
    s = o[(o.region == "Sub-Saharan Africa") & o.year.between(2000, 2019)].set_index("year").out_of_school
    assert s.idxmin() == 2008                                            # script slide 3


def test_learning_and_history():
    li = rows("lays_income.json").query("year == 2020").set_index("entity").lays
    assert li["Low-income countries"] == 4.31 and li["High-income countries"] == 10.81  # deck 2, README
    assert round(li["Lower-middle-income countries"], 1) == 6.9         # "close to the lower-middle-income average"
    w = rows("history.json").query("entity == 'World'").set_index("year").no_edu
    assert round(w[2020]) == 13 and round(w[1820]) == 83                # deck 2


def test_index_headlines(c):
    assert len(c) == 110                                                # deck 4, 5
    assert round(c.retention_leak.corr(c.lays), 2) == -0.81             # deck 4, README
    assert c.group.value_counts().to_dict() == {"On track": 63, "Double leak": 37, "Learning leak": 7, "Enrolment leak": 3}
    ssa = c[c.region == "Sub-Saharan Africa"]
    assert len(ssa) == 26 and (ssa.group != "On track").all() and (ssa.group == "Double leak").sum() == 25  # deck 6
    assert (c.gender_flag == "Girls behind").sum() == 13                # deck 7, script
    assert (c.gender_flag == "Boys behind").sum() == 18
    assert (c.lays_2018_eq_2020).sum() == 11                            # README limits, dashboard method
    assert c.enrol_year.min() == 2010 and c.enrol_year.max() == 2019
    access_led = c[(c.group == "Double leak") & (c.access_leak > c.retention_leak)]
    assert len(access_led) == 6                                         # README groups


@pytest.mark.parametrize("country, expected", [
    ("Chad", dict(rank=5, group="Double leak", leak_index=70.0, enrol_year=2016, primary_ner=73.1, secondary_ner=18.8,
                  secondary_ner_girls=12.3, secondary_ner_boys=25.4, access_leak=26.9, retention_leak=54.3, lays=2.83,
                  learning_leak=10.0, out_of_school=2513503, oos_year=2019, oos_girls_share=58.6, no_formal_edu_2020=56.0)),
    ("Lesotho", dict(rank=28, group="Double leak", leak_index=46.5, enrol_year=2016, primary_ner=90.6, secondary_ner=41.4,
                     secondary_ner_girls=50.0, secondary_ner_boys=32.7, access_leak=9.4, retention_leak=49.2, lays=6.31,
                     learning_leak=6.5, out_of_school=68886, oos_year=2016, oos_girls_share=41.5, no_formal_edu_2020=6.0,
                     lays_2018_eq_2020=True)),
])
def test_case_studies(c, country, expected):
    row = c.set_index("country").loc[country]
    for k, v in expected.items():
        assert row[k] == v, f"{country} {k}: data {row[k]}, case study says {v}"


def test_case_study_rankings(c):
    girls = c.sort_values("secondary_ner_girls").country.tolist()
    assert girls.index("Chad") == 3                                     # "fourth-lowest secondary enrolment for girls"
    gap = c.sort_values("sec_gap_boys_minus_girls", ascending=False).country.tolist()
    assert gap.index("Chad") == 3                                       # "fourth-largest gap in boys' favour"
    assert gap[-1] == "Lesotho"                                         # "largest gap in girls' favour"


def test_2030_outlook(ssa_2030):
    assert round(ssa_2030["trend"], 1) == 122.0                         # deck 8, README, script
    assert round(ssa_2030["pace"], 1) == 77.1                           # deck 8 ("77M" in README and script)
    assert round(ssa_2030["rate"] * 100, 1) == 2.6
    assert round(ssa_2030["trend"] - ssa_2030["pace"]) == 45            # "about 45M more"
    assert round(ssa_2030["slope"], 1) == 1.8                           # deck 8 footnote


def test_robustness_note():
    s = pd.read_csv(P / "sensitivity.csv")
    alt = s[(s.kind.astype(str).str.startswith("weights") | (s.kind == "scaling")) & ~s.scenario.astype(str).str.startswith("Baseline")]
    assert len(alt) == 7                                                # deck 10, script, dashboard
    assert (alt.top20_kept.min(), alt.top20_kept.max()) == (16, 19)
    assert alt.spearman.min() >= 0.97
