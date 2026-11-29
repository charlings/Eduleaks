"""Pipeline tests: rebuild everything from data/raw and check the numbers the dashboard and pitch rely on.

Extend these (see docs/team.md). If a test fails after you changed the method on purpose,
update the expected value AND say so in your pull request.
"""
import json
import subprocess
import sys
from pathlib import Path

import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]
GROUPS = {"Double leak", "Learning leak", "Enrolment leak", "On track"}


@pytest.fixture(scope="session")
def built(tmp_path_factory):
    out = tmp_path_factory.mktemp("processed")
    subprocess.run([sys.executable, str(ROOT / "scripts/build.py"), str(ROOT / "data/raw"), str(out)],
                   check=True, capture_output=True)
    return out


def rows(folder, name):
    return pd.DataFrame(json.load(open(Path(folder) / name))["rows"])


def test_country_panel_shape(built):
    c = rows(built, "countries.json")
    assert len(c) == 110
    assert c.country.is_unique and c.code.is_unique
    assert set(c.group) == GROUPS


def test_index_bounds_and_rank(built):
    c = rows(built, "countries.json")
    for k in ["leak_index", "access_leak_score", "retention_leak_score", "learning_leak_score"]:
        assert c[k].between(0, 100).all(), k
    assert c.sort_values("rank").leak_index.is_monotonic_decreasing


def test_group_rules(built):
    c = rows(built, "countries.json")
    losing = (c.retention_leak >= 25) | (c.access_leak >= 25)
    low = c.lays < 7
    assert (c[losing & low].group == "Double leak").all()
    assert (c[~losing & ~low].group == "On track").all()


def test_headline_numbers(built):
    o = rows(built, "oos_regions.json")
    v = lambda r, y: o[(o.region == r) & (o.year == y)].out_of_school.item() / 1e6  # noqa: E731
    assert round(v("World", 2019), 1) == 257.0
    assert round(v("Sub-Saharan Africa", 2019) / v("World", 2019) * 100, 1) == 39.8
    assert round(v("Sub-Saharan Africa", 2019) - v("Sub-Saharan Africa", 2010), 1) == 14.6
    c = rows(built, "countries.json")
    assert c[["retention_leak", "lays"]].corr().iloc[0, 1] < -0.75


def test_committed_outputs_are_current(built):
    """data/processed must match a fresh rebuild: run `python scripts/build.py` before you commit."""
    for name in ["countries.json", "oos_regions.json", "history.json", "lays_income.json", "gender_regions.json",
                 "nigeria_spotlight.json"]:
        fresh, committed = rows(built, name), rows(ROOT / "data/processed", name)
        pd.testing.assert_frame_equal(fresh, committed, check_dtype=False, obj=name)
