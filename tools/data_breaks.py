# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""Looks for sudden jumps in the source data of the registered test and shows what they change.

    python tools/data_breaks.py --run-files DIR [--ilostat DIR/inputs/ilostat] [--out results/data_breaks] [--docs docs]

DIR is a copy of branch sealed-run-result; every file taken from it is checked against the SHA-256 the run kept. --ilostat is
a folder with the ILOSTAT table as downloaded. A newer download (python -m rof.data.ilostat download) works too, as long as
the table made from it has the same SHA-256 as the one the registered run used.

This look is not part of the registered plan. It was made on 22 December 2026, after the results were known, because an
error in the ILOSTAT job data was found while the robustness checks were read. It changes no registered number.

A jump: the share of an industry or product in the total of its data group changes by a factor of 2 or more from one year
(or census) to the next. The registered test compares every place with that total, so a jump can make other places look
stronger or weaker. The comparisons are made again without the industries and products that jump in the years the
registered test uses, from the saved scores of the registered run and with its own statistics (rof/backtest.py compare).

Writes <out>/ and <out>_india_nc/ (jumps.csv, without_jumps.csv; the first also the tables about the job data),
<docs>/DATA_BREAKS.md and .pdf and <docs>/img/data_breaks.png.
"""
from __future__ import annotations

import argparse
import hashlib
import io
import tempfile
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

import make_results_report as R
import robustness as T
from make_world_report import _pdf
from rof.backtest import compare, run_group
from rof.data import ilostat as ILO
from rof.stats import place_metrics

FACTOR = 2.0
JOBS = "employment_country"
LEAVE_OUT = ["IRN", "SVK"]
# Iran, 2008 to 2012: division number, what it means in the older list (ISIC Rev.3), and where these jobs are in the list in use now (ISIC Rev.4)
IRAN = [("60", "Land transport, pipelines", ["49"]), ("75", "Public administration and defence", ["84"]), ("52", "Retail trade", ["47"]),
        ("80", "Education", ["85"]), ("45", "Construction", ["41", "42", "43"]), ("50", "Sale and repair of motor vehicles", ["45"])]
SETTING = {"registered": "Registered test (main year 2015)", "year_2012": "Check: main year 2012", "candidate_0.25": "Check: candidates below 0.25",
           "horizon_3": "Check: after 3 years"}


def jumps(df: pd.DataFrame, first: int, last: int) -> pd.DataFrame:
    """Industries or products whose share of the total changes by a factor of 2 or more between two years (censuses) in a row."""
    d = df[(df["year"].astype(int) >= first) & (df["year"].astype(int) <= last)]
    w = d.pivot_table(index="activity_id", columns="year", values="value", aggfunc="sum", fill_value=0.0)
    s, name, rows = w / w.sum(), d.drop_duplicates("activity_id").set_index("activity_id")["activity_name"], []
    for a, b in zip(s.columns[:-1], s.columns[1:]):
        x = s[(s[[a, b]].max(axis=1) > 0) & (s[[a, b]].max(axis=1) >= FACTOR * s[[a, b]].min(axis=1))]
        rows += [{"activity_id": i, "activity_name": name[i], "from": int(a), "to": int(b), "share_before": r[a], "share_after": r[b],
                  "factor": r[b] / r[a] if r[a] else np.inf} for i, r in x.iterrows()]
    return pd.DataFrame(rows, columns=["activity_id", "activity_name", "from", "to", "share_before", "share_after", "factor"])


def moved(df: pd.DataFrame) -> pd.DataFrame:
    """For each place and year: the share of its jobs that is in another industry than one year before."""
    w = df.pivot_table(index=["place_id", "activity_id"], columns="year", values="value", aggfunc="sum", fill_value=0.0)
    s = w / w.groupby(level=0).transform("sum")
    m = (s.diff(axis=1).abs().groupby(level=0).sum() / 2).iloc[:, 1:]
    return m.stack().rename("moved").reset_index().rename(columns={"level_1": "year"})


def per_place(p: pd.DataFrame, group: str) -> pd.DataFrame:
    """Scores of A, B and C for each place, from the saved scores of all its candidates."""
    use = [c for c in p.columns if c in ("score_A_density", "score_B_ml") or c.startswith("score_C_")]
    y, rows = p["label"].to_numpy(), []
    for pid, ix in p.groupby("place_id").indices.items():
        rows += [{"group": group, "method": c[6:], "place_id": pid, "cutoff": 0, "is_primary": True, **place_metrics(y[ix], p[c].to_numpy()[ix])} for c in use]
    return pd.DataFrame(rows)


def answers(res: pd.DataFrame, reg: pd.DataFrame) -> pd.DataFrame:
    """The registered comparisons on these scores: same statistics, same rule, Holm's correction over all of them."""
    cfg = T.settings("registered")
    cfg["backtest"]["metrics"] = ["auc"]
    c = compare(res, cfg)
    c = c[c["analysis"] == "primary"].merge(reg[["hypothesis", "group", "method_a", "method_b", "gate_status"]], on=["group", "method_a", "method_b"], validate="1:1")
    c["answer"] = [R.verdict(r) for _, r in c.iterrows()]
    return c


def jobs_again(df: pd.DataFrame) -> pd.DataFrame:
    """Countries by jobs with and without the two countries: is there anything to test, and what do A and B score?"""
    rows = []
    for out in ([], LEAVE_OUT[:1], LEAVE_OUT):
        d = df[~df["place_id"].isin(out)]
        for check in SETTING:
            cfg = T.settings(check)
            with tempfile.TemporaryDirectory() as tmp:
                res, p = run_group(JOBS, T.MainYear(d, cfg["features"]), cfg, {}, Path(tmp), T.Notes())
            auc, new = res.groupby("method")["auc"], p[p["label"] == 1]
            rows.append({"check": check, "left_out": " ".join(out) or "none", "countries": d["place_id"].nunique(), "candidates": len(p), "new_strengths": len(new),
                         "in_codes_60_and_75": int(new["activity_id"].isin(["ISICJ60", "ISICM75"]).sum()), "countries_with_a_score": int(auc.count()["A_density"]),
                         "auc_A_density": auc.mean()["A_density"], "auc_B_ml": auc.mean()["B_ml"]})
    return pd.DataFrame(rows)


def own_change(df: pd.DataFrame) -> pd.Series:
    """Check with main year 2012, the "new industries" with codes 60 and 75: by which factor did the share of the industry in the
    country's own jobs change, between the years of the strength (2010 to 2012) and the years of the outcome (2016, 2017)?"""
    cfg = T.settings("year_2012")
    with tempfile.TemporaryDirectory() as tmp:
        _, p = run_group(JOBS, T.MainYear(df, cfg["features"]), cfg, {}, Path(tmp), T.Notes())
    w = df.pivot_table(index=["place_id", "activity_id"], columns="year", values="value", aggfunc="sum", fill_value=0.0)
    s = w / w.groupby(level=0).transform("sum")
    new = p[(p["label"] == 1) & p["activity_id"].isin(["ISICJ60", "ISICM75"])].set_index(["place_id", "activity_id"]).index
    return s.loc[new, [2016, 2017]].mean(axis=1) / s.loc[new, [2010, 2011, 2012]].mean(axis=1)


def source(folder: Path) -> pd.DataFrame:
    """The ILOSTAT table as downloaded: two-digit industries, total of both sexes, in thousand jobs."""
    d = pd.read_csv(folder / f"{ILO.INDICATOR}.csv.gz", dtype={"ref_area": str, "classif1": str, "sex": str}, low_memory=False)
    d = d[(d["sex"] == "SEX_T") & d["classif1"].str.startswith("EC2_ISIC4_") & ~d["classif1"].str.endswith("TOTAL")]
    return d.rename(columns={"ref_area": "place_id", "time": "year"}).astype({"year": int})


def in_source(folder: Path, df: pd.DataFrame, sha256: str) -> pd.DataFrame:
    """Jobs in the ILOSTAT table as downloaded, and in the prepared table after missing years were filled (registered rule)."""
    if hashlib.sha256(ILO.build(folder).to_csv(index=False).encode("utf-8")).hexdigest() != sha256:
        raise SystemExit(f"{folder}: ILOSTAT has changed numbers that the registered run used, so this table cannot be made again from it")
    d = source(folder)
    d["other"] = d["obs_value"].where(d["classif1"].str.endswith("_X"))
    s = d.groupby(["place_id", "year"]).agg(jobs_in_source=("obs_value", "sum"), industries_in_source=("obs_value", "count"),
                                            not_classified_in_source=("other", lambda v: v.sum(min_count=1))) * [1000, 1, 1000]
    t = df.groupby(["place_id", "year"])["value"].sum().rename("jobs_in_table").reset_index()
    t = t.merge(s.reset_index(), on=["place_id", "year"], how="left")
    t["added_by_filling"] = t["jobs_in_table"] / t["jobs_in_source"] - 1
    return t


def picture(d: pd.DataFrame, out: Path) -> None:
    """Iran in the source: the jobs of six industries under their code in the older list and under their code in the list in use now."""
    d = d[(d["place_id"] == "IRN") & d["year"].between(*ILO.PANEL)]
    t = d.assign(no=d["classif1"].str[-2:]).pivot_table(index="no", columns="year", values="obs_value") / 1000
    old, new, line = "#59636e", "#6f42c1", {"lw": 2, "marker": "o", "ms": 4.5, "solid_capstyle": "round", "clip_on": False, "zorder": 5}
    fig, axes = plt.subplots(2, 3, figsize=(11, 5.6), dpi=150, sharex=True, sharey=True)
    for ax, (no, name, now) in zip(axes.ravel(), IRAN):
        a, b = t.loc[no].dropna(), t.loc[now].sum(min_count=1).loc[2013:].dropna()
        ax.plot(a.index, a, color=old, mfc="white", mew=1.5, **line)
        ax.plot(b.index, b, color=new, **line)
        ax.annotate(f"code {no}", (a.index[0], a.iloc[:3].max()), xytext=(-2, 8), textcoords="offset points", fontsize=9, color=R.INK)
        ax.annotate(f"code{'s' if len(now) > 1 else ''} {', '.join(now)}", (b.index[-1], b.iloc[-3:].max()), xytext=(2, 8), textcoords="offset points", ha="right", fontsize=9, color=R.INK)
        ax.set_title(name, loc="left", fontsize=10, fontweight="bold", color=R.INK)
        R._style(ax)
        ax.tick_params(length=0, labelsize=8.5)
        ax.grid(axis="y", color=R.GRID, lw=0.6)
        ax.set_xticks([2008, 2012, 2016, 2020])
        ax.set_ylim(0, 1.18 * t.loc[[x for n, _, m in IRAN for x in (n, *m)]].max().max())
    fig.supylabel("Million jobs in the ILOSTAT table", fontsize=9, color=R.MUTED)
    fig.legend([plt.Line2D([], [], color=old, mfc="white", mew=1.5, **line), plt.Line2D([], [], color=new, **line)],
               ["code of this industry in the older list (ISIC Rev.3)", "its code in the list in use now (ISIC Rev.4), from 2013"], loc="lower center", ncol=2, frameon=False, fontsize=9)
    fig.tight_layout(rect=(0.01, 0.06, 1, 1), h_pad=1.6, w_pad=1.6)
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out)
    plt.close(fig)


def million(x: float) -> str:
    return f"{x / 1e6:.1f} million"


def years(v) -> str:
    """2008, 2009, 2012, 2017, 2018, 2019 -> '2008, 2009, 2012 and 2017 to 2019'."""
    runs = []
    for y in sorted(int(x) for x in v):
        if runs and y == runs[-1][-1] + 1:
            runs[-1].append(y)
        else:
            runs.append([y])
    say = [t for r in runs for t in ([f"{r[0]} to {r[-1]}"] if len(r) > 2 else map(str, r))]
    return " and ".join([", ".join(say[:-1]), say[-1]] if len(say) > 1 else say)


def percent(v: pd.Series) -> str:
    a, b = f"{100 * v.min():.0f}%", f"{100 * v.max():.0f}%"
    return a if a == b else f"{a} to {b}"


def write(files: Path, ilostat: Path, out: Path, docs: Path) -> Path:
    reg = pd.concat([pd.read_csv(T.ROOT / "results" / f / "hypotheses.csv") for f in ("registered", "registered_india_nc")], ignore_index=True)
    found, scores, size = [], [], []
    for g in R.ORDER:
        df, sha256 = T.prepared(files, g)
        df["value"], df["year"] = pd.to_numeric(df["value"]), df["year"].astype(int)
        p = pd.read_csv(io.BytesIO(T.run_file(files, f"backtest/predictions_primary_{g}.csv")[0]), dtype={"place_id": str, "activity_id": str},
                        keep_default_na=False, na_values={c: [""] for c in ("label",)}, float_precision="round_trip")
        p = p.apply(lambda c: pd.to_numeric(c, errors="coerce") if c.name.startswith("score_") else c)
        c, h = int(p["cutoff"].iloc[0]), int(p["horizon"].iloc[0])
        first = c if g in T.CENSUS else c - int(T.settings("registered")["features"]["smooth_years"]) + 1
        j = jumps(df, first, c + h).assign(group=g)
        gone = p["activity_id"].isin(j["activity_id"])
        found.append(j)
        size.append({"group": g, "first": first, "last": c + h, "activities": df["activity_id"].nunique(), "with_a_jump": j["activity_id"].nunique(),
                     "candidates": len(p), "candidates_in_them": int(gone.sum()), "new_strengths": int(p["label"].sum()), "new_strengths_in_them": int(p[gone]["label"].sum())})
        scores.append(per_place(p[~gone].reset_index(drop=True), g))
        if g == JOBS:
            jobs, table = df, in_source(ilostat, df, sha256)
    found, size = pd.concat(found, ignore_index=True), pd.DataFrame(size)
    new = answers(pd.concat(scores, ignore_index=True), reg)
    k = ["hypothesis", "group", "method_a", "method_b"]
    num = ["n_places", "mean_a", "mean_b", "mean_diff", "ci_low", "ci_high", "p_value", "p_holm"]
    both = reg.rename(columns={"verdict": "answer"})[[*k, *num, "answer"]].merge(new[[*k, *num, "answer"]], on=k, suffixes=("", "_without_jumps"), validate="1:1")
    again = jobs_again(jobs)
    table = table.merge(moved(jobs), on=["place_id", "year"], how="left").rename(columns={"moved": "share_moved_to_another_industry"})
    # ---- tables, Indian groups apart (other licence)
    tabs = {"jumps.csv": found[["group", *[c for c in found.columns if c != "group"]]], "without_jumps.csv": both, "data_groups.csv": size}
    folders = {out: False, out.parent / (out.name + "_india_nc"): True}
    listed = []
    for folder, india in folders.items():
        folder.mkdir(parents=True, exist_ok=True)
        mine = {n: t[t["group"].map(R.is_india) == india] for n, t in tabs.items()}
        if not india:
            mine |= {"jobs_by_country_and_year.csv": table, "jobs_without_two_countries.csv": again}
        for n, t in mine.items():
            t.to_csv(folder / n, index=False)
        lic = ("CC BY-NC-SA 4.0 (non-commercial). Source data: Economic Census of India via SHRUG v2." if india else
               "CC BY 4.0. Source data: CEPII BACI (Etalab 2.0) and ILOSTAT (CC BY 4.0).")
        (folder / "README.md").write_text("\n".join([
            f"# Jumps in the source data{' (Indian groups)' if india else ''}", "", f"**Author:** {R.AUTHOR}", "", f"Licence: {lic}", "",
            "Not part of the registered plan; made after the results were known. Made by `tools/data_breaks.py`. In words: `docs/DATA_BREAKS.md`.", "",
            "| File | SHA-256 |", "|---|---|", *[f"| `{n}` | `{R.sha(folder / n)}` |" for n in mine]]) + "\n", encoding="utf-8")
        listed += [folder / n for n in mine]
    picture(source(ilostat), docs / "img" / "data_breaks.png")
    L = page(jobs, table, again, size, both, listed)
    (docs / "DATA_BREAKS.md").write_text("\n".join(L), encoding="utf-8")
    _pdf(docs, L, {"issue": ""}, False, name="DATA_BREAKS.pdf", title="Regional Opportunity Finder: jumps in the source data",
         widths={6: [12, 46, 22, 22, 40, 28], 5: [54, 26, 32, 32, 26]})
    return docs / "DATA_BREAKS.md"


def page(jobs, table, again, size, both, listed) -> list[str]:
    """The report in plain words. Every number comes from the tables."""
    code = {a[5:]: a for a in jobs["activity_id"].unique()}                                                     # '60' -> ISICJ60
    name = jobs.drop_duplicates("activity_id").set_index("activity_id")["activity_name"]
    iran = jobs[jobs["place_id"] == "IRN"].pivot_table(index="activity_id", columns="year", values="value")
    total = jobs.pivot_table(index="activity_id", columns="year", values="value", aggfunc="sum")
    at = table.set_index(["place_id", "year"])
    row = again.astype({"auc_A_density": object, "auc_B_ml": object}).set_index(["check", "left_out"])          # object: whole numbers stay whole
    own = own_change(jobs)
    all_, no_iran, no_two = (row.loc[("year_2012", x)] for x in ("none", "IRN", "IRN SVK"))
    r15, r15b = row.loc[("registered", "none")], row.loc[("registered", "IRN SVK")]
    sv, big = table[table["place_id"] == "SVK"].set_index("year"), iran[[2012, 2013]].max(axis=1) >= FACTOR * iran[[2012, 2013]].min(axis=1)
    much = sv[sv["not_classified_in_source"] > 0.1 * sv["jobs_in_source"]]
    fill = sv[sv["added_by_filling"] > 0.1]
    rest = table[~table["place_id"].isin(LEAVE_OUT)]
    judged = both[both["answer"].isin(JUDGED) & both["answer_without_jumps"].isin(JUDGED)]
    same = judged[judged["answer"] == judged["answer_without_jumps"]]
    yes = both[both["answer"] == "supported"]
    still = int((yes["answer_without_jumps"] == "supported").sum())
    L = ["# Jumps in the source data: what was found and what it changes", "", f"**Author:** {R.AUTHOR}", "",
         "**Use of AI assistance:** An AI assistant (Claude, by Anthropic) helped write code and text. The research idea, the study design and every key decision were made by the author.", "",
         "**Registered results:** [RESULTS.md](RESULTS.md)  ", "**Robustness checks:** [ROBUSTNESS.md](ROBUSTNESS.md)", "",
         "## In one minute", "",
         "- On 22 December 2026, while the robustness checks were read, an error was found in one data source. In the ILOSTAT job data, the numbers of Iran for 2008 to 2012 "
         "carry the codes of an older industry list.",
         f"- **No registered answer changes.** Countries by jobs had no usable answer in the registered test: only {r15['countries_with_a_score']} countries have a score, and a comparison needs 5. "
         f"Without the two countries with a problem (Iran and Slovakia) it is still {r15b['countries_with_a_score']}.",
         f"- **One robustness check cannot be used:** countries by jobs with main year 2012. Its {all_['new_strengths']} \"new industries\" fall to {no_two['new_strengths']} without the two countries.",
         f"- The same kind of jump was then looked for in all other data. **All {len(yes)} registered \"yes\" answers {'stay \"yes\"' if still == len(yes) else f'were tested again: {still} stay \"yes\"'}** "
         "when the products and industries that jump are left out.",
         "- This look is not part of the registered plan. It was made after the results were known.", "",
         "## The job data (ILOSTAT)", "", "### Iran: an older industry list, 2008 to 2012", "",
         "The table should use the industry list ISIC Rev.4 in every year. For Iran, the numbers of 2008 to 2012 fit the older list, ISIC Rev.3, where the same code means another industry:", "",
         "| Code | Name in the table (ISIC Rev.4) | Jobs in 2012 | Jobs in 2013 | Meaning in the older list (ISIC Rev.3) | That industry in 2013 |", "|---|---|---|---|---|---|"]
    by_no = {a[-2:]: i for a, i in code.items()}
    for no, old, now in IRAN:
        i = by_no[no]
        L.append(f"| {no} | {name[i]} | {iran.loc[i, 2012]:,.0f} | {iran.loc[i, 2013]:,.0f} | {old} | {sum(iran.loc[by_no[n], 2013] for n in now):,.0f} (code{'s' if len(now) > 1 else ''} {', '.join(now)}) |")
    j60, m75 = by_no["60"], by_no["75"]
    L += ["", "![Iran in the ILOSTAT table: the jobs of six industries move from one code to another code in 2013.](img/data_breaks.png)", "",
          "*Iran in the ILOSTAT table (CC BY 4.0). In 2013 the jobs of these six industries did not disappear: they moved to another code.*"]
    L += ["", f"- From 2012 to 2013, {int(big.sum())} of Iran's {int(iran[2013].notna().sum())} industries change by a factor of 2 or more.",
          f"- The registered rule fills an industry's missing years with its nearest reported year. For Iran, both lists were therefore counted: {million(at.loc[('IRN', 2012), 'jobs_in_table'])} jobs in 2012 instead of "
          f"{million(at.loc[('IRN', 2012), 'jobs_in_source'])}.",
          "- The study compares each country with the total of all 35 countries. In 2013 the total of code 60 falls from "
          f"{million(total.loc[j60, 2012])} to {million(total.loc[j60, 2013])} jobs, and code 75 from {million(total.loc[m75, 2012])} to {million(total.loc[m75, 2013])}. Other countries then look strong in these two "
          f"industries: {all_['in_codes_60_and_75']} of the {all_['new_strengths']} \"new industries\" with main year 2012 are codes 60 and 75. In these {len(own)} cases the share of the industry in the country's "
          f"own jobs changed by {100 * (own.median() - 1):+.0f}% (median), and it doubled in {'none' if own.max() < 2 else (own >= 2).sum()} of them.", "",
          "### Slovakia: jobs without an industry", "",
          f"- In {years(much.index)} the source puts {percent(much['not_classified_in_source'] / much['jobs_in_source'])} of Slovakia's jobs under \"not elsewhere classified\". "
          "In the other years this line is empty or close to zero.",
          f"- The registered rule filled the empty years of that line too ({years(fill.index)}). This added {percent(fill['added_by_filling'])} jobs that do not exist.", "",
          f"In the other {rest['place_id'].nunique()} countries, filling added {100 * rest['added_by_filling'].max():.0f}% or less in every year, and at most {100 * rest['share_moved_to_another_industry'].max():.0f}% "
          f"of a country's jobs moved to another industry within one year (Iran in 2013: {100 * at.loc[('IRN', 2013), 'share_moved_to_another_industry']:.0f}%, "
          f"Slovakia: up to {100 * sv['share_moved_to_another_industry'].max():.0f}%).", "",
          "### What it changes", "", "| Setting | Countries | Candidates | New industries that came true | Countries with a score |", "|---|---|---|---|---|"]
    for check, s in SETTING.items():
        for left, say in (("none", "all 35"), ("IRN SVK", "33, without Iran and Slovakia")):
            r = row.loc[(check, left)]
            L.append(f"| {s} | {say} | {r['candidates']:,} | {r['new_strengths']} | {r['countries_with_a_score']} |")
    L += ["", f"A comparison needs at least 5 countries with a score. Without Iran alone, main year 2012 has {no_iran['new_strengths']} new industries and {no_iran['countries_with_a_score']} countries with a score.", "",
          "The live page does not use the job data of countries. The data rule of the registered plan is not changed; the forward-looking lists for countries by jobs in the files of the registered run "
          "were made with these numbers and should not be used.", "",
          "## The same look at the other data", "",
          "A jump: the share of a product or industry in the total changes by a factor of 2 or more from one year (or census) to the next. Real events can do this too (for example face masks in 2020), and "
          "so can a new version of the product codes. The comparisons were made again without all of them, from the saved scores of the registered run. The AI models were not asked again.", "",
          "| Data group | Years | Products or industries with a jump | Candidates in them | New strengths in them |", "|---|---|---|---|---|"]
    for _, s in size.iterrows():
        L.append(f"| {R.GROUP[s['group']]} | {s['first']} to {s['last']} | {s['with_a_jump']} of {s['activities']:,} | {s['candidates_in_them']:,} of {s['candidates']:,} | {s['new_strengths_in_them']:,} of {s['new_strengths']:,} |")
    L += ["", "| Question | Data group | Registered test | Without the jumps |", "|---|---|---|---|"]
    for _, r in both.assign(o=both["group"].map(R.ORDER.index)).sort_values(["hypothesis", "o", "method_b"]).iterrows():
        cells = [f"{SAY.get(r['answer' + x], r['answer' + x])}" + ("" if pd.isna(r["mean_diff" + x]) else f", {R.signed(r['mean_diff' + x], 4 if abs(r['mean_diff' + x]) < 0.0005 else 3)} "
                 f"({R.signed(r['ci_low' + x], 4 if abs(r['mean_diff' + x]) < 0.0005 else 3)} to {R.signed(r['ci_high' + x], 4 if abs(r['mean_diff' + x]) < 0.0005 else 3)})") for x in ("", "_without_jumps")]
        L.append(f"| {r['hypothesis']}: {R.SHORT[r['method_b']]} against {R.SHORT[r['method_a']]} | {R.GROUP[r['group']]} | " + " | ".join(cells) + " |")
    other = judged[judged["answer"] != judged["answer_without_jumps"]]
    L += ["", f"**{len(same)} of the {len(judged)} answers that could be judged both times are the same.**" + (" Changed:" if len(other) else "")] + ([""] if len(other) else [])
    L += [f"- {R.GROUP[r['group']]}, {r['hypothesis']} ({R.SHORT[r['method_b']]} against {R.SHORT[r['method_a']]}): {SAY[r['answer_without_jumps']]}, {R.signed(r['mean_diff_without_jumps'])} "
          f"(Holm p = {r['p_holm_without_jumps']:.2g}). Registered test: {SAY[r['answer']]}, {R.signed(r['mean_diff'])}." for _, r in other.iterrows()]
    L += ["", "The rule is the registered one: \"yes\" needs a p-value below 0.05 after Holm's correction for all comparisons and a positive difference. In brackets: the 95% range.", "",
          "## Files and fingerprints", "", "| File | SHA-256 |", "|---|---|", *[f"| `results/{f.parent.name}/{f.name}` | `{R.sha(f)}` |" for f in listed], "",
          "Licence of this report: CC BY 4.0; numbers of the Indian groups: CC BY-NC-SA 4.0 (source: SHRUG v2).", ""]
    return L


JUDGED = ["supported", "not supported (no clear difference)", "not supported (clear difference the other way)"]
SAY = {"supported": "**yes**", "not supported (no clear difference)": "no clear difference", "not supported (clear difference the other way)": "no, clearly lower",
       "uninformative (a known-answer check failed)": "uninformative", "not tested (too few places with a score)": "not testable"}


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--run-files", required=True, type=Path)
    ap.add_argument("--ilostat", type=Path, help="default: the files of the registered run, DIR/inputs/ilostat")
    ap.add_argument("--out", type=Path, default=T.ROOT / "results" / "data_breaks")
    ap.add_argument("--docs", type=Path, default=T.ROOT / "docs")
    a = ap.parse_args()
    print(write(a.run_files, a.ilostat or a.run_files / "inputs" / "ilostat", a.out, a.docs))
