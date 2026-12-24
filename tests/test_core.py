# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""Automatic checks of the maths against hand-computed answers, the leakage guard, hashing and the number checker."""
import numpy as np
import pandas as pd
import pytest

from rof.backtest import GroupData
from rof.complexity import density, eci_pci, proximity, rca
from rof.data.synthetic import generate
from rof.hashing import sha256_df, sha256_text
from rof.numcheck import check_numbers
from rof.schema import validate
from rof.stats import holm, place_metrics

CFG = {"smooth_years": 3, "candidate_max_rca": 0.5, "success_min_rca": 1.0}


def test_rca_hand_example():
    X = np.array([[10.0, 0.0], [5.0, 5.0]])
    # total 20; place0 share of a0 = 1, world share of a0 = 15/20 -> RCA = 1/0.75
    R = rca(X)
    assert R[0, 0] == pytest.approx(4 / 3)
    assert R[0, 1] == 0
    assert R[1, 1] == pytest.approx((5 / 10) / (5 / 20))


def test_proximity_hand_example():
    M = np.array([[1, 1, 0], [1, 0, 0], [1, 1, 1]], dtype=bool)
    phi = proximity(M)
    # a0 ubiquity 3, a1 ubiquity 2, both in 2 places -> 2/max(3,2)
    assert phi[0, 1] == pytest.approx(2 / 3)
    assert phi[1, 2] == pytest.approx(1 / 2)
    assert np.allclose(phi, phi.T) and np.all(np.diag(phi) == 0)


def test_density_range():
    rng = np.random.default_rng(0)
    M = rng.random((20, 30)) < 0.3
    d = density(M, proximity(M))
    assert d.min() >= 0 and d.max() <= 1 + 1e-12


def test_eci_sign_follows_diversity():
    rng = np.random.default_rng(1)
    M = rng.random((30, 40)) < np.linspace(0.1, 0.8, 30)[:, None]
    eci, _ = eci_pci(M)
    ok = ~np.isnan(eci)
    assert np.corrcoef(eci[ok], M.sum(1)[ok])[0, 1] > 0


def test_df_hash_ignores_row_order():
    df = pd.DataFrame({"a": [1, 2, 3], "b": ["x", "y", "z"]})
    assert sha256_df(df) == sha256_df(df.iloc[::-1])
    assert sha256_text("abc") == "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"


def test_number_checker():
    facts = [{"value": 37.5}, {"value": 1_250_000_000}, {"value": 0.62}]
    assert check_numbers("Chance is 37.5% and the market is USD 1.25 billion; relatedness 0.62.", facts)["passed"]
    bad = check_numbers("Chance is 88.4% this year.", facts)
    assert not bad["passed"] and "88.4%" in bad["unmatched"]


def test_no_leakage_in_training():
    df = validate(generate(seed=1, years=(2000, 2016), n_products=30, n_industries=10, n_capabilities=12))
    g = GroupData(df[(df.outcome == "exports") & (df.place_level == "country")], CFG)
    tr = g.train_set(2012, 5, 10**9, 0)
    assert len(tr) > 0
    assert (tr["cutoff"] + tr["horizon"] <= 2012).all()


def test_features_do_not_use_future():
    df = validate(generate(seed=2, years=(2000, 2014), n_products=30, n_industries=10, n_capabilities=12))
    sub = df[(df.outcome == "exports") & (df.place_level == "country")]
    g1 = GroupData(sub, CFG)
    g2 = GroupData(sub[sub.year <= 2008], CFG)
    t1 = g1.table(2008, 5).drop(columns=["label", "horizon"]).reset_index(drop=True)
    t2 = g2.table(2008, 5).drop(columns=["label", "horizon"]).reset_index(drop=True)
    pd.testing.assert_frame_equal(t1, t2)


def test_metrics_and_holm():
    y = np.array([1, 0, 1, 0, 0])
    m = place_metrics(y, np.array([0.9, 0.1, 0.8, 0.2, 0.3]), k=2)
    assert m["auc"] == 1.0 and m["p_at_2"] == 1.0
    assert holm([0.01, 0.04, 0.03]) == pytest.approx([0.03, 0.06, 0.06])


def test_synthetic_is_deterministic():
    a = generate(seed=5, years=(2000, 2003), n_products=10, n_industries=5, n_capabilities=8)
    b = generate(seed=5, years=(2000, 2003), n_products=10, n_industries=5, n_capabilities=8)
    assert sha256_df(a) == sha256_df(b)


class FakeLLM:
    """Stands in for a real model so the AI code paths are tested without a server."""
    enabled = True

    def __init__(self, reply):
        self.reply = reply
        self.calls = 0

    def chat(self, system, user, json_mode=False):
        self.calls += 1
        return self.reply(user) if callable(self.reply) else self.reply


def test_llm_rerank_valid_and_fallback():
    from rof.methods.llm_rank import rerank_place
    rows = pd.DataFrame({c: np.linspace(0, 1, 6) for c in ["density", "rca_now", "rca_trend", "pci", "activity_growth", "ubiquity"]})
    base = np.array([0.1, 0.9, 0.5, 0.3, 0.7, 0.2])
    import json as _j
    # model reverses whatever codes it is shown
    def rev(user):
        codes = [c for c in _j.loads(user.split("Candidates:\n")[1].split("\nRank")[0])]
        return _j.dumps({"ranking": [c["code"] for c in codes][::-1]})
    new, audit = rerank_place(FakeLLM(rev), rows, base, k=3, seed=0, place_context={})
    assert audit["status"] == "ok"
    top3 = set(np.argsort(-base)[:3])
    assert set(np.argsort(-new)[:3]) == top3          # only the top-k are reordered
    assert np.all(new[list(top3)] > 1) and np.all(new[[0, 5, 3]] <= 1)
    new2, audit2 = rerank_place(FakeLLM("not json"), rows, base, k=3, seed=0, place_context={})
    assert audit2["status"].startswith("fallback")
    assert list(np.argsort(-new2)[:3]) == list(np.argsort(-base)[:3])


def test_llm_plan_rejects_invented_numbers():
    from rof.opportunities import llm_plan
    row = pd.Series({"place_name": "X", "activity_name": "Y", "related_strengths": "Z", "ml_prob": 0.375,
                     "density": 0.62, "rca_now": 0.1, "pci": 1.2, "value_now": 1000.0, "world_size": 2.5e9,
                     "growth_pct_per_year": 4.2, "rank": 1, "data_year": 2024})
    good = FakeLLM("A 37.5% chance; relatedness 0.62; market USD 2.5 billion growing 4.2% a year.")
    text, audit = llm_plan(good, row, "exports", "TEMPLATE")
    assert audit["status"] == "llm_checked" and text != "TEMPLATE"
    bad = FakeLLM("This will create 50,000 jobs and 99.9% success.")
    text, audit = llm_plan(bad, row, "exports", "TEMPLATE")
    assert text == "TEMPLATE" and bad.calls == 2


def test_full_pipeline_small(tmp_path, capsys):
    """Runs the whole study on tiny synthetic data, with a fake AI, and checks every fingerprint. The second calculation
    (tools/recheck_from_data.py) must agree with the run, and must find a changed number in each kind of file."""
    import json
    import shutil
    import sys
    import threading
    from http.server import HTTPServer
    from pathlib import Path

    import yaml

    from rof.pipeline import ROOT, run
    from rof.verify import verify_run
    from tests.mock_ollama import H as MockHandler

    srv = HTTPServer(("127.0.0.1", 0), MockHandler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    cfg = yaml.safe_load((ROOT / "config.yaml").read_text())
    cfg["data"]["years"] = [2000, 2012]
    cfg["data"]["synthetic_sizes"] = {"n_products": 25, "n_industries": 12, "n_capabilities": 10}
    cfg["backtest"].update({"primary_cutoff": 2006, "llm_cutoffs": [2006], "n_bootstrap": 200, "extra_baselines": True})
    cfg["llm"].update({"provider": "ollama", "base_url": f"http://127.0.0.1:{srv.server_port}"})
    cfgp = tmp_path / "cfg.yaml"
    cfgp.write_text(yaml.safe_dump(cfg))
    out = "outputs/_test_runs"
    try:
        rd = run(str(cfgp), out)
        assert verify_run(rd)
        res = pd.read_csv(rd / "backtest/results_per_place.csv")
        assert {"C_qwen2.5-7b-instruct", "C_llama3.1-8b", "B_ml", "A_density"} <= set(res["method"])
        assert (rd / "reports/world.html").exists() and any((rd / "reports/india_states").glob("*.html"))
        assert "KEYUR SHAILESHKUMAR PATEL" in (rd / "reports/world.md").read_text()
        assert "Use of AI assistance" in (rd / "reports/world.md").read_text()
        assert "ai_assistance" in (rd / "manifest.json").read_text()
        opps = pd.read_csv(rd / "forecast/opportunities.csv")
        assert not opps["activity_id"].isin(["P007", "I005"]).any()           # demo level 1 never shown
        assert (rd / "forecast/safety_exclusions_log.csv").exists() and (rd / "forecast/safety_warnings_log.csv").exists()
        assert (rd / "safety_policy_used.yaml").exists()
        assert "Safety policy and transparency" in (rd / "reports/world.md").read_text()
        # reader guides: every column of every table is explained
        assert (rd / "READ_ME_FIRST.html").exists() and (rd / "DATA_DICTIONARY.md").exists()
        dd = pd.read_csv(rd / "DATA_DICTIONARY.csv")
        assert (dd["meaning"] != "(not yet described)").all(), dd[dd["meaning"] == "(not yet described)"]
        # the second calculation agrees; a changed value, outcome, score or AI answer is found
        sys.path.insert(0, str(ROOT / "tools"))
        from recheck_from_data import main as recheck

        def changed(name, column, row, value):
            t = pd.read_csv(rd / name)
            t.loc[t.index[row(t)][0], column] = value
            t.to_csv(copy / name, index=False)

        def other_answers():                                             # every ranking of one AI model the other way round
            asked = [json.loads(x) for x in (rd / "logs/llm_calls.jsonl").read_text().splitlines()]
            for q in asked:
                if q["model"] == "llama3.1:8b" and '"ranking"' in q["response"]:
                    q["response"] = json.dumps({"ranking": json.loads(q["response"])["ranking"][::-1]})
            (copy / "logs/llm_calls.jsonl").write_text("".join(json.dumps(x) + "\n" for x in asked))

        capsys.readouterr()
        assert recheck(["--run", str(rd), "--main-year", "2006"]) == 0
        assert "Everything agrees" in capsys.readouterr().out
        copy = tmp_path / "copy"
        for change, words in [
            (lambda: changed("data/prepared_exports_country.csv", "value", lambda t: t["year"] == 2006, 1e15), "candidates, outcomes"),
            (lambda: changed("backtest/predictions_primary_exports_state.csv", "label", lambda t: t["label"] == 0, 1), "one by one"),
            (lambda: changed("backtest/results_per_place.csv", "auc", lambda t: (t["method"] == "R_random") & (t["cutoff"] == 2006) & t["auc"].notna(), 0.123),
             "wrong: ['R_random']"),
            (other_answers, "llama3.1-8b: the numbers it was shown, its answer")]:
            shutil.rmtree(copy, ignore_errors=True)
            shutil.copytree(rd, copy, ignore=shutil.ignore_patterns("reports", "forecast"))
            change()
            assert recheck(["--run", str(copy), "--main-year", "2006"]) == 1
            wrong = [line for line in capsys.readouterr().out.splitlines() if line.startswith("WRONG")]
            assert any(words in line for line in wrong) and not any("qwen" in line for line in wrong if words.startswith("llama")), (words, wrong)
        # tools/top5_overlap.py makes the ranking of a test year again and compares it with the scores that the run saved
        from top5_overlap import ranking_again
        table = pd.read_csv(rd / "data/prepared_exports_country.csv")
        assert {"score_A_density", "score_B_ml"} <= set(ranking_again(rd, table, "exports_country", 2007))
        shutil.rmtree(copy)
        shutil.copytree(rd, copy, ignore=shutil.ignore_patterns("reports", "forecast"))
        changed("backtest/results_per_place.csv", "ap",
                lambda t: (t["group"] == "exports_country") & (t["method"] == "B_ml") & (t["cutoff"] == 2007) & t["ap"].notna(), 0.123)
        with pytest.raises(SystemExit, match="but the run saved 0.123"):
            ranking_again(copy, table, "exports_country", 2007)
        # run history: a second identical run shows zero change
        rd2 = run(str(cfgp), out)
        assert verify_run(rd2)
        hist = (ROOT / out / "run_history.jsonl").read_text().strip().splitlines()
        assert len(hist) == 2
        comp = (rd2 / "COMPARISON_WITH_PREVIOUS_RUN.md").read_text()
        assert "+0.0000" in comp or "-0.0000" in comp or "0.0000 |" in comp
        assert all(x not in comp for x in ["+0.0001", "-0.0001"])
    finally:
        srv.shutdown()
        shutil.rmtree(ROOT / out, ignore_errors=True)


# ---------- safety policy ----------

def test_safety_policy_levels():
    from rof.pipeline import ROOT
    from rof.safety import SafetyPolicy
    pol = SafetyPolicy.load(ROOT / "safety/safety_policy.yaml")
    assert pol.match("HS9301")["safety_level"] == 1          # arms
    assert pol.match("HS3602")["safety_level"] == 1          # explosives
    assert pol.match("HS2844")["safety_level"] == 2          # radioactive: shown with a warning
    assert pol.match("HS2844")["safety_warning"]
    assert pol.match("HS0101")["safety_level"] == 3          # ordinary product
    assert pol.match("P007")["safety_level"] == 3            # demo rules only apply to synthetic data
    demo = SafetyPolicy.load(ROOT / "safety/safety_policy.yaml", synthetic=True)
    assert demo.match("P007")["safety_level"] == 1 and demo.match("P010")["safety_level"] == 2


def test_safety_place_specific_rule():
    from rof.safety import SafetyPolicy
    pol = SafetyPolicy({"level2": [{"id": "X", "codes": ["HS1801"], "warning": "w", "places": ["AAA"]}]})
    assert pol.match("HS1801", "AAA")["safety_level"] == 2
    assert pol.match("HS1801", "BBB")["safety_level"] == 3


def test_safety_never_changes_scores_only_what_is_shown():
    """Level 1 is held back and logged with its true rank; level 2 keeps its true score; nothing else moves."""
    import yaml

    from rof.backtest import GroupData
    from rof.data.synthetic import generate
    from rof.hashing import Manifest
    from rof.opportunities import forecast_group
    from rof.pipeline import ROOT
    from rof.safety import SafetyPolicy

    cfg = yaml.safe_load((ROOT / "config.yaml").read_text())
    df = generate(seed=1, years=(2000, 2010), n_products=25, n_industries=12, n_capabilities=10)
    gdf = df[(df["outcome"] == "exports") & (df["place_level"] == "country")]
    g = GroupData(gdf, cfg["features"])
    m = Manifest("t", cfg, ROOT / "rof")
    pol = SafetyPolicy({"level1": [{"id": "T1", "codes": ["P000", "P001", "P002"]}],
                        "level2": [{"id": "T2", "codes": ["P003", "P004"], "warning": "w"}]})
    top0, _, x0 = forecast_group("exports_country", g, cfg, None, m, SafetyPolicy.empty())
    top1, _, x1 = forecast_group("exports_country", g, cfg, None, m, pol)
    assert len(x0) == 0 and len(x1) > 0
    assert not top1["activity_id"].isin(["P000", "P001", "P002"]).any()      # level 1 never shown
    assert set(x1["activity_id"]) <= {"P000", "P001", "P002"}                 # ...but always logged
    for pid, sub in top1.groupby("place_id"):                                # ranks shown stay 1..N
        assert list(sub.sort_values("rank")["rank"]) == list(range(1, len(sub) + 1))
    # scores are identical with and without the policy
    a = top0.set_index(["place_id", "activity_id"])["final_score"]
    b = top1.set_index(["place_id", "activity_id"])["final_score"]
    common = a.index.intersection(b.index)
    assert len(common) and np.allclose(a[common], b[common])
    # the true rank (rank_all) of every shown item matches the run without the policy
    r0 = top0.set_index(["place_id", "activity_id"])["rank_all"]
    r1 = top1.set_index(["place_id", "activity_id"])["rank_all"]
    assert (r0[common] == r1[common]).all()
    w = top1[top1["activity_id"].isin(["P003", "P004"])]
    assert (w["safety_level"] == 2).all() and (w["safety_warning"] == "w").all()


def test_self_tuning_uses_only_past_years():
    """Tuning picks settings using the newest PAST cutoff as validation; tested years are never seen."""
    import yaml

    from rof.backtest import GroupData, ml_settings
    from rof.pipeline import ROOT

    cfg = yaml.safe_load((ROOT / "config.yaml").read_text())
    df = generate(seed=3, years=(2000, 2014), n_products=30, n_industries=10, n_capabilities=10)
    g = GroupData(df[(df["outcome"] == "exports") & (df["place_level"] == "country")], cfg["features"])
    cutoff = 2012
    tr = g.train_set(cutoff, 3, 400_000, 1)
    assert (tr["cutoff"] + tr["horizon"] <= cutoff).all()
    params, audit = ml_settings(cfg, tr, 1)
    assert audit["tuned"] and audit["validation_cutoff"] == tr["cutoff"].max() < cutoff
    assert len(audit["scores"]) == len(cfg["ml_tuning"]["grid"])
    cfg["ml_tuning"]["enabled"] = False
    p2, a2 = ml_settings(cfg, tr, 1)
    assert not a2["tuned"] and p2 == cfg["ml_params"]


# ---------- known-answer checks (validity gates) ----------
def test_known_answer_static_checks_pass():
    from rof.checks import static_checks
    rows = static_checks()
    assert rows and all(r["passed"] for r in rows)


def test_known_answer_data_checks_on_synthetic():
    """Planted signals are found and shuffled answers fall to chance on the study's own (demo) data."""
    import yaml

    from rof.checks import data_checks
    from rof.pipeline import ROOT

    cfg = yaml.safe_load((ROOT / "config.yaml").read_text())
    cfg["backtest"]["primary_cutoff"] = 2008
    df = generate(seed=4, years=(2000, 2014), n_products=40, n_industries=10, n_capabilities=12)
    g = GroupData(df[(df["outcome"] == "exports") & (df["place_level"] == "country")], cfg["features"])
    rows = data_checks("exports_country", g, cfg, 7)
    gates = {(r["gate"], r["method"]): r for r in rows}
    assert gates[("G3 planted signal", "A_density")]["passed"]
    assert gates[("G3 planted signal", "B_ml")]["passed"]
    assert gates[("G4 shuffled answers", "A_density")]["passed"]
    assert gates[("G4 shuffled answers", "B_ml")]["passed"]


def test_known_answer_catches_flat_and_lazy_scorers():
    """A scorer that gives everything the same score, or an AI that echoes its input, must FAIL."""
    import json as _j

    from rof.checks import flat_checks, gate_status, llm_checks, status_for

    cfg = {"checks": {}, "backtest": {}}
    preds = pd.DataFrame({"place_id": np.repeat(["a", "b", "c"], 5), "score_A_density": np.tile(np.linspace(0, 1, 5), 3),
                          "score_X_flat": 0.3})
    rows = flat_checks("g", preds, cfg, 3)
    res = {r["method"]: r["passed"] for r in rows}
    assert res["A_density"] and not res["X_flat"]

    def echo(user):
        rows_ = _j.loads(user.split("Candidates:\n")[1].split("\nRank")[0])
        return _j.dumps({"ranking": [r["code"] for r in rows_]})

    def reader(user):
        rows_ = _j.loads(user.split("Candidates:\n")[1].split("\nRank")[0])
        rows_.sort(key=lambda r: -r["density"])
        return _j.dumps({"ranking": [r["code"] for r in rows_]})

    bad = llm_checks({"echo": FakeLLM(echo)}, cfg, 1, lambda m: "C_" + m)
    good = llm_checks({"reader": FakeLLM(reader)}, cfg, 1, lambda m: "C_" + m)
    assert not all(r["passed"] for r in bad) and all(r["passed"] for r in good)
    st = gate_status(pd.DataFrame(rows + bad))
    assert status_for(st, "g", "C_echo").startswith("uninformative") and status_for(st, "g", "A_density") == "passed"
    assert status_for(st, "g", "X_flat").startswith("uninformative")


# ---------- census data (India Economic Census years with gaps) ----------
def test_census_mode_uses_next_census_and_past_only():
    df = generate(seed=6, years=(1990, 2013), n_products=20, n_industries=12, n_capabilities=10)
    df = df[(df["outcome"] == "employment") & (df["place_level"] == "state") & df["year"].isin([1990, 1998, 2005, 2013])]
    g = GroupData(df, CFG)
    assert g.census and g.cutoffs({"first_cutoff": 2002}) == [1990, 1998, 2005]
    t = g.table(1998, 5)
    assert (t["horizon"] == 7).all() and t["label"].notna().all()   # outcome = next census (2005)
    tr = g.train_set(2005, 5, 10**6, 0)
    assert set(tr["cutoff"]) == {1990, 1998} and (tr["cutoff"] + tr["horizon"] <= 2005).all()
    assert g.table(2013, 5)["label"].isna().all()                    # latest census: no outcome yet


def test_exploratory_limits_keep_registered_years_sealed():
    from rof.pipeline import exploratory_limits

    class M:
        def __init__(self):
            self.data, self.w = {}, []

        def warn(self, x):
            self.w.append(x)

    yearly = generate(seed=2, years=(2000, 2020), n_products=8, n_industries=4, n_capabilities=6)
    yearly = yearly[yearly["outcome"] == "exports"]
    census = yearly[yearly["year"].isin([2000, 2005, 2013])].assign(place_level="taluka")
    cfg = {"backtest": {"llm_cutoffs": [2015]}, "exploratory": {"last_cutoff": 2009, "census_last_year": 2005}}
    m = M()
    out = exploratory_limits(cfg, pd.concat([yearly, census]), m)
    assert cfg["backtest"]["last_cutoff"] == 2009 and cfg["backtest"]["llm_cutoffs"] == []
    assert out[out["place_level"] == "taluka"]["year"].max() == 2005
    assert out[out["place_level"] == "country"]["year"].max() == 2020   # yearly data kept; only tested years limited
    assert any("EXPLORATORY" in w for w in m.w)


def test_authorship_branding_and_no_other_email():
    """Every code file carries the author/lab header; the only email anywhere is the lab address."""
    import re
    from pathlib import Path

    from rof.authorship import LAB_EMAIL, author_dict

    root = Path(__file__).resolve().parents[1]
    code = [p for p in root.rglob("*.py") if "outputs" not in p.parts and ".venv" not in p.parts and p.stat().st_size > 0]
    assert code
    for p in code:
        head = p.read_text(encoding="utf-8").splitlines()[:7]
        assert head[1] == "# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)", p
        assert head[6].startswith("# License: AGPL-3.0-only"), p
    email = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+\.[A-Za-z0-9.-]*[A-Za-z]")
    allowed = {LAB_EMAIL, "noreply@anthropic.com"}
    texts = {".py", ".md", ".cff", ".yaml", ".toml", ".txt", ".sh", ".bat", ".html"}
    for p in root.rglob("*"):
        if not p.is_file() or "outputs" in p.parts or ".venv" in p.parts:
            continue
        if p.suffix not in texts and p.name not in {"LICENSE", "Dockerfile"}:
            continue
        found = set(email.findall(p.read_text(encoding="utf-8", errors="ignore"))) - allowed
        assert not found, (p, found)
    d = author_dict()
    assert d["publisher"].startswith("KP26 Research Lab") and d["lab_contact"] == LAB_EMAIL
    assert "AGPL-3.0-only" in d["license_code"]
    for bad in ("Ltd", "Limited", "Director"):
        assert bad not in d["publisher"]


def test_release_metadata_is_complete_and_fresh():
    """The package carries its own reproducibility metadata, and it matches the real files."""
    import re
    import subprocess
    import sys
    from pathlib import Path

    import yaml

    from rof import __version__

    root = Path(__file__).resolve().parents[1]
    for name in ("CITATION.cff", "LICENSE", "NOTICE.md", "COMMERCIAL.md", "REPRODUCE.md", "SHA256SUMS.txt"):
        assert (root / name).is_file(), f"missing {name}"
    cff = yaml.safe_load((root / "CITATION.cff").read_text(encoding="utf-8"))
    assert str(cff["version"]) == __version__
    r = subprocess.run([sys.executable, str(root / "tools" / "make_release.py"), "--check"], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr
    # the pages that name the number of tests name the right one
    n = Path(__file__).read_text(encoding="utf-8").count("\ndef test_")
    for name in ("README.md", "wiki/Home.md", "docs/IMPACT.md"):
        said = re.findall(r"(\d+) (?:automatic )?tests\b", (root / name).read_text(encoding="utf-8"))
        assert said and set(said) == {str(n)}, f"{name} says {said}, but there are {n} tests"


def test_authors_yaml_matches_code():
    from pathlib import Path

    import yaml

    from rof.authorship import AUTHOR_AFFILIATIONS, AUTHOR_NAME, AUTHOR_NOTE, AUTHOR_ORCID

    a = yaml.safe_load((Path(__file__).resolve().parents[1] / "AUTHORS.yaml").read_text(encoding="utf-8"))
    who = a["authors"][0]
    assert who["name"] == AUTHOR_NAME and who["orcid"] == AUTHOR_ORCID
    assert who["affiliations"] == AUTHOR_AFFILIATIONS and a["note"] == AUTHOR_NOTE


# ---------- data sources added in 0.5.0 (ILOSTAT, DGCI&S) ----------

def test_ilostat_balanced_panel_and_gap_filling(tmp_path):
    """Only countries with every panel year stay; a missing industry-year is filled, never read as 'no jobs'."""
    from rof.data import ilostat
    rows = []
    for c, years in {"AAA": range(2008, 2021), "BBB": range(2009, 2021)}.items():   # BBB misses 2008: dropped
        for y in years:
            for code, v in {"A01": 10.0, "C10": 5.0}.items():
                if c == "AAA" and code == "C10" and y == 2012:
                    continue                                                        # one gap inside the series
                rows.append({"ref_area": c, "source": "x", "indicator": ilostat.INDICATOR, "sex": "SEX_T",
                             "classif1": f"EC2_ISIC4_{code}", "time": y, "obs_value": v + (y - 2008)})
            rows.append({"ref_area": c, "source": "x", "indicator": ilostat.INDICATOR, "sex": "SEX_T",
                         "classif1": "EC2_ISIC4_TOTAL", "time": y, "obs_value": 99.0})
    rows.append({"ref_area": "X01", "source": "x", "indicator": ilostat.INDICATOR, "sex": "SEX_T",
                 "classif1": "EC2_ISIC4_A01", "time": 2010, "obs_value": 1.0})
    pd.DataFrame(rows).to_csv(tmp_path / f"{ilostat.INDICATOR}.csv.gz", index=False)
    df = validate(ilostat.build(tmp_path))
    assert set(df["place_id"]) == {"AAA"}
    assert set(df["activity_id"]) == {"ISICA01", "ISICC10"}
    assert sorted(df["year"].unique()) == list(range(2008, 2021))
    gap = df[(df["activity_id"] == "ISICC10") & (df["year"] == 2012)]["value"].iloc[0]
    assert gap == pytest.approx((5.0 + 4) * 1000)                                  # straight line: 2011 = 8, 2013 = 10


def test_dgcis_states_and_unspecified_dropped(tmp_path):
    import json
    from rof.data import dgcis
    rows = [{"STATE": "GUJARAT", "HS_CODE": "0104", "COMMODITY": "LIVE SHEEP AND GOATS", "DVALUE": "100"},
            {"STATE": "ANDAMAN & NICOBAR", "HS_CODE": "303", "COMMODITY": "FISH FROZEN", "DVALUE": "7"},
            {"STATE": "UNSPECIFIED", "HS_CODE": "0104", "COMMODITY": "LIVE SHEEP AND GOATS", "DVALUE": "5"}]
    (tmp_path / "FY2017.json").write_text(json.dumps({"fy": 2017, "rows": rows}))
    rows2 = [dict(r, STATE="ANDAMAN AND NICOBAR ISLANDS") if r["STATE"].startswith("ANDAMAN") else r for r in rows]
    (tmp_path / "FY2018.json").write_text(json.dumps({"fy": 2018, "rows": rows2}))
    df = validate(dgcis.build(tmp_path))
    assert set(df["place_id"]) == {"IN-GJ", "IN-AN"}                                # both spellings -> one place
    assert set(df["activity_id"]) == {"HS0104", "HS0303"}
    assert df["value"].sum() == pytest.approx(214.0)


def test_forecast_only_group_has_no_history_test(tmp_path):
    """A group listed in data.forecast_only_groups gets forward lists but never enters the history test."""
    from pathlib import Path

    import yaml

    from rof.data import synthetic
    from rof.pipeline import ROOT, run
    df = synthetic.generate(seed=1, years=(2000, 2012), n_products=20, n_industries=10, n_capabilities=8)
    extra = df[(df["outcome"] == "exports") & (df["place_level"] == "country")].copy()
    extra["place_level"] = "state"
    extra = extra[extra["year"] >= 2008]
    p = tmp_path / "extra.csv"
    extra.to_csv(p, index=False)
    cfg = yaml.safe_load((ROOT / "config.yaml").read_text())
    cfg["data"]["years"] = [2000, 2012]
    cfg["data"]["synthetic_sizes"] = {"n_products": 20, "n_industries": 10, "n_capabilities": 8}
    cfg["backtest"].update({"primary_cutoff": 2006, "llm_cutoffs": [], "n_bootstrap": 100, "extra_baselines": False})
    cfg["data"]["forecast_only_groups"] = ["exports_state"]
    cfgp = tmp_path / "cfg.yaml"
    cfgp.write_text(yaml.safe_dump(cfg))
    import rof.pipeline as pl
    orig = pl.load_data
    pl.load_data = lambda c, m: validate(pd.concat([orig(c, m), extra], ignore_index=True))
    out = "outputs/_test_runs_fo"
    try:
        rd = run(str(cfgp), out)
        res = pd.read_csv(rd / "backtest/results_per_place.csv")
        assert "exports_state" not in set(res["group"])
        opps = pd.read_csv(rd / "forecast/opportunities.csv")
        assert "exports_state" in set(opps["group"])
    finally:
        pl.load_data = orig
        import shutil
        shutil.rmtree(Path(ROOT) / out, ignore_errors=True)


def test_census_group_main_year_is_2005_and_in_confirmatory_family():
    """Plan 1.2: census data are tested at 2005 (outcome = 2013 census); yearly data at 2015. Method C runs at each."""
    from rof.backtest import compare
    cfg = {"seed": 1, "features": {}, "backtest": {"primary_cutoff": 2015, "n_bootstrap": 50, "metrics": ["auc"]}}
    years = [1990, 1998, 2005, 2013]
    rows = [{"outcome": "employment", "place_level": "state", "place_id": f"S{i}", "place_name": f"S{i}", "parent_id": "IND",
             "continent": "Asia", "activity_id": f"I{j}", "activity_name": f"I{j}", "year": y, "value": float(1 + (i * j + y) % 7)}
            for i in range(12) for j in range(15) for y in years]
    g = GroupData(validate(pd.DataFrame(rows)), cfg["features"])
    assert g.census and g.primary(cfg["backtest"]) == 2005
    res = pd.DataFrame([{"group": "employment_state", "cutoff": c, "is_primary": c == 2005, "method": m, "place_id": f"S{i}",
                         "auc": 0.5 + 0.01 * i * (m == "B_ml")} for c in (1998, 2005) for m in ("A_density", "B_ml") for i in range(12)])
    cmp = compare(res, cfg)
    prim = cmp[cmp["analysis"] == "primary"]
    assert len(prim) == 1 and prim["group"].iloc[0] == "employment_state"


# ---------- results report (registered verdict rule) ----------
def test_results_report_verdicts(tmp_path):
    """The verdict rule of plan 1.2 (Holm p < 0.05 AND positive difference), missing comparisons listed, and a run
    whose metric code fails its known-answer check is reported as NOT VALID."""
    import json
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
    from make_results_report import main

    run = tmp_path / "run"
    (run / "backtest").mkdir(parents=True)
    (run / "checks").mkdir()
    cols = "analysis,group,metric,method_a,method_b,n_places,mean_a,mean_b,mean_diff,ci_low,ci_high,p_value,p_holm,gate_status"
    rows = ["primary,exports_country,auc,A_density,B_ml,200,0.67,0.73,0.06,0.05,0.07,1e-9,1e-8,passed",
            "primary,exports_country,auc,B_ml,C_qwen2.5-7b-instruct,200,0.73,0.70,-0.03,-0.04,-0.02,1e-5,1e-4,passed",
            "primary,exports_country,auc,A_density,C_qwen2.5-7b-instruct,200,0.67,0.68,0.01,-0.01,0.03,0.2,0.4,passed"]
    (run / "backtest/comparisons.csv").write_text(cols + "\n" + "\n".join(rows) + "\n")
    (run / "backtest/leaderboard_by_year.csv").write_text(
        "group,cutoff,method,auc,ap,p_at_10\n" + "\n".join(f"exports_country,2015,{m},{v},0.1,0.1" for m, v in
                                                          [("A_density", 0.67), ("B_ml", 0.73), ("C_qwen2.5-7b-instruct", 0.70)]) + "\n")
    (run / "backtest/results_per_place.csv").write_text("group,cutoff,is_primary,method,place_id,n,auc,ap,p_at_10\n" + "\n".join(
        f"exports_country,2015,True,{m},P{i},{900 + i},{'' if i == 6 else 0.7},{'' if i == 6 else 0.1},0.1" for m in ("A_density", "B_ml") for i in range(7)) + "\n")
    (run / "checks/known_answer_checks.csv").write_text("gate,group,method,what,measured,expected,passed,meaning\nG1 metric code,all,all,x,1,1,True,m\n")
    man = {"run_id": "t", "config": {"data": {"source": "synthetic"}, "run_type": "confirmatory", "backtest": {"primary_cutoff": 2015}},
           "llm_models_used": [{"model": "qwen2.5:7b-instruct"}, {"model": "llama3.1:8b"}]}
    (run / "manifest.json").write_text(json.dumps(man))
    from make_results_report import BENCH_MARK

    for d in ("docs", "docs2"):                 # the benchmark page gets the same numbers between its markers
        (tmp_path / d).mkdir()
        (tmp_path / d / "BENCHMARK.md").write_text(f"# page\n\n{BENCH_MARK[0]}\nold text\n{BENCH_MARK[1]}\n\n## next section\n")
    md = main(["--run", str(run), "--out", str(tmp_path / "res"), "--docs", str(tmp_path / "docs"), "--no-pdf"])
    bench = (tmp_path / "docs/BENCHMARK.md").read_text()
    assert bench.startswith("# page") and bench.rstrip().endswith("## next section") and "old text" not in bench
    assert "DEMO, NOT A RESULT" in bench and "| Countries: new export products | 2015 | 6 |" in bench       # 6 of 7 places have an AUC
    assert "0.6700 | not run | not run | 0.7300 |" in bench            # A, B1 and B2 not in this toy run, B
    assert "| **H1** B machine learning minus A classic | Countries: new export products | 200 | +0.0600 | +0.0500 to +0.0700 | 1e-08 | supported |" in bench
    assert "| **H2** C Llama 3.1 8B minus B machine learning | Countries: new export products | - | - | - | - | missing from the run |" in bench
    h = pd.read_csv(tmp_path / "res/hypotheses.csv").set_index(["hypothesis", "method_b"])["verdict"]
    assert h[("H1", "B_ml")] == "supported"
    assert h[("H2", "C_qwen2.5-7b-instruct")].startswith("not supported (clear difference the other way)")
    assert h[("H3", "C_qwen2.5-7b-instruct")] == "not supported (no clear difference)"
    assert h[("H2", "C_llama3.1-8b")] == "missing from the run"          # never dropped silently
    text = md.read_text()
    assert "DEMO, NOT A RESULT" in text and "KEYUR SHAILESHKUMAR PATEL" in text
    grid = next(ln for ln in text.splitlines() if ln.startswith("| Countries: new export products | "))
    assert "| **Yes**: 0.730 against 0.670 |" in grid
    assert "C Qwen2.5 7B: No, clearly lower: 0.700 against 0.730" in grid and "C Llama 3.1 8B: Missing from the run" in grid
    assert "| **H1** B machine learning against A classic | Countries: new export products | 200 | 0.730 against 0.670 | +0.060 (+0.050 to +0.070) | 1e-08 | supported |" in text
    assert "| B machine learning minus A classic | Countries: new export products | +0.060* | - | - | - |  |" in text
    assert "only the top 25" in text and "Countries: new export products: 902." in text                         # median list length
    # plan 4.8: a failed check of one method in one group labels only the tests of that method there, numbers stay
    good = (run / "checks/known_answer_checks.csv").read_text()
    comp_ok = (run / "backtest/comparisons.csv").read_text()
    (run / "checks/known_answer_checks.csv").write_text(good + "G3 planted signal,exports_country,B_ml,x,0.76,>= 0.79,False,m\n")
    (run / "backtest/comparisons.csv").write_text("\n".join(
        l.replace(",passed", ",B_ml: uninformative (failed: G3 planted signal)") if "B_ml" in l else l for l in comp_ok.splitlines()) + "\n")
    text = main(["--run", str(run), "--out", str(tmp_path / "res3"), "--docs", str(tmp_path / "docs3"), "--no-pdf"]).read_text()
    v = pd.read_csv(tmp_path / "res3/hypotheses.csv").set_index(["hypothesis", "method_b"])["verdict"]
    assert v[("H1", "B_ml")].startswith("uninformative") and v[("H2", "C_qwen2.5-7b-instruct")].startswith("uninformative")
    assert v[("H3", "C_qwen2.5-7b-instruct")] == "not supported (no clear difference)"
    assert "NOT VALID" not in text and "needed >= 0.79" in text and "0.730" in text
    (run / "backtest/comparisons.csv").write_text(comp_ok)
    # a failed check of the metric code (G1) affects every method: the run is not valid, no verdict table
    (run / "checks/known_answer_checks.csv").write_text("gate,group,method,what,measured,expected,passed,meaning\nG1 metric code,all,all,x,0,1,False,m\n")
    text = main(["--run", str(run), "--out", str(tmp_path / "res2"), "--docs", str(tmp_path / "docs2"), "--no-pdf"]).read_text()
    assert "NOT VALID" in text and "**Yes**" not in text and "| Comparison |" not in text
    bench = (tmp_path / "docs2/BENCHMARK.md").read_text()
    assert "NOT VALID" in bench and "| Data group |" not in bench and "0.7300" not in bench


def test_recheck_agrees_and_finds_a_wrong_table(tmp_path, capsys):
    """tools/recheck_results.py: agrees with a table made by the study's own statistics, and reports a changed number,
    a changed place count and a changed answer."""
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
    from recheck_results import main

    from rof.stats import paired_compare

    rng = np.random.default_rng(5)
    a = rng.uniform(0.5, 0.8, 60)
    scores = {"A_density": a, "B_ml": a + rng.normal(0.05, 0.03, 60), "C_x": a + rng.normal(0.0, 0.03, 60)}
    per_place = pd.DataFrame([{"group": "g", "is_primary": True, "method": m, "place_id": f"P{i}", "auc": v}
                              for m, vals in scores.items() for i, v in enumerate(vals)])
    rows = []
    for x, y in [("A_density", "B_ml"), ("B_ml", "C_x"), ("A_density", "C_x")]:
        rows.append({"analysis": "primary", "metric": "auc", "group": "g", "method_a": x, "method_b": y,
                     **paired_compare(scores[x], scores[y], n_boot=4000, seed=3)})
    comp = pd.DataFrame(rows)
    comp["p_holm"] = holm(comp["p_value"].tolist())
    run = tmp_path / "run/backtest"
    run.mkdir(parents=True)
    per_place.to_csv(run / "results_per_place.csv", index=False)
    comp.to_csv(run / "comparisons.csv", index=False)
    assert main(["--run", str(tmp_path / "run")]) == 0
    assert "All 3 registered comparisons agree" in capsys.readouterr().out
    for col, value, words in [("mean_diff", 0.9, "difference"), ("n_places", 59, "places"), ("p_holm", 0.5, "another answer")]:
        bad = comp.copy()
        bad.loc[0, col] = value
        bad.to_csv(run / "comparisons.csv", index=False)
        assert main(["--run", str(tmp_path / "run")]) == 1 and words in capsys.readouterr().out


def test_practice_run_is_the_one_named_in_the_plan(tmp_path, monkeypatch, capsys):
    """The files of the practice run (plan, section 2.2): the kept list is the one that the registered plan names, the
    published tables are the run's own, and a changed file, a missing file or another score is found."""
    import hashlib
    import json
    from pathlib import Path

    root = Path(__file__).resolve().parents[1]
    monkeypatch.syspath_prepend(str(root / "tools"))
    import recheck_exploratory as R

    def sha(text):
        return hashlib.sha256(text.encode()).hexdigest()

    files = R.list_in_the_plan()
    assert len(files) == 2712
    for name, order in (("leaderboard_by_year.csv", lambda r: 0), ("comparisons.csv", lambda r: r.split(",")[2])):
        parts = [(root / "results" / d / name).read_text(encoding="utf-8").splitlines() for d in ("exploratory_india_nc", "exploratory_countries")]
        assert parts[0][0] == parts[1][0]
        rows = sorted(parts[0][1:] + parts[1][1:], key=order)              # the run's order: per score, Indian groups before countries
        assert sha("\n".join([parts[0][0], *rows]) + "\n") == files["backtest/" + name], name

    # two small runs: the practice run knows the census of 1998, the registered run also the one of 2013
    lines = ["place_id,activity_id,year,value", "P1,S1,1998,5", "P1,S1,2013,7", "P2,S1,1998,3", "P2,S1,2013,9"]
    scores = pd.DataFrame({"group": "employment_state", "cutoff": 1990, "method": "A_density", "place_id": ["01", "02"], "horizon": 8, "n": 9,
                           "positives": [2, 3], "auc": [0.75, np.nan], "ap": [0.5, np.nan], "p_at_10": [0.2, 0.3]})
    keep, practice, registered = tmp_path / "keep", tmp_path / "practice", tmp_path / "registered"
    for d in (keep, practice / "backtest", registered / "backtest", registered / "data"):
        d.mkdir(parents=True)
    (registered / "data/prepared_employment_state.csv").write_text("\n".join(lines) + "\n")
    later = pd.concat([scores, scores.assign(cutoff=2005)])
    later.to_csv(registered / "backtest/results_per_place.csv", index=False)
    scores.to_csv(practice / "backtest/results_per_place.csv", index=False)
    (practice / "log.txt").write_text("done")
    manifest = json.dumps({"exploratory": {"census_last_year": 1998, "rows_removed": 2}})
    for d in (keep, practice):
        (d / "manifest.json").write_text(manifest)
    of_practice = {"manifest.json": sha(manifest), "log.txt": sha("done"), "data/prepared_employment_state.csv": sha("\n".join([lines[0], lines[1], lines[3]]) + "\n"),
                   "backtest/results_per_place.csv": sha((practice / "backtest/results_per_place.csv").read_text())}
    kept = "".join(f"{h}  {n}\n" for n, h in of_practice.items())
    (keep / "SHA256SUMS.txt").write_text(kept)
    plan = tmp_path / "plan.md"
    plan.write_text(f"its list of files: `{sha(kept)}`")
    monkeypatch.setattr(R, "KEEP", keep)
    monkeypatch.setattr(R, "PLAN", plan)

    def check():
        code = R.main(["--practice", str(practice), "--registered", str(registered)])
        return code, capsys.readouterr().out

    code, out = check()
    assert code == 0 and "Everything agrees." in out and "left out: 2" in out and "1 data tables made again" in out
    (practice / "log.txt").write_text("other")
    later.assign(auc=later["auc"] + 1e-12).to_csv(registered / "backtest/results_per_place.csv", index=False)
    (registered / "data/prepared_employment_state.csv").write_text("\n".join([*lines, "P3,S1,2013,1"]) + "\n")
    code, out = check()
    assert code == 1 and out.count("WRONG") == 3
    assert "log.txt: not the file on the list" in out and "auc differs in 1 of 2 rows" in out and "3 lines of later censuses left out" in out
    (practice / "log.txt").unlink()
    assert "log.txt: missing" in check()[1]
    plan.write_text("another list")
    with pytest.raises(SystemExit, match="does not name this list"):
        check()


def test_same_short_lists_are_counted(monkeypatch):
    """tools/top5_overlap.py: what the five best of two methods have in common; the published numbers fit the published lists."""
    from pathlib import Path

    root = Path(__file__).resolve().parents[1]
    monkeypatch.syspath_prepend(str(root / "tools"))
    import top5_overlap as T

    codes = [f"HS{i:02}" for i in range(8)]
    up, down = np.arange(8.0), -np.arange(8.0)
    ranking = pd.concat([pd.DataFrame({"place_id": pid, "activity_id": codes[::-1], "cutoff": 2015, "label": [1, 0, 0, 0, 0, 0, 0, 1], "score_R_random": up[::-1],
                                       "score_A_density": a[::-1], "score_B_ml": b[::-1], "score_C_x": 0.0}) for pid, a, b in (("P1", up, down), ("P2", up, up))])
    lists = T.short_lists(ranking).set_index("place_id")
    assert lists.loc["P1", "top5_A_density"] == "HS07;HS06;HS05;HS04;HS03" and lists.loc["P1", "top5_B_ml"] == "HS00;HS01;HS02;HS03;HS04"
    assert lists.loc["P2", "top5_C_x"] == "HS00;HS01;HS02;HS03;HS04"                          # equal scores: in the order of the codes
    assert lists["came_true"].tolist() == [2, 2] and lists["candidates"].tolist() == [8, 8] and lists["came_true_A_density"].tolist() == [1, 1]
    assert T.same(lists, T.A, T.B).tolist() == [2, 5]
    one, two = T.summary(lists.reset_index(), "g", "registered", "passed")
    assert (one["mean_same"], one["same_2"], one["same_5"], one["same_0"], one["lists"]) == (3.5, 1, 1, 0, 2) and np.isclose(one["mean_jaccard"], (2 / 8 + 1) / 2)
    assert (two["method_1"], two["method_2"], two["mean_same"]) == ("B_ml", "C_x", 3.5)
    assert [T.share(*x) for x in ((0, 5), (1, 500), (1, 3), (5, 5))] == ["0%", "under 1%", "33%", "100%"]

    every = {}
    for folder in ("top5_overlap", "top5_overlap_india_nc"):
        o, places = (pd.read_csv(root / "results" / folder / f, dtype={"years": str}, keep_default_na=False) for f in ("overlap.csv", "places.csv"))
        assert (root / "results" / folder / "README.md").read_text(encoding="utf-8") == T.page(o, folder.endswith("nc"), root / "results" / folder)
        for r in o[o["method_1"] == T.A].itertuples():
            p = places[(places["group"] == r.group) & (places["test"] == r.test)]
            n = T.same(p, T.A, T.B)
            assert len(p) == r.lists and (n == p["same_A_B"]).all() and [int((n == i).sum()) for i in range(6)] == [getattr(r, f"same_{i}") for i in range(6)]
            assert np.allclose([n.mean(), p["came_true_A_density"].mean(), p["came_true_B_ml"].mean()], [r.mean_same, r.mean_came_true_1, r.mean_came_true_2], atol=1e-5)
            every[r.group, r.test] = r
    c, d, k = (every[g, "registered"] for g in ("exports_country", "employment_district", "employment_taluka"))
    for page in ("README.md", "wiki/Results-so-far.md"):
        text = (root / page).read_text(encoding="utf-8")
        for words in (f"{c.mean_same:.2f} are on both lists on average, and {c.same_0} of {c.lists} countries have none in common", f"it is {d.mean_same:.2f} and {k.mean_same:.2f} of 5",
                      f"machine learning got {c.mean_came_true_2:.2f} right on average, the classic formula {c.mean_came_true_1:.2f} and random order {c.mean_came_true_random:.2f}"):
            assert words in text, (page, words)


def test_run_facts_count_only_the_bookkeeping(tmp_path):
    """The 'sealed run in numbers' block of the benchmark page: counts of answers, jobs, hours, failed calls and the
    speed per model and CPU, from a copy of the state branch. A page without the markers is left alone."""
    import json
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
    import make_run_facts as F

    st = tmp_path / "state"
    (st / "answers/p1/qwen-0").mkdir(parents=True)
    (st / "llm_cache.jsonl").write_text("".join(json.dumps({"key": f"k{i}", "model": "qwen2.5:7b-instruct", "text": "x"}) + "\n" for i in range(3)))
    (st / "answers/p1/qwen-0/r1.jsonl").write_text(
        "".join(json.dumps({"key": f"n{i}", "model": m, "text": "y"}) + "\n" for i, m in enumerate(["qwen2.5:7b-instruct", "llama3.1:8b"]))
        + json.dumps({"key": "k0", "model": "qwen2.5:7b-instruct", "text": "x"}) + "\n")          # a repeat is counted once
    log = [{"event": "start", "phase": "1", "restart": False, "started": ["qwen:0", "llama:0"]},
           {"event": "start", "phase": "1", "restart": True, "started": ["qwen:0"]},
           {"lane": "qwen:0", "exit_code": "124", "new_answers": 100, "ai_errors": 0, "seconds": "9000", "diag": {"cpu": "CPU X"}},
           {"lane": "qwen:0", "exit_code": "124", "new_answers": 50, "ai_errors": 2, "seconds": "9000", "diag": {"cpu": "CPU X"}},
           {"lane": "llama:0", "exit_code": "124", "new_answers": 90, "ai_errors": 5, "seconds": "18000"},
           {"lane": "llama:0", "exit_code": "0", "new_answers": 10, "ai_errors": 0, "seconds": "3600"}]
    (st / "state.json").write_text(json.dumps({"rounds": [{"shards_run": 17, "new_answers": 3}], "lanes": {"phase": "1", "log": log}}))
    f = F.facts(st)
    assert f["answers"] == 5 and f["by_model"] == {"llama3.1:8b": 1, "qwen2.5:7b-instruct": 4}
    assert (f["round_jobs"], f["round_answers"], f["lane_jobs"], f["failed_calls"], f["restarted_lanes"]) == (17, 3, 4, 7, 1)
    assert abs(f["lane_hours"] - 11.0) < 1e-9
    text = "\n".join(F.block(f))
    assert "in progress (phase 1)" in text and "| `qwen2.5:7b-instruct` | CPU X | 2 | 150 | 135 | 90 | 180 |" in text
    assert "| `llama3.1:8b` | not recorded | 1 | 90 | 200 | 200 | 200 |" in text       # the job that ended early is not a speed
    docs = tmp_path / "docs"
    docs.mkdir()
    (docs / "BENCHMARK.md").write_text("no markers here\n")
    assert F.update(docs, F.block(f)) is False and (docs / "BENCHMARK.md").read_text() == "no markers here\n"
    (docs / "BENCHMARK.md").write_text(f"a\n{F.MARK[0]}\nold\n{F.MARK[1]}\nz\n")
    assert F.update(docs, F.block(f)) is True
    page = (docs / "BENCHMARK.md").read_text()
    assert page.startswith("a\n") and page.endswith("z\n") and "old" not in page and "| AI answers kept (one per task) | 5 (" in page


# ---------- shard mode of the AI client (execution setting) ----------
def test_llm_shards_split_every_task_once(tmp_path, monkeypatch):
    """With ROF_LLM_SHARD every task is answered by exactly one job; the merged cache then answers everything,
    and a final run without shard settings asks the model nothing new."""
    from rof import llm_client as L

    asked = []

    def fake_ask(self, system, user, json_mode):
        asked.append((self.model, user))
        return f"answer {self.model} {user}"

    monkeypatch.setattr(L.LLMClient, "_ask", fake_ask)
    tasks = [(m, f"prompt {k}", k % 3 == 0) for m in ["qwen", "llama"] for k in range(40)]
    parts = []
    for model, n in [("qwen", 3), ("llama", 2)]:
        for i in range(n):
            cache = tmp_path / f"{model}{i}.jsonl"
            monkeypatch.setenv("ROF_LLM_CACHE", str(cache))
            monkeypatch.setenv("ROF_LLM_SHARD", f"{i}/{n}")
            monkeypatch.setenv("ROF_LLM_SHARD_MODEL", model)
            L.LLMClient._cache = None
            for m, u, j in tasks:
                c = L.LLMClient({"provider": "ollama", "model": m})
                assert c.ping()
                try:
                    c.chat("sys", u, json_mode=j)
                except L.LLMUnavailable:
                    pass
            parts.append(cache)
    assert len(asked) == len(tasks) and len(set(asked)) == len(tasks)          # each task asked once, none missed
    merged = tmp_path / "merged.jsonl"
    merged.write_text("".join(p.read_text() for p in parts if p.exists()))
    for k in ["ROF_LLM_SHARD", "ROF_LLM_SHARD_MODEL"]:
        monkeypatch.delenv(k)
    monkeypatch.setenv("ROF_LLM_CACHE", str(merged))
    L.LLMClient._cache = None
    asked.clear()
    for m, u, j in tasks:
        assert L.LLMClient({"provider": "ollama", "model": m}).chat("sys", u, json_mode=j) == f"answer {m} {u}"
    assert asked == []
    L.LLMClient._cache = None


# ---------- sealed run on GitHub: lanes (tools/sealed_state.py)
def _sealed_state_module():
    import importlib.util
    from pathlib import Path
    p = Path(__file__).resolve().parents[1] / "tools" / "sealed_state.py"
    spec = importlib.util.spec_from_file_location("sealed_state", p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _answers_file(path, recs):
    import json
    path.write_text("".join(json.dumps({"key": k, "model": m, "text": t}) + "\n" for k, m, t in recs))
    return path


def test_sealed_lanes_phases_and_final(tmp_path):
    """Phase 1 lanes end when a full pass had no failed AI call; then phase 2 starts; a phase-2 lane is done only when
    no other lane added answers during its pass; new answers send finished lanes through one more pass; then final."""
    import json
    S = _sealed_state_module()
    st = tmp_path / "state"
    st.mkdir()
    (st / "state.json").write_text(json.dumps({"inputs_run": "7", "rounds": [
        {"phase": "1", "round": 1, "utc": "u", "shards_run": 20, "finished_now": 0, "new_answers": 1, "merge": "",
         "next": {"action": "run"}}]}))
    _answers_file(st / "llm_cache.jsonl", [("r1", "qwen2.5:7b-instruct", "round one")])
    out = S.start(st, "1")
    lanes1 = S.lane_ids("1")
    assert len(lanes1) == 15 and [d["lane"] for d in out["dispatch"]] == lanes1
    assert all(d["round"] == 1 for d in out["dispatch"])
    st0 = lambda code, start, errors=0: {"exit_code": code, "start_count": start, "ai_errors": errors}  # noqa: E731
    # time budget used: the lane's next job goes on, answers kept in their own file
    r = S.lane_end(st, "1", "qwen:0", 1, st0("124", 1), _answers_file(tmp_path / "a", [("q1", "qwen2.5:7b-instruct", "x")]))
    assert r["dispatch"] == [{"phase": "1", "lane": "qwen:0", "round": 2}]
    assert (st / "answers/p1/qwen-0/r001.jsonl").exists()
    # a full pass with a failed AI call is not done
    r = S.lane_end(st, "1", "qwen:0", 2, st0("0", 2, errors=1), None)
    assert r["dispatch"] == [{"phase": "1", "lane": "qwen:0", "round": 3}] and "failed AI call" in r["why"]
    # in phase 1 other lanes' answers do not matter: a clean full pass is done
    for lane in lanes1:
        r = S.lane_end(st, "1", lane, 3, st0("0", 0), None)
    assert [d["lane"] for d in r["dispatch"]] == S.lane_ids("2") and "phase 2" in r["why"]
    state = json.loads((st / "state.json").read_text())
    assert state["lanes"]["phase"] == "2" and state["rounds"]          # round-mode history kept
    # phase 2: lane 0 ends first, clean -> done
    base = 2
    lanes2 = S.lane_ids("2")
    r = S.lane_end(st, "2", lanes2[0], 1, st0("0", base), None)
    assert r["dispatch"] == [] and not r["final"]
    # lane 1 adds a first plan answer: done itself, and lane 0 gets one more pass
    r = S.lane_end(st, "2", lanes2[1], 1, st0("0", base), _answers_file(tmp_path / "b", [("p1", "qwen2.5:7b-instruct", "plan")]))
    assert [d["lane"] for d in r["dispatch"]] == [lanes2[0]]
    # the other lanes started before that answer existed: one more pass each
    for lane in lanes2[2:]:
        r = S.lane_end(st, "2", lane, 1, st0("0", base), None)
        assert r["dispatch"] == [{"phase": "2", "lane": lane, "round": 2}]
    # second passes see everything and add nothing: the last one starts the final run
    for lane in [lanes2[0]] + lanes2[2:]:
        r = S.lane_end(st, "2", lane, 2, st0("0", base + 1), None)
    assert r["final"] and r["dispatch"] == []
    assert json.loads((st / "state.json").read_text())["lanes"]["phase"] == "final"
    assert "answers so far: 3" in (st / "README.md").read_text()
    info = S.answers(st, tmp_path / "all.jsonl")
    assert info["answers"] == 3 and len(info["sha256"]) == 64


def test_sealed_lanes_stop_rules(tmp_path):
    import json
    S = _sealed_state_module()

    def fresh():
        import shutil
        st = tmp_path / "s"
        shutil.rmtree(st, ignore_errors=True)
        st.mkdir()
        _answers_file(st / "llm_cache.jsonl", [("k1", "llama3.1:8b", "a")])
        S.start(st, "1")
        return st

    st0 = lambda code, errors=0: {"exit_code": code, "start_count": 1, "ai_errors": errors}  # noqa: E731
    # two different answers for one task stop everything
    st = fresh()
    r = S.lane_end(st, "1", "llama:0", 1, st0("124"), _answers_file(tmp_path / "c", [("k1", "llama3.1:8b", "b")]))
    assert r["dispatch"] == [] and "two different answers" in r["why"]
    r = S.lane_end(st, "1", "llama:1", 1, st0("124"), None)
    assert r["dispatch"] == []
    with pytest.raises(SystemExit):
        S.lane_end(st, "1", "nope:0", 1, st0("0"), None)
    # three failed jobs in a row stop the lane
    st = fresh()
    for k in (1, 2):
        assert S.lane_end(st, "1", "llama:2", k, st0("1"), None)["dispatch"]
    r = S.lane_end(st, "1", "llama:2", 3, st0(None), None)
    assert r["dispatch"] == [] and "lane stopped" in r["why"]
    assert json.loads((st / "state.json").read_text())["lanes"]["lanes"]["1"]["llama:2"]["state"] == "failed"
    # a cancelled job and the STOP file start nothing; start refuses while STOP exists, then restarts the lane
    st = fresh()
    assert S.lane_end(st, "1", "qwen:4", 1, st0("124"), None, cancelled=True)["dispatch"] == []
    (st / "STOP").write_text("")
    assert S.lane_end(st, "1", "qwen:5", 1, st0("124"), None)["dispatch"] == []
    assert S.start(st, "1")["dispatch"] == []
    (st / "STOP").unlink()
    assert [d["lane"] for d in S.start(st, "1")["dispatch"]] == ["qwen:4", "qwen:5"]
    assert [d["lane"] for d in S.start(st, "1", ["qwen:0"], restart=True)["dispatch"]] == ["qwen:0"]
    # a lane setting outside the layout is refused
    with pytest.raises(SystemExit):
        S.lane_info("1", "qwen:9")
    assert S.lane_info("2", "qwen:14")["n"] == 15


def test_sealed_state_push_retries(tmp_path, monkeypatch):
    """lane-end commits to the state branch; when another job pushed first it starts again from the new state."""
    import json
    import subprocess
    S = _sealed_state_module()
    monkeypatch.setattr(S, "SLEEP", lambda s: None)
    for k, v in {"GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "none", "GIT_COMMITTER_NAME": "t",
                 "GIT_COMMITTER_EMAIL": "none"}.items():
        monkeypatch.setenv(k, v)
    run = lambda *a, cwd=None: subprocess.run(a, cwd=cwd, check=True, capture_output=True)  # noqa: E731
    bare = tmp_path / "remote.git"
    run("git", "init", "-q", "--bare", str(bare))
    seed = tmp_path / "seed"
    run("git", "init", "-q", "-b", S.BRANCH, str(seed))
    _answers_file(seed / "llm_cache.jsonl", [("k0", "qwen2.5:7b-instruct", "a")])
    S.start(seed, "1")
    run("git", "add", "-A", cwd=seed)
    run("git", "commit", "-q", "-m", "seed", cwd=seed)
    run("git", "push", "-q", str(bare), f"HEAD:{S.BRANCH}", cwd=seed)
    calls = []

    def end(d):
        calls.append(1)
        if len(calls) == 1:            # another lane pushes between our clone and our push
            other = tmp_path / "other"
            run("git", "clone", "-q", "--branch", S.BRANCH, str(bare), str(other))
            S.lane_end(other, "1", "llama:0", 1, {"exit_code": "124", "start_count": 1},
                       _answers_file(tmp_path / "o", [("k2", "llama3.1:8b", "b")]))
            run("git", "add", "-A", cwd=other)
            run("git", "commit", "-q", "-m", "other", cwd=other)
            run("git", "push", "-q", "origin", f"HEAD:{S.BRANCH}", cwd=other)
        return S.lane_end(d, "1", "qwen:0", 1, {"exit_code": "124", "start_count": 1},
                          _answers_file(tmp_path / "n", [("k1", "qwen2.5:7b-instruct", "c")]))

    out = S.transact(str(bare), tmp_path / "work", end, "lane end")
    assert len(calls) == 2 and out["dispatch"] == [{"phase": "1", "lane": "qwen:0", "round": 2}]
    check = tmp_path / "check"
    run("git", "clone", "-q", "--branch", S.BRANCH, str(bare), str(check))
    assert S.answers(check, tmp_path / "all.jsonl")["answers"] == 3
    log = json.loads((check / "state.json").read_text())["lanes"]["log"]
    assert [e.get("lane") for e in log if "lane" in e] == ["llama:0", "qwen:0"]


def test_sealed_merge_round_artifacts(tmp_path):
    """The answers kept by a cancelled round-mode run are added once; a different answer for a known task stops."""
    S = _sealed_state_module()
    st = tmp_path / "state"
    st.mkdir()
    _answers_file(st / "llm_cache.jsonl", [("k1", "qwen2.5:7b-instruct", "a")])
    shards = tmp_path / "shards"
    for name, recs in {"shard-p1-qwen-0-r1": [("k1", "qwen2.5:7b-instruct", "a"), ("k2", "qwen2.5:7b-instruct", "b")],
                       "shard-p1-llama-3-r1": [("k3", "llama3.1:8b", "c")]}.items():
        (shards / name).mkdir(parents=True)
        _answers_file(shards / name / "shard_new.jsonl", recs)
    assert S.merge_round_artifacts(st, shards, "42") == {"answers_in_artifacts": 3, "added": 2}
    assert S.merge_round_artifacts(st, shards, "42")["added"] == 0              # a second time adds nothing
    assert S.answers(st, tmp_path / "all.jsonl")["answers"] == 3
    _answers_file(shards / "shard-p1-llama-3-r1" / "shard_new.jsonl", [("k3", "llama3.1:8b", "other")])
    with pytest.raises(SystemExit):
        S.merge_round_artifacts(st, shards, "43")


def test_sealed_checkpoint_keeps_answers_of_a_running_job(tmp_path):
    """Answers saved while a job runs are not lost, not counted twice, and are not taken for another lane's answers."""
    S = _sealed_state_module()
    st = tmp_path / "state"
    st.mkdir()
    _answers_file(st / "llm_cache.jsonl", [("k1", "qwen2.5:7b-instruct", "a")])
    S.start(st, "2")
    part = _answers_file(tmp_path / "part", [("p1", "qwen2.5:7b-instruct", "x")])
    assert S.checkpoint(st, "2", "qwen:0", 1, part) == {"saved": 1}
    assert S.checkpoint(st, "2", "qwen:0", 1, part) == {"saved": 0}
    full = _answers_file(tmp_path / "full", [("p1", "qwen2.5:7b-instruct", "x"), ("p2", "qwen2.5:7b-instruct", "y")])
    r = S.lane_end(st, "2", "qwen:0", 1, {"exit_code": "0", "start_count": 1, "ai_errors": 0}, full)
    assert "done" in r["why"] and S.answers(st, tmp_path / "all.jsonl")["answers"] == 3
    assert len((st / "answers/p2/qwen-0/r001.jsonl").read_text().splitlines()) == 2
    # a job whose answers were all saved by checkpoints still made progress
    S.checkpoint(st, "2", "qwen:1", 1, _answers_file(tmp_path / "c1", [("p3", "qwen2.5:7b-instruct", "z")]))
    r = S.lane_end(st, "2", "qwen:1", 1, {"exit_code": "124", "start_count": 3, "ai_errors": 0},
                   _answers_file(tmp_path / "c2", [("p3", "qwen2.5:7b-instruct", "z")]))
    assert "1 new answers" in r["why"] and {"phase": "2", "lane": "qwen:1", "round": 2} in r["dispatch"]
    assert {"phase": "2", "lane": "qwen:0", "round": 2} in r["dispatch"]      # the finished lane gets one more pass


def test_sealed_lost_lanes_and_early_stop(tmp_path, monkeypatch):
    """The watchdog finds lanes marked running that have no job on GitHub, but only after a grace time and never while
    a start is on its way; a job that ended early because its AI server died goes on with a new job."""
    import json
    S = _sealed_state_module()
    st = tmp_path / "state"
    st.mkdir()
    _answers_file(st / "llm_cache.jsonl", [("k1", "llama3.1:8b", "a")])
    S.start(st, "1")
    active = [f"sealed-run lane p1 {lane} job 1" for lane in S.lane_ids("1") if lane not in ("qwen:6", "qwen:8")]
    assert S.lost_lanes(st, active) == []                                   # just started: inside the grace time
    state = json.loads((st / "state.json").read_text())
    for e in state["lanes"]["log"]:
        e["utc"] = "2026-12-15T09:22:15+00:00"
    (st / "state.json").write_text(json.dumps(state))
    assert S.lost_lanes(st, active) == ["qwen:6", "qwen:8"]
    assert S.lost_lanes(st, active + ["sealed-run run phase 1"]) == []      # a start is already queued
    assert S.lost_lanes(st, active + ["sealed-run lane p1 qwen:6 job 1"]) == ["qwen:8"]
    assert S.lost_lanes(st, active + ["sealed-run lane p2 qwen:6 job 1"]) == ["qwen:6", "qwen:8"]   # other phase
    (st / "STOP").write_text("")
    assert S.lost_lanes(st, active) == []
    (st / "STOP").unlink()
    r = S.lane_end(st, "1", "llama:0", 1, {"exit_code": "75", "start_count": 1, "ai_errors": 12},
                   _answers_file(tmp_path / "n", [("k2", "llama3.1:8b", "b")]))
    assert r["dispatch"] == [{"phase": "1", "lane": "llama:0", "round": 2}] and "stopped answering" in r["why"]
    # the wrapper ends the job with exit code 75 after n failed calls in a row, and not before
    import importlib.util
    from pathlib import Path
    from rof import llm_client as L
    original = L.LLMClient._ask
    try:
        monkeypatch.setenv("ROF_LANE_STOP_AFTER_FAILS", "3")
        monkeypatch.setenv("ROF_LANE_ERRORS", str(tmp_path / "errors.jsonl"))
        monkeypatch.delenv("ROF_LLM_CACHE", raising=False)
        calls = []

        def flaky(self, system, user, json_mode):
            calls.append(user)
            if user.startswith("ok"):
                return "fine"
            raise L.LLMUnavailable("server gone")

        L.LLMClient._ask = flaky
        spec = importlib.util.spec_from_file_location("sealed_lane_run", Path(__file__).resolve().parents[1] / "tools" / "sealed_lane_run.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        c = L.LLMClient({"provider": "ollama", "model": "llama3.1:8b"})
        for u in ["bad 1", "bad 2", "ok 1", "bad 3", "bad 4"]:               # a success resets the count
            try:
                c.chat("s", u)
            except L.LLMUnavailable:
                pass
        with pytest.raises(SystemExit) as stop:
            c.chat("s", "bad 5")
        assert stop.value.code == 75 and len((tmp_path / "errors.jsonl").read_text().splitlines()) == 5
    finally:
        L.LLMClient._ask = original


# ---------- robustness checks, plan 4.5 (tools/robustness.py, tools/robustness_report.py)
def test_robustness_checks_change_one_setting_and_match_the_study_code(tmp_path, monkeypatch):
    """Each check changes only the setting that the plan names. The tool gives the study code's own scores for methods
    A, B and C (answers saved first, scored later). Every AI task goes to one job. A changed prepared file is noticed."""
    import copy
    import hashlib
    import json
    import subprocess
    from pathlib import Path

    import yaml

    from rof import llm_client as L
    from rof.backtest import run_group
    from tests.mock_ollama import reply

    root = Path(__file__).resolve().parents[1]
    monkeypatch.syspath_prepend(str(root / "tools"))
    import robustness as T
    import robustness_report as Rep

    plain = yaml.safe_load((root / "config_confirmatory.yaml").read_text())
    plain["backtest"]["extra_baselines"] = False               # B1 and B2 are not part of section 4.5
    assert T.settings("registered") == plain
    for check, part, key, value in [("year_2012", "backtest", "primary_cutoff", 2012), ("candidate_0.25", "features", "candidate_max_rca", 0.25),
                                    ("horizon_3", "backtest", "horizon", 3)]:
        want = copy.deepcopy(plain)
        assert want[part][key] != value
        want[part][key] = value
        assert T.settings(check) == want
    assert len(T.jobs()) == 14 and not any(g in T.CENSUS for c, g in T.jobs() if c in ("year_2012", "horizon_3"))

    # a small stand-in for the folder of the registered run: made-up data, two groups
    df = generate(seed=3, years=(1990, 2020), n_products=4, n_industries=16, n_capabilities=10)
    df = df[df["outcome"] == "employment"]
    some = {lv: set(sorted(set(df[df["place_level"] == lv]["place_id"]))[:12]) for lv in ("country", "state")}
    sets = {"employment_country": df[df["place_id"].isin(some["country"]) & (df["place_level"] == "country") & (df["year"] >= 2008)],
            "employment_state": df[df["place_id"].isin(some["state"]) & (df["place_level"] == "state") & df["year"].isin([1990, 1998, 2005, 2013])]}
    run = tmp_path / "files" / "20260101T000000Z_real_test"
    for d in ("data", "checks"):
        (run / d).mkdir(parents=True)
    for g, x in sets.items():
        x.to_csv(run / "data" / f"prepared_{g}.csv", index=False)
    (run / "checks/known_answer_checks.csv").write_text("gate,group,method,what,measured,expected,passed,meaning\n" + "".join(
        f"G6 AI known answer,probe,{m},x,1.0,>= 0.8,True,m\n" for m in ("C_qwen2.5-7b-instruct", "C_llama3.1-8b")))
    (run / "SHA256SUMS.txt").write_text("".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(run)}\n" for p in run.rglob("*.csv")))
    monkeypatch.setattr(T, "YEARLY", ["employment_country"])
    monkeypatch.setattr(T, "CENSUS", ["employment_state"])
    work = tmp_path / "work"
    facts = {(c, g): T.prepare(c, g, tmp_path / "files", work) for c, g in T.jobs()}
    assert len(facts) == 6 and facts["year_2012", "employment_country"]["main_year"] == 2012
    assert facts["horizon_3", "employment_country"]["horizon"] == 3 and facts["registered", "employment_state"]["horizon"] == 8
    assert facts["candidate_0.25", "employment_state"]["candidates"] < facts["registered", "employment_state"]["candidates"]

    # the scores of A and B are those of the study code itself
    study, _ = run_group("employment_state", GroupData(sets["employment_state"], plain["features"]), plain, {}, tmp_path, T.Notes())
    study = study[study["is_primary"]].drop(columns="is_primary").reset_index(drop=True)
    mine = pd.read_csv(work / "registered/employment_state/per_place.csv").drop(columns="is_primary")
    pd.testing.assert_frame_equal(mine, study, check_dtype=False, rtol=0, atol=1e-12)

    # the state branch: prepared files in, every task answered by exactly one job, nothing replaced afterwards
    for k, v in {"GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "none", "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "none"}.items():
        monkeypatch.setenv(k, v)
    git = lambda *a, cwd=None: subprocess.run(["git", *a], cwd=cwd, check=True, capture_output=True)  # noqa: E731
    bare, seed = tmp_path / "remote.git", tmp_path / "seed"
    git("init", "-q", "--bare", str(bare))
    git("init", "-q", "-b", T.BRANCH, str(seed))
    git("commit", "-q", "--allow-empty", "-m", "start", cwd=seed)
    git("push", "-q", str(bare), f"HEAD:{T.BRANCH}", cwd=seed)
    n = T.keep(work, str(bare))["tasks"]
    assert n == sum(f["ai_tasks"] for f in facts.values()) == sum(2 * f["places"] for f in facts.values() if f["check"] in T.AI_CHECKS)
    state = tmp_path / "state"
    git("clone", "-q", "--branch", T.BRANCH, str(bare), str(state))
    asked = []
    monkeypatch.setattr(L.LLMClient, "_ask", lambda self, system, user, json_mode: (asked.append((self.model, user)), reply(system, user, json_mode))[1])
    monkeypatch.delenv("ROF_LLM_SHARD", raising=False)
    monkeypatch.setenv("ROF_LLM_CACHE", "")                    # so that the value set by answer() ends with this test
    jobs = T.plan(state)["matrix"]["include"]
    assert 1 < len(jobs) <= T.MAX_JOBS and {j["model"] for j in jobs} == set(T.SHORT)
    for j in jobs:
        new = tmp_path / f"{j['short']}-{j['i']}.jsonl"
        assert T.answer(state, j["model"], j["share"], new, 5)["failed"] == 0
        left = T.save(new, f"r1-{j['short']}-{j['i']}", str(bare))["left"]
    assert left == 0 and len(asked) == n
    with pytest.raises(SystemExit):
        T.keep(work, str(bare))
    git("pull", "-q", cwd=state)
    assert f"{n} of {n}" in (state / "README.md").read_text()

    # the report scores the saved answers exactly like the study code that asks the model itself
    (tmp_path / "docs").mkdir()
    text = Rep.write(state / "work", state / "answers", tmp_path / "res", tmp_path / "docs", pdf=False).read_text()
    assert Rep.WAITING not in text.split("## Answers side by side")[1] and "KEYUR SHAILESHKUMAR PATEL" in text
    cfg = T.settings("candidate_0.25")

    class Direct:
        def chat(self, system, user, json_mode=False):
            return reply(system, user, json_mode)

    study, _ = run_group("employment_state", T.MainYear(sets["employment_state"], cfg["features"]), cfg,
                         {m: Direct() for m in T.SHORT}, tmp_path, T.Notes())
    want = study.groupby("method")[["auc", "ap", "p_at_10"]].mean()
    got = pd.read_csv(tmp_path / "res_india_nc/scores.csv")
    got = got[(got["check"] == "candidate_0.25")].set_index("method")[["auc", "ap", "p_at_10"]]
    assert len(want) == 5
    pd.testing.assert_frame_equal(got.sort_index(), want.sort_index(), rtol=0, atol=1e-12)
    c = pd.read_csv(tmp_path / "res/comparisons.csv")
    assert set(c["check"]) == {"year_2012", "candidate_0.25", "horizon_3"} and set(c["group"]) == {"employment_country"}
    # the one part with an error in the source data is never used as an answer; what the rule says is kept next to it
    spoiled = (c["check"] == "year_2012") & c["answer_by_rule"].isin(Rep.JUDGED)
    assert spoiled.any() and (c[spoiled]["answer"] == Rep.NOT_USABLE).all() and (c[~spoiled]["answer"] == c[~spoiled]["answer_by_rule"]).all()
    line = {"group": "employment_country", "metric": "auc", "hypothesis": "H1", "method_a": "A_density", "method_b": "B_ml", "n_places": 23, "mean_a": 0.4, "mean_b": 0.6,
            "mean_diff": 0.2, "ci_low": 0.1, "ci_high": 0.3, "p_value": 0.001, "p_holm": 0.002, "answer": Rep.NOT_USABLE, "answer_by_rule": "supported"}
    places = pd.read_csv(tmp_path / "res/places.csv")
    said = "\n".join(Rep.source_error({"year_2012": {"comp": pd.DataFrame([line])}}, places))
    assert said.startswith("## Not usable: countries by jobs, main year 2012") and "the answers would have been: H1" in said
    assert Rep.source_error({"year_2012": {"comp": pd.DataFrame([{**line, "answer": Rep.WAITING}])}}, places) == []

    # while AI answers are missing, the report names every answer that they could still change through Holm's correction
    family = pd.DataFrame({"metric": "auc", "group": "employment_state", "hypothesis": "H1", "p_value": [0.01, 0.04, 0.5, np.nan, np.nan],
                           "answer": ["not supported (no clear difference)"] * 3 + [Rep.WAITING] * 2})
    assert len(Rep.can_still_change({"candidate_0.25": {"comp": family}})) == 1                  # 3 x 0.01 < 0.05, but 2 x 0.04 is not
    assert Rep.can_still_change({"candidate_0.25": {"comp": family[1:]}}) == []

    with open(state / "work/registered/employment_state/per_place.csv", "a") as f:
        f.write("x\n")
    with pytest.raises(SystemExit):
        T.verify(state / "work")
    L.LLMClient._cache = None


def test_data_breaks_finds_a_place_that_used_other_codes(monkeypatch):
    """One country swaps two industry codes until 2015. The tool finds both industries and the country, and nothing else."""
    from pathlib import Path

    monkeypatch.syspath_prepend(str(Path(__file__).resolve().parents[1] / "tools"))
    import data_breaks as D

    size = {"I0": 100.0, "I1": 1000.0, "I2": 500.0, "I3": 500.0}
    rows = [{"place_id": f"P{p}", "activity_id": i, "activity_name": i, "year": y,
             "value": size[{"I0": "I1", "I1": "I0"}.get(i, i) if p == 0 and y <= 2015 else i] * (1 + 0.01 * p) * 1.02 ** (y - 2013) * (5 if p == 0 else 1)}
            for p in range(6) for i in size for y in range(2013, 2021)]
    df = pd.DataFrame(rows)
    j = D.jumps(df, 2013, 2020)
    assert set(j["activity_id"]) == {"I0"} and set(zip(j["from"], j["to"])) == {(2015, 2016)}      # I1 is large elsewhere: it changes by less than 2
    assert D.jumps(df, 2016, 2020).empty
    m = D.moved(df)
    assert set(m[m["moved"] > 0.01][["place_id", "year"]].itertuples(index=False, name=None)) == {("P0", 2016)}
    assert D.years([2008, 2009, 2012, 2017, 2018, 2019]) == "2008, 2009, 2012 and 2017 to 2019" and D.years([2012]) == "2012"

    # with nothing left out, the comparisons are the registered ones: the statistics of rof/backtest.py on the per-place scores
    from rof.backtest import compare
    rng = np.random.default_rng(1)
    p = pd.DataFrame([{"place_id": f"P{k}", "activity_id": str(a), "label": float(a < 3), "score_A_density": rng.random(), "score_B_ml": rng.random() + 0.5 * (a < 3)}
                      for k in range(12) for a in range(20)])
    res = D.per_place(p, "exports_country")
    reg = pd.DataFrame([{"hypothesis": "H1", "group": "exports_country", "method_a": "A_density", "method_b": "B_ml", "gate_status": "passed"}])
    got, cfg = D.answers(res, reg).iloc[0], D.T.settings("registered")
    want = compare(res, {**cfg, "backtest": {**cfg["backtest"], "metrics": ["auc"]}}).iloc[0]
    assert got["mean_diff"] == want["mean_diff"] > 0 and got["p_holm"] == want["p_holm"] and got["answer"] == "supported"


def test_sealed_inputs_take_the_saved_file_when_ilostat_changed(tmp_path, monkeypatch, capsys):
    """ILOSTAT adds rows to its table often. The file of the registered run is kept, and every file must match its registered SHA-256."""
    import hashlib
    from pathlib import Path

    monkeypatch.syspath_prepend(str(Path(__file__).resolve().parents[1] / "tools"))
    import sealed_inputs as S
    from rof.data import ilostat

    def put(root, last):
        (root / "ilostat").mkdir(parents=True)
        pd.DataFrame([{"ref_area": "AAA", "source": "x", "indicator": ilostat.INDICATOR, "sex": "SEX_T", "classif1": f"EC2_ISIC4_{a}", "time": y, "obs_value": 5.0 + y - 2008}
                      for a in ("A01", "C10") for y in range(2008, last + 1)]).to_csv(root / "ilostat" / f"{ilostat.INDICATOR}.csv.gz", index=False)
        (root / "ilostat/classif1_names.csv").write_text("classif1,classif1.label\nEC2_ISIC4_A01,ISIC-Rev.4: 01 - Farming\nEC2_ISIC4_C10,ISIC-Rev.4: 10 - Food\n")
        ilostat.build(root / "ilostat").to_csv(root / "ilostat_country_employment.csv", index=False)
        (root / "dgcis").mkdir()
        (root / "dgcis/FY2017.json").write_text("{}")

    names = [f"ilostat/{ilostat.INDICATOR}.csv.gz", "ilostat/classif1_names.csv", "ilostat_country_employment.csv", "dgcis/FY2017.json"]
    then, now = tmp_path / "then", tmp_path / "now"
    put(then, 2020)
    put(now, 2021)
    (tmp_path / "list.txt").write_text("# list\n" + "".join(f"{hashlib.sha256((then / n).read_bytes()).hexdigest()}  {n}\n" for n in names))
    monkeypatch.setattr(S, "LIST", tmp_path / "list.txt")
    monkeypatch.setattr(S, "RAW", now)
    monkeypatch.setattr(S, "SAVED", then.as_uri() + "/")
    with pytest.raises(SystemExit):
        S.check(now)
    S.registered_ilostat()
    assert capsys.readouterr().out.count("taking the file of the registered run") == 1            # only the table changed, not the names
    S.check(now)
    assert "all 4 input files match" in capsys.readouterr().out
    (now / "dgcis/FY2017.json").write_text("new")                                                    # a file that no test uses
    with pytest.raises(SystemExit):
        S.check(now)
    S.check(now, new_dgcis=True)
    (now / "ilostat_country_employment.csv").write_text("x")
    with pytest.raises(SystemExit):
        S.check(now, new_dgcis=True)


def test_live_issue_labels_groups_with_a_failed_check(tmp_path, monkeypatch):
    """Plan 4.8 in the 3-month routine: a failed check of the method in one data group is written into the sealed issue
    (the live page shows it); a failed check of the scoring code stops the issue."""
    import json
    from pathlib import Path

    monkeypatch.syspath_prepend(str(Path(__file__).resolve().parents[1] / "tools"))
    import make_issue as M

    run = tmp_path / "run"
    for d in ("forecast", "checks"):
        (run / d).mkdir(parents=True)
    rows = [{**dict.fromkeys(M.OPP_COLS, "x"), "group": g, "place_id": p, "rank": 1, "data_year": 2024, "method_used": "B_ml"}
            for g in ("exports_country", "employment_state") for p in ("P1", "P2")]
    pd.DataFrame(rows).to_csv(run / "forecast/opportunities.csv", index=False)
    pd.DataFrame([{**dict.fromkeys(M.STR_COLS, 1), "group": g, "place_id": "P1"} for g in ("exports_country", "employment_state")]
                 ).to_csv(run / "forecast/strengths.csv", index=False)
    (run / "manifest.json").write_text(json.dumps({"run_id": "t", "config": {"data": {"source": "real"}, "run_type": "confirmatory"}, "config_sha256": "c",
                                                   "code_sha256": {"combined": "k"}, "author_name": "a", "author_orcid": "o"}))
    (run / "SHA256SUMS.txt").write_text("")
    head = "gate,group,method,what,measured,expected,passed,meaning\nG1 metric code,all,all,x,1,1,True,m\n"
    checks = run / "checks/known_answer_checks.csv"
    monkeypatch.setattr(M, "ROOT", tmp_path)
    monkeypatch.setattr(M, "complete_scores", lambda run: pd.DataFrame({"place_id": ["P1"]}))        # has its own test, below
    monkeypatch.setattr("sys.argv", ["make_issue.py", "--run-dir", str(run), "--issue", "2027-Q1"])
    checks.write_text(head.replace("True", "False"))
    assert M.main() == 1 and not (tmp_path / "live").exists()
    checks.write_text(head + "G3 planted signal,employment_state,B_ml,x,0.75,>= 0.79,False,m\nG4 shuffled answers,exports_country,A_density,x,0.6,0.5,False,m\n")
    assert M.main() == 0
    groups = json.loads((tmp_path / "live/issues/2027-Q1/ISSUE_MANIFEST.json").read_text())["groups"]
    assert groups["employment_state"]["failed_checks"] == ["G3 planted signal (B_ml)"]
    assert groups["exports_country"]["failed_checks"] == []            # method A does not make the lists
    assert M.main() == 1                                                # a sealed issue is never made again


def test_sealed_issue_is_scored_later_like_the_history_test(tmp_path, monkeypatch, capsys):
    """A live issue made with data up to 2007 and scored with the data of 2012 gets exactly the scores of the study's own
    history test for 2007. It is not scored too early, not twice, and not when a sealed file has changed."""
    import json
    import shutil
    from pathlib import Path
    from types import SimpleNamespace

    import yaml

    from rof.backtest import GroupData, run_group
    from rof.opportunities import forecast_group
    from rof.safety import SafetyPolicy

    root = Path(__file__).resolve().parents[1]
    monkeypatch.syspath_prepend(str(root / "tools"))
    import all_candidates as A
    import make_issue as M
    import score_issue as S

    cfg = yaml.safe_load((root / "config_confirmatory.yaml").read_text())
    cfg["data"]["source"] = "synthetic"                                    # the demo safety rules, which hold back product P007
    cfg["backtest"].update(extra_baselines=False, primary_cutoff=2007, first_cutoff=2007, last_cutoff=2007)
    data = generate(seed=3, years=(2000, 2012), n_products=25, n_industries=2, n_capabilities=10)
    data = data[(data["outcome"] == "exports") & (data["place_level"] == "country")]

    def run_folder(last):
        run, part = tmp_path / f"run{last}", data[data["year"] <= last]
        for d in ("data", "forecast", "checks"):
            (run / d).mkdir(parents=True)
        part.to_csv(run / "data/prepared_exports_country.csv", index=False)
        (run / "config_used.yaml").write_text(yaml.safe_dump(cfg))
        shutil.copy(root / "safety/safety_policy.yaml", run / "safety_policy_used.yaml")
        lists = forecast_group("exports_country", GroupData(part, cfg["features"]), cfg, None, A.NoRecord(),
                               SafetyPolicy.load(run / "safety_policy_used.yaml", synthetic=True))
        for name, t in zip(("opportunities", "strengths", "safety_exclusions_log"), lists):
            t.to_csv(run / "forecast" / f"{name}.csv", index=False)
        (run / "checks/known_answer_checks.csv").write_text("gate,group,method,passed\nG1 metric code,all,all,True\n")
        (run / "manifest.json").write_text(json.dumps({"run_id": run.name, "config": {"data": {"source": "real"}, "run_type": "confirmatory"},
                                                       "config_sha256": "c", "code_sha256": {"combined": "k"}, "author_name": "a", "author_orcid": "o"}))
        (run / "SHA256SUMS.txt").write_text("")
        return run

    then, now = run_folder(2007), run_folder(2012)
    for tool in (M, S):
        monkeypatch.setattr(tool, "ROOT", tmp_path)
    monkeypatch.setattr("sys.argv", ["make_issue.py", "--run-dir", str(then), "--issue", "2008-Q1"])
    lists = pd.read_csv(then / "forecast/opportunities.csv")
    lists.assign(ml_prob=lists["ml_prob"] + 1e-6).to_csv(then / "forecast/opportunities.csv", index=False)
    with pytest.raises(SystemExit, match="ml_prob differs"):               # a table that is not the run's forecast is never sealed
        M.main()
    assert not (tmp_path / "live").exists()
    lists.assign(method_used="C_some-model").to_csv(then / "forecast/opportunities.csv", index=False)
    assert M.main() == 1 and not (tmp_path / "live").exists()              # lists of an AI model could not be scored later
    lists.to_csv(then / "forecast/opportunities.csv", index=False)
    assert M.main() == 0
    issue = tmp_path / "live/issues/2008-Q1"
    every = pd.read_csv(issue / S.CANDIDATES)
    assert len(every) > len(lists) and set(every.loc[every["safety_level"] == 1, "activity_id"]) == {"P007"}
    assert "P007" not in set(pd.read_csv(issue / "countries/opportunities.csv")["activity_id"])

    capsys.readouterr()
    assert S.main(["--run-dir", str(then)]) == 0 and "not due" in capsys.readouterr().out
    seal = (issue / "SHA256SUMS.txt").read_text()
    (issue / "countries/strengths.csv").write_text("changed")
    with pytest.raises(SystemExit, match="not the sealed file"):
        S.main(["--run-dir", str(now)])
    pd.read_csv(then / "forecast/strengths.csv")[M.STR_COLS].to_csv(issue / "countries/strengths.csv", index=False, lineterminator="\n")
    assert S.main(["--run-dir", str(now)]) == 0 and "1 issue(s) scored" in capsys.readouterr().out
    assert S.main(["--run-dir", str(now)]) == 0 and "already scored" in capsys.readouterr().out
    assert (issue / "SHA256SUMS.txt").read_text() == seal

    history, _ = run_group("exports_country", GroupData(data, cfg["features"]), cfg, {}, now, SimpleNamespace(stage=lambda *a, **k: None, add_output=lambda *a: None))
    history = history.set_index(["place_id", "method"]).sort_index()
    mine = pd.read_csv(tmp_path / "live/scores/2008-Q1_per_country.csv").set_index(["place_id", "method"]).sort_index()
    assert list(mine.index) == list(history.index) and history["auc"].notna().sum() > 30
    for c in ("auc", "ap", "p_at_10", "n", "positives"):
        assert np.allclose(mine[c].astype(float), history[c].astype(float), atol=1e-12, equal_nan=True), c
    result = json.loads((tmp_path / "live/scores/2008-Q1.json").read_text())
    assert result["outcome_years"] == [2011, 2012] and result["left_out_not_in_new_data"] == 0
    assert result["mean"]["B_ml"]["auc"] == round(history["auc"].xs("B_ml", level="method").mean(), 4)


def test_a_busy_data_server_is_asked_again(tmp_path, monkeypatch, capsys):
    """The source check and the downloads try four times, with pauses. A page that stays closed is reported, never guessed.
    When the census server stays closed, the census table of the registered run is taken, and only with its registered SHA-256."""
    import gzip
    import hashlib
    import io
    import json
    import urllib.error
    from pathlib import Path

    monkeypatch.syspath_prepend(str(Path(__file__).resolve().parents[1] / "tools"))
    import check_sources as C
    import fetch_data as F

    real_urlopen = F.urllib.request.urlopen
    pauses, calls = [], []
    monkeypatch.setattr(C.time, "sleep", pauses.append)
    monkeypatch.setattr(C, "STATE", tmp_path / "sources.json")
    monkeypatch.setattr(C, "LOG", tmp_path / "log.csv")
    C.STATE.write_text(json.dumps({"versions": {"baci_hs92": "V202601", "shrug_dataverse": "5.0"}}))

    def closed(tries):
        def page(url):
            calls.append(url)
            if url == C.BACI_URL:
                return "BACI_HS92_V202601.zip"
            if calls.count(url) <= tries:
                raise OSError("closed")
            return json.dumps({"data": {"latestVersion": {"versionNumber": 5, "versionMinorNumber": 0}}})
        return page

    monkeypatch.setattr(C, "_get", closed(2))
    C.main(["--log"])
    out = capsys.readouterr().out
    assert pauses == [30, 120] and "changed=false" in out and "check_failed=false" in out
    pauses.clear(), calls.clear()
    monkeypatch.setattr(C, "_get", closed(9))
    C.main(["--log"])
    out = capsys.readouterr().out
    assert pauses == [30, 120, 300] and "could not check shrug_dataverse: closed" in out and "check_failed=true" in out
    assert [r.split(",")[1:] for r in C.LOG.read_text().splitlines()[1:]] == [["V202601", "5.0", "none", "none"], ["V202601", "", "none", "shrug_dataverse"]]

    def trade_data_newer(url):                                                      # and the census page stays closed
        if url == C.BACI_URL:
            return "BACI_HS92_V202601.zip BACI_HS92_V202701.zip"
        raise OSError("closed")

    monkeypatch.setattr(C, "_get", trade_data_newer)
    C.main(["--save", str(tmp_path / "seen.json")])
    out = capsys.readouterr().out
    assert "changed=true" in out and "check_failed=true" in out                    # one newer source is enough for an issue
    seen = json.loads((tmp_path / "seen.json").read_text())
    assert seen["versions"] == {"baci_hs92": "V202701", "shrug_dataverse": "5.0"} and seen["could_not_be_read"] == ["shrug_dataverse"]
    assert json.loads(C.STATE.read_text())["versions"]["baci_hs92"] == "V202601"   # --save leaves live/sources.json as it is
    page = io.BytesIO(b"<html><style>p{color:red}</style><h1>Access denied</h1>\n<p>Blocked by the firewall.</p></html>")
    assert str(C.refusal(urllib.error.HTTPError("https://x", 403, "Forbidden", {}, page))) == \
        "HTTP Error 403: Forbidden (the server says: Access denied Blocked by the firewall.)"
    page = io.BytesIO(b"<h1>Access Denied</h1>You don't have permission to access &quot;http&#58;&#47;&#47;status&#46;example&#46;org&#47;now&quot; on this server.<p>Reference&#32;&#35;3&#46;ab1")
    assert str(C.refusal(urllib.error.HTTPError("https://x", 403, "Forbidden", {}, page))) == \
        "HTTP Error 403: Forbidden (the server says: Access Denied You don't have permission to access http://status.example.org/now on this server. Reference 3.ab1)"

    answers = [OSError("busy"), io.BytesIO(b""), io.BytesIO(b"data")]               # refused, then an empty file, then the file

    def urlopen(request, timeout):
        a = answers.pop(0)
        if isinstance(a, Exception):
            raise a
        return a

    monkeypatch.setattr(F.urllib.request, "urlopen", urlopen)
    F._download("https://data/file.zip", tmp_path / "file.zip")
    assert (tmp_path / "file.zip").read_bytes() == b"data" and not answers and not (tmp_path / "file.zip.part").exists()

    # The census server stays closed. The registered run wrote the rows of its census table into three files; under one
    # header line they are the table again.
    head, rows = b"outcome,place_level,place_id,value\n", [b"employment,district,D1,4.0\n", b"employment,state,S1,9.0\n", b"employment,taluka,T1,2.0\n"]
    saved, names = tmp_path / "saved", ("run/data/district.csv", "run/data/state.csv", "big_files/taluka.csv.gz")
    for name, part in zip(names, rows):
        (saved / name).parent.mkdir(parents=True, exist_ok=True)
        (saved / name).write_bytes(gzip.compress(head + part) if name.endswith(".gz") else head + part)
    table = head + b"".join(rows)
    (tmp_path / "pins.txt").write_text(f"# registered inputs\n{hashlib.sha256(table).hexdigest()}  india_shrug_employment.csv\n")

    def census_server_closed(request, timeout):
        if "dataverse" in request.full_url:
            raise OSError("closed")
        return real_urlopen(request, timeout=timeout)

    def no_build(*args, **kwargs):
        raise AssertionError("without the census files the table cannot be built")

    monkeypatch.setattr(F.urllib.request, "urlopen", census_server_closed)
    monkeypatch.setattr(F.subprocess, "run", no_build)
    for name, value in (("RAW", tmp_path / "raw"), ("PINS", tmp_path / "pins.txt"), ("SAVED_RUN", saved.as_uri() + "/"), ("SAVED_CENSUS", names)):
        monkeypatch.setattr(F, name, value)
    pauses.clear()
    rec = F.fetch_shrug()
    assert pauses == [30, 120, 300] and (F.RAW / "india_shrug_employment.csv").read_bytes() == table
    assert rec["same_table_as_registered_run"] and "registered run" in rec["taken_from"] and rec["files"] == {}
    assert rec["india_shrug_employment.csv"] == hashlib.sha256(table).hexdigest() and not (F.RAW / "saved_census").exists()
    (saved / names[1]).write_bytes(head + b"employment,state,S1,9.5\n")           # one changed number in a saved file
    with pytest.raises(SystemExit, match="STOP: the saved census table"):
        F.fetch_shrug()
    assert not (F.RAW / "india_shrug_employment.csv").exists()


def test_issue_records_register_a_plan_once(tmp_path, monkeypatch, capsys):
    """The OSF registration of a counted issue, against a stand-in for OSF: nothing goes out without the author's
    confirmation, for a practice issue, for a changed file or when the outcome years have begun; no issue goes out twice."""
    import datetime as dt
    import hashlib
    import json
    import shutil
    from pathlib import Path

    monkeypatch.syspath_prepend(str(Path(__file__).resolve().parents[1] / "tools"))
    import issue_records as R

    year = dt.datetime.now(dt.timezone.utc).year - 2                       # newest data year; the outcome is 5 years later

    def seal(name, kind="COUNTED", data_year=year):
        folder = tmp_path / "live/issues" / name
        for d in ("countries", "run-record", "report"):
            (folder / d).mkdir(parents=True, exist_ok=True)
        (folder / R.CANDIDATES).write_bytes(b"table")
        (folder / "report/WORLD_REPORT.pdf").write_bytes(b"text")
        (folder / "run-record/known_answer_checks.csv").write_text(
            "gate,group,method,passed\nG1 metric code,all,all,True\nG3 planted signal,employment_country,B_ml,False\nG3 planted signal,employment_state,B_ml,False\n")
        (folder / "ISSUE_MANIFEST.json").write_text(json.dumps({
            "issue": name, "kind": kind, "horizon_years": 5, "code_sha256": "k" * 64, "config_sha256": "c" * 64, "made_from_run": "run1",
            "run_manifest_sha256": "m" * 64, "run_sha256sums_sha256": "s" * 64,
            "groups": {"exports_country": {"places": 226, "data_year": data_year, "all_candidates": 226469, "failed_checks": []},
                       "employment_state": {"places": 35, "data_year": 2013, "failed_checks": ["G3 planted signal (B_ml)"]}}}))
        sums = "".join(f"{hashlib.sha256((folder / n).read_bytes()).hexdigest()}  {n}\n" for n in ("ISSUE_MANIFEST.json", R.CANDIDATES))
        (folder / "SHA256SUMS.txt").write_text(sums)
        (folder / "ISSUE_ROOT.txt").write_text(f"{kind}\nissue {name}\nroot {hashlib.sha256(sums.encode()).hexdigest()}\n")
        return folder

    class OSF:
        """Keeps what a client sends, as the real service does."""
        def __init__(self):
            self.sent, self.drafts, self.public, self.files, self.spoil = [], {}, [], [], False

        def __call__(self, method, path, body=None):
            body = json.loads(json.dumps(body))                            # the service gets a copy, not the tool's own object
            if method != "GET":
                self.sent.append((method, path))
            if path.startswith("/users/me/registrations"):
                return {"data": self.public, "links": {"next": None}}
            if path.startswith("/users/me/draft_registrations"):
                return {"data": list(self.drafts.values()), "links": {"next": None}}
            if path == "/draft_registrations/":
                assert body["data"]["attributes"] == {"acceptable_use_confirmed": True}
                self.drafts["d1"] = {"id": "d1", "attributes": {}, "relationships": {"branched_from": {"links": {"related": {"href": "https://api/v2/nodes/n1/"}}}}}
                return {"data": self.drafts["d1"]}
            if path == "/registrations/":
                draft = self.drafts.pop(body["data"]["attributes"]["draft_registration"])
                self.public.append({"id": "reg01", "attributes": {**draft["attributes"], "withdrawn": False, "date_registered": "2027-04-05T08:00:00.123"}})
                return {"data": self.public[-1]}
            if method == "PATCH":
                self.drafts["d1"]["attributes"].update(body["data"]["attributes"])
                if self.spoil:
                    self.drafts["d1"]["attributes"]["registration_responses"][R.SUMMARY] += "."
            return {"data": self.drafts.get("d1")}

    osf = OSF()
    monkeypatch.setattr(R, "ROOT", tmp_path)
    monkeypatch.setattr(R, "call", osf)
    monkeypatch.setattr(R.osf_upload, "ensure_folder", lambda node, parent, name: f"{parent}{name}/")
    monkeypatch.setattr(R.osf_upload, "upload_file", lambda node, folder, f: osf.files.append(folder + f.name))
    monkeypatch.setattr(R, "code_zip", lambda to: to / "code.zip")
    issue = seal("2027-Q2")
    text = R.plan_text(R.facts(issue))
    root = (issue / "ISSUE_ROOT.txt").read_text().split()[-1]
    for words in ("This registration is the plan for one check", "226 countries", f"average over {year + 4} and {year + 5}", "226,469 pairs", root,
                  "1 of 3 passed", "G3 planted signal (B_ml) in the group employment_country, which is not part of this forecast; G3 planted signal (B_ml) in the group "
                  "employment_state. The lists of employment_state carry this label.", "35 states"):
        assert words in text, words
    assert root in R.notes(R.facts(issue))

    def refused(words, *command):
        before = len(osf.sent)
        with pytest.raises(SystemExit, match=words):
            R.main(["osf", *command])
        assert len(osf.sent) == before

    refused("has not confirmed", str(issue), "--submit")
    (tmp_path / "live/OSF_STATEMENT.json").write_text(json.dumps({"statement": R.STATEMENT, "issues": ["first"]}))
    refused("has not confirmed", str(seal("2028-Q2")), "--submit")         # confirmed for the first issue only
    refused("practice issue", str(seal("2026-Q4", kind="PRACTICE (never counted or scored)")), "--submit")
    refused("have begun", str(seal("2021-Q1", data_year=year - 3)), "--submit")
    for other in ("2026-Q4", "2021-Q1"):
        shutil.rmtree(tmp_path / "live/issues" / other)                    # else 2027-Q2 is not the first counted issue
    osf.spoil = True
    with pytest.raises(SystemExit, match="word for word"):                 # OSF kept other words: the draft is not made public
        R.main(["osf", str(issue), "--submit"])
    osf.spoil = False
    assert not osf.public and "osf" not in R.record(issue)
    osf.files.clear()
    assert R.main(["osf", str(issue), "--draft"]) == 0 and not osf.public
    on_disk = ["/" + p.relative_to(issue).as_posix() for p in issue.rglob("*") if p.is_file()]
    assert sorted(osf.files) == sorted([*on_disk, "/code/code.zip"]) and len(on_disk) == 6             # every file of the issue, and the code
    assert R.main(["osf", str(issue), "--submit"]) == 0
    assert [p for m, p in osf.sent if m == "POST"] == ["/draft_registrations/", "/registrations/"]       # one draft, one registration
    assert R.record(issue)["osf"] == {"registration": "reg01", "url": "https://osf.io/reg01/", "registered_utc": "2027-04-05T08:00:00"}
    R.record_file(issue).unlink()                                          # the record is lost: OSF is asked, and nothing is sent again
    capsys.readouterr()
    sent = len(osf.sent)
    assert R.main(["osf", str(issue), "--submit"]) == 0 and "registered already" in capsys.readouterr().out
    assert len(osf.sent) == sent and R.record(issue)["osf"]["registration"] == "reg01"
    R.main(["add-release", str(issue)])
    assert R.main(["missing", "osf"]) == 0 and "2027-Q2" not in capsys.readouterr().out
    assert R.sealed_files(issue) and R.record(issue)["release"]["tag"] == "live-2027-Q2"
    (issue / R.CANDIDATES).write_bytes(b"other table")
    refused("not the sealed file", str(issue), "--submit")


def test_osf_resources_are_linked_once(monkeypatch, capsys):
    """The links from the registered plan on OSF to its outputs, against a stand-in for OSF: nothing goes out without --write
    or without a token, an unfinished link is finished and not made again, a link on the page is left alone, and a link
    typed by hand counts as the same link."""
    import json
    from pathlib import Path

    monkeypatch.syspath_prepend(str(Path(__file__).resolve().parents[1] / "tools"))
    import osf_resource as R

    class OSF:
        """Keeps what a client sends, as the real service does. A reader without the author's token sees finished links only."""
        def __init__(self):
            self.rows, self.sent, self.refuse_last_step = [], [], False

        def __call__(self, method, path, body=None, token=""):
            body = json.loads(json.dumps(body))                            # the service gets a copy, not the tool's own object
            if method == "GET":
                assert path.startswith("/registrations/csdq5/resources/")
                return {"data": [{"id": r["id"], "attributes": dict(r)} for r in self.rows if r["finalized"] or token], "links": {"next": None}}
            assert token == "the-token"
            self.sent.append(method)
            if method == "POST":
                assert path == "/resources/" and body["data"]["relationships"]["registration"]["data"] == {"type": "registrations", "id": "csdq5"}
                self.rows.append({"id": f"r{len(self.rows) + 1}", "pid": "", "resource_type": "undefined", "description": "", "finalized": False,
                                  "date_created": "2026-12-24T15:00:00"})
                return {"data": {"id": self.rows[-1]["id"]}}
            row = next(r for r in self.rows if path == f"/resources/{r['id']}/" and body["data"]["id"] == r["id"])
            if body["data"]["attributes"].get("finalized") and self.refuse_last_step:
                raise SystemExit("OSF PATCH failed (409)")
            row.update(body["data"]["attributes"])
            return {"data": {"id": row["id"], "attributes": dict(row)}}

    osf = OSF()
    monkeypatch.setattr(R, "call", osf)
    monkeypatch.setattr(R, "WAIT", 0)
    monkeypatch.delenv("OSF_TOKEN", raising=False)
    node, want = R.wanted()
    first = want[0]
    assert node == "csdq5" and ("10.5281/zenodo.25602810", "supplements") in {(w["doi"], w["type"]) for w in want}

    def run(*command):
        capsys.readouterr()
        code = R.main(list(command))
        return code, capsys.readouterr().out

    assert run("check", "--tries", "2")[0] == 1                            # nothing is linked yet
    code, text = run("add")
    assert code == 0 and text.count("would be sent") == len(want) and not osf.sent
    with pytest.raises(SystemExit, match="OSF_TOKEN is not set"):
        R.main(["add", "--write"])
    assert not osf.sent
    monkeypatch.setenv("OSF_TOKEN", "the-token")
    osf.refuse_last_step = True
    with pytest.raises(SystemExit, match="409"):
        R.main(["add", "--write"])
    assert len(osf.rows) == 1 and "links 0 resource(s)" in run("show")[1]  # readers do not see an unfinished link
    osf.refuse_last_step = False
    code, text = run("add", "--write")                                     # the unfinished one is finished; no second one is made for it
    assert code == 0 and osf.sent.count("POST") == len(want) == len(osf.rows) and all(r["finalized"] for r in osf.rows)
    assert {(r["pid"], r["resource_type"], r["description"]) for r in osf.rows} == {(w["doi"], w["type"], w["description"]) for w in want}
    sent = len(osf.sent)
    code, text = run("add", "--write")
    assert code == 0 and text.count("left alone") == len(want) and len(osf.sent) == sent       # nothing is linked twice
    monkeypatch.delenv("OSF_TOKEN")
    code, text = run("check")
    assert code == 0 and text.count("text as listed") == len(want)
    # typed by hand on OSF's page: the resolver's address in front, capital letters, other spacing
    mine = next(r for r in osf.rows if (r["pid"], r["resource_type"]) == (first["doi"], first["type"]))
    mine.update(pid="https://doi.org/" + first["doi"].upper(), description="  " + first["description"].replace(". ", ".\n") + " ")
    code, text = run("check")
    assert code == 0 and text.count("text as listed") == len(want)
    mine["description"] = "other words"
    code, text = run("check")
    assert code == 0 and "not the text of the list" in text
    mine["resource_type"] = "papers" if first["type"] != "papers" else "data"                # the same DOI under another kind is another link
    assert run("check")[0] == 1


def test_plan_units_finds_wrong_units():
    """The number checker compares digits only; tools/plan_units.py counts the wrong units that it lets through."""
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
    from plan_units import unit_errors

    f = {"current_value": 8474.0, "world_market_size": 2781486.0, "world_growth_pct_per_year": -2.7}
    money, size = "wrong money sign", "wrong size word"
    for text, jobs, exports in [
        ("valued at $2,781,486 million, growing by -2.7% per year", {money, size}, {size}),
        ("valued at $2,781,486", {money}, set()),
        ("a size of 2,781,486 (USD)", {money}, set()),
        ("about 2.8 million jobs worldwide and 8,474 here", set(), set()),
        ("a market of $2.8 million", {money}, set()),
        ("a market of $2.8 billion", {money, size}, {size}),
        ("the local market is ₹8,474.0 million", {money, size}, {money, size}),
        ("a market of 2,781,486 EUR", {money}, {money}),
    ]:
        assert unit_errors(text, f, True) == jobs, text
        assert unit_errors(text, f, False) == exports, text


def test_osf_results_deposit(tmp_path):
    """The results record: numbers from the result tables, no forward-looking lists, every file in the SHA-256 list."""
    import shutil
    import subprocess
    import sys
    import zipfile
    from pathlib import Path

    if not shutil.which("git"):
        pytest.skip("git is not installed")
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
    import make_osf_deposit as D

    run = tmp_path / "sealed"
    for f in ("README.md", "RESULTS.md", "results/old.csv", "llm_cache.jsonl", "2026_run/backtest/scores.csv", "2026_run/forecast/opportunities.csv",
              "2026_run/reports/countries/a.md", "2026_run/READ_ME_FIRST.md"):
        (run / f).parent.mkdir(parents=True, exist_ok=True)
        (run / f).write_text(f)
    git = ["git", "-c", "user.name=t", "-c", "user.email=t", "-c", "commit.gpgsign=false"]
    for cmd in (["init", "-q"], ["add", "-A"], ["commit", "-qm", "x"]):
        subprocess.run([*git, *cmd], cwd=run, check=True)
    out = tmp_path / "out"
    out.mkdir()
    name = D.archive(run, out, "registered-run-files", D.LEFT_OUT)
    inside = {n.split("/", 1)[1] for n in zipfile.ZipFile(out / name).namelist() if not n.endswith("/")}
    assert inside == {"README.md", "llm_cache.jsonl", "2026_run/backtest/scores.csv", "2026_run/READ_ME_FIRST.md"}
    tables = D.archive(run, tmp_path, "result-tables", only=["results"])
    assert [n for n in zipfile.ZipFile(tmp_path / tables).namelist() if not n.endswith("/")] == [f"{tables[:-4]}/results/old.csv"]
    (run / "README.md").write_text("changed")
    with pytest.raises(SystemExit):
        D.archive(run, out, "registered-run-files", D.LEFT_OUT)
    D.write_list(out)
    h, n = (out / "DEPOSIT_SHA256SUMS.txt").read_text().split()
    assert n == name and h == D.hashlib.sha256((out / name).read_bytes()).hexdigest()

    text = "\n".join(D.in_one_minute("**22 of the 23 answers that could be judged both times are the same as in the registered test.**"))
    assert "25 registered comparisons: 4 supported, 13 not supported, 6 uninformative, 2 not testable" in text
    assert "0.756 against 0.691" in text and "none of the 3 data groups" in text and "22 of the 23" in text
    page = Path(D.__file__).read_text(encoding="utf-8").split("## What is in this record", 1)[1]
    assert all(f"`{Path(f).name}`" in page for f in D.REPORTS)                       # READ_ME_FIRST names every report
    assert "practice run of 2 November 2026" in page
    for folder in [f"{t}{nc}" for t in D.TABLES for nc in ("", "_india_nc")] + D.PRACTICE[""] + D.PRACTICE["_nc"]:
        assert (D.ROOT / "results" / folder / "README.md").exists(), folder                                 # every table folder goes in, with its page


# ---------- what people see: names, counts, the app
def test_names_carry_the_customs_code_and_are_counted_by_code():
    """Readers see the official names of a customs group and its code, and counts go by code ("Copper" is several groups)."""
    import hashlib
    import sys
    from pathlib import Path
    root = Path(__file__).resolve().parents[1]
    sys.path.insert(0, str(root / "tools"))
    import display_names as D

    assert hashlib.sha256(D.OFFICIAL.read_bytes()).hexdigest() == "51bcc9e8946b5efb0a7c7e9756c42e72c35861f32a7a7059e2d768a0f2f61166"
    p = D.product
    assert p("Copper", "HS7404") == "Copper: waste and scrap (HS 7404)" and D.code("HS0101") == "HS 0101"
    assert p("Rangefinders", "HS9015") == "Rangefinders; Surveying equipment (HS 9015)"                        # the short name covers only a part
    assert p("Rubber", "HS4011") == "Rubber: new pneumatic tyres (HS 4011)"                                    # words that hold for the whole group
    assert p("Meat", "HS0202") == "Meat: of bovine animals, frozen (HS 0202)"                                  # also words that stand elsewhere in every name
    assert "powered" not in p("Clocks", "HS9105")                                                              # "other than battery, accumulator or mains powered"
    assert p("Vehicles", "HS8703") == "Vehicles (HS 8703)"                                                     # one product never stands for the others
    assert p("Cereals", "HS1006").startswith("Cereals: rice in the husk") and p("Cereals", "HS1006", longest=60) == "Cereals (HS 1006)"
    assert p("Ethylene polymers", "HS3915", longest=50) == "Ethylene polymers; \u2026: waste, parings and scrap (HS 3915)"
    assert p("Sheep", "HS0104", longest=9) == "Sheep\u2026 (HS 0104)"
    assert p("Coffee, Indian state exports", "HS0901") == "Coffee, Indian state exports (HS 0901)"             # another source with names of its own
    assert p("Molybdenum ores and concentrates", "HS2613") == "Molybdenum ores and concentrates: roasted; other than roasted (HS 2613)"
    assert p("Molybdenum ores and concentrates", "HS2613", official_names=False) == "Molybdenum ores and concentrates (HS 2613)"
    assert p("Dairy", "S12") == "Dairy" and D.code("S12") == ""                                                # Indian industries have no customs code
    groups = {h: g for h, g in D.official().items() if h != "9999"}
    assert len(groups) == 1241
    for h, g in groups.items():
        name = D.short_name(g)
        assert D.products(name, "HS" + h) == g and D.title(name, "HS" + h).startswith(g[0].split(":")[0].strip())
        assert all(a in t for a in D.also(g) for t in g)
        assert len(D.title(name, "HS" + h, 60)) <= 60 and all(t.partition(":")[2].strip().replace(":", ",").startswith(D.shared(g).replace(":", ",")) for t in g)
    table = (root / "docs/PRODUCT_NAMES.md").read_text(encoding="utf-8")
    assert all(f"| {h} | {D.short_name(g)} | " in table and all(b.strip() in table for t in g for b in t.split(":", 1)) for h, g in groups.items())

    assert D.place("Sudan (...2011)") == "Sudan" and D.place("C\u00c3\u00b4te d'Ivoire") == "C\u00f4te d'Ivoire" and D.place("Brazil") == "Brazil"
    assert D.continent("PCN", "Unknown") == "Oceania" and D.continent("BRA", "South America") == "South America"
    rows = pd.DataFrame({"place_id": ["A", "B", "C", "C", "D", "E"], "activity_id": ["HS7404", "HS7404", "HS7402", "HS0701", "HS0701", "HS0701"],
                         "activity_name": ["Copper", "Copper", "Copper", "Potatoes", "Potatoes", "Potatoes"]})
    assert D.most_common(rows, 3) == [("Potatoes", "HS0701", 3), ("Copper", "HS7404", 2), ("Copper", "HS7402", 1)]


def test_app_opens_every_level_and_place(tmp_path):
    """The web app shows every group of a run (countries, Indian states, districts, talukas) without an error."""
    import shutil
    from pathlib import Path

    from streamlit.testing.v1 import AppTest

    root = Path(__file__).resolve().parents[1]
    demo = max((root / "outputs/runs").glob("*_synthetic_*"))
    run = tmp_path / "outputs/runs" / demo.name
    shutil.copytree(demo, run, ignore=shutil.ignore_patterns("data", "logs", "predictions_*"))
    for name in ["forecast/opportunities.csv", "forecast/strengths.csv", "backtest/results_per_place.csv", "backtest/comparisons.csv"]:
        t = pd.read_csv(run / name)                                    # the demo has no districts and talukas: use its states again
        states = t[t["group"] == "employment_state"]
        pd.concat([t[t["group"] != "exports_state"], *(states.assign(group=f"employment_{lv}") for lv in ("district", "taluka"))]).to_csv(run / name, index=False)
    for name in ["app/streamlit_app.py", "tools/display_names.py", "live/names/product_codes_HS92_V202601.csv"]:
        (tmp_path / name).parent.mkdir(parents=True)
        shutil.copy(root / name, tmp_path / name)
    app = AppTest.from_file(str(tmp_path / "app/streamlit_app.py"), default_timeout=120).run()
    look, seen = app.sidebar.radio[0], []
    for kind in ("exports", "employment"):
        look.set_value(kind).run()
        for level in list(app.sidebar.radio[1].options):
            app.sidebar.radio[1].set_value(level).run()
            assert not app.exception, (kind, level, app.exception[0].value)
            seen.append(level)
            box = next((b for b in app.sidebar.selectbox if b.label in ("Country", "State", "District", "Taluka")), None)
            if box:
                name = box.options[1]
                box.set_value(name).run()
                assert not app.exception and app.header[0].value.startswith(name), (kind, level, name)
    assert seen == ["World", "Continent / Country", "World", "Continent / Country", "Indian state", "Indian district", "Indian taluka"]
