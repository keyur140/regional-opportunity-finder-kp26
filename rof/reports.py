# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""Long plain-language written reports: world, continent, country and Indian state."""
from __future__ import annotations

import datetime as _dt
import re
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import markdown as md  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

from . import __version__  # noqa: E402
from .authorship import LICENSE_LINE, author_block_md, how_to_cite  # noqa: E402
from .guide import glossary_md  # noqa: E402
from .opportunities import llm_plan, money, template_plan, warning_line  # noqa: E402

CSS = """body{font-family:Georgia,'Times New Roman',serif;max-width:900px;margin:2rem auto;padding:0 1rem;line-height:1.55;color:#1d1d1d}
h1,h2,h3{font-family:Helvetica,Arial,sans-serif;color:#1f3a5f}table{border-collapse:collapse;width:100%;font-size:.9rem;margin:.6rem 0}
th,td{border:1px solid #c9d1dc;padding:4px 6px;text-align:left;vertical-align:top}th{background:#e8eef6}
.demo{background:#fff3cd;border:1px solid #e0b100;padding:.6rem 1rem;font-weight:bold}img{max-width:100%}
code{font-size:.8rem;word-break:break-all}"""

COLORS = {"R_random": "#c4c4c4", "A_density": "#7a8ca5", "B1_logit": "#9bbbe0", "B2_forest": "#5b8fc7",
          "B_ml": "#2f6db5", "C_llm_checked": "#d9822b"}
LABELS = {"R_random": "R: random (floor)", "A_density": "A: classic formula", "B1_logit": "B1: logistic regression",
          "B2_forest": "B2: random forest", "B_ml": "B: gradient boosting", "C_llm_checked": "C: AI with checked numbers"}


def label(m: str) -> str:
    if m in LABELS:
        return LABELS[m]
    if m.startswith("C_"):
        return f"C: AI with checked numbers ({m[2:]})"
    return m


def color(m: str) -> str:
    return COLORS.get(m) or ("#d9822b" if m.endswith(("qwen2.5-7b-instruct",)) else "#b5527a" if m.startswith("C_") else "#333333")


OUT_WORDS = {"exports": "export products", "employment": "industries (by jobs)"}


def slug(s: str) -> str:
    return re.sub(r"[^A-Za-z0-9]+", "-", str(s)).strip("-").lower()


def write_md_html(path_md: Path, text: str, title: str):
    path_md.parent.mkdir(parents=True, exist_ok=True)
    path_md.write_text(text)
    html = md.markdown(text, extensions=["tables"])
    path_md.with_suffix(".html").write_text(
        f"<!doctype html><html><head><meta charset='utf-8'><title>{title}</title><style>{CSS}</style></head><body>{html}</body></html>")


def _table(df: pd.DataFrame) -> str:
    if df.empty:
        return "_No data._\n"
    cols = list(df.columns)
    lines = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    for _, r in df.iterrows():
        lines.append("| " + " | ".join(str(r[c]) for c in cols) + " |")
    return "\n".join(lines) + "\n"


def _fmt(v, nd=2):
    return "n/a" if v is None or (isinstance(v, float) and np.isnan(v)) else f"{v:.{nd}f}"


class ReportWriter:
    def __init__(self, run_dir: Path, cfg: dict, results: pd.DataFrame, comparisons: pd.DataFrame,
                 opps: pd.DataFrame, strengths: pd.DataFrame, client, manifest, synthetic: bool,
                 exclusions: pd.DataFrame | None = None, policy=None):
        self.dir = run_dir / "reports"
        self.fig = self.dir / "figures"
        self.fig.mkdir(parents=True, exist_ok=True)
        self.cfg, self.res, self.cmp, self.opps, self.str = cfg, results, comparisons, opps, strengths
        self.client, self.manifest, self.synthetic = client, manifest, synthetic
        self.run_id = run_dir.name
        self.primary = int(cfg["backtest"]["primary_cutoff"])
        # each group's preregistered main year (2015 for yearly data, 2005 for census data)
        self._prim = (self.res["is_primary"].astype(bool) if "is_primary" in self.res
                      else self.res["cutoff"] == self.primary) if len(self.res) else pd.Series(dtype=bool)
        self.plan_audit = []
        self.excl = exclusions if exclusions is not None else pd.DataFrame(
            columns=["group", "place_id", "activity_id", "rank_if_shown", "would_be_in_top_n", "safety_rule", "safety_label"])
        self.policy = policy

    # ---------- shared pieces ----------
    def header(self, title: str, question: str) -> str:
        demo = ("<div class='demo'>DEMO DATA: these results come from synthetic (made-up) data used to test the "
                "software. They say nothing about real places.</div>\n\n") if self.synthetic else ""
        if self.cfg.get("run_type", "confirmatory") == "exploratory":
            demo += ("<div class='demo'>EXPLORATORY RUN made before the study was registered: only early years were "
                     "tested. These results guide the plan; they are not the study's confirmatory results.</div>\n\n")
        return (f"# {title}\n\n{demo}{author_block_md()}\n\n"
                f"Run: `{self.run_id}` · Software version {__version__} · Written {_dt.date.today().isoformat()}\n\n"
                f"## The question this report answers\n\n{question}\n\n")

    def footer(self) -> str:
        return (f"\n## How to cite\n\n{how_to_cite(__version__)}\n\n"
                + LICENSE_LINE
                + (f" {self.cfg['report']['extra_licence_note']}" if self.cfg["report"].get("extra_licence_note") else "") + "\n")

    def track_record(self, group: str) -> dict | None:
        r = self.res[(self.res["group"] == group) & (self._prim)]
        if r.empty:
            r = self.res[self.res["group"] == group]
        if r.empty:
            return None
        cs = sorted(m for m in set(r["method"]) if m.startswith("C_"))
        best = cs[0] if cs else "B_ml"
        rr = r[r["method"] == best]
        if rr["p_at_10"].isna().all():
            rr = r[r["method"] == "A_density"]
        return {"p_at_10": float(rr["p_at_10"].mean()), "auc": float(rr["auc"].mean()), "method": best}

    # ---------- figures ----------
    def fig_history(self, group: str) -> str | None:
        r = self.res[self.res["group"] == group]
        if r.empty:
            return None
        fig, axes = plt.subplots(1, 2, figsize=(10, 3.6))
        for ax, metric, lab in [(axes[0], "auc", "AUC (0.5 = guessing, 1 = perfect)"), (axes[1], "p_at_10", "Share of top 10 that came true")]:
            m = r.groupby(["cutoff", "method"])[metric].mean().unstack()
            for col in m.columns:
                ax.plot(m.index, m[col], marker="o", ms=3, label=label(col), color=color(col))
            ax.axvline(self.primary, color="#999", ls="--", lw=1)
            ax.set_title(lab, fontsize=10)
            ax.set_xlabel("'Today' year in the history test")
            ax.grid(alpha=.3)
        axes[0].legend(fontsize=8)
        fig.tight_layout()
        p = self.fig / f"history_{group}.png"
        fig.savefig(p, dpi=130)
        plt.close(fig)
        return f"figures/{p.name}"

    def fig_place(self, group: str, pid: str, sub: pd.DataFrame) -> str:
        fig, ax = plt.subplots(figsize=(8, 0.35 * len(sub) + 1))
        vals = sub["ml_prob"].fillna(sub["density"]).to_numpy()[::-1] * 100
        ax.barh([str(n)[:45] for n in sub["activity_name"]][::-1], vals, color="#2f6db5")
        ax.set_xlabel("Chance of becoming strong (%)" if sub["ml_prob"].notna().any() else "Relatedness (x100)")
        ax.grid(axis="x", alpha=.3)
        fig.tight_layout()
        p = self.fig / f"top_{group}_{slug(pid)}.png"
        fig.savefig(p, dpi=120)
        plt.close(fig)
        return f"../figures/{p.name}"

    # ---------- place report ----------
    def place_report(self, pid: str) -> Path:
        o = self.opps[self.opps["place_id"] == pid]
        name = o["place_name"].iloc[0]
        level = "state" if o["group"].iloc[0].endswith("state") else "country"
        q = (f"Which new {', and which new '.join(OUT_WORDS[g.split('_')[0]] for g in sorted(o['group'].unique()))} can "
             f"**{name}** most likely grow into a strong position in the next few years, why, and what are the first steps?")
        txt = self.header(f"Opportunity report: {name}", q)
        parent = o["parent_id"].iloc[0]
        where = f"state of {parent}, " if level == "state" else ""
        txt += f"**Where:** {name} · {where}continent {o['continent'].iloc[0]} · data up to {int(o['data_year'].max())}\n\n"
        short = []
        for grp, sub in o.groupby("group"):
            top3 = ", ".join(sub.sort_values("rank")["activity_name"].head(3))
            short.append(f"For {OUT_WORDS[grp.split('_')[0]]}, the strongest openings are {top3}.")
        txt += "## Short answer\n\n" + " ".join(short) + " Details, reasons and first steps follow.\n\n"
        txt += self.at_a_glance(pid, o)
        txt += ("**Contents:** at a glance · where the place stands today · top opportunities · plans · "
                "safety and transparency · how much to trust this · limits · words used · how to cite\n\n")
        for grp, sub in o.groupby("group"):
            outcome = grp.split("_")[0]
            unit = "employees" if outcome == "employment" else "usd"
            sub = sub.sort_values("rank")
            st = self.str[(self.str["group"] == grp) & (self.str["place_id"] == pid)].sort_values("rank")
            txt += f"## {OUT_WORDS[outcome].capitalize()}\n\n### Where {name} stands today\n\n"
            if not st.empty:
                eci = st["eci"].iloc[0]
                txt += (f"{name} is strong (RCA of 1 or more) in {int(st['diversity'].iloc[0])} activities. "
                        f"Total size: {money(st['total_value'].iloc[0], unit)}. Economic complexity (ECI): {_fmt(eci)} "
                        "(above 0 means more complex than the average place in this group).\n\n")
                t = st[["rank", "activity_name", "rca"]].copy()
                t["value"] = st["value_now"].map(lambda v: money(v, unit))
                t["rca"] = t["rca"].map(lambda v: f"{v:.2f}")
                txt += "Current top strengths:\n\n" + _table(t.rename(columns={"activity_name": "activity", "rca": "strength (RCA)"}))
            txt += "\n### Top opportunities\n\n"
            t = pd.DataFrame({"rank": sub["rank"], "activity": sub["activity_name"],
                              "chance %": sub["ml_prob"].map(lambda v: _fmt(v * 100, 1) if v == v else "n/a"),
                              "relatedness": sub["density"].map(_fmt), "world growth %/yr": sub["growth_pct_per_year"].map(lambda v: _fmt(v, 1)),
                              "complexity": sub["pci"].map(_fmt),
                              "warning": sub.apply(lambda r: f"⚠ {r['safety_label']}" if int(r.get("safety_level", 3)) == 2 else "", axis=1)})
            txt += _table(t)
            txt += f"\n![Top opportunities]({self.fig_place(grp, pid, sub)})\n\n### Plans\n\n"
            tr = self.track_record(grp)
            for _, r in sub.iterrows():
                base = template_plan(r, outcome, tr)
                text, audit = llm_plan(self.client, r, outcome, base) if int(r["rank"]) <= int(self.cfg["report"].get("llm_plans_top", 3)) else (base, {"status": "template"})
                self.plan_audit.append({"group": grp, "place_id": pid, "activity_id": r["activity_id"], **audit})
                tag = "AI-written, all numbers checked" if audit["status"] == "llm_checked" else "written from checked facts by template"
                warn = warning_line(r)
                txt += f"{text}\n\n" + (f"{warn}\n\n" if warn else "") + f"_({tag}; fact fingerprint `{r['fact_sha256'][:16]}…`)_\n\n"
            txt += self.safety_note(grp, pid, sub)
            txt += "### How much to trust this\n\n"
            if tr:
                txt += (f"In the history test for this group (method {label(tr['method'])}), "
                        f"about {tr['p_at_10'] * 100:.0f}% of top-10 suggestions came true, and the AUC was {tr['auc']:.2f} "
                        "(0.5 is guessing, 1.0 is perfect). See the world report for full results.\n\n")
            else:
                txt += "No history test results are available for this group yet.\n\n"
        txt += ("## Limits\n\nThese are chances, not promises. The tool sees only the data, not politics, land, "
                "power supply, laws or local knowledge. Use it as a first screen, then check locally. "
                "It must not be used to plan harm to people. Check every opportunity for labour conditions, "
                "environmental harm and effects on local communities before acting.\n\n")
        txt += glossary_md() + "\n"
        txt += "## Data fingerprints\n\nEvery row of numbers above has a SHA-256 fingerprint in `forecast/opportunities.csv` (column `fact_sha256`). The run manifest lists the fingerprints of all inputs and outputs.\n"
        txt += self.footer()
        folder = "india_states" if level == "state" else "countries"
        p = self.dir / folder / f"{slug(pid)}.md"
        write_md_html(p, txt, f"Opportunity report: {name}")
        return p

    def at_a_glance(self, pid: str, o: pd.DataFrame) -> str:
        rows = []
        for grp, sub in o.groupby("group"):
            sub = sub.sort_values("rank")
            top3 = "; ".join(f"{r['activity_name']}" + (" ⚠" if int(r.get("safety_level", 3)) == 2 else "")
                             for _, r in sub.head(3).iterrows())
            first = sub.iloc[0]
            x = self.excl[(self.excl["group"] == grp) & (self.excl["place_id"] == pid)]
            tr = self.track_record(grp)
            rows.append({"looking at": OUT_WORDS[grp.split("_")[0]], "top 3 opportunities": top3,
                         "chance of no. 1": _fmt(first["ml_prob"] * 100, 1) + "%" if first["ml_prob"] == first["ml_prob"] else "n/a",
                         "with warning": int((sub.get("safety_level", pd.Series(dtype=int)) == 2).sum()),
                         "held back": int(x["would_be_in_top_n"].astype(bool).sum()),
                         "past top-10 hit rate": f"{tr['p_at_10'] * 100:.0f}%" if tr else "n/a"})
        return ("## At a glance\n\n" + _table(pd.DataFrame(rows)) +
                "\n⚠ = shown with a safety warning (rank unchanged). 'Held back' = weapons or explosives never recommended "
                "(logged). 'Past top-10 hit rate' = how often top-10 picks came true in the history test.\n\n")

    # ---------- safety and transparency ----------
    def safety_note(self, grp: str, pid: str, sub: pd.DataFrame) -> str:
        x = self.excl[(self.excl["group"] == grp) & (self.excl["place_id"] == pid)]
        x_top = x[x["would_be_in_top_n"].astype(bool)]
        n_warn = int((sub.get("safety_level", pd.Series(dtype=int)) == 2).sum())
        txt = "### Safety and transparency\n\n"
        txt += (f"{n_warn} of the opportunities above carry a safety warning; their rank is unchanged. "
                if n_warn else "None of the opportunities above carries a safety warning. ")
        if len(x_top):
            items = "; ".join(f"{r['safety_label']} (`{r['activity_id']}`, would have been rank {int(r['rank_if_shown'])}, rule {r['safety_rule']})"
                              for _, r in x_top.iterrows())
            txt += (f"{len(x_top)} activity was held back from this list by the safety policy (level 1, never recommended): {items}. "
                    if len(x_top) == 1 else
                    f"{len(x_top)} activities were held back from this list by the safety policy (level 1, never recommended): {items}. ")
            txt += "The ranks shown are renumbered without them, so the list stays full length.\n\n"
        else:
            txt += "Nothing was held back from this list by the safety policy.\n\n"
        txt += "All held-back items, with their scores, are in `forecast/safety_exclusions_log.csv`.\n\n"
        return txt

    def safety_section(self) -> str:
        txt = ("## Safety policy and transparency\n\n"
               "One rule: hold back only what a public growth tool must never promote, show everything else at its true "
               "rank with a warning when it carries risk, and never hide anything from the science. The history test and "
               "all statistics above use every product and industry; the policy only changes what is shown as a recommendation.\n\n")
        if self.policy is not None and self.policy.rules:
            t = pd.DataFrame([{"rule": r["id"], "level": r["level"], "what": r.get("label", ""),
                               "codes": ", ".join(map(str, r.get("codes") or [])) or "(none yet)", "source": r.get("source", "")}
                              for r in self.policy.rules])
            txt += f"Policy version {self.policy.version}. Status: {self.policy.status}\n\n" + _table(t) + "\n"
        n1 = int(len(self.excl))
        n1_top = int(self.excl["would_be_in_top_n"].astype(bool).sum()) if n1 else 0
        n2 = int((self.opps.get("safety_level", pd.Series(dtype=int)) == 2).sum())
        txt += (f"In this run, {n1} candidate activities across all places matched level 1; {n1_top} of them would have "
                f"been in a place's top {int(self.cfg['report'].get('top_n', 10))} and were held back. {n2} shown "
                "opportunities carry a level 2 warning. Logs: `forecast/safety_exclusions_log.csv`, "
                "`forecast/safety_warnings_log.csv`; policy copy: `safety_policy_used.yaml`.\n\n")
        return txt

    # ---------- group summaries ----------
    def area_report(self, title: str, places: pd.DataFrame, fname: str, question: str) -> Path:
        txt = self.header(title, question)
        for grp, sub in places.groupby("group"):
            outcome = grp.split("_")[0]
            unit = "employees" if outcome == "employment" else "usd"
            st = self.str[(self.str["group"] == grp) & (self.str["place_id"].isin(sub["place_id"]))]
            summ = st.groupby("place_id").agg(eci=("eci", "first"), diversity=("diversity", "first"), total=("total_value", "first")).reset_index()
            first = sub[sub["rank"] == 1].set_index("place_id")
            summ["place"] = summ["place_id"].map(sub.drop_duplicates("place_id").set_index("place_id")["place_name"])
            first_label = first["activity_name"] + first.get("safety_level", pd.Series(3, index=first.index)).map(
                lambda v: " (⚠ warning)" if int(v) == 2 else "")
            summ["top opportunity"] = summ["place_id"].map(first_label)
            summ = summ.sort_values("eci", ascending=False)
            summ["eci"] = summ["eci"].map(_fmt)
            summ["total"] = summ["total"].map(lambda v: money(v, unit))
            txt += f"## {OUT_WORDS[outcome].capitalize()}\n\n### Places ranked by economic complexity\n\n"
            txt += _table(summ[["place", "eci", "diversity", "total", "top opportunity"]])
            common = sub.groupby("activity_name").size().sort_values(ascending=False).head(10)
            txt += "\n### Opportunities that appear for many places here\n\nThese could suit shared regional programmes (training, transport, trade deals):\n\n"
            txt += _table(pd.DataFrame({"activity": common.index, "number of places with it in their top 10": common.values}))
            txt += "\n"
        txt += self.footer()
        p = self.dir / fname
        write_md_html(p, txt, title)
        return p

    def world_report(self, place_links: dict) -> Path:
        q = ("Can an AI that is only allowed to use checked numbers predict which new products and industries "
             "countries and Indian states will grow into, better than the classic relatedness formula and a "
             "machine learning model? And what are the best opportunities for each place today?")
        txt = self.header("World report and study results", q)
        txt += ("_Start with `READ_ME_FIRST.html` in the run folder for results at a glance, where every file is, and "
                "what every column means (`DATA_DICTIONARY.md`)._\n\n")
        txt += ("## How the test works\n\nFor every year from the start of the data, we pretend it is 'today', "
                "use only data up to that year, and predict which activities each place will become strong in "
                f"(RCA of 1 or more) within {self.cfg['backtest']['horizon']} years. Then we check against what really happened. "
                f"The main (preregistered) year is {self.primary}.\n\n")
        txt += "Methods: " + "; ".join(LABELS.values()) + ". The preregistered comparisons are A vs B, and B vs C and A vs C for each language model; the others are reference points.\n\n"
        for grp in sorted(self.res["group"].unique()):
            txt += f"## Results: {grp.replace('_', ' ')}\n\n"
            f = self.fig_history(grp)
            if f:
                txt += f"![History test]({f})\n\n"
            prim = self.res[(self.res["group"] == grp) & (self._prim)]
            pooled = prim.empty
            if pooled:
                prim = self.res[self.res["group"] == grp]
            if not prim.empty:
                t = prim.groupby("method")[["auc", "ap", "p_at_10"]].mean().reindex([m for m in LABELS if m in set(prim["method"])] + sorted(m for m in set(prim["method"]) if m.startswith("C_"))).reset_index()
                t["method"] = t["method"].map(label)
                for c in ["auc", "ap", "p_at_10"]:
                    t[c] = t[c].map(_fmt)
                txt += ((f"Average over places and every tested year ({', '.join(str(int(y)) for y in sorted(prim['cutoff'].unique()))}):\n\n"
                         if pooled else f"Average over places, main year {self.primary}:\n\n") + _table(t))
            c = self.cmp[(self.cmp["group"] == grp)] if not self.cmp.empty else self.cmp
            if not c.empty:
                c = c[c["analysis"] == ("pooled_all_cutoffs" if pooled else "primary")].copy()
                c["comparison"] = c["method_b"].map(label) + " minus " + c["method_a"].map(label)
                c["difference (95% CI)"] = c.apply(lambda r: f"{r['mean_diff']:+.3f} ({r['ci_low']:+.3f} to {r['ci_high']:+.3f})", axis=1)
                c["p (Holm)"] = c["p_holm"].map(lambda v: f"{v:.4f}")
                c["checks"] = c.get("gate_status", pd.Series("passed", index=c.index)).map(lambda v: "passed" if v == "passed" else "FAILED: uninformative")
                txt += "\nPaired tests over places (preregistered):\n\n" + _table(c[["metric", "comparison", "n_places", "difference (95% CI)", "p (Holm)", "checks"]])
                txt += "\nA positive difference means the second method did better. If the confidence interval includes 0, we cannot say it is better.\n\n"
        txt += self.checks_section()
        txt += self.safety_section()
        txt += glossary_md() + "\n"
        txt += "## Reports by area\n\n"
        for name, link in place_links.items():
            txt += f"- [{name}]({link})\n"
        txt += self.footer()
        p = self.dir / "world.md"
        write_md_html(p, txt, "World report and study results")
        return p

    def checks_section(self) -> str:
        p = self.dir.parent / "checks" / "known_answer_checks.csv"
        if not p.exists():
            return ""
        try:
            ch = pd.read_csv(p)
        except pd.errors.EmptyDataError:
            return ""
        bad = ch[~ch["passed"].astype(bool)]
        t = ("## Known-answer checks\n\nBefore any result is read, every scorer is tested on cases where the right answer is "
             "known: invented outcomes with a planted signal (it must be found), shuffled outcomes (the score must fall to "
             "chance, 0.5), flat scores, and, for the AI, small made-up tasks with one obviously best answer. A run without "
             "errors does not prove a scorer works; these checks do. ")
        t += (f"**All {len(ch)} checks passed.**\n\n" if bad.empty else
              f"**{len(bad)} of {len(ch)} checks FAILED.** The affected methods are still reported, marked uninformative, "
              "and are not replaced:\n\n" + _table(bad[["gate", "group", "method", "what", "measured", "expected"]]) + "\n")
        return t + "Full table: `checks/known_answer_checks.md`.\n\n"

    def write_all(self) -> dict:
        links = {}
        all_places = self.opps.drop_duplicates("place_id")
        max_places = int(self.cfg["report"].get("max_place_reports", 100_000))
        levels = self.cfg["report"].get("place_report_levels")
        if levels:
            all_places = all_places[all_places["group"].str.rsplit("_", n=1).str[-1].isin(levels)]
        for i, (_, r) in enumerate(all_places.iterrows()):
            if i >= max_places:
                break
            self.place_report(r["place_id"])
        countries = self.opps[self.opps["group"].str.endswith("country")]
        for cont in sorted(countries["continent"].unique()):
            p = self.area_report(f"Continent report: {cont}", countries[countries["continent"] == cont],
                                 f"continents/{slug(cont)}.md",
                                 f"Which countries in {cont} are most developed in what they make, and which new products and industries could each one grow next?")
            links[f"Continent: {cont}"] = f"continents/{p.with_suffix('.html').name}"
        states = self.opps[self.opps["group"].str.endswith("state")]
        if not states.empty:
            p = self.area_report("India: state report", states, "india_states/_india_overview.md",
                                 "Which Indian states are most developed in what they make, and which new products and industries could each state grow next?")
            links["India: all states"] = f"india_states/{p.with_suffix('.html').name}"
        links["Country reports folder"] = "countries/"
        self.world_report(links)
        pd.DataFrame(self.plan_audit).to_csv(self.dir / "plan_audit.csv", index=False)
        return links
