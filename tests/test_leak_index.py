"""Method tests for the Leak Index (issue: Add tests for the Leak Index).

Each test protects one rule the dashboard, deck and pitch rely on. They reuse the `built` fixture idea from
test_pipeline.py: rebuild everything from data/raw into a temp folder and test that fresh output.
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw"
LEAKS = ["access_leak", "retention_leak", "learning_leak"]
# countries.json rounds leaks/NER to 1 dp and LAYS to 2 dp, and computes from unrounded values,
# so a recomputed leak can differ from the stored one by up to two rounding steps.
TOL = 0.11


@pytest.fixture(scope="module")
def built(tmp_path_factory):
    out = tmp_path_factory.mktemp("processed")
    subprocess.run([sys.executable, str(ROOT / "scripts/build.py"), str(RAW), str(out)], check=True, capture_output=True)
    return out


@pytest.fixture(scope="module")
def c(built):
    return pd.DataFrame(json.load(open(built / "countries.json"))["rows"])


def frontier():
    lays = pd.read_csv(RAW / "learning_adjusted_years.csv")
    lays.columns = ["entity", "code", "year", "lays"]
    return lays[(lays.year == 2020) & lays.code.str.len().eq(3)].lays.max()


def test_no_negative_leaks_and_scores_span_0_to_100(c):
    """Clipping and min-max scaling: a negative leak or a score outside 0-100 means the formula broke."""
    for k in LEAKS:
        assert (c[k] >= 0).all(), k
        assert c[k + "_score"].min() == 0 and c[k + "_score"].max() == 100, k


def test_leaks_follow_their_formulas(c):
    """The three leaks are exactly what README and the dashboard say they are."""
    assert ((100 - c.primary_ner).clip(lower=0) - c.access_leak).abs().max() <= TOL
    assert ((c.primary_ner - c.secondary_ner).clip(lower=0) - c.retention_leak).abs().max() <= TOL
    assert ((frontier() - c.lays).clip(lower=0) - c.learning_leak).abs().max() <= TOL


def test_frontier_is_singapore_2020():
    """Learning leak is measured against the best 2020 LAYS; if the raw data or the year changes, the pitch line must too."""
    assert round(frontier(), 2) == 12.81


def test_index_is_equal_weight_mean_and_rank_is_consistent(c):
    """Leak Index = mean of the three scores; ranks are 1..N with no gaps and follow the index.
    (Ranks use unrounded values, so two countries can show the same rounded index, e.g. Honduras and Lesotho 46.5.)"""
    mean = c[[k + "_score" for k in LEAKS]].mean(axis=1)
    assert (mean - c.leak_index).abs().max() <= 0.1
    assert sorted(c["rank"]) == list(range(1, len(c) + 1))
    assert c.sort_values("rank").leak_index.is_monotonic_decreasing


def test_every_country_is_in_exactly_the_right_group(c):
    """All four group rules, not just Double leak and On track."""
    losing = (c.retention_leak >= 25) | (c.access_leak >= 25)
    low = c.lays < 7
    expected = pd.Series("On track", index=c.index)
    expected[losing] = "Enrolment leak"
    expected[low] = "Learning leak"
    expected[losing & low] = "Double leak"
    assert (expected == c.group).all()
    assert c.group.value_counts().to_dict() == {"On track": 63, "Double leak": 37, "Learning leak": 7, "Enrolment leak": 3}


def test_gender_flag_matches_secondary_gap(c):
    """'Girls behind' must mean boys' secondary NER exceeds girls' by more than 5 points.
    The flag uses the unrounded gap, so a stored gap of exactly +/-5.0 can carry either label (Iran, Marshall Islands)."""
    gap = c.sec_gap_boys_minus_girls
    assert (c[gap > 5.05].gender_flag == "Girls behind").all()
    assert (c[gap < -5.05].gender_flag == "Boys behind").all()
    assert (c[gap.between(-4.95, 4.95)].gender_flag == "Near parity").all()
    assert (c[c.gender_flag == "Girls behind"].sec_gap_boys_minus_girls >= 4.95).all()


def test_regions_add_up_to_world(built):
    """The 7 World Bank regions must sum to the World total, or regional shares in the deck are wrong."""
    o = pd.DataFrame(json.load(open(built / "oos_regions.json"))["rows"])
    world = o[o.region == "World"].set_index("year").out_of_school
    regions = o[o.region != "World"].groupby("year")
    complete = regions.region.nunique() == 7
    total = regions.out_of_school.sum()[complete]
    rel = (total - world.reindex(total.index)).abs() / world.reindex(total.index)
    assert len(total) > 0 and rel.max() < 0.01


def test_only_real_countries_and_known_gaps(c):
    """No regional aggregate leaks into the country table; Nigeria's absence and the carried-forward LAYS are intentional."""
    assert c.code.str.fullmatch(r"[A-Z]{3}|OWID_KOS").all()
    assert "NGA" not in set(c.code)
    assert int(c.lays_2018_eq_2020.sum()) == 11


def test_published_csv_matches_pipeline(c):
    """leak_index_countries.csv (published on Pages) must agree with countries.json (used by the dashboard)."""
    csv = pd.read_csv(ROOT / "data/processed/leak_index_countries.csv")
    assert list(csv.code) == list(c.code)
    for k in ["leak_index", "rank", "group"] + LEAKS:
        assert (csv[k] == c[k]).all(), k


def test_independent_validation_passes():
    """scripts/validate.py recomputes everything from raw rows with separate code; it must find 0 mismatches."""
    r = subprocess.run([sys.executable, str(ROOT / "scripts/validate.py"), str(RAW),
                        str(ROOT / "data/processed/leak_index_countries.csv")], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout


def test_sensitivity_baseline_and_committed_output(built, tmp_path):
    """The sensitivity script runs on fresh pipeline output, its baseline is the published ranking, and the
    committed sensitivity.csv is current."""
    shutil.copy(built / "countries.json", tmp_path / "countries.json")
    subprocess.run([sys.executable, str(ROOT / "scripts/sensitivity.py"), str(tmp_path)], check=True, capture_output=True)
    s = pd.read_csv(tmp_path / "sensitivity.csv")
    base = s.iloc[0]
    assert base.top20_kept == 20 and base.spearman == 1.0 and base.groups_changed == 0
    assert (s[s.kind.str.startswith("weights")].spearman >= 0.95).all()
    pd.testing.assert_frame_equal(s, pd.read_csv(ROOT / "data/processed/sensitivity.csv"))
