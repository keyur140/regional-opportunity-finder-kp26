# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""Runs the whole study: data -> history test -> statistics -> forecasts -> reports -> manifest and checksums."""
from __future__ import annotations

import argparse
import os
import json
import datetime as _dt
import logging
import shutil
from pathlib import Path

import pandas as pd
import yaml

from . import __version__
from . import checks as kac
from .backtest import GroupData, c_name, compare, run_group
from .data.baci import load_baci
from .data.generic import load_long_csv
from .data.synthetic import generate
from .hashing import Manifest, sha256_file, sha256_text, write_checksums
from .llm_client import LLMClient
from .opportunities import forecast_group
from .guide import data_dictionary, read_me_first
from .history import record as record_history
from .history import summarise
from .reports import ReportWriter, write_md_html
from .reports import label as method_label
from .safety import COLS as SAFETY_COLS
from .safety import policy_for
from .schema import validate

ROOT = Path(__file__).resolve().parent.parent
log = logging.getLogger("rof")


def load_data(cfg: dict, manifest: Manifest) -> pd.DataFrame:
    d = cfg["data"]
    y0, y1 = d["years"]
    if d["source"] == "synthetic":
        df = generate(seed=int(cfg["seed"]), years=(y0, min(y1, 2024)), **d.get("synthetic_sizes", {}))
        manifest.warn("SYNTHETIC DEMO DATA: results are not about real places.")
        return validate(df)
    frames = []
    baci = ROOT / d["baci_folder"]
    if baci.exists() and any(baci.glob("BACI_*.csv")):
        frames.append(load_baci(baci, (y0, y1), int(d.get("baci_hs_digits", 4)), manifest))
    else:
        manifest.warn(f"No BACI files found in {baci}; country exports skipped.")
    for f in d.get("extra_csv", []):
        p = ROOT / f
        if p.exists():
            frames.append(load_long_csv(p, manifest))
        else:
            manifest.warn(f"Optional file not found, skipped: {f}")
    if not frames:
        raise SystemExit("No data found. Run with data.source: synthetic, or add files (see docs/DATA_SOURCES.md).")
    return validate(pd.concat(frames, ignore_index=True))


def exploratory_limits(cfg: dict, df: pd.DataFrame, manifest: Manifest) -> pd.DataFrame:
    """Exploratory run before registration: only early 'today' years are tested, so the outcome years of the
    registered tests are never looked at. Yearly data: last 'today' year (default 2009, outcomes end by 2014).
    Census data (India): census rounds after census_last_year (default 2005) are removed, so 2005 -> 2013 stays sealed."""
    ex = {"last_cutoff": 2009, "census_last_year": 2005, **(cfg.get("exploratory") or {})}
    bt = cfg["backtest"]
    bt["last_cutoff"] = min(int(bt.get("last_cutoff", 9999)), int(ex["last_cutoff"]))
    bt["llm_cutoffs"] = [c for c in bt.get("llm_cutoffs", []) if int(c) <= bt["last_cutoff"]]
    keep = []
    for _, g in df.groupby(["outcome", "place_level"]):
        yrs = sorted(g["year"].unique())
        census = len(yrs) > 1 and max(b - a for a, b in zip(yrs, yrs[1:])) > 1
        keep.append(g[g["year"] <= int(ex["census_last_year"])] if census else g)
    out = pd.concat(keep, ignore_index=True)
    manifest.data["exploratory"] = {**ex, "last_cutoff_used": bt["last_cutoff"], "rows_removed": int(len(df) - len(out))}
    manifest.warn(f"EXPLORATORY RUN (before registration): yearly data tested only up to 'today' year {bt['last_cutoff']}; "
                  f"census data after {ex['census_last_year']} removed. Results are exploratory, not confirmatory.")
    return out


def run(config_path: str, out_root: str = "outputs/runs") -> Path:
    cfg = yaml.safe_load(Path(config_path).read_text())
    stamp = _dt.datetime.now(_dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    run_id = f"{stamp}_{cfg['data']['source']}_{sha256_text(yaml.safe_dump(cfg, sort_keys=True))[:8]}"
    run_dir = ROOT / out_root / run_id
    for sub in ["data", "backtest", "checks", "forecast", "reports", "logs"]:
        (run_dir / sub).mkdir(parents=True, exist_ok=True)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s",
                        handlers=[logging.FileHandler(run_dir / "logs" / "run.log"), logging.StreamHandler()], force=True)
    shutil.copy(config_path, run_dir / "config_used.yaml")
    manifest = Manifest(run_id, cfg, ROOT)
    manifest.data["software_version"] = __version__
    log.info("Run %s started", run_id)

    policy, policy_path = policy_for(cfg, ROOT)
    if policy_path is not None:
        manifest.add_input("safety_policy", policy_path)
        shutil.copy(policy_path, run_dir / "safety_policy_used.yaml")
        manifest.add_output("safety_policy_used", run_dir / "safety_policy_used.yaml")
    else:
        manifest.warn("Safety policy disabled (safety.enabled: false): nothing is held back or labelled.")
    manifest.data["safety_policy"] = {**policy.summary(), "file": str(policy_path) if policy_path else None,
                                      "note": "Applied only to recommendations shown to people. The history test and "
                                              "all preregistered statistics use every product and industry."}
    if "PROVISIONAL" in policy.status.upper():
        manifest.warn("Safety policy is PROVISIONAL: confirm the level 2 lists and sources before the real-data run.")

    df = load_data(cfg, manifest)
    if cfg.get("run_type", "confirmatory") == "exploratory":
        df = exploratory_limits(cfg, df, manifest)
    manifest.add_table("prepared_data", df, kind="inputs")
    models = cfg["llm"].get("models") or [cfg["llm"].get("model")]
    clients = {}
    # Execution settings (not study settings; the registered configuration file is unchanged): ROF_LLM_BASE_URLS
    # gives each model its own Ollama server (for example one per GPU), ROF_LLM_PARALLEL_MODELS=1 runs the models
    # at the same time. Each server answers one request at a time, so every answer is the same as in a serial run.
    url_map = json.loads(os.environ.get("ROF_LLM_BASE_URLS", "{}") or "{}")
    if url_map or os.environ.get("ROF_LLM_PARALLEL_MODELS") or os.environ.get("ROF_LLM_CACHE"):
        manifest.data["llm_execution"] = {"base_urls": url_map, "parallel_models": os.environ.get("ROF_LLM_PARALLEL_MODELS") == "1"}
        cpath = os.environ.get("ROF_LLM_CACHE")
        if cpath:   # answers given earlier (for example by shard jobs) and reused for exactly the same prompts
            cp = Path(cpath)
            manifest.data["llm_execution"]["answer_cache"] = {
                "file": cp.name, "answers_at_start": sum(1 for _ in cp.open()) if cp.exists() else 0,
                "sha256_at_start": sha256_file(cp) if cp.exists() else None,
                "shard": os.environ.get("ROF_LLM_SHARD"), "shard_model": os.environ.get("ROF_LLM_SHARD_MODEL"),
                "shard_json_only": os.environ.get("ROF_LLM_SHARD_JSON_ONLY") == "1"}
    for m in models:
        c = LLMClient({**cfg["llm"], "model": m, "base_url": url_map.get(m, cfg["llm"].get("base_url"))},
                      log_path=str(run_dir / "logs" / "llm_calls.jsonl"))
        if not c.enabled:
            manifest.warn("No LLM configured (llm.provider: none); method C and AI-written text are skipped.")
            break
        if not c.ping():
            manifest.warn(f"LLM '{m}' via '{c.provider}' not reachable; skipped.")
            log.warning("LLM %s not reachable; skipped", m)
            continue
        clients[m] = c
    client = next(iter(clients.values()), None)  # the first model writes plans and forecasts
    manifest.data["llm_models_used"] = [c.model_info() for c in clients.values()]

    chk_on = bool(kac.settings(cfg)["enabled"])
    chk = (kac.static_checks() + kac.llm_checks(clients, cfg, int(cfg["seed"]), c_name)) if chk_on else []
    all_res, opps, strengths, excl = [], [], [], []
    forecast_only = set(cfg["data"].get("forecast_only_groups") or [])
    for (outcome, level), gdf in df.groupby(["outcome", "place_level"]):
        name = f"{outcome}_{level}"
        if gdf["place_id"].nunique() < int(cfg["data"].get("min_places_per_group", 10)):
            manifest.warn(f"Group {name} skipped: too few places")
            continue
        p = run_dir / "data" / f"prepared_{name}.csv"
        gdf.to_csv(p, index=False)
        manifest.add_output(f"prepared_{name}", p)
        g = GroupData(gdf, cfg["features"])
        log.info("Group %s: %d places, %d activities, years %s-%s", name, len(g.places), len(g.acts), g.years[0], g.years[-1])
        if name in forecast_only:
            # too short a history for the history test (for example DGCI&S state exports from 2017-18): forward lists only
            manifest.warn(f"Group {name} is forecast-only (data.forecast_only_groups): no history test, no hypothesis.")
        else:
            if chk_on:
                chk += kac.data_checks(name, g, cfg, int(cfg["seed"]))
            res, preds = run_group(name, g, cfg, clients, run_dir / "backtest", manifest)
            if chk_on:
                chk += kac.flat_checks(name, preds, cfg, int(cfg["backtest"].get("llm_top_k", 25)))
            all_res.append(res)
        o, s, x = forecast_group(name, g, cfg, client, manifest, policy)
        opps.append(o)
        strengths.append(s)
        excl.append(x)

    results = pd.concat(all_res, ignore_index=True)
    checks = pd.DataFrame(chk, columns=kac.COLS)
    gates = kac.gate_status(checks)
    comps = compare(results, cfg)
    if len(comps):
        comps["gate_status"] = [
            "passed" if kac.status_for(gates, r["group"], r["method_a"]) == "passed" == kac.status_for(gates, r["group"], r["method_b"])
            else "; ".join(f"{m}: {kac.status_for(gates, r['group'], m)}" for m in (r["method_a"], r["method_b"])
                           if kac.status_for(gates, r["group"], m) != "passed")
            for _, r in comps.iterrows()]
    n_fail = int((~checks["passed"]).sum()) if len(checks) else 0
    manifest.stage("known_answer_checks", run=chk_on, checks=int(len(checks)), failed=n_fail, status=gates)
    if not chk_on:
        manifest.warn("Known-answer checks are switched off (checks.enabled: false).")
    elif n_fail:
        manifest.warn(f"{n_fail} known-answer check(s) FAILED: affected methods are reported as uninformative. See checks/known_answer_checks.md")
    (run_dir / "checks" / "known_answer_checks.md").write_text(kac.to_md(checks))
    manifest.add_output("known_answer_checks_md", run_dir / "checks" / "known_answer_checks.md")
    opps = pd.concat(opps, ignore_index=True)
    strengths = pd.concat(strengths, ignore_index=True)
    exclusions = pd.concat(excl, ignore_index=True)
    warnings_log = opps[opps["safety_level"] == 2][["group", "place_id", "rank", "rank_all", "activity_id", "activity_name",
                                                    *SAFETY_COLS, "fact_sha256"]].reset_index(drop=True)
    for label, d, path in [("known_answer_checks", checks, "checks/known_answer_checks.csv"),
                           ("results_per_place", results, "backtest/results_per_place.csv"),
                           ("comparisons", comps, "backtest/comparisons.csv"),
                           ("opportunities", opps, "forecast/opportunities.csv"),
                           ("strengths", strengths, "forecast/strengths.csv"),
                           ("safety_exclusions_log", exclusions, "forecast/safety_exclusions_log.csv"),
                           ("safety_warnings_log", warnings_log, "forecast/safety_warnings_log.csv")]:
        d.to_csv(run_dir / path, index=False)
        manifest.add_output(label, run_dir / path)
    summary = results.groupby(["group", "cutoff", "method"])[["auc", "ap", "p_at_10"]].mean().reset_index()
    summary.to_csv(run_dir / "backtest/leaderboard_by_year.csv", index=False)
    manifest.add_output("leaderboard_by_year", run_dir / "backtest/leaderboard_by_year.csv")

    rw = ReportWriter(run_dir, cfg, results, comps, opps, strengths, client, manifest,
                      synthetic=cfg["data"]["source"] == "synthetic", exclusions=exclusions, policy=policy)
    rw.write_all()
    manifest.stage("reports_written")
    log.info("Run %s finished. Reports: %s", run_id, run_dir / "reports" / "world.html")
    for h in logging.getLogger().handlers:
        h.flush()
        if isinstance(h, logging.FileHandler):
            h.close()
    plan_audit = pd.DataFrame(rw.plan_audit)
    write_md_html(run_dir / "READ_ME_FIRST.md",
                  read_me_first(run_dir, cfg, results, comps, opps, exclusions, plan_audit,
                                cfg["data"]["source"] == "synthetic", method_label), "Read me first")
    manifest.write(run_dir / "manifest.json")
    dd = data_dictionary(run_dir)
    dd.to_csv(run_dir / "DATA_DICTIONARY.csv", index=False)
    undocumented = dd[dd["meaning"] == "(not yet described)"]
    (run_dir / "DATA_DICTIONARY.md").write_text(
        "# Data dictionary: every column of every table in this run\n\n"
        + "\n".join(f"## `{f}`\n\n| column | meaning |\n|---|---|\n"
                     + "\n".join(f"| `{r['column']}` | {r['meaning']} |" for _, r in sub.iterrows()) + "\n"
                     for f, sub in dd.groupby("file", sort=True)))
    if len(undocumented):
        log.warning("Columns without a description: %s", sorted(set(undocumented["column"])))
    cur = summarise(run_dir, cfg, manifest.data, results, comps, opps, exclusions, plan_audit)
    sugg = record_history(run_dir, ROOT / out_root, cur, results)
    log.info("Run history updated (%d things worth looking at). See COMPARISON_WITH_PREVIOUS_RUN.md", len(sugg))
    write_checksums(run_dir)
    (ROOT / out_root / "LATEST").write_text(run_id)
    print(f"Finished. Open {run_dir / 'reports' / 'world.html'}")
    return run_dir


def main():
    ap = argparse.ArgumentParser(description="Regional Opportunity Finder")
    ap.add_argument("command", choices=["run", "verify"])
    ap.add_argument("--config", default=str(ROOT / "config.yaml"))
    ap.add_argument("--run-dir", default=None, help="for verify: which run folder to check")
    ap.add_argument("--out", default="outputs/runs", help="folder for runs")
    a = ap.parse_args()
    if a.command == "run":
        run(a.config, a.out)
    else:
        from .verify import verify_run
        rd = Path(a.run_dir) if a.run_dir else ROOT / a.out / (ROOT / a.out / "LATEST").read_text().strip()
        ok = verify_run(rd)
        raise SystemExit(0 if ok else 1)
