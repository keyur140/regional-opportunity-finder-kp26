# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""The report of the robustness checks (plan, section 4.5):  python tools/robustness.py report --work WORK [--answers DIR]

Scores method C from the saved AI answers with the study's own re-ranking code, makes the same comparisons as the
registered test (rof/backtest.py compare, rof/stats.py) and writes:

  <out>/  and  <out>_india_nc/     comparisons.csv, scores.csv, places.csv, known_answer_checks.csv, README.md
  <docs>/ROBUSTNESS.md, ROBUSTNESS.pdf, img/robustness.png
  the short table in README.md and wiki/Results-so-far.md (only when <docs> is the docs folder of the repository)

Every number is computed here from the work files or read from results/registered*/. The answer to each comparison uses
the registered rule (Holm p < 0.05 and a positive difference; "uninformative" when a known-answer check of a method
failed). Holm's correction is made within each check over all its comparisons; one that has no result yet counts with p = 1.
One part is not used: an error in the source data makes most of its "new industries" (SOURCE_ERROR, docs/DATA_BREAKS.md).
What the rule would have said there is kept in the column answer_by_rule and in the report.
"""
from __future__ import annotations

import gzip
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

import make_results_report as R  # noqa: E402
import robustness as T  # noqa: E402
from rof import checks as kac  # noqa: E402
from rof.backtest import c_name, compare  # noqa: E402
from rof.methods.llm_rank import SHOW, rerank_place  # noqa: E402
from rof.stats import holm, place_metrics  # noqa: E402

GROUPS = ["exports_country", "employment_taluka", "employment_district", "employment_state", "employment_country"]
HEAD = {"registered": "Registered test", "year_2012": "Main year 2012", "candidate_0.25": "Candidates below 0.25", "horizon_3": "After 3 years"}
WAITING = "AI answers still running"
SOURCE_ERROR = {("year_2012", "employment_country"): "countries by jobs"}          # found on 22 December 2026: docs/DATA_BREAKS.md, ISSUES.md row 25
NOT_USABLE = "not usable (error in the source data)"
COMP_COLS = ["analysis", "group", "metric", "method_a", "method_b", "n_places", "mean_a", "mean_b", "mean_diff", "ci_low", "ci_high", "p_value", "p_holm"]
NO_CHECK = "no such check (census)"
JUDGED = ["supported", "not supported (no clear difference)", "not supported (clear difference the other way)"]
SAY = {"supported": "yes", "not supported (no clear difference)": "no clear difference",
       "not supported (clear difference the other way)": "no, clearly lower",
       "uninformative (a known-answer check failed)": "uninformative",
       "not tested (too few places with a score)": "not testable", NOT_USABLE: "not usable (source error)"}


class Saved:
    """Gives method C the answer the model gave earlier for this place."""

    def __init__(self, text: str):
        self.text = text

    def chat(self, system, user, json_mode=False):
        return self.text


def method_c(folder: Path, preds: pd.DataFrame, cfg: dict, have: dict) -> tuple[pd.DataFrame, dict, list[str]]:
    """Per-place scores of method C for the models whose answers are complete. Returns (scores, answer counts, models still open)."""
    seed, top_k, k = int(cfg["seed"]), int(cfg["backtest"]["llm_top_k"]), int(cfg["backtest"]["precision_k"])
    base, label = preds["base"].to_numpy(), preds["label"].to_numpy()
    where = preds.groupby("place_id").indices
    with gzip.open(folder / "tasks.jsonl.gz", "rt", encoding="utf-8") as f:
        tasks = [json.loads(line) for line in f]
    rows, counts, still_open = [], {}, []
    for model in dict.fromkeys(t["model"] for t in tasks):
        mine, name = [t for t in tasks if t["model"] == model], c_name(model)
        if any(t["key"] not in have for t in mine):
            still_open.append(name)
            continue
        scores, valid = np.full(len(preds), np.nan), 0
        for t in mine:
            ix = where[t["place_id"]]
            blank = pd.DataFrame(0.0, index=range(len(ix)), columns=SHOW[:-1])      # the prompt was made earlier; only the order is needed here
            new, audit = rerank_place(Saved(have[t["key"]]), blank, base[ix], top_k, seed + t["j"], {})
            shown = json.loads(t["user"].split("Candidates:\n", 1)[1].rsplit("\nRank all", 1)[0])
            if any(abs(c["ml_prob"] - round(float(base[ix][audit["codes"][c["code"]]]), 3)) > 1.1e-3 for c in shown) or len(shown) != len(audit["codes"]):
                raise SystemExit(f"{folder}: the prompt of {t['place_id']} does not belong to these scores")
            valid += audit["status"] == "ok"
            scores[ix] = new
        preds["score_" + name] = scores
        counts[name] = {"asked": len(mine), "valid": valid}
        for pid, ix in where.items():
            rows.append({"method": name, "place_id": pid, **place_metrics(label[ix], scores[ix], k)})
    return pd.DataFrame(rows), counts, still_open


def one_check(work: Path, check: str, have: dict | None, probes: pd.DataFrame) -> dict | None:
    """Everything about one check: per-place scores, comparisons with the registered rule, known-answer checks, facts."""
    cfg = T.settings(check)
    models = [c_name(m) for m in cfg["llm"]["models"]]
    res, known, facts, waiting, ai = [], [probes], [], set(), []
    for check_, g in T.jobs():
        d = work / check / g
        if check_ != check or not (d / "facts.json").exists():
            continue
        f = json.loads((d / "facts.json").read_text())
        per = pd.read_csv(d / "per_place.csv", dtype={"place_id": str})
        preds = pd.read_csv(d / "predictions.csv.gz", dtype={"place_id": str, "activity_id": str}, float_precision="round_trip")
        kn = pd.read_csv(d / "known_answer_checks.csv")
        if f["ai_tasks"]:
            c, counts, still_open = method_c(d, preds, cfg, have or {})
            waiting |= {(g, m) for m in still_open}
            ai += [{"check": check, "group": g, "method": m, **n} for m, n in counts.items()]
            if len(c):
                per = pd.concat([per, c.assign(group=g, cutoff=f["main_year"], horizon=f["horizon"], is_primary=True)], ignore_index=True)
                flat = pd.DataFrame(kac.flat_checks(g, preds, cfg, int(cfg["backtest"]["llm_top_k"])), columns=kac.COLS)
                kn = pd.concat([kn, flat[flat["method"].str.startswith("C_")]], ignore_index=True)
        f["places_with_score"] = int(per[per["method"] == "A_density"]["auc"].notna().sum())
        res.append(per)
        known.append(kn)
        facts.append(f)
    if not res:
        return None
    res, known = pd.concat(res, ignore_index=True), pd.concat(known, ignore_index=True)
    known["passed"] = known["passed"].astype(str).str.lower() == "true"
    gates = kac.gate_status(known)
    comp = compare(res, cfg).reindex(columns=COMP_COLS)          # no rows at all when no data group has 5 places with a score
    comp = comp[comp["analysis"] == "primary"].drop(columns="analysis").reset_index(drop=True)
    pairs = [("A_density", "B_ml")] + [(a, m) for m in models for a in ("B_ml", "A_density")]
    parts = []
    for metric in ("auc", "ap", "p_at_10"):
        family = pd.DataFrame([{"group": g, "metric": metric, "method_a": a, "method_b": b} for g in [f["group"] for f in facts] for a, b in pairs])
        m = family.merge(comp.drop(columns="p_holm"), on=list(family.columns), how="left")
        m["p_holm"] = holm(m["p_value"].tolist())
        parts.append(m)
    comp = pd.concat(parts, ignore_index=True)
    comp["gate_status"] = ["; ".join(f"{m}: {kac.status_for(gates, r['group'], m)}" for m in (r["method_a"], r["method_b"])
                                     if kac.status_for(gates, r["group"], m) != "passed") or "passed" for _, r in comp.iterrows()]
    comp["answer_by_rule"] = [WAITING if (r["group"], r["method_b"]) in waiting else R.verdict(r) for _, r in comp.iterrows()]
    comp.insert(len(comp.columns) - 1, "answer", [NOT_USABLE if (check, r["group"]) in SOURCE_ERROR and r["answer_by_rule"] in JUDGED else r["answer_by_rule"]
                                                  for _, r in comp.iterrows()])
    comp.insert(0, "hypothesis", [next(h for h, (a, b, _) in R.HYP.items() if a == r["method_a"] and (b == r["method_b"] or b == "C_*" and r["method_b"].startswith("C_")))
                                  for _, r in comp.iterrows()])
    return {"check": check, "scores": res, "comp": comp, "known": known, "facts": facts, "ai": ai}


def registered(root: Path) -> pd.DataFrame:
    """The registered answers, as published."""
    d = pd.concat([pd.read_csv(root / "results" / f / "hypotheses.csv") for f in ("registered", "registered_india_nc")], ignore_index=True)
    return d.rename(columns={"verdict": "answer"}).assign(metric="auc")


def numbers(r) -> str:
    """The difference and its 95% range, with a fourth digit when all three would read 0.000."""
    v = [r["mean_diff"], r["ci_low"], r["ci_high"]]
    d = 3 if max(abs(x) for x in v) >= 0.0005 else 4
    return "{} ({} to {})".format(*[R.signed(x, d) for x in v])


def cell(r) -> str:
    say = SAY.get(r["answer"], r["answer"])
    say = f"**{say}**" if say == "yes" else say
    return say if pd.isna(r.get("mean_diff")) else f"{say}, {numbers(r)}"


def exists(check: str, group: str) -> bool:
    """A census has no 2012 edition and no answer after 3 years, so two of the checks exist for yearly data only."""
    return check == "registered" or (check, group) in T.jobs()


def answer_tables(reg: pd.DataFrame, done: dict) -> list[str]:
    checks = [c for c in ("year_2012", "candidate_0.25", "horizon_3") if c in done]
    L = []
    for h, (_, b, q) in R.HYP.items():
        ai = b == "C_*"
        L += [f"### {h}: {q}?", "", "| Data group | " + ("AI model | " if ai else "") + " | ".join([HEAD["registered"], *[HEAD[c] for c in checks]]) + " |",
              "|---|" + ("---|" if ai else "") + "---|" * (len(checks) + 1)]
        for g in GROUPS:
            for _, r in reg[(reg["hypothesis"] == h) & (reg["group"] == g)].iterrows():
                cells = [cell(r)]
                for c in checks:
                    x = done[c]["comp"]
                    x = x[(x["metric"] == "auc") & (x["group"] == g) & (x["method_a"] == r["method_a"]) & (x["method_b"] == r["method_b"])]
                    cells.append(cell(x.iloc[0]) if len(x) else "not computed yet" if exists(c, g) else NO_CHECK)
                L.append(f"| {R.GROUP[g]} | " + (f"{R.SHORT[r['method_b']][2:]} | " if ai else "") + " | ".join(cells) + " |")
        L.append("")
    return L


def agreement(reg: pd.DataFrame, done: dict) -> dict:
    """Puts each answer of a check next to the registered one. Only answers that could be judged both times are compared."""
    k = ["group", "method_a", "method_b"]
    out = {"both": 0, "same": 0, "changed": [], "registered_only": 0, "check_only": [], "neither": 0, "source_error": 0}
    for c, d in done.items():
        if c == "registered":
            continue
        x = d["comp"][(d["comp"]["metric"] == "auc") & (d["comp"]["answer"] != WAITING)].merge(reg[[*k, "answer", "mean_diff"]], on=k, suffixes=("", "_registered"))
        for _, r in x.iterrows():
            now, then = r["answer"] in JUDGED, r["answer_registered"] in JUDGED
            if now and not then:
                out["check_only"].append(SAY[r["answer"]])
                continue
            if not now:
                out["source_error" if r["answer"] == NOT_USABLE else "registered_only" if then else "neither"] += 1
                continue
            out["both"] += 1
            if r["answer"] == r["answer_registered"]:
                out["same"] += 1
            else:
                out["changed"].append(f"{HEAD[c]}, {R.GROUP[r['group']]}, {r['hypothesis']} ({R.SHORT[r['method_b']]} against {R.SHORT[r['method_a']]}): "
                                      f"{SAY[r['answer']]}, {numbers(r)}, Holm p = {r['p_holm']:.2g}. Registered test: {SAY[r['answer_registered']]}, {R.signed(r['mean_diff_registered'])}.")
    return out


def source_error(done: dict, places: pd.DataFrame) -> list[str]:
    """The part that is not used, in plain words, with what the registered rule would have said."""
    L = []
    for (c, g), name in SOURCE_ERROR.items():
        x = done[c]["comp"] if c in done else pd.DataFrame({"answer": []})
        x = x[(x["answer"] == NOT_USABLE) & (x["metric"] == "auc") & (x["group"] == g)] if len(x) else x
        if not len(x):
            continue
        f = places[(places["check"] == c) & (places["group"] == g)].iloc[0]
        saved, less = T.ROOT / "results" / "data_breaks" / "jobs_without_two_countries.csv", ""
        if saved.exists():
            t = pd.read_csv(saved)
            t = t[(t["check"] == c) & (t["left_out"] == "IRN SVK")].iloc[0]
            less = (f"This check has {f['came_true']} new industries in {f['places_with_score']} countries. Without the two countries with a problem (Iran and Slovakia) {t['new_strengths']} are left, "
                    f"in {t['countries_with_a_score']} countries; a comparison needs at least 5. ")
        said = "; ".join(f"{r['hypothesis']}, {R.SHORT[r['method_b']]} against {R.SHORT[r['method_a']]}: \"{SAY[r['answer_by_rule']]}\", {numbers(r)}"
                         + (f", but both rank worse than guessing ({r['mean_b']:.3f} and {r['mean_a']:.3f}; guessing is 0.5)" if max(r["mean_a"], r["mean_b"]) < 0.5 else "")
                         for _, r in x.iterrows())
        L += [f"## Not usable: {name}, {HEAD[c].lower()}", "",
              "An error in the source data spoils this check. In the ILOSTAT table, the numbers of Iran for 2008 to 2012 carry the codes of an older industry list. Every country is compared with the total of all "
              f"35 countries, so this error makes other countries look strong in industries where little changed. {less}**No registered answer is touched.** Details, and the same look at all other data: "
              "[DATA_BREAKS.md](DATA_BREAKS.md).", "",
              f"By the registered rule the answers would have been: {said}.", ""]
    return L


def held(reg: pd.DataFrame, done: dict) -> list[str]:
    """One line for each comparison that was supported in the registered test: in how many checks it is supported too."""
    L = []
    for _, r in reg[reg["answer"] == "supported"].iterrows():
        now = []
        for c, d in done.items():
            x = d["comp"][(d["comp"]["metric"] == "auc") & (d["comp"][["group", "method_a", "method_b"]] == r[["group", "method_a", "method_b"]]).all(axis=1)]
            if c != "registered" and len(x):
                now.append((HEAD[c], x.iloc[0]))
        judged = [(n, x) for n, x in now if x["answer"] in JUDGED]
        wait, yes = sum(x["answer"] == WAITING for _, x in now), sum(x["answer"] == "supported" for _, x in judged)
        said = [f"yes in {yes} of {len(judged)} {'check' if len(judged) == 1 else 'checks'} ("
                + ", ".join(f"{n.lower()}: {R.signed(x['mean_diff'])}" for n, x in judged) + f"; registered: {R.signed(r['mean_diff'])})"] if judged else []
        L.append(f"- **{r['hypothesis']}, {R.GROUP[r['group']]}**, {R.SHORT[r['method_b']]} against {R.SHORT[r['method_a']]}: "
                 + "; ".join(said + ([f"{wait} {'check waits' if wait == 1 else 'checks wait'} for AI answers"] if wait else [])) + ".")
    return L


def grid(reg: pd.DataFrame, done: dict) -> list[str]:
    """The short table: one row per data group, one column per question; in each cell the registered answer and what the checks gave."""
    def said(answer: str) -> str:
        return WAITING if answer == WAITING else R.ANSWER.get(answer, answer[0].upper() + answer[1:])

    def spread(x: pd.DataFrame) -> str:
        v = sorted({R.signed(d) for d in (x["mean_diff"].min(), x["mean_diff"].max()) if not pd.isna(d)}, key=float)
        return f" ({' to '.join(v)})" if v else ""

    L = ["| Data group | " + " | ".join(R.QUESTION.values()) + " |", "|---" * (1 + len(R.QUESTION)) + "|"]
    for g in GROUPS:
        cells = []
        for h in R.QUESTION:
            pick = lambda d: d[(d["metric"] == "auc") & (d["group"] == g) & (d["hypothesis"] == h)]     # noqa: E731, B023
            each = [pick(d["comp"]) for c, d in done.items() if c != "registered"]
            old, new, n_checks = pick(reg), pd.concat(each), sum(len(x) > 0 for x in each)
            parts = []
            for a, x in new.groupby("answer", sort=False):
                parts.append(said(a) + ("" if len(x) == len(new) == 1 else (" in both" if len(new) == 2 else f" in all {len(new)}") if len(x) == len(new) else f" in {len(x)} of {len(new)}")
                             + (spread(x) if a in JUDGED else "") if a != WAITING else WAITING + ("" if len(x) == len(new) else f" for {len(x)} of {len(new)}"))
            cells.append("Registered test: " + "; ".join(said(a) + (spread(x) if a in JUDGED else "") for a, x in old.groupby("answer", sort=False))
                         + ("<br/>Check: " if n_checks == 1 else "<br/>Checks: ") + ("; ".join(parts) or "-"))
        L.append(f"| {R.GROUP[g]} | " + " | ".join(cells) + " |")
    return L


def fill_pages(lines: list[str]) -> None:
    """Puts the short version between the two markers in README.md and the wiki."""
    a, b = "<!-- robustness:start (written by tools/robustness.py report; do not edit by hand) -->", "<!-- robustness:end -->"
    for p in (T.ROOT / "README.md", T.ROOT / "wiki" / "Results-so-far.md"):
        s = p.read_text(encoding="utf-8")
        if a in s and b in s:
            p.write_text(s[:s.index(a) + len(a)] + "\n" + "\n".join(lines) + "\n" + s[s.index(b):], encoding="utf-8")


def can_still_change(done: dict) -> list[str]:
    """Answers that the waiting AI answers could still change, through Holm's correction over the whole family of a check.

    The waiting comparisons are counted with p = 1, the strictest case, so a supported answer stays supported. A comparison
    without a clear difference is final when its corrected p-value stays at 0.05 or more even if every waiting one came first."""
    L = []
    for c, d in done.items():
        x = d["comp"][d["comp"]["metric"] == "auc"]
        known = x[x["answer"] != WAITING]
        if c == "registered" or len(known) == len(x):
            continue
        p = known["p_value"].fillna(1.0)
        for i, r in known[known["answer"] == "not supported (no clear difference)"].iterrows():
            if p[i] * (p >= p[i]).sum() < 0.05:
                L.append(f"{HEAD[c]}, {R.GROUP[r['group']]}, {r['hypothesis']}")
    return L


def picture(reg: pd.DataFrame, done: dict, out: Path) -> None:
    """One row of small pictures per data group, one column per hypothesis: the difference with its 95% range in each setting."""
    checks = [c for c in ("year_2012", "candidate_0.25", "horizon_3") if c in done]
    look = {"registered": reg, **{c: done[c]["comp"][done[c]["comp"]["metric"] == "auc"] for c in checks}}
    groups = [g for g in GROUPS if any(g in set(look[c]["group"]) for c in checks)]
    sets = {g: ["registered", *[c for c in checks if g in set(look[c]["group"])]] for g in groups}
    hyps, grey = list(R.HYP), "#9aa3b2"
    fig, axes = plt.subplots(len(groups), len(hyps), figsize=(13, 1.35 + sum(0.62 + 0.34 * len(v) for v in sets.values())), dpi=150, squeeze=False,
                             gridspec_kw={"height_ratios": [0.35 + len(v) for v in sets.values()]})
    lo = hi = 0.0
    for i, g in enumerate(groups):
        for j, h in enumerate(hyps):
            ax = axes[i, j]
            ax.axvline(0, color=R.MUTED, lw=1, ls="--", zorder=1)
            for y, c in enumerate(sets[g]):
                x = look[c][(look[c]["group"] == g) & (look[c]["hypothesis"] == h)].sort_values("method_b", ascending=False)
                drawn = x.dropna(subset=["mean_diff"])
                if not len(drawn):
                    ax.annotate(SAY.get(x["answer"].iloc[0], x["answer"].iloc[0]) if len(x) else "", (0, y), xytext=(7, 0), textcoords="offset points",
                                va="center", fontsize=8, color=R.MUTED, style="italic")
                for q, (_, r) in enumerate(drawn.iterrows()):
                    at = y + (0 if len(x) == 1 else (-0.17, 0.17)[q])
                    col = R.COL[r["method_b"]] if r["answer"] in JUDGED else grey
                    ax.plot([r["ci_low"], r["ci_high"]], [at] * 2, color=col, lw=2, solid_capstyle="round", zorder=2)
                    ax.plot(r["mean_diff"], at, "o", ms=6.5, mew=1.5, mec="white" if c == "registered" else col, color=col if c == "registered" else "white", zorder=3)
                    if r["answer"] == NOT_USABLE and q == 0:
                        ax.annotate(SAY[NOT_USABLE], (0, y), xytext=(-7, 0), textcoords="offset points", va="center", ha="right", fontsize=8, color=R.MUTED, style="italic")
                    lo, hi = min(lo, r["ci_low"]), max(hi, r["ci_high"])
            ax.set_yticks(range(len(sets[g])))
            ax.set_yticklabels([HEAD[c] for c in sets[g]] if j == 0 else [], fontsize=8.5, color=R.INK)
            ax.set_ylim(len(sets[g]) - 0.45, -0.55)
            R._style(ax)
            ax.tick_params(axis="both", length=0, labelsize=8)
            ax.grid(axis="x", color=R.GRID, lw=0.6)
            if i == 0:
                ax.annotate({"H1": "H1: machine learning minus classic", "H2": "H2: AI minus machine learning", "H3": "H3: AI minus classic"}[h],
                            (0.5, 1), xytext=(0, 26), xycoords="axes fraction", textcoords="offset points", ha="center", fontsize=10, color=R.INK)
        axes[i, 0].set_title(R.GROUP[g], fontsize=9.5, color=R.INK, loc="left", fontweight="bold", x=-0.36, pad=6)
    for ax in axes.ravel():
        ax.set_xlim(lo - 0.02 * (hi - lo) - 0.005, hi + 0.02 * (hi - lo) + 0.005)
    used = [m for m in ("B_ml", "C_qwen2.5-7b-instruct", "C_llama3.1-8b") if any(len(x[(x["method_b"] == m) & x["mean_diff"].notna()]) for x in look.values())]
    dot = {"marker": "o", "lw": 2, "ms": 6.5}
    fig.legend([plt.Line2D([], [], color=R.COL[m], **dot) for m in used] + [plt.Line2D([], [], color=grey, **dot), plt.Line2D([], [], color=R.INK, **{**dot, "lw": 0}),
               plt.Line2D([], [], color=R.INK, mfc="white", mew=1.5, **{**dot, "lw": 0})],
               [R.SHORT[m] for m in used] + ["uninformative or not usable", "registered test", "robustness check"], loc="lower center", ncol=len(used) + 3, frameon=False, fontsize=9)
    fig.supxlabel("Difference in score (AUC) with its 95% range. Right of the dashed line: the first-named method scored higher.", fontsize=9, color=R.MUTED, y=0.42 / fig.get_figheight())
    fig.tight_layout(rect=(0, 0.6 / fig.get_figheight(), 1, 1), h_pad=1.2)
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out)
    plt.close(fig)


def write(work: Path, answers: Path | None, out: Path, docs: Path, pdf: bool = True) -> Path:
    T.verify(work)
    have = T.answers(answers) if answers else {}
    probes = pd.read_csv(work / "registered_ai_checks.csv")
    done = {c: d for c in T.CHECKS if (d := one_check(work, c, have, probes)) is not None}
    reg = registered(T.ROOT)
    waiting = sum(int(((d["comp"]["metric"] == "auc") & (d["comp"]["answer"] == WAITING)).sum()) for c, d in done.items() if c != "registered")
    # ---- tables, Indian groups apart (other licence)
    tabs = {"comparisons.csv": pd.concat([d["comp"].assign(check=c) for c, d in done.items() if c != "registered"]),
            "scores.csv": pd.concat([d["scores"].groupby(["group", "cutoff", "horizon", "method"], as_index=False)[["auc", "ap", "p_at_10"]].mean().assign(check=c)
                                     for c, d in done.items()]),
            "places.csv": pd.DataFrame([{**{k: f[k] for k in ("check", "group", "main_year", "horizon", "places", "places_with_score", "candidates",
                                                              "came_true", "ml_trained")}, "ml_train_years": " ".join(map(str, f["ml_train_years"])), "data_sha256": f["data_sha256"]}
                                        for d in done.values() for f in d["facts"]]),
            "known_answer_checks.csv": pd.concat([d["known"][d["known"]["group"] != "probe"].assign(check=c) for c, d in done.items()])}
    folders = {out: False, out.parent / (out.name + "_india_nc"): True}
    for folder, india in folders.items():
        folder.mkdir(parents=True, exist_ok=True)
        for name, t in tabs.items():
            t = t[t["group"].map(R.is_india) == india]
            t[["check", *[c for c in t.columns if c != "check"]]].to_csv(folder / name, index=False)
        lic = ("CC BY-NC-SA 4.0 (non-commercial). Source data: Economic Census of India via SHRUG v2." if india else
               "CC BY 4.0. Source data: CEPII BACI (Etalab 2.0) and ILOSTAT (CC BY 4.0).")
        (folder / "README.md").write_text("\n".join([
            f"# Robustness checks{' (Indian groups)' if india else ''}", "", f"**Author:** {R.AUTHOR}", "", f"Licence: {lic}", "",
            "Plan section 4.5 (doi:10.17605/OSF.IO/CSDQ5). Made by `tools/robustness.py`. In words: `docs/ROBUSTNESS.md`. "
            "`check` = `registered` is the registered setting computed again.", "", "| File | SHA-256 |", "|---|---|",
            *[f"| `{n}` | `{R.sha(folder / n)}` |" for n in tabs]]) + "\n", encoding="utf-8")
    picture(reg, done, docs / "img" / "robustness.png")
    # ---- the report
    A = agreement(reg, done)
    P = tabs["places.csv"]
    again = done.get("registered")
    L = ["# Robustness checks of the registered test", "", f"**Author:** {R.AUTHOR}", "",
         "**Use of AI assistance:** An AI assistant (Claude, by Anthropic) helped write code and text. The research idea, "
         "the study design and every key decision were made by the author.", "",
         "**Plan:** section 4.5 of the OSF registration, https://doi.org/10.17605/OSF.IO/CSDQ5  ", "**Registered results:** [RESULTS.md](RESULTS.md)", "",
         "## In one minute", "",
         "A robustness check asks: would the answer be the same if one choice of the study had been different? The plan named three such "
         "choices before any result was known. Each check changes one of them and keeps the rest. **These checks do not change the registered answers.**", "",
         "| Check | What changes | For which data |", "|---|---|---|",
         "| Main year 2012 | the pretended 'today' is 2012, not 2015, so the answer year is 2017, before the COVID years | yearly data (there is no 2012 census) |",
         "| Candidates below 0.25 | only activities with a strength (RCA) below 0.25 count as candidates, not below 0.5 | all |",
         "| After 3 years | what grew is checked after 3 years, not 5 | yearly data (a census is followed by the next census) |", "",
         f"**{A['same']} of the {A['both']} answers that could be judged both times are the same as in the registered test.**"
         + (" Changed:" if A["changed"] else "")] + ([""] + [f"- {x}" for x in A["changed"]] if A["changed"] else [])
    L += ["", f"The {int((reg['answer'] == 'supported').sum())} answers that were \"yes\" in the registered test, in the checks (difference in score):", "", *held(reg, done)]
    only = pd.Series(A["check_only"], dtype=object).value_counts()
    n = {"neither": A["neither"], "registered_only": A["registered_only"], "check_only": len(A["check_only"]), "source_error": A["source_error"]}
    other = [f"{n[k]} {'has' if n[k] == 1 else 'have'} {t}" for k, t in (("neither", "no answer in the registered test nor in the check"),
             ("registered_only", "an answer in the registered test only"),
             ("check_only", f"an answer in the check only ({'; '.join(f'{v} times {a}' if v > 1 else a for a, v in only.items())})"),
             ("source_error", "an answer in the check that cannot be used, because of an error in the source data (explained below)")) if n[k]]
    if other:
        L += ["", f"The other comparisons cannot be put side by side, mostly because a known-answer check failed or too few places have a score: {'; '.join(other)}. "
              "All of them are in the tables below."]
    if waiting:
        L += ["", f"> The two AI models are still answering their tasks for {waiting} of the comparisons of method C. Those cells say \"{WAITING}\"; "
              "this page is updated when they are done. " + (f"The answers given here are final, except: {'; '.join(open_)}." if (open_ := can_still_change(done)) else
                                                            "The answers given here are final: the waiting ones cannot change them.")]
    L += ["", "![Difference in score with its 95% range: registered test and robustness checks.](img/robustness.png)", "",
          "*Difference in score with its 95% range: registered test and robustness checks.*", "", "## Answers side by side", "",
          "Each cell: the answer by the registered rule, the difference in score (AUC) and its 95% range. A \"yes\" needs a p-value below 0.05 after Holm's "
          "correction for all comparisons of that check, so a 95% range above zero is not always enough. \"Uninformative\": a known-answer check of a method "
          "failed in that data group and check. \"Not testable\": fewer than 5 places have a score. \"No such check (census)\": a census has no 2012 edition and "
          "no answer after 3 years.", ""] + answer_tables(reg, done) + source_error(done, P)
    L += ["## Places and candidates in each check", "", "| Check | Data group | 'Today' year | Years ahead | Places with a score | Candidates | Came true | Machine learning learned from |", "|---|---|---|---|---|---|---|---|"]
    for _, f in P.iterrows():
        y = f["ml_train_years"].split()
        L.append(f"| {HEAD[f['check']]} | {R.GROUP[f['group']]} | {f['main_year']} | {f['horizon']} | {f['places_with_score']:,} of {f['places']:,} | {f['candidates']:,} | {f['came_true']:,} | "
                 + (f"{y[0]} to {y[-1]}" if len(y) > 2 else " and ".join(y) or "no past years, so not trained") + " |")
    if (~P["ml_trained"].astype(bool)).any():
        L += ["", "\"Learned from\": the past 'today' years whose answers were already known. Without any, H1 and H2 have no answer, and the AI models start from the order of the classic formula."]
    K = tabs["known_answer_checks.csv"]
    bad = K[(K["check"] != "registered") & ~K["passed"]]
    L += ["", "## Known-answer checks", "", f"The checks of plan section 4.8 ran again for every robustness check: {int(K[K['check'] != 'registered']['passed'].sum())} of "
          f"{int((K['check'] != 'registered').sum())} passed." + (" Failed:" if len(bad) else ""), ""]
    L += [f"- {HEAD[r['check']]}, {R.GROUP[r['group']]}, {r['gate']}, {R.SHORT.get(r['method'], r['method'])}: {r['what']}: "
          + ("could not be measured, because no place has a score." if pd.isna(r["measured"]) else f"measured {r['measured']:.3f}, needed {r['expected']}.") for _, r in bad.iterrows()]
    ai = pd.DataFrame([x for d in done.values() for x in d["ai"]])
    L += ["", "## How this was done", "",
          "- **When:** computed after the registered results were known, because the study code did not contain these checks (listed as a deviation in "
          "`OSF_REGISTRATION.md`). What changes in each check was fixed in the registered plan.",
          "- **Same code:** `tools/robustness.py` calls the study's own functions (features, training, scoring, statistics) and the registered settings file. "
          "The training years are rebuilt with the changed setting too. Holm's correction is made within each check over all its comparisons.",
          "- **Same data:** the prepared data of the registered run, each file checked against the run's own SHA-256 list."]
    if again is not None:
        L.append("- **Test of the tool:** with nothing changed it gives the registered scores: " + same_as_registered(again, T.ROOT))
    if len(ai):
        L.append(f"- **AI answers:** {int(ai['asked'].sum()):,} used, {int(ai['valid'].sum()):,} valid; the two registered models, same versions, settings and prompt text.")
    L += ["", "## Files and fingerprints", "", "| File | SHA-256 |", "|---|---|"]
    L += [f"| `results/{f.name}/{x}` | `{R.sha(f / x)}` |" for f in folders for x in tabs]
    L += ["", "Licence of this report: CC BY 4.0; numbers and pictures of the Indian groups: CC BY-NC-SA 4.0 (source: SHRUG v2).", ""]
    (docs / "ROBUSTNESS.md").write_text("\n".join(L), encoding="utf-8")
    if pdf:
        from make_world_report import _pdf

        _pdf(docs, L, {"issue": ""}, False, name="ROBUSTNESS.pdf", title="Regional Opportunity Finder: robustness checks of the registered test",
             widths={5: [42, 32, 32, 32, 32], 6: [38, 20, 28, 28, 28, 28], 8: [24, 46, 14, 14, 20, 19, 14, 19]})
    if docs.resolve() == (T.ROOT / "docs").resolve():
        fill_pages([f"**{A['same']} of the {A['both']} answers that could be judged both times are the same as in the registered test.**" + (" Changed:" if A["changed"] else ""), "",
                    *([f"- {x}" for x in A["changed"]] + [""] if A["changed"] else []), *grid(reg, done), "",
                    "- In brackets: the difference in mean AUC, and the smallest and the largest one where there are several. Country groups have three checks; census data has only "
                    "the check with stricter candidates, because there is no 2012 census and no answer after 3 years. For H2 and H3 each AI model counts as its own comparison.",
                    *([f"- \"{NOT_USABLE[0].upper()}{NOT_USABLE[1:]}\": explained in [DATA_BREAKS.md](https://github.com/keyur140/regional-opportunity-finder-kp26/blob/main/docs/DATA_BREAKS.md). "
                       "It touches no registered answer."] if A["source_error"] else []),
                    *([f"- \"{WAITING}\": Qwen and Llama are still working on these checks; this table is updated when they are done."] if waiting else [])])
    print(f"{A['same']} of {A['both']} answers that could be judged both times are the same; {waiting} comparisons wait for AI answers")
    return docs / "ROBUSTNESS.md"


def same_as_registered(again: dict, root: Path) -> str:
    """Compares the scores of A and B with the published table of the registered run."""
    pub = pd.concat([pd.read_csv(root / "results" / f / "leaderboard_by_year.csv") for f in ("registered", "registered_india_nc")])
    now = again["scores"].groupby(["group", "cutoff", "method"], as_index=False)[["auc", "ap", "p_at_10"]].mean()
    m = now[now["method"].isin(["A_density", "B_ml"])].merge(pub, on=["group", "cutoff", "method"], suffixes=("", "_registered"))
    gap = max((m[c] - m[c + "_registered"]).abs().max() for c in ("auc", "ap", "p_at_10"))
    where = f"{m['group'].nunique()} data groups, methods A and B, three scores each"
    return f"{where}; " + ("no difference in any of them." if gap < 1e-12 else f"the largest difference is {gap:.1g}.")
