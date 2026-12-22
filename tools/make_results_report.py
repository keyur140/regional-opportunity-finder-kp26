# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""Turns one finished run into the results report: tables, pictures and an easy-words report.

    python tools/make_results_report.py --run outputs/runs/<run_id> [--out results/registered] [--docs docs]

Reads only the run's own files (backtest/comparisons.csv, backtest/leaderboard_by_year.csv, results_per_place.csv,
checks/known_answer_checks.csv, manifest.json). It computes nothing new except the yes/no verdict, using
the registered rule (plan 1.2): a hypothesis is supported only if Holm-adjusted p < 0.05 AND the mean
difference is positive. Every number in the report is copied from those files.

Writes
  <out>/                         countries and employment by country (CC BY 4.0)
  <out>_india_nc/                Indian groups (CC BY-NC-SA 4.0, source SHRUG), if any
  <docs>/RESULTS.md, RESULTS.pdf, img/results_*.png
  <docs>/BENCHMARK.md: the registered scores of every method as tables (between the page's markers)
Failed known-answer checks follow plan section 4.8: the tests of the affected method in that data group are reported in
full but labelled "uninformative". Only a failure that affects every method (G1, metric code) makes the whole run NOT VALID.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import plan_units  # noqa: E402

INK, MUTED, GRID = "#1f2328", "#59636e", "#d8dee4"
COL = {"A_density": "#257de0", "B_ml": "#f47230", "C_qwen2.5-7b-instruct": "#00b894", "C_llama3.1-8b": "#f2a600",
       "R_random": "#8c959f"}
NAME = {"R_random": "R: random order", "A_density": "A: classic formula (relatedness)", "B_ml": "B: machine learning",
        "C_qwen2.5-7b-instruct": "C: AI with checked numbers (Qwen2.5 7B)", "C_llama3.1-8b": "C: AI with checked numbers (Llama 3.1 8B)"}
SHORT = {"R_random": "R random", "A_density": "A classic", "B_ml": "B machine learning",
         "C_qwen2.5-7b-instruct": "C Qwen2.5 7B", "C_llama3.1-8b": "C Llama 3.1 8B"}
GROUP = {"exports_country": "Countries: new export products", "employment_country": "Countries: new industries by jobs (ILOSTAT)",
         "employment_state": "Indian states: new industries by jobs (census)",
         "employment_district": "Indian districts: new industries by jobs (census)",
         "employment_taluka": "Indian talukas: new industries by jobs (census)",
         "exports_state": "Indian states: new export products"}
ORDER = ["exports_country", "employment_taluka", "employment_district", "employment_state", "employment_country"]      # on every page
HYP = {"H1": ("A_density", "B_ml", "Machine learning beats the classic formula"),
       "H2": ("B_ml", "C_*", "The AI with checked numbers beats machine learning"),
       "H3": ("A_density", "C_*", "The AI with checked numbers beats the classic formula")}
GREY = "#9aa3b2"        # numbers that give no answer (uninformative)
AUTHOR = ("KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent) · ORCID https://orcid.org/0009-0008-5261-043X  \n"
          "Affiliations: 1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; "
          "2) KP26 Research Lab, London, UK  \n*Conducted independently; not an official Brunel University London project.*")


def is_india(group: str) -> bool:
    return group.split("_")[-1] in {"state", "district", "taluka"}


def in_order(groups) -> list[str]:
    """The data groups in the order of every page: countries' exports, India from small to large places, countries' jobs."""
    return sorted(groups, key=lambda g: (ORDER.index(g) if g in ORDER else len(ORDER), g))


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def verdict(row) -> str:
    if str(row.get("gate_status", "passed")) != "passed":       # plan 4.8: reported in full, but labelled
        return "uninformative (a known-answer check failed)"
    if pd.isna(row["p_holm"]) or pd.isna(row["mean_diff"]):
        return "not tested (too few places with a score)"
    if row["p_holm"] < 0.05 and row["mean_diff"] > 0:
        return "supported"
    if row["p_holm"] < 0.05 and row["mean_diff"] < 0:
        return "not supported (clear difference the other way)"
    return "not supported (no clear difference)"


def hypotheses(comp: pd.DataFrame, groups: list[str], c_methods: list[str]) -> pd.DataFrame:
    """One row per registered comparison (plan 1.2, 4.2), in a fixed order. A comparison the run did not produce
    is listed as 'missing from the run', never dropped silently."""
    p = comp[(comp["analysis"] == "primary") & (comp["metric"] == "auc")]
    rows = []
    for g in groups:
        for h, (a, b, _) in HYP.items():
            for mb in (c_methods if b == "C_*" else [b]):
                for ma in (c_methods if a == "C_*" else [a]):
                    hit = p[(p["group"] == g) & (p["method_a"] == ma) & (p["method_b"] == mb)]
                    if len(hit):
                        d = hit.iloc[0].to_dict()
                        d.update(hypothesis=h, verdict=verdict(hit.iloc[0]))
                    else:
                        d = {"group": g, "method_a": ma, "method_b": mb, "hypothesis": h, "verdict": "missing from the run"}
                    rows.append(d)
    cols = ["hypothesis", "group", "method_a", "method_b", "n_places", "mean_a", "mean_b", "mean_diff", "ci_low", "ci_high",
            "p_value", "p_holm", "gate_status", "verdict"]
    return pd.DataFrame(rows, columns=cols)


BENCH_MARK = ("<!-- registered-scores:start -->", "<!-- registered-scores:end -->")
BENCH_COLS = [("R_random", "R random"), ("A_density", "A relatedness"), ("B1_logit", "B1 logistic"),
              ("B2_forest", "B2 forest"), ("B_ml", "B boosting")]
BENCH_METRICS = [("auc", "AUC in the registered test year (0.5 = guessing, 1.0 = perfect)"),
                 ("ap", "Average precision in the registered test year"),
                 ("p_at_10", "Precision at 10 in the registered test year")]


def signed(x: float, digits: int = 3) -> str:
    """+0.065, -0.022, and 0.000 without a sign when the value rounds to zero."""
    t = f"{x:+.{digits}f}"
    return t[1:] if float(t) == 0 else t


def _digits(r) -> int:
    """3 digits, or 4 when the difference and its range would all read 0.000."""
    return 3 if max(abs(r[k]) for k in ("mean_diff", "ci_low", "ci_high")) >= 0.0005 else 4


def diff(r) -> str:
    return signed(r["mean_diff"], _digits(r))


def spread(r) -> str:
    return f"{signed(r['ci_low'], _digits(r))} to {signed(r['ci_high'], _digits(r))}"


def places_scored(res: pd.DataFrame, primary: dict) -> dict:
    """(group, metric) -> number of places that have this score in the registered test year. A place without any
    activity that came true (or with nothing else) has no AUC and no average precision (plan, section 4.1)."""
    out = {}
    if "method" not in res:
        return out
    for g, c in primary.items():
        d = res[(res["group"] == g) & (res["cutoff"] == c) & (res["method"] == "A_density")]
        for m in [x for x in ("auc", "ap", "p_at_10") if x in d]:
            out[(g, m)] = int(d[m].notna().sum())
    return out


def list_length_note(res: pd.DataFrame, primary: dict, top_n: int) -> str:
    """How long the scored lists are next to the top part that the AI re-orders (median over places, main test year)."""
    if not {"method", "n", "auc"} <= set(res.columns):
        return ""
    parts = []
    for g, c in primary.items():
        d = res[(res["group"] == g) & (res["cutoff"] == c) & (res["method"] == "B_ml") & res["auc"].notna()]
        if len(d) >= MIN_PLACES:
            parts.append(f"{GROUP.get(g, g)}: {d['n'].median():,.0f}")
    return (f"- The AI re-orders only the top {top_n} of each place's list. Typical number of candidates per place (median): "
            + "; ".join(parts) + ". In a long list the AUC can hardly move, so there the hits in the top 10 say more about the AI." if parts else "")


def benchmark_block(lb: pd.DataFrame, hyp: pd.DataFrame, primary: dict, c_methods: list[str], man: dict, ok: bool,
                    real: bool, source: str, rtype: str, scored: dict) -> list[str]:
    """The registered scores for docs/BENCHMARK.md: every method, every tested data group, three scores, and every
    registered comparison. Every number is a copy from the run's tables."""
    L = []
    if not real:
        L += [f"> **DEMO, NOT A RESULT** (run `{man['run_id']}`, data: {source}, type: {rtype}).", ""]
    fin = str(man.get("finished_utc", "?"))[:16].replace("T", " ")
    L += [f"Run `{man['run_id']}` · software {man.get('software_version', '?')} · finished {fin} UTC · "
          "plan https://doi.org/10.17605/OSF.IO/CSDQ5. Every number below is a copy from `leaderboard_by_year.csv` and "
          "`comparisons.csv` in `results/registered/` (Indian groups: `results/registered_india_nc/`, licence "
          "CC BY-NC-SA 4.0). The same results in words and pictures: [RESULTS.md](RESULTS.md).", ""]
    if not ok:
        return L + ["**A known-answer check that affects every method failed, so this run is NOT VALID and no score is listed** "
                    "(plan, section 4.8).", ""]
    cols = BENCH_COLS + [(m, SHORT.get(m, m)) for m in c_methods]
    for metric, title in BENCH_METRICS:
        L += [f"**{title}**", "", "| Data group | 'Today' year | Places with a score | " + " | ".join(n for _, n in cols) + " |",
              "|---|---|---|" + "---|" * len(cols)]
        for g, c in primary.items():
            row = lb[(lb["group"] == g) & (lb["cutoff"] == c)].set_index("method")[metric]
            cells = [f"{row[m]:.4f}" if m in row.index and pd.notna(row[m]) else "not run" for m, _ in cols]
            L.append(f"| {GROUP.get(g, g)} | {c} | {scored.get((g, metric), '-')} | " + " | ".join(cells) + " |")
        L.append("")
    L += ["**Registered comparisons** (AUC, paired over places, 95% range from 10,000 resamples, Holm-corrected p)", "",
          "| Hypothesis | Data group | Places | Difference | 95% range | Holm p | Answer by the registered rule |",
          "|---|---|---|---|---|---|---|"]
    for _, r in hyp.iterrows():
        what = f"**{r['hypothesis']}** {SHORT.get(r['method_b'], r['method_b'])} minus {SHORT.get(r['method_a'], r['method_a'])}"
        if pd.isna(r["mean_diff"]):
            n = "-" if pd.isna(r["n_places"]) else int(r["n_places"])
            L.append(f"| {what} | {GROUP.get(r['group'], r['group'])} | {n} | - | - | - | {r['verdict']} |")
        else:
            L.append(f"| {what} | {GROUP.get(r['group'], r['group'])} | {int(r['n_places'])} | {signed(r['mean_diff'], 4)} | "
                     f"{signed(r['ci_low'], 4)} to {signed(r['ci_high'], 4)} | {r['p_holm']:.2g} | {r['verdict']} |")
    return L + [""]


def update_block(path: Path, mark: tuple[str, str], lines: list[str]) -> bool:
    """Replaces the text between two markers of a page; False when the page or its markers are missing."""
    if not path.exists():
        return False
    s = path.read_text(encoding="utf-8")
    if mark[0] not in s or mark[1] not in s:
        return False
    head, rest = s.split(mark[0], 1)
    path.write_text(head + mark[0] + "\n" + "\n".join(lines).rstrip() + "\n" + mark[1] + rest.split(mark[1], 1)[1],
                    encoding="utf-8")
    return True


def checks_ok(run: Path) -> tuple[bool, pd.DataFrame, pd.DataFrame]:
    """(False when a failed check affects every method, counts per gate, the failed checks)"""
    k = pd.read_csv(run / "checks" / "known_answer_checks.csv")
    k["passed"] = k["passed"].astype(str).str.lower() == "true"
    s = k.groupby("gate", sort=False)["passed"].agg(checks="size", passed="sum").reset_index()
    failed = k[~k["passed"]]
    return not bool((failed["method"] == "all").any()), s, failed


# ---------- pictures ----------
def _style(ax):
    for s in ["top", "right"]:
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color(GRID)
    ax.spines["bottom"].set_color(GRID)
    ax.tick_params(colors=MUTED, labelsize=9)


def fig_hypotheses(h: pd.DataFrame, out: Path):
    """One line per registered comparison, grouped by data group. Grey: uninformative (plan, section 4.8)."""
    h = h.dropna(subset=["mean_diff"]).reset_index(drop=True)
    groups = list(dict.fromkeys(h["group"]))
    fig, ax = plt.subplots(figsize=(11, 0.4 * len(h) + 0.75 * len(groups) + 1.5), dpi=150)
    y, ticks, labels = 0.0, [], []
    lo, hi = min(h["ci_low"].min(), 0), max(h["ci_high"].max(), 0)
    for g in groups:
        ax.text(-0.008, y, GROUP.get(g, g), transform=ax.get_yaxis_transform(), fontsize=10, fontweight="bold", color=INK, va="center", ha="right")
        y -= 0.8
        for _, r in h[h["group"] == g].iterrows():
            c = GREY if str(r["verdict"]).startswith("uninformative") else COL.get(r["method_b"], INK)
            ax.plot([r["ci_low"], r["ci_high"]], [y, y], color=c, lw=2.5, solid_capstyle="round")
            ax.plot(r["mean_diff"], y, "o", color=c, ms=8, mec="white", mew=1.5)
            words = {"supported": "supported", "not supported (no clear difference)": "not supported: no clear difference",
                     "not supported (clear difference the other way)": "not supported: clearly lower"}.get(r["verdict"], str(r["verdict"]).split(" (")[0])
            ax.text(max(r["ci_high"], 0) + 0.004, y, f"{diff(r)}  {words}", va="center", fontsize=9, color=INK,
                    fontweight="bold" if r["verdict"] == "supported" else "normal")
            ticks.append(y)
            labels.append(f"{r['hypothesis']}: {SHORT.get(r['method_b'], r['method_b'])} against {SHORT.get(r['method_a'], r['method_a'])}")
            y -= 0.8
        y -= 0.5
    ax.axvline(0, color=MUTED, lw=1, ls="--", zorder=1)
    ax.set_ylim(y + 0.6, 0.7)
    ax.set_xlim(lo - 0.01, hi + (hi - lo) * 0.62 + 0.02)
    ax.set_xlabel("Difference in score (AUC) with its 95% range. Right of the dashed line: the first-named method scored higher.", fontsize=9, color=MUTED)
    ax.set_title("The registered test: every comparison that has a number", loc="left", fontsize=12.5, color=INK, pad=12)
    _style(ax)
    ax.set_yticks(ticks, labels, fontsize=9)
    ax.tick_params(axis="y", length=0, labelcolor=INK)
    ax.grid(axis="x", color=GRID, lw=0.6)
    fig.tight_layout()
    fig.savefig(out)
    plt.close(fig)


def fig_scores(comp: pd.DataFrame, lb: pd.DataFrame, primary: dict, scored: dict, out: Path):
    groups = list(primary)
    fig, axes = plt.subplots(len(groups), 1, figsize=(9, 1.0 + 1.55 * len(groups)), dpi=150, squeeze=False)
    for ax, g in zip(axes[:, 0], groups):
        d = lb[(lb["group"] == g) & (lb["cutoff"] == primary[g])].dropna(subset=["auc"])
        d = d.set_index("method").reindex([m for m in COL if m in set(d["method"])]).reset_index()
        ax.barh(range(len(d)), d["auc"] - 0.5, left=0.5, color=[COL[m] for m in d["method"]], height=0.62, edgecolor="white", linewidth=2)
        for i, (m, v) in enumerate(zip(d["method"], d["auc"])):
            ax.text(max(v, 0.5) + 0.006, i, f"{v:.3f}", va="center", fontsize=8.5, color=INK)
        ax.set_yticks(range(len(d)))
        ax.set_yticklabels([SHORT[m] for m in d["method"]], fontsize=8.5, color=INK)
        ax.invert_yaxis()
        ax.axvline(0.5, color=MUTED, lw=1, ls="--")
        ax.set_xlim(0.4, 1.0)
        n = scored.get((g, "auc"))
        few = " (too few to test)" if n is not None and n < MIN_PLACES else ""
        ax.set_title(f"{GROUP.get(g, g)} · 'today' = {primary[g]}" + (f" · {n:,} places{few}" if n is not None else ""),
                     loc="left", fontsize=10, color=INK)
        _style(ax)
    axes[-1, 0].set_xlabel("Score (AUC). Bars start at 0.5 = guessing (dashed line); 1.0 = perfect", fontsize=9, color=MUTED)
    fig.tight_layout()
    fig.savefig(out)
    plt.close(fig)


def fig_years(lb: pd.DataFrame, years: pd.DataFrame, group: str, out: Path):
    d = lb[lb["group"] == group].dropna(subset=["auc"])
    y = years[years["group"] == group].set_index("cutoff")
    d = d[d["cutoff"].map(lambda c: c not in y.index or y.loc[c, "places_with_score"] >= MIN_PLACES)]
    short = y[(y["horizon"] < y["horizon"].max()) & y.index.isin(d["cutoff"])]["horizon"] if len(y) else y.get("horizon", pd.Series(dtype=int))
    later = "checked 5 years later" + (f"; from {short.index.min()} on, 4 to {short.min()} years later" if len(short) else "")
    fig, ax = plt.subplots(figsize=(9, 4.6), dpi=150)
    for m in COL:
        s = d[d["method"] == m].sort_values("cutoff")
        if s.empty:
            continue
        if len(s) == 1:      # methods run in one year only (method C): a dot, named in the legend
            dx = {"C_qwen2.5-7b-instruct": -0.12, "C_llama3.1-8b": 0.12}.get(m, 0)   # side by side, so equal dots stay visible
            ax.plot(s["cutoff"] + dx, s["auc"], "o", color=COL[m], ms=9, mec="white", mew=2, label=SHORT[m], zorder=3)
            continue
        ax.plot(s["cutoff"], s["auc"], color=COL[m], lw=2, label=SHORT[m])
        ax.text(s["cutoff"].iloc[-1] + 0.15, s["auc"].iloc[-1], SHORT[m], fontsize=8.5, color=INK, va="center")
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.2), ncol=5, frameon=False, fontsize=8.5)
    ax.axhline(0.5, color=MUTED, lw=1, ls="--")
    ax.set_ylabel("Score (AUC)", fontsize=9, color=MUTED)
    ax.set_xlabel(f"'Today' year in the history test ({later})", fontsize=9, color=MUTED)
    ax.set_title(f"{GROUP.get(group, group)}: score by year", loc="left", fontsize=12, color=INK)
    _style(ax)
    ax.grid(axis="y", color=GRID, lw=0.6)
    xmax = d["cutoff"].max()
    ax.set_xlim(d["cutoff"].min() - 0.5, xmax + 2.6)
    fig.tight_layout()
    fig.savefig(out)
    plt.close(fig)


# ---------- text ----------
def easy(r) -> str:
    a, b = SHORT.get(r["method_a"], r["method_a"]), SHORT.get(r["method_b"], r["method_b"])
    return (f"{b} scored {r['mean_b']:.3f} and {a} scored {r['mean_a']:.3f} on average over {int(r['n_places']):,} places. "
            f"The difference is {diff(r)}; with other places drawn from the same data it would mostly lie between {spread(r)} (95% range). "
            f"The p-value after Holm's correction is {r['p_holm']:.2g}")


ANSWER = {"supported": "**Yes**", "not supported (no clear difference)": "No clear difference",
          "not supported (clear difference the other way)": "No, clearly lower",
          "uninformative (a known-answer check failed)": "Uninformative", "not tested (too few places with a score)": "Not testable",
          "missing from the run": "Missing from the run"}
QUESTION = {"H1": "H1: does machine learning beat the classic formula?", "H2": "H2: does the AI beat machine learning?",
            "H3": "H3: does the AI beat the classic formula?"}


def answer_grid(hyp: pd.DataFrame) -> list[str]:
    """One row per data group, one column per question: the answer in words and the two scores."""
    L = ["| Data group | " + " | ".join(QUESTION.values()) + " |", "|---|---|---|---|"]
    for g in dict.fromkeys(hyp["group"]):
        cells = []
        for h in QUESTION:
            d = hyp[(hyp["hypothesis"] == h) & (hyp["group"] == g)]
            parts = []
            for v, x in d.groupby("verdict", sort=False):
                who = "" if len(x) == len(d) else ", ".join(SHORT.get(m, m) for m in x["method_b"]) + ": "
                nums = ""
                if v in ANSWER and v.split(" (")[0] in ("supported", "not supported"):
                    score = {f"{r['mean_b']:.3f}" for _, r in x.iterrows()}
                    mine = (score.pop() if len(score) == 1 else
                            " and ".join(f"{r['mean_b']:.3f} ({SHORT.get(r['method_b'], r['method_b'])[2:]})" for _, r in x.iterrows()))
                    nums = f": {mine} against {x['mean_a'].iloc[0]:.3f}"
                parts.append(who + ANSWER.get(v, v) + nums)
            cells.append("; ".join(parts) or "-")
        L.append(f"| {GROUP.get(g, g)} | " + " | ".join(cells) + " |")
    return L


def comparison_table(hyp: pd.DataFrame) -> list[str]:
    """Every registered comparison with its numbers, one row each."""
    L = ["| Comparison | Data group | Places | Scores | Difference (95% range) | Holm p | Answer by the registered rule |", "|---|---|---|---|---|---|---|"]
    for _, r in hyp.iterrows():
        what = f"**{r['hypothesis']}** {SHORT.get(r['method_b'], r['method_b'])} against {SHORT.get(r['method_a'], r['method_a'])}"
        where, n = GROUP.get(r["group"], r["group"]), "-" if pd.isna(r["n_places"]) else f"{int(r['n_places']):,}"
        L.append(f"| {what} | {where} | {n} | " + ("- | - | - | " if pd.isna(r["mean_diff"]) else
                 f"{r['mean_b']:.3f} against {r['mean_a']:.3f} | {diff(r)} ({spread(r)}) | {r['p_holm']:.2g} | ") + f"{r['verdict']} |")
    return L


def secondary_table(comp: pd.DataFrame, hyp: pd.DataFrame) -> list[str]:
    """Differences in the secondary scores (plan 4.3) next to the main one; a star marks Holm p < 0.05 in that family."""
    cols = [("primary", "auc"), ("primary", "ap"), ("primary", "p_at_10"), ("pooled_all_cutoffs", "auc")]
    key = comp.set_index(["analysis", "metric", "group", "method_a", "method_b"])
    L = ["| Comparison | Data group | AUC (main test) | Average precision | Hits in the top 10 | AUC, all test years together | Label |",
         "|---|---|---|---|---|---|---|"]
    for _, r in hyp.iterrows():
        cells = []
        for a, m in cols:
            k = (a, m, r["group"], r["method_a"], r["method_b"])
            x = key.loc[k] if k in key.index else None
            cells.append("-" if x is None or pd.isna(x["mean_diff"]) else signed(x["mean_diff"]) + ("*" if x["p_holm"] < 0.05 else ""))
        label = "uninformative" if str(r["verdict"]).startswith("uninformative") else ""
        L.append(f"| {SHORT.get(r['method_b'], r['method_b'])} minus {SHORT.get(r['method_a'], r['method_a'])} | "
                 f"{GROUP.get(r['group'], r['group'])} | " + " | ".join(cells) + f" | {label} |")
    return L


def ai_facts(run: Path) -> list[str]:
    """How many AI rankings were valid in the history test (plan 3.3) and how many AI plans passed the number checker (4.3)."""
    L = []
    n = bad = 0
    for f in sorted((run / "backtest").glob("llm_rerank_audit_*.jsonl")):
        for line in f.read_text(encoding="utf-8").splitlines():
            n += 1
            bad += json.loads(line).get("status") != "ok"
    if n:
        L.append(f"- **AI rankings in the history test:** {n:,} asked for (one per place and model), {n - bad:,} valid. "
                 + (f"In the other {bad:,}, method B's order was used." if bad else "Method B's order was never needed as a replacement."))
    p = run / "reports" / "plan_audit.csv"
    if p.exists():
        a = pd.read_csv(p, low_memory=False)
        good, failed = a[a["status"] == "llm_checked"], a[a["status"] == "template (number check failed)"]
        asked = len(good) + len(failed)
        if asked:
            first = int((good["attempt"] == 1).sum())
            L.append(f"- **AI-written plans** (forward-looking lists; descriptive, plan section 4.3): of {asked:,} plans the AI wrote, "
                     f"{len(good):,} ({100 * len(good) / asked:.1f}%) passed the number checker, {first:,} at the first try and "
                     f"{len(good) - first:,} at the second. The other {len(failed):,} used a number that is not in the facts twice, so the "
                     "report shows the plan made from the template instead.")
        if len(good) and plan_units.calls_file(run):
            u = plan_units.counts(run)
            jobs, exports = (u[u.index.str.startswith(k)].sum() for k in ("employment", "exports"))
            L.append("- **Units in these plans** (a later look, `tools/plan_units.py`): the number checker compares the digits with the facts, not the unit. "
                     f"Of the {jobs['plans']:,} plans about jobs that passed, {jobs['wrong_money_sign']:,} ({jobs['wrong_money_sign'] / jobs['plans']:.0%}) put a money sign on a "
                     f"number of jobs, and {jobs['wrong_size_word']:,} ({jobs['wrong_size_word'] / jobs['plans']:.0%}) add a wrong size word, such as \"million\". "
                     f"Of the {exports['plans']:,} plans about exports, {exports['any_error']:,} have another currency than the data (US dollars) or a wrong size word. "
                     "In all texts about Indian places, AI-written or not, \"world\" and \"global\" numbers cover India only. "
                     "Please do not quote these plans. No test uses them, and the rankings do not depend on them.")
    return L


MIN_PLACES = 5      # rof/stats.py makes no test below this; no yearly score is drawn below it either


def places_by_year(res: pd.DataFrame) -> pd.DataFrame:
    """For each group and 'today' year: places, places with a score (AUC), candidates, and candidates that came true."""
    need = {"horizon", "method", "n", "positives", "auc"}
    if not need <= set(res.columns):
        return pd.DataFrame(columns=["group", "cutoff", "horizon", "places", "places_with_score", "candidates", "came_true"])
    d = res[res["method"] == "A_density"]
    return d.groupby(["group", "cutoff"], as_index=False).agg(
        horizon=("horizon", "first"), places=("n", "size"), places_with_score=("auc", "count"), candidates=("n", "sum"),
        came_true=("positives", "sum"))


def write_tables(out: Path, comp, lb, hyp, ksum, years, run_id: str, india: bool):
    out.mkdir(parents=True, exist_ok=True)
    keep = (lambda g: is_india(g)) if india else (lambda g: not is_india(g))
    files = {"hypotheses.csv": hyp[hyp["group"].map(keep)], "comparisons.csv": comp[comp["group"].map(keep)],
             "leaderboard_by_year.csv": lb[lb["group"].map(keep)],
             "places_by_year.csv": years[years["group"].map(keep)], "known_answer_checks_summary.csv": ksum}
    for n, df in files.items():
        df.to_csv(out / n, index=False)
    lic = ("CC BY-NC-SA 4.0 (non-commercial). Source data: Economic Census of India via SHRUG v2." if india else
           "CC BY 4.0. Source data: CEPII BACI (Etalab 2.0) and ILOSTAT (CC BY 4.0).")
    lines = [f"# Registered test results{' (Indian groups)' if india else ''}", "", f"**Author:** {AUTHOR}", "",
             f"Licence: {lic}", "",
             f"Copied unchanged from run `{run_id}` (only rows for these groups); `places_by_year.csv` is counted from its per-place "
             "scores. A yearly score that rests on only a few places says little. Verdict rule from the plan (doi:10.17605/OSF.IO/CSDQ5, "
             "section 1.2): supported only if Holm-adjusted p < 0.05 and the difference is positive. \"Uninformative\" (section 4.8): a "
             "method in the pair failed a known-answer check in that data group. In words: `docs/RESULTS.md`.", "",
             "| File | SHA-256 |", "|---|---|"]
    lines += [f"| `{n}` | `{sha(out / n)}` |" for n in files]
    (out / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main(argv=None) -> Path:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--run", required=True)
    ap.add_argument("--out", default="results/registered")
    ap.add_argument("--docs", default="docs")
    ap.add_argument("--no-pdf", action="store_true")
    ap.add_argument("--notes", help="a Markdown file with facts about the execution, copied into the report")
    ap.add_argument("--state-dir", help="a copy of branch sealed-run-state: also refreshes the run facts in BENCHMARK.md")
    a = ap.parse_args(argv)
    run = Path(a.run).resolve()
    out, docs = (ROOT / a.out), (ROOT / a.docs)
    img = docs / "img"
    img.mkdir(parents=True, exist_ok=True)
    man = json.loads((run / "manifest.json").read_text())
    cfg = man.get("config", {})
    comp = pd.read_csv(run / "backtest" / "comparisons.csv")
    lb = pd.read_csv(run / "backtest" / "leaderboard_by_year.csv")
    ok, ksum, failed = checks_ok(run)
    run_id = man["run_id"]
    source = (cfg.get("data") or {}).get("source", "?")
    rtype = cfg.get("run_type", "?")
    bt = cfg.get("backtest") or {}
    tested = sorted(set(comp.loc[comp["analysis"] == "primary", "group"]))
    res = pd.read_csv(run / "backtest" / "results_per_place.csv", usecols=lambda c: c in {"group", "cutoff", "horizon", "is_primary", "method", "n", "positives", "auc", "ap", "p_at_10"}, low_memory=False)
    if "is_primary" in res:
        pr = res[res["is_primary"].astype(str).str.lower() == "true"].drop_duplicates("group")
        primary = {g: int(c) for g, c in zip(pr["group"], pr["cutoff"]) if g in tested}
    else:
        primary = {g: int(bt.get("primary_cutoff", 2015)) for g in tested}

    c_methods = sorted({m for m in comp["method_b"].dropna() if str(m).startswith("C_")} |
                       {"C_" + (m["model"] if isinstance(m, dict) else str(m)).replace(":", "-")
                        for m in (man.get("llm_models_used") or [])})
    primary = {g: primary[g] for g in in_order(primary)}
    hyp = hypotheses(comp, tested, c_methods)               # the table on disk keeps the order of the run
    scored = places_scored(res, primary)
    years = places_by_year(res)
    list_note = list_length_note(res, primary, int(bt.get("llm_top_k", 25)))
    write_tables(out, comp, lb, hyp, ksum, years, run_id, india=False)
    if any(is_india(g) for g in tested):
        write_tables(out.parent / (out.name + "_india_nc"), comp, lb, hyp, ksum, years, run_id, india=True)

    hyp = hypotheses(comp, in_order(tested), c_methods)
    real = source == "real" and rtype == "confirmatory"
    figs = []
    if ok:
        fig_hypotheses(hyp, img / "results_hypotheses.png")
        fig_scores(comp, lb, primary, scored, img / "results_scores.png")
        none = int(hyp["mean_diff"].isna().sum())
        figs += [("results_hypotheses.png", "Each registered hypothesis: the difference in score with its 95% range."
                  + (f" {none} comparisons have no number and are not drawn (too few places with a score)." if none else "")),
                 ("results_scores.png", "Score of every method in the registered test year, per data group.")]
        for g in [x for x in ["exports_country", "employment_country"] if x in tested and scored.get((x, "auc"), MIN_PLACES) >= MIN_PLACES]:
            fig_years(lb, years, g, img / f"results_years_{g}.png")
            figs.append((f"results_years_{g}.png", f"{GROUP[g]}: score of every method for each 'today' year."))

    L = ["# Results of the registered test", ""]
    if not real:
        L += [f"> **DEMO, NOT A RESULT.** This report was made from run `{run_id}` (data: {source}, type: {rtype}). "
              "It only shows what the real report will look like. No number here says anything about the world.", ""]
    used = run / "config_used.yaml"
    settings = f"`{sha(used)}`" if used.exists() else "not kept"
    L += [f"**Author:** {AUTHOR}", "",
          "**Use of AI assistance:** An AI assistant (Claude, by Anthropic) helped write code and text. The research idea, "
          "the study design and every key decision were made by the author.", "",
          f"**Plan:** registered on OSF before this run: https://doi.org/10.17605/OSF.IO/CSDQ5  ",
          f"**Run:** `{run_id}` · software {man.get('software_version', '?')} · finished {str(man.get('finished_utc', '?'))[:16].replace('T', ' ')} UTC  ",
          f"**Settings file, SHA-256:** {settings}" + (" (the registered `config_confirmatory.yaml`, unchanged)" if real and used.exists() and
              sha(used) == sha(ROOT / "config_confirmatory.yaml") else "") + "  ",
          f"**The same settings as the run read them** (`config_sha256` in the run's manifest): `{man.get('config_sha256', '?')}`  ",
          f"**AI models used:** {', '.join(m['model'] if isinstance(m, dict) else str(m) for m in (man.get('llm_models_used') or [])) or 'none'}", ""]
    L += ["## In one minute", ""]
    if not ok:
        L += ["**A known-answer check that affects every method failed, so this run is NOT VALID.** By the plan (section 4.8) no hypothesis "
              "is judged from it. The failed checks are listed below.", ""]
    else:
        n_sup = int((hyp["verdict"] == "supported").sum())
        n_miss = int((hyp["verdict"] == "missing from the run").sum())
        n_unin = int(hyp["verdict"].str.startswith("uninformative").sum())
        n_unt = int(hyp["verdict"].str.startswith("not tested").sum())
        L += [f"The study asked three questions for each data group. Out of {len(hyp)} registered comparisons, "
              f"**{n_sup} were supported** and **{len(hyp) - n_sup - n_miss - n_unin - n_unt} were not**, using the rule fixed before the run."
              + (f" **{n_miss} are missing from the run** (listed, not hidden)." if n_miss else "")
              + (f" **{n_unin} are uninformative**: a method in the pair failed a known-answer check in that data group, so its "
                 "numbers are shown but give no answer (plan, section 4.8)." if n_unin else "")
              + (f" **{n_unt} could not be tested**: too few places have a score." if n_unt else ""), "",
              *answer_grid(hyp), "",
              "- **Yes:** supported by the registered rule: the first-named method scored higher, and the p-value after Holm's correction is below 0.05.",
              "- **No clear difference** and **No, clearly lower:** not supported.",
              "- **Uninformative:** a known-answer check of one of the two methods failed in that data group.",
              f"- **Not testable:** fewer than {MIN_PLACES} places have a score.",
              "- **The numbers** are scores (AUC): 0.5 means guessing, 1.0 means perfect. The score says how well a method put the activities that really "
              "grew later (five years later; in the 2013 census for the Indian groups) above those that did not.", ""]
    L += ["## Known-answer checks (run before any result was read)", "", "| Check | Ran | Passed |", "|---|---|---|"]
    L += [f"| {r['gate']} | {int(r['checks'])} | {int(r['passed'])} |" for _, r in ksum.iterrows()]
    L.append("")
    if len(failed):
        L += ["**Failed checks:**", ""]
        L += [f"- {r['gate']}, {GROUP.get(r['group'], r['group'])}, {SHORT.get(r['method'], r['method'])}: {r['what']}: measured "
              f"{r['measured']}, needed {r['expected']}." for _, r in failed.iterrows()]
        L.append("")
    if a.notes:
        L += ["## How the run was executed", "", Path(a.notes).read_text(encoding="utf-8").strip(), ""]
    if ok:
        L += ["## Pictures", ""]
        L += [f"![{t}](img/{f})\n\n*{t}*\n" for f, t in figs]
        L += ["## Every registered comparison", ""] + comparison_table(hyp)
        first = hyp.dropna(subset=["mean_diff"])
        if len(first):
            r = first.iloc[0]
            L += ["", f"**How to read a row, with {r['hypothesis']} for \"{GROUP.get(r['group'], r['group'])}\" as the example:** {easy(r)}. "
                  f"By the registered rule (below 0.05 and a positive difference) the answer is: {r['verdict']}."]
        L += ["", "## Secondary scores", "",
              "Differences in the other scores the plan names (section 4.3). They do not change the answers above. A star means a "
              "Holm p below 0.05 within that score's own family of tests. The AI ran in one test year per data group, so its "
              "last column repeats the main test.", ""] + secondary_table(comp, hyp)
        facts = ai_facts(run)
        if facts:
            L += ["", "## The AI's answers", ""] + facts
        L += ["", "## What this does and does not mean", "",
              "- A hypothesis that is not supported is a real result. It is reported in full, as the plan requires.",
              "- Method C starts from method B's order and only re-ranks each place's top 25. So a win of C over A does not show "
              "that the AI adds anything to B; that question is H2.",
              *([list_note] if list_note else []),
              "- These are tests on the past (the history test). They show how well each method would have worked; "
              "they do not promise what happens next.",
              "- Every number of the main and secondary tests, with its 95% range, is in `comparisons.csv`.",
              "- Indian results use census data with a non-commercial licence; their tables are in a separate folder "
              "(`results/registered_india_nc/`).", ""]
    L += ["## Files and fingerprints", "", "| File | SHA-256 |", "|---|---|"]
    for f in ["backtest/comparisons.csv", "backtest/leaderboard_by_year.csv", "checks/known_answer_checks.csv", "manifest.json",
              "SHA256SUMS.txt"]:
        if (run / f).exists():
            L.append(f"| run `{f}` | `{sha(run / f)}` |")
    L += ["", "Licence of this report: CC BY 4.0; numbers and pictures of the Indian groups: CC BY-NC-SA 4.0 (source: SHRUG v2).", ""]
    md = docs / "RESULTS.md"
    md.write_text("\n".join(L), encoding="utf-8")
    # the benchmark page gets the same registered numbers as tables (between its markers), and the run facts
    if update_block(docs / "BENCHMARK.md", BENCH_MARK,
                    benchmark_block(lb, hyp, primary, c_methods, man, ok, real, source, rtype, scored)):
        print("registered scores written into", docs / "BENCHMARK.md")
    if a.state_dir:
        import make_run_facts
        make_run_facts.update(docs, make_run_facts.block(make_run_facts.facts(Path(a.state_dir))))
    if not a.no_pdf:
        from make_world_report import _pdf
        _pdf(docs, L, {"issue": ""}, False, name="RESULTS.pdf", title="Regional Opportunity Finder: results of the registered test")
    print("written", md, "and tables in", out)
    return md


if __name__ == "__main__":
    main()
