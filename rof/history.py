# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""Run history: a permanent log of every run, a comparison with the previous run, and suggestions.

How the project learns across runs, without cheating:
- every run is appended to outputs/run_history.jsonl (and .csv) with its fingerprints and key results;
- each run folder gets COMPARISON_WITH_PREVIOUS_RUN.md: what changed (settings, code, data, safety policy)
  and how each method's score moved;
- rule-based suggestions point to things worth looking at.
Nothing is changed automatically. Tuning the methods on the history-test results would let them learn from
the answers they are graded on, which inflates scores and breaks the preregistration. Only the author changes
settings; after OSF registration every change goes into the deviations table.
"""
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

from . import __version__


def _flat(d: dict, pre: str = "") -> dict:
    out = {}
    for k, v in d.items():
        key = f"{pre}{k}"
        if isinstance(v, dict):
            out.update(_flat(v, key + "."))
        else:
            out[key] = json.dumps(v, sort_keys=True, default=str)
    return out


def summarise(run_dir: Path, cfg: dict, manifest: dict, results: pd.DataFrame, comps: pd.DataFrame,
              opps: pd.DataFrame, exclusions: pd.DataFrame, plan_audit: pd.DataFrame) -> dict:
    primary = int(cfg["backtest"]["primary_cutoff"])
    prim = results[results["is_primary"].astype(bool)] if "is_primary" in results else results[results["cutoff"] == primary]
    auc = {f"{g}|{m}": round(float(v), 4) for (g, m), v in prim.groupby(["group", "method"])["auc"].mean().items()}
    p10 = {f"{g}|{m}": round(float(v), 4) for (g, m), v in prim.groupby(["group", "method"])["p_at_10"].mean().items()}
    tests = []
    if not comps.empty:
        c = comps[(comps["analysis"] == "primary") & (comps["metric"] == "auc")]
        tests = [{"group": r["group"], "a": r["method_a"], "b": r["method_b"], "mean_diff": round(float(r["mean_diff"]), 4),
                  "p_holm": round(float(r["p_holm"]), 6)} for _, r in c.iterrows()]
    st = plan_audit.get("status", pd.Series(dtype=str)) if len(plan_audit) else pd.Series(dtype=str)
    return {
        "run_id": run_dir.name, "finished_utc": manifest.get("finished_utc") or manifest.get("started_utc"),
        "software_version": __version__, "data_source": cfg["data"]["source"], "primary_cutoff": primary,
        "config_sha256": manifest["config_sha256"], "code_sha256": manifest["code_sha256"]["combined"],
        "safety_policy_sha256": manifest.get("inputs", {}).get("safety_policy", {}).get("sha256"),
        "inputs_sha256": {k: v.get("sha256") for k, v in manifest.get("inputs", {}).items()},
        "llm_models": [m.get("model") for m in manifest.get("llm_models_used", [])],
        "auc_primary": auc, "p_at_10_primary": p10, "tests_primary_auc": tests,
        "places": int(opps["place_id"].nunique()) if len(opps) else 0,
        "held_back_level1": int(len(exclusions)), "warned_level2": int((opps.get("safety_level", pd.Series(dtype=int)) == 2).sum()),
        "plans": int(len(st)), "plans_ai_checked": int((st == "llm_checked").sum()),
        "plans_check_failed": int(st.astype(str).str.contains("number check failed").sum()),
        "warnings": manifest.get("warnings", []), "config_flat": _flat(cfg),
    }


def previous(history_path: Path, data_source: str) -> dict | None:
    if not history_path.exists():
        return None
    rows = [json.loads(x) for x in history_path.read_text().splitlines() if x.strip()]
    rows = [r for r in rows if r.get("data_source") == data_source]
    return rows[-1] if rows else None


def suggestions(cur: dict, results: pd.DataFrame) -> list[str]:
    out = []
    auc = cur["auc_primary"]
    groups = sorted({k.split("|")[0] for k in auc})
    for g in groups:
        r = auc.get(f"{g}|R_random")
        for m in [k.split("|")[1] for k in auc if k.startswith(g + "|")]:
            if m != "R_random" and r is not None and auc[f"{g}|{m}"] <= r + 0.02:
                out.append(f"{g}: method {m} is barely better than random (AUC {auc[f'{g}|{m}']:.3f} vs {r:.3f}). Check the data for this group.")
    undefined = results["auc"].isna().mean() if len(results) else 0
    if undefined > 0.2:
        out.append(f"{undefined * 100:.0f}% of place-year scores have no AUC (no successes or no failures). Consider more places or years.")
    if cur["plans"] and cur["plans_check_failed"] / max(cur["plans"], 1) > 0.1:
        out.append(f"{cur['plans_check_failed']} of {cur['plans']} AI plans failed the number check. Look at reports/plan_audit.csv and the prompt.")
    if not cur["llm_models"]:
        out.append("No language model was connected, so method C and its hypotheses were not tested in this run.")
    if cur["data_source"] == "synthetic":
        out.append("This is a demo run on synthetic data. Run with data.source: real for study results.")
    for w in cur["warnings"]:
        if "PROVISIONAL" in w or "not found" in w or "skipped" in w:
            out.append(f"Manifest warning: {w}")
    return out


def comparison_md(cur: dict, prev: dict | None, sugg: list[str]) -> str:
    t = f"# Comparison with the previous run\n\nThis run: `{cur['run_id']}` (version {cur['software_version']}, data: {cur['data_source']})\n\n"
    if prev is None:
        t += "This is the first recorded run with this data source, so there is nothing to compare yet.\n\n"
    else:
        t += f"Previous run with the same data source: `{prev['run_id']}` (version {prev['software_version']})\n\n## What changed\n\n"
        ch = []
        if prev["code_sha256"] != cur["code_sha256"]:
            ch.append("The code changed (different code fingerprint).")
        if prev.get("safety_policy_sha256") != cur.get("safety_policy_sha256"):
            ch.append("The safety policy file changed.")
        diff = sorted(k for k in set(prev["config_flat"]) | set(cur["config_flat"])
                      if prev["config_flat"].get(k) != cur["config_flat"].get(k))
        for k in diff:
            ch.append(f"Setting `{k}`: {prev['config_flat'].get(k, '(none)')} → {cur['config_flat'].get(k, '(none)')}")
        changed_inputs = sorted(k for k in set(prev["inputs_sha256"]) | set(cur["inputs_sha256"])
                                if prev["inputs_sha256"].get(k) != cur["inputs_sha256"].get(k))
        for k in changed_inputs:
            ch.append(f"Input `{k}` is new, removed or changed.")
        t += ("\n".join(f"- {c}" for c in ch) if ch else "- Nothing: same code, settings, data and policy.") + "\n\n"
        t += f"## How the scores moved (AUC, main year {cur['primary_cutoff']})\n\n| group | method | previous | now | change |\n|---|---|---|---|---|\n"
        for k in sorted(set(prev["auc_primary"]) | set(cur["auc_primary"])):
            g, m = k.split("|")
            a, b = prev["auc_primary"].get(k), cur["auc_primary"].get(k)
            d = f"{b - a:+.4f}" if a is not None and b is not None else "new" if a is None else "removed"
            t += f"| {g} | {m} | {'' if a is None else f'{a:.4f}'} | {'' if b is None else f'{b:.4f}'} | {d} |\n"
        t += "\nIf code, settings, data and policy are all the same, every change should be 0.0000 (the runs are deterministic).\n\n"
    t += "## Things worth looking at\n\n" + ("\n".join(f"- {s}" for s in sugg) if sugg else "- Nothing flagged.") + "\n\n"
    t += ("## How improvement works here\n\nThe system records and compares every run and points to problems, but it never changes "
          "itself. Tuning methods on the history-test results would let them learn from the answers they are graded on, "
          "which inflates scores and breaks the preregistration. You decide every change; after the OSF registration each "
          "change goes into the deviations table, and the full history is in `outputs/run_history.jsonl`.\n")
    return t


def record(run_dir: Path, history_dir: Path, cur: dict, results: pd.DataFrame) -> list[str]:
    hist = history_dir / "run_history.jsonl"
    prev = previous(hist, cur["data_source"])
    sugg = suggestions(cur, results)
    (run_dir / "COMPARISON_WITH_PREVIOUS_RUN.md").write_text(comparison_md(cur, prev, sugg))
    history_dir.mkdir(parents=True, exist_ok=True)
    with hist.open("a") as f:
        f.write(json.dumps(cur, sort_keys=True, default=str) + "\n")
    rows = [json.loads(x) for x in hist.read_text().splitlines() if x.strip()]
    flat = []
    for r in rows:
        row = {k: r.get(k) for k in ["run_id", "finished_utc", "software_version", "data_source", "primary_cutoff",
                                     "config_sha256", "code_sha256", "safety_policy_sha256", "places",
                                     "held_back_level1", "warned_level2", "plans", "plans_ai_checked"]}
        row.update({f"auc[{k}]": v for k, v in r.get("auc_primary", {}).items()})
        flat.append(row)
    pd.DataFrame(flat).to_csv(history_dir / "run_history.csv", index=False)
    return sugg
