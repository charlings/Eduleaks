"""Nigeria spotlight: scored from UIS estimates (data/external) on the 110-country scales, outside the index."""
import json
from pathlib import Path

import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]
P = ROOT / "data/processed"


def rows(name):
    return json.loads((P / name).read_text())["rows"]


@pytest.fixture(scope="module")
def ng():
    return rows("nigeria_spotlight.json")[0]


def test_index_is_untouched():
    c = rows("countries.json")
    assert len(c) == 110
    assert "NGA" not in {r["code"] for r in c}


def test_inputs_come_from_the_uis_file(ng):
    ext = pd.read_csv(ROOT / "data/external/nigeria_uis.csv")
    sc = ext[ext.use == "score"].set_index("level").value
    assert ng["primary_ner"] == 100 - sc["primary"] == 73.0
    assert ng["secondary_ner"] == 100 - (sc["lower_secondary"] + sc["upper_secondary"]) / 2 == 64.5
    assert ng["enrol_year"] == 2020


def test_leaks_and_group(ng):
    assert ng["access_leak"] == 27.0
    assert ng["retention_leak"] == 8.5
    assert ng["lays"] == 5.04
    assert ng["group"] == "Double leak"  # access leak >= 25 and LAYS < 7
    assert ng["lead"] == "access"


def test_scores_use_the_110_country_scales(ng):
    c = pd.DataFrame(rows("countries.json"))
    for k in ["access_leak", "retention_leak", "learning_leak"]:
        lo, hi = c[k].min(), c[k].max()
        # published leaks are rounded to 1 decimal, so allow for that
        assert abs(ng[k + "_score"] - (ng[k] - lo) / (hi - lo) * 100) < 0.5, k
    assert abs(ng["leak_index"] - (ng["access_leak_score"] + ng["retention_leak_score"] + ng["learning_leak_score"]) / 3) < 0.1
    assert ng["would_rank"] == int((c.leak_index > ng["leak_index"]).sum()) + 1 == 34
    assert ng["n_with_nigeria"] == 111


def test_group_holds_on_the_cross_check_figures():
    """The newer modelled rate (26%) and MICS 2021 (25.6%) both keep the access leak at 25+ (Double leak)."""
    ext = pd.read_csv(ROOT / "data/external/nigeria_uis.csv")
    prim = ext[(ext.level == "primary")].value
    assert (prim >= 25).all()
