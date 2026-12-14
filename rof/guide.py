# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""Reader guides for every run: READ_ME_FIRST (results at a glance and where everything is),
DATA_DICTIONARY (every column of every table explained), and the shared glossary."""
from __future__ import annotations

import datetime as _dt
from pathlib import Path

import pandas as pd

from . import __version__
from .authorship import LICENSE_LINE, author_block_md, how_to_cite

# ---------------------------------------------------------------- glossary
GLOSSARY = [
    ("RCA (strength score)", "How unusually strong a place is in an activity: its share of that activity divided by the world's share. "
                             "1.00 or more = strong. Averaged over 3 years."),
    ("Candidate", "An activity the place is not yet strong in (average RCA below 0.5). Only candidates can be recommended."),
    ("Success", "A candidate that became strong (average RCA of 1.00 or more) at the end of the time window."),
    ("Relatedness (density)", "0 to 1. How close a new activity is to what the place already does well. Higher = easier move."),
    ("Complexity (ECI, PCI)", "How sophisticated a place (ECI) or an activity (PCI) is. Above 0 = more complex than average; "
                              "complex activities are usually better paid and harder to copy."),
    ("Chance %", "The machine learning model's estimate that the place becomes strong in the activity, based on what "
                 "happened to similar places in the past. A chance, not a promise."),
    ("History test (backtest)", "Pretend it is a past year, predict using only data known then, and check against what really happened."),
    ("Cutoff year", "The 'today' year in the history test. The main (preregistered) year is set in config.yaml."),
    ("Horizon", "How many years ahead the prediction is checked (5, shorter for the most recent cutoffs)."),
    ("AUC", "0.5 = guessing, 1.0 = perfect. How often a method ranks a candidate that came true above one that did not."),
    ("Average precision (AP)", "How well the successes are concentrated at the top of the ranking (higher is better)."),
    ("Top-10 hit rate (p_at_10)", "Share of a place's top 10 suggestions that really became strong."),
    ("Mean difference and 95% CI", "Average gain of one method over another across places, with its uncertainty range. "
                                   "If the range includes 0, we cannot say the method is better."),
    ("p (Holm)", "Chance of seeing such a difference if there were no real difference, corrected for running many tests. "
                 "Below 0.05 = statistically significant."),
    ("Safety level", "1 = never recommended (weapons, explosives; logged); 2 = shown at its true rank with a warning; 3 = normal."),
    ("True rank (rank_all)", "Rank among all candidates before the safety policy. The shown rank skips level 1 items only."),
    ("SHA-256 fingerprint", "A 64-character code computed from a file or a row of facts. If anything changes, the code changes."),
    ("Method R / A / B1 / B2 / B / C", "R random; A classic relatedness formula; B1 logistic regression; B2 random forest; "
                                       "B gradient boosting; C language model re-ranking with checked numbers."),
]


def glossary_md(title: str = "## Words used in this report") -> str:
    return title + "\n\n" + "\n".join(f"- **{k}:** {v}" for k, v in GLOSSARY) + "\n"


# ---------------------------------------------------------------- data dictionary
COLUMNS = {
    # identifiers
    "group": "Data group: outcome and level, for example exports_country or employment_state ('all' or 'probe' = general known-answer checks)",
    "outcome": "exports or employment",
    "place_level": "country or state",
    "place_id": "Place code: ISO3 for countries, IN-xx for Indian states",
    "place_name": "Readable place name",
    "parent_id": "Country of a state, or continent of a country",
    "continent": "Continent name",
    "activity_id": "Product code (HSxxxx) or industry code (for example NIC13); demo data use P### and I###",
    "activity_name": "Readable product or industry name",
    "year": "Calendar year",
    "value": "Export value in USD, or number of employees",
    # history test
    "analysis": "primary (main preregistered year) or pooled (all years averaged)",
    "cutoff": "'Today' year: features use only data up to this year",
    "horizon": "Years ahead the outcome is checked (5; shorter for recent cutoffs)",
    "is_primary": "True if this cutoff is the preregistered main year of the group (2015 for yearly data, 2005 for census data)",
    "method": "Method code (R_random, A_density, B1_logit, B2_forest, B_ml, C_<model>)",
    "n": "Number of candidate activities scored for this place",
    "positives": "How many of those candidates really became strong",
    "auc": "AUC for this place (0.5 = guessing, 1 = perfect)",
    "ap": "Average precision for this place",
    "p_at_10": "Share of this place's top 10 that came true (0 to 1)",
    "label": "Outcome: 1 = became strong within the horizon, 0 = did not, empty = not yet known",
    "metric": "Score compared (auc, ap or p_at_10)",
    "method_a": "First method in the comparison",
    "method_b": "Second method; a positive difference means method_b did better",
    "n_places": "Number of places in the paired comparison",
    "mean_a": "Average score of method_a",
    "mean_b": "Average score of method_b",
    "mean_diff": "Average of (method_b minus method_a) over places",
    "ci_low": "Lower end of the 95% bootstrap interval of mean_diff",
    "ci_high": "Upper end of the 95% bootstrap interval of mean_diff",
    "p_value": "Wilcoxon signed-rank p-value before correction",
    "p_holm": "p-value after Holm correction (use this one)",
    "gate_status": "passed, or 'uninformative' if a method in the pair failed a known-answer check (see checks/)",
    # known-answer checks
    "gate": "Which known-answer check (G1 to G6; see checks/known_answer_checks.md)",
    "what": "What was tested, in plain words",
    "measured": "The number the check measured",
    "expected": "The value or range a working method must give",
    "passed": "True if the check passed",
    "meaning": "What passing this check shows",
    # features
    "density": "Relatedness density, 0 to 1",
    "rca_now": "Current strength score (RCA, 3-year average); below 0.5 for every candidate",
    "rca_trend": "Change in RCA over the 3-year window",
    "pci": "Product (activity) complexity, standardised",
    "eci": "Economic complexity of the place, standardised",
    "log_place_size": "log(1 + total exports or jobs of the place)",
    "log_activity_size": "log(1 + world total of the activity)",
    "activity_growth": "Yearly log growth of the activity's world total",
    "diversity": "Number of activities the place is strong in",
    "ubiquity": "Number of places strong in the activity",
    "value_now": "Current exports (USD) or jobs of the place in the activity",
    "rca": "Current strength score (RCA, 3-year average)",
    "total_value": "Total exports (USD) or jobs of the place",
    # forecast
    "ml_prob": "Model chance of becoming strong (0 to 1); multiply by 100 for %",
    "final_score": "Score used for ranking (from the method in method_used)",
    "method_used": "Method that produced final_score",
    "rank": "Rank shown to users (1 = best), after holding back safety level 1 items",
    "rank_all": "True rank among all candidates, before the safety policy",
    "related_strengths": "Up to 3 current strengths this activity is most linked to, with link strength",
    "world_size": "World total of the activity in the latest year (USD or jobs)",
    "growth_pct_per_year": "World growth of the activity, % per year",
    "data_year": "Latest data year used",
    "fact_sha256": "SHA-256 fingerprint of this row's facts",
    # safety
    "safety_level": "2 = shown with a warning, 3 = normal (level 1 items are never in this table)",
    "safety_rule": "Id of the safety rule that matched (empty if none)",
    "safety_label": "Short name of the safety rule",
    "safety_warning": "Warning text shown to users",
    "safety_source": "Source of the safety rule",
    "rank_if_shown": "Rank the held-back item would have had",
    "would_be_in_top_n": "True if the held-back item would have been in the shown top list",
    "policy_version": "Version of the safety policy file",
    # audits
    "status": "How the plan text was produced: llm_checked (AI, all numbers verified) or template",
    "attempt": "Which AI attempt passed the number checker (1 or 2)",
    "numbers": "Numbers in the AI text that matched the facts",
    "unmatched": "Numbers the checker rejected",
}
PREFIXES = {"score_": "Score given by the method named after score_ (higher = more likely)"}

FILES = [
    ("READ_ME_FIRST.html / .md", "This guide: results at a glance and where everything is", "Everyone"),
    ("reports/world.html", "Full study results, history-test charts, preregistered tests, safety summary, links to every report", "Everyone"),
    ("reports/continents/*.html", "One report per continent", "Policy teams"),
    ("reports/countries/*.html", "One report per country: strengths, top opportunities, plans, warnings, trust", "Planners"),
    ("reports/india_states/*.html", "One report per Indian state, plus an all-states overview", "Planners"),
    ("forecast/opportunities.csv", "Top opportunities per place with every fact and its fingerprint", "Analysts"),
    ("forecast/strengths.csv", "Current strengths per place", "Analysts"),
    ("forecast/safety_exclusions_log.csv", "Every weapons or explosives candidate held back, with its score and rank", "Reviewers"),
    ("forecast/safety_warnings_log.csv", "Every shown opportunity that carries a warning", "Reviewers"),
    ("checks/known_answer_checks.md / .csv", "Known-answer checks: every scorer tested on cases with a known answer before its results are read", "Researchers, reviewers"),
    ("backtest/results_per_place.csv", "History-test scores per place, method and year", "Researchers"),
    ("backtest/comparisons.csv", "Preregistered paired tests between methods", "Researchers"),
    ("backtest/leaderboard_by_year.csv", "Average score per method and year", "Researchers"),
    ("backtest/predictions_primary_*.csv", "Every candidate's score from every method at the main year", "Researchers"),
    ("data/prepared_*.csv", "The exact data used, per group", "Reviewers"),
    ("logs/run.log, logs/llm_calls.jsonl", "Full run log; every AI prompt and answer with fingerprints", "Reviewers"),
    ("reports/plan_audit.csv", "How each plan was written and checked", "Reviewers"),
    ("manifest.json", "Author, settings, code and data fingerprints, package versions, stages, warnings", "Reviewers"),
    ("SHA256SUMS.txt", "Fingerprint of every file; re-check with python -m rof verify", "Reviewers"),
    ("config_used.yaml, safety_policy_used.yaml", "Exact settings and safety policy used", "Reviewers"),
    ("DATA_DICTIONARY.md / .csv", "Every column of every table explained", "Analysts"),
]


def describe(col: str) -> str:
    if col in COLUMNS:
        return COLUMNS[col]
    for pre, txt in PREFIXES.items():
        if col.startswith(pre):
            return f"{txt} ({col[len(pre):]})"
    return ""


def data_dictionary(run_dir: Path) -> pd.DataFrame:
    rows = []
    for f in sorted(run_dir.rglob("*.csv")):
        try:
            cols = list(pd.read_csv(f, nrows=0).columns)
        except Exception:  # empty file
            cols = []
        for c in cols:
            rows.append({"file": str(f.relative_to(run_dir)), "column": c, "meaning": describe(c) or "(not yet described)"})
    return pd.DataFrame(rows, columns=["file", "column", "meaning"])


def _table(df: pd.DataFrame) -> str:
    if df.empty:
        return "_None._\n"
    cols = list(df.columns)
    out = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    out += ["| " + " | ".join(str(r[c]).replace("|", "/") for c in cols) + " |" for _, r in df.iterrows()]
    return "\n".join(out) + "\n"


def verdict(row) -> str:
    if str(row.get("gate_status", "passed")) != "passed":
        return "Uninformative: a method failed a known-answer check"
    if row["mean_diff"] > 0 and row["p_holm"] < 0.05:
        return "Supported: second method better"
    if row["mean_diff"] < 0 and row["p_holm"] < 0.05:
        return "Not supported: first method better"
    return "Not supported: no clear difference"


def read_me_first(run_dir: Path, cfg: dict, results: pd.DataFrame, comps: pd.DataFrame, opps: pd.DataFrame,
                  exclusions: pd.DataFrame, plan_audit: pd.DataFrame, synthetic: bool, label) -> str:
    primary = int(cfg["backtest"]["primary_cutoff"])
    demo = ("> **DEMO DATA.** This run uses synthetic (made-up) data to test the software. "
            "None of its results are about real places.\n\n") if synthetic else ""
    explo = cfg.get("run_type", "confirmatory") == "exploratory"
    if explo:
        demo += ("> **EXPLORATORY RUN, made before the study was registered.** Only early 'today' years were tested "
                 f"(yearly data up to {cfg['backtest'].get('last_cutoff')}; census data up to "
                 f"{(cfg.get('exploratory') or {}).get('census_last_year', 2005)} as 'today' year), so the outcome years "
                 "of the registered tests were never looked at. These results guide the plan; they are not the "
                 "study's confirmatory results.\n\n")
    t = (f"# Read me first: run {run_dir.name}\n\n{demo}{author_block_md()}\n\n"
         f"Software version {__version__} · written {_dt.date.today().isoformat()} · data source: {cfg['data']['source']}\n\n"
         "This page explains the run in five minutes: what was asked, what was found, how far to trust it, "
         "and where every file is.\n\n"
         "## 1. The question\n\nWhich new products and industries will each place become strong in, and does an AI that "
         "may only use checked numbers predict this better than the classic relatedness formula and machine learning?\n\n")
    # results at a glance
    prim = results[results["cutoff"] == primary]
    if prim.empty:
        prim = results
        t += "## 2. Results at a glance (average over every tested 'today' year)\n\n"
    else:
        t += f"## 2. Results at a glance (main year {primary})\n\n"
    if not prim.empty:
        lb = prim.groupby(["group", "method"])["auc"].mean().reset_index()
        rows = []
        for g, sub in lb.groupby("group"):
            sub = sub.sort_values("auc", ascending=False)
            best = sub.iloc[0]
            a = sub[sub["method"] == "A_density"]["auc"]
            r = sub[sub["method"] == "R_random"]["auc"]
            pr = prim[prim["group"] == g].drop_duplicates("place_id")
            base = float((pr["positives"] / pr["n"]).mean()) if len(pr) else float("nan")
            p10 = prim[prim["group"] == g].groupby("method")["p_at_10"].mean()
            rows.append({"data group": g, "best method": label(best["method"]), "best AUC": f"{best['auc']:.3f}",
                         "classic formula AUC": f"{a.iloc[0]:.3f}" if len(a) else "n/a",
                         "random AUC": f"{r.iloc[0]:.3f}" if len(r) else "n/a",
                         "best top-10 hit rate": f"{p10.max():.3f}" if len(p10) else "n/a",
                         "top-10 hit rate by chance": f"{base:.3f}" if base == base else "n/a"})
        t += _table(pd.DataFrame(rows)) + ("\nAUC: 0.5 = guessing, 1.0 = perfect. Top-10 hit rate by chance = the share of "
                                           "candidates that really became strong, which is what a random top 10 would get on average.\n\n")
    c = comps[(comps["analysis"] == "primary") & (comps["metric"] == "auc")] if not comps.empty else comps
    if (c is None or c.empty) and not comps.empty:
        c = comps[(comps["analysis"] == "pooled_all_cutoffs") & (comps["metric"] == "auc")]
        t += "### Paired tests (all tested years pooled; exploratory)\n\n"
    else:
        t += "### Preregistered tests\n\n"
    if c is not None and not c.empty:
        c = c.copy()
        c["comparison"] = c["method_b"].map(label) + " vs " + c["method_a"].map(label)
        c["gain (95% CI)"] = c.apply(lambda r: f"{r['mean_diff']:+.3f} ({r['ci_low']:+.3f} to {r['ci_high']:+.3f})", axis=1)
        c["p (Holm)"] = c["p_holm"].map(lambda v: f"{v:.4f}")
        c["verdict"] = c.apply(verdict, axis=1)
        if "gate_status" not in c:
            c["gate_status"] = "passed"
        c["checks"] = c["gate_status"].map(lambda v: "passed" if v == "passed" else "FAILED")
        t += _table(c[["group", "comparison", "n_places", "gain (95% CI)", "p (Holm)", "checks", "verdict"]])
        t += "\nA hypothesis counts as supported only if the gain is positive and p (Holm) is below 0.05.\n\n"
    else:
        t += "_No paired tests in this run._\n\n"
    if not any(str(m).startswith("C_") for m in set(results["method"])):
        t += ("Method C (the AI) did not run in this run because no language model was connected. "
              "Its hypotheses can only be tested on a run with a model.\n\n")
    # safety and checks
    n1 = int(len(exclusions))
    n1_top = int(exclusions["would_be_in_top_n"].astype(bool).sum()) if n1 else 0
    n2 = int((opps.get("safety_level", pd.Series(dtype=int)) == 2).sum())
    n_plans = int(len(plan_audit))
    n_ai = int((plan_audit.get("status", pd.Series(dtype=str)) == "llm_checked").sum()) if n_plans else 0
    chk_path = run_dir / "checks" / "known_answer_checks.csv"
    chk = pd.read_csv(chk_path) if chk_path.exists() and chk_path.stat().st_size > 1 else pd.DataFrame()
    n_chk = int(len(chk))
    n_bad = int((~chk["passed"].astype(bool)).sum()) if n_chk else 0
    chk_line = ("- **Known-answer checks:** switched off.\n" if not n_chk else
                f"- **Known-answer checks:** all {n_chk} passed. Every scorer found a known answer and fell to chance on shuffled "
                "answers (`checks/known_answer_checks.md`).\n" if n_bad == 0 else
                f"- **Known-answer checks: {n_bad} of {n_chk} FAILED.** Results of the affected methods are reported but "
                "labelled uninformative (`checks/known_answer_checks.md`).\n")
    t += ("## 3. Safety and checks\n\n" + chk_line +
          f"- **Held back (level 1, never recommended):** {n1} candidates in total; {n1_top} would have been in a top list. "
          "All are in `forecast/safety_exclusions_log.csv`.\n"
          f"- **Shown with a warning (level 2):** {n2} opportunities. All are in `forecast/safety_warnings_log.csv`.\n"
          "- **The science is not changed:** the history test and every statistic use all candidates.\n"
          f"- **Plans:** {n_plans} written; {n_ai} by the AI with every number checked; the rest from checked facts by template.\n"
          "- **Fingerprints:** every file is listed in `SHA256SUMS.txt`. Re-check with `python -m rof verify`.\n\n")
    # where everything is
    t += "## 4. Where to find what\n\n" + _table(pd.DataFrame(FILES, columns=["file", "what it holds", "best for"]))
    t += ("\n## 5. How to read a place report\n\n"
          "1. **At a glance:** the top 3 opportunities per data group, warnings, and the track record.\n"
          "2. **Where the place stands today:** current strengths.\n"
          "3. **Top opportunities:** ranked table with chance, relatedness, growth, complexity and any warning.\n"
          "4. **Plans:** why it fits, market size and growth, first steps, track record, and any safety warning.\n"
          "5. **Safety and transparency:** anything held back or warned about, and why.\n"
          "6. **How much to trust this,** limits, and the words used.\n\n")
    t += glossary_md("## 6. Words used") + "\n"
    t += f"## How to cite\n\n{how_to_cite(__version__)}\n\n{LICENSE_LINE}\n"
    return t
