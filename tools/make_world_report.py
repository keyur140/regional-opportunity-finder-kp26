# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""Writes the world report for one sealed live issue: text, charts and a PDF.

    python tools/make_world_report.py --issue-dir live/practice/2026-Q4

Writes <issue-dir>/report/: WORLD_REPORT.md, WORLD_REPORT.pdf, img/*.png, REPORT_SHA256SUMS.txt.
Every number is counted from the sealed issue files. Nothing is forecast here.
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
import matplotlib.ticker  # noqa: E402
import pandas as pd  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from display_names import continent, most_common, place, product, text  # noqa: E402

from rof.authorship import AI_ASSISTANCE, AUTHOR_NAME, AUTHOR_NOTE, AUTHOR_ORCID, AUTHOR_WITH_LAB, LAB_NOTE  # noqa: E402
from rof.reports import label as method_name  # noqa: E402

BLUE, ORANGE, AQUA, YELLOW, MAGENTA, GREEN, VIOLET = "#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2"
NAMES = "https://github.com/keyur140/regional-opportunity-finder-kp26/blob/main/docs/PRODUCT_NAMES.md"
CONT_COL = dict(zip(["Africa", "Asia", "Europe", "North America", "Oceania", "South America"], [BLUE, ORANGE, AQUA, YELLOW, MAGENTA, GREEN]))
INK, MUTED = "#1f1f1f", "#5f6670"


def _frame(ax):
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#c9ced6")
    ax.tick_params(colors=MUTED, length=0)


def _barh(labels, values, color, title, sub, xlabel, path, fmt="{:.0f}", legend=None):
    import textwrap
    from matplotlib.patches import Patch

    sub = textwrap.fill(sub, 105)
    top = 0.95 + 0.22 * sub.count("\n") + (0.35 if legend else 0)
    h = 0.42 * len(labels) + 1.1 + top
    fig, ax = plt.subplots(figsize=(9, h), dpi=160)
    ax.barh(range(len(labels))[::-1], values, height=0.6, color=color)
    ax.set_yticks(range(len(labels))[::-1], [text(x) for x in labels], color=INK, fontsize=10)
    for i, v in zip(range(len(labels))[::-1], values):
        ax.text(v, i, " " + fmt.format(v), va="center", color=INK, fontsize=10)
    ax.set_xlim(0, max(values) * 1.12)
    ax.set_xlabel(xlabel, color=MUTED)
    fig.text(0.012, 1 - 0.28 / h, title, ha="left", va="top", fontsize=13, fontweight="bold", color=INK)
    fig.text(0.012, 1 - 0.62 / h, sub, ha="left", va="top", fontsize=9.5, color=MUTED)
    _frame(ax)
    if legend:
        fig.legend(handles=[Patch(color=c, label=k) for k, c in legend.items()], loc="upper left", bbox_to_anchor=(0.005, 1 - (top - 0.42) / h),
                   ncol=len(legend), frameon=False, fontsize=9, labelcolor=INK, handlelength=1.2, columnspacing=1.4)
    fig.tight_layout(rect=(0, 0, 1, 1 - top / h))
    fig.savefig(path)
    plt.close(fig)


def _md_table(df):
    cols = list(df.columns)
    out = ["| " + " | ".join(cols) + " |", "|" + "|".join("---" for _ in cols) + "|"]
    out += ["| " + " | ".join(str(v).replace("|", "/").replace("\n", " ") for v in r) + " |" for r in df.itertuples(index=False)]
    return "\n".join(out)


def _pct(v):
    return "" if pd.isna(v) else f"{100 * v:.1f}%"


def _top3_table(opp, stg, name_col="Place", longest=50):
    """One row per place: its three highest-ranked opportunities and its largest strength."""
    rows = []
    s1 = {r.place_id: product(r.activity_name, r.activity_id, longest) for r in stg[stg["rank"] == 1].itertuples()} if stg is not None else {}
    for pid, g in opp[opp["rank"] <= 3].sort_values(["place_name", "rank"]).groupby("place_id", sort=False):
        g = g.sort_values("rank")
        cells = [f"{product(r.activity_name, r.activity_id, longest)}: {_pct(r.ml_prob)}" + (" ⚠" if r.safety_level == 2 else "") for r in g.itertuples()]
        cells += [""] * (3 - len(cells))
        rows.append((g.place_name.iloc[0], *cells, s1.get(pid, "")))
    rows.sort(key=lambda r: str(r[0]))
    return pd.DataFrame(rows, columns=[name_col, "Rank 1 (chance)", "Rank 2 (chance)", "Rank 3 (chance)", "Largest strength"])


def main() -> int:
    import re as _re

    ap = argparse.ArgumentParser()
    ap.add_argument("--issue-dir", required=True)
    ap.add_argument("--note", default="", help="a sentence under the title, for example why the report was made again")
    a = ap.parse_args()
    d = Path(a.issue_dir)
    man = json.loads((d / "ISSUE_MANIFEST.json").read_text())
    root = _re.search(r"[0-9a-f]{64}", (d / "ISSUE_ROOT.txt").read_text()).group(0)
    out = d / "report"
    (out / "img").mkdir(parents=True, exist_ok=True)
    practice = "PRACTICE" in man["kind"]
    hz = man["horizon_years"]
    opp = pd.read_csv(d / "countries" / "opportunities.csv")
    opp["place_name"] = opp.place_name.map(place)
    opp["continent"] = [continent(p, c) for p, c in zip(opp.place_id, opp.continent)]
    stg = pd.read_csv(d / "countries" / "strengths.csv")
    top3 = opp[opp["rank"] <= 3]
    top1 = opp[opp["rank"] == 1]
    n_c = opp.place_id.nunique()
    year = int(opp.data_year.max())
    n_act = opp.activity_id.nunique()
    warn = opp[opp.safety_level == 2]

    most = most_common(top3, 12)
    common = [(product(name, i, 46), n) for name, i, n in most]
    _barh([k for k, _ in common], [n for _, n in common], BLUE, "Most common top-3 opportunities, all countries",
          f"Number of countries (of {n_c}) where the product is ranked 1 to 3. HS: official customs code. Trade data up to {year}.",
          "countries", out / "img" / "world_common_top3.png")

    cont = top1.groupby("continent").agg(countries=("place_id", "nunique"), median_top1=("ml_prob", "median")).sort_values("median_top1", ascending=False)
    _barh(list(cont.index), [100 * v for v in cont.median_top1], [CONT_COL.get(c, VIOLET) for c in cont.index],
          "Estimated chance of the rank-1 opportunity, by continent",
          "Median over the countries of each continent, model B (gradient boosting). An estimate, not a promise.",
          "median chance, %", out / "img" / "continent_top1_chance.png", "{:.1f}%")

    best = opp.sort_values("ml_prob", ascending=False).head(12)
    _barh([f"{r.place_name}: {product(r.activity_name, r.activity_id, 40)}" for r in best.itertuples()], [100 * v for v in best.ml_prob],
          [CONT_COL.get(c, VIOLET) for c in best.continent], "Highest estimated chances in this issue",
          f"Country and activity pairs with the highest model chance of becoming a new strength in {hz} years.",
          "chance, %", out / "img" / "highest_chances.png", "{:.1f}%",
          legend={c: CONT_COL.get(c, VIOLET) for c in dict.fromkeys(best.continent)})

    # how sure is the model: spread of the rank-1 chance over countries
    fig, ax = plt.subplots(figsize=(9, 3.6), dpi=160)
    edges = [i / 20 for i in range(0, 21)]
    ax.hist(top1.ml_prob, bins=edges, color=BLUE, edgecolor="white", linewidth=2)
    med = float(top1.ml_prob.median())
    ax.axvline(med, color=INK, linewidth=1)
    ax.set_ylim(0, ax.get_ylim()[1] * 1.1)                       # room for the label above the bars
    ax.text(med, ax.get_ylim()[1] * 0.99, f"  median {100 * med:.1f}%", color=INK, fontsize=10, va="top")
    ax.set_xlim(0, max(0.5, float(top1.ml_prob.max()) + 0.05))
    ax.xaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1.0, decimals=0))
    ax.set_xlabel("estimated chance of the rank-1 opportunity", color=MUTED)
    ax.set_ylabel("countries", color=MUTED)
    ax.set_title(f"How sure is the model? Chance of the rank-1 opportunity in each of {n_c} countries", loc="left", fontsize=13, fontweight="bold", color=INK, pad=12)
    _frame(ax)
    fig.tight_layout()
    fig.savefig(out / "img" / "top1_chance_spread.png")
    plt.close(fig)

    L = []
    w = L.append
    w(f"# World report, issue {man['issue']}" + (" (PRACTICE)" if practice else ""))
    w("")
    w(f"**{AUTHOR_WITH_LAB}**  \nORCID: {AUTHOR_ORCID}  \n{AUTHOR_NOTE}  \n{LAB_NOTE}")
    w("")
    if practice:
        w("> **Practice issue.** Made before the study was registered, from the exploratory run. It is never counted or scored. "
          "It shows what a real issue will look like.")
        w("")
    if a.note:
        w(f"> {a.note}")
        w("")
    w("## In one minute")
    w("")
    w(f"- **What this is.** For each of {n_c} countries, a list of the 10 export products it is most likely to become strong in within {hz} years, that it is not strong in today.")
    w(f"- **Where the numbers come from.** Public trade data up to {year} (CEPII BACI). {n_act:,} different products (groups of the official customs list) appear in the lists. A computer model learned from past years which new strengths appeared.")
    w(f"- **How sure the model is.** For a country's rank-1 opportunity the model's chance is between {_pct(top1.ml_prob.min())} and {_pct(top1.ml_prob.max())}; the middle country is at {_pct(top1.ml_prob.median())}. So most single suggestions are more likely not to happen than to happen. The list is useful as a short list to study, not as a prediction of one thing.")
    w(f"- **Most frequent suggestion.** \"{product(*most[0][:2])}\" is in the top 3 of {most[0][2]} countries. HS is the official customs code.")
    w(f"- **Warnings.** {len(warn)} of the {len(opp):,} listed rows are risky legal goods and carry a warning. Weapons, ammunition and explosives are never listed as opportunities; a place that already exports them can show them under 'largest strength' and 'builds on'.")
    w("- **What it is not.** It is not investment advice, and it does not know about politics, prices, laws or local skills that are not in the trade data.")
    w("")
    w("## What this issue is")
    w("")
    w(_md_table(pd.DataFrame([
        ("Issue", man["issue"]), ("Kind", man["kind"]), ("Made from run", man["made_from_run"]),
        ("Run type", man.get("run_type", "")), ("Software version of the run", man["software_version"]),
        ("Method", ", ".join(method_name(m) for m in man["method_used"])), ("Looking ahead", f"{hz} years (India lists: to the next census, 7 to 8 years later)"),
        ("Code fingerprint of the run (SHA-256)", f"`{man.get('code_sha256', '')}`"),
        ("Issue fingerprint (SHA-256)", f"`{root}`"),
    ], columns=["Item", "Value"])))
    w("")
    w("## Places covered")
    w("")
    names = {"exports_country": "Countries", "employment_state": "Indian states", "employment_district": "Indian districts", "employment_taluka": "Indian talukas"}
    w(_md_table(pd.DataFrame([(names.get(k, k), f"{g['places']:,}", g["data_year"], g["source"], g["licence"])
                              for k, g in sorted(man["groups"].items(), key=lambda kv: list(names).index(kv[0]) if kv[0] in names else 9)],
                             columns=["Level", "Places", "Data year", "Source", "Licence"])))
    w("")
    w("## How the lists are made, in easy words")
    w("")
    w("1. **Count what each place sells.** For every place and product, the engine works out if the place is *strong* in it: it sells a bigger share of it than the world does on average.")
    w("2. **Measure which products go together.** Two products are *related* when the same places tend to be strong in both. Shirts and trousers are related. Shirts and aircraft engines are not.")
    w("3. **Look at what a place is not yet strong in.** These are the candidates.")
    w("4. **Learn from the past.** The model looks at earlier years: which candidates did become strengths 5 years later (for India: at the next census), and what did they look like before (how related, how big, how fast the world market grew)? It then gives every candidate of today a chance between 0% and 100%.")
    w("5. **Rank, check and seal.** Candidates are sorted by chance. Every number is checked against the engine's own calculation. The files are sealed with SHA-256 fingerprints so nobody, including the author, can change them later without it showing.")
    w("")
    w("Each run first takes known-answer checks: tests where the right answer is known in advance (for example, scores that are perfectly right must get the top mark, and shuffled answers must score like guessing). When the scoring code fails one, no issue is made. How well the method did on past years is in `docs/RESULTS.md`.")
    for g, v in man["groups"].items():
        if v.get("failed_checks"):
            w("")
            w(f"**Less certain: {names.get(g, g)}.** The method behind these lists did not pass every known-answer check there ({', '.join(v['failed_checks'])}). Read these lists with extra care.")
    w("")
    ex = top1.sort_values("place_name").iloc[0]
    w("## How to read one row: a worked example")
    w("")
    w(_md_table(pd.DataFrame([
        ("Place", ex.place_name), ("Rank", int(ex["rank"])), ("Opportunity", f"{product(ex.activity_name, ex.activity_id)}: official name and customs code"),
        ("Chance", f"{_pct(ex.ml_prob)}: out of 100 cases that look like this one in past data, about {round(100 * ex.ml_prob)} became a new strength within {hz} years"),
        ("Relatedness", f"{ex.density:.2f} on a scale from 0 to 1: how close the product is to what the place is already strong in"),
        ("Strength in the newest year", f"{ex.rca_now:.2f} in {year}: 1 means the same share as in world trade. A place counts as strong when its average over the last three years is 1 or more, and as a candidate when this average is below 0.5"),
        ("World growth per year", f"{ex.growth_pct_per_year:+.1f}%: how fast world trade in this product changed per year in recent years"),
        ("Builds on", str(ex.related_strengths)),
        ("Row fingerprint", f"`{ex.fact_sha256}`"),
    ], columns=["Column", "Value and meaning"])))
    w("")
    w("## The world")
    w("")
    w("![Most common top-3 opportunities](img/world_common_top3.png)")
    w("")
    w("The same product can be a top suggestion in many countries. That does not mean all of them will succeed: they would compete in the same world market.")
    w("")
    w("![How sure is the model](img/top1_chance_spread.png)")
    w("")
    w("![Highest chances](img/highest_chances.png)")
    w("")
    t = best[["place_name", "continent", "activity_name", "ml_prob", "density", "growth_pct_per_year"]].copy()
    t["activity_name"] = [product(n, i) for n, i in zip(best.activity_name, best.activity_id)]
    t["ml_prob"] = (100 * t.ml_prob).map("{:.1f}%".format)
    t["density"] = t.density.map("{:.2f}".format)
    t["growth_pct_per_year"] = t.growth_pct_per_year.map("{:+.1f}%".format)
    t.columns = ["Country", "Continent", "Activity", "Chance", "Relatedness", "World growth per year"]
    w(_md_table(t))
    w("")
    w("Very small places can show high chances with low relatedness, because their trade data are thin and one shipment can change the picture. Read small places with extra care.")
    w("")
    if len(warn):
        w("### Rows with a warning (risky legal goods)")
        w("")
        k = warn.assign(activity_name=[product(n, i) for n, i in zip(warn.activity_name, warn.activity_id)])
        k = k.groupby(["activity_name", "safety_label"], dropna=False).place_id.nunique().sort_values(ascending=False).reset_index()
        k.columns = ["Activity", "Warning group", "Countries where it is listed"]
        w(_md_table(k.fillna("")))
        w("")
        w("These rows keep their true rank. The warning text and its published source are shown on the live page and in the CSV file (columns `safety_warning`, `safety_source`).")
        w("")
    w("## By continent")
    w("")
    w("![Chance of rank-1 by continent](img/continent_top1_chance.png)")
    w("")
    w(_md_table(pd.DataFrame({"Continent": cont.index, "Countries": cont.countries.values, "Median chance of rank 1": [_pct(v) for v in cont.median_top1]})))
    w("")
    for c in sorted(top3.continent.dropna().unique()):
        sub = top3[top3.continent == c]
        k = most_common(sub, 5)
        w(f"### {c} ({sub.place_id.nunique()} countries)")
        w("")
        w(_md_table(pd.DataFrame([(product(name, i), n) for name, i, n in k], columns=["Most common product", "Countries with it in top 3"])))
        w("")
        w(f"Every country in {c}, with its three highest-ranked opportunities. ⚠ marks a row with a warning.")
        w("")
        w(_md_table(_top3_table(opp[opp.continent == c], stg, "Country")))
        w("")
    ind = d / "india-CC-BY-NC-SA"
    if ind.exists():
        w("## India (non-commercial licence, CC BY-NC-SA 4.0)")
        w("")
        iy = None
        for lvl, label in (("states", "states"), ("districts", "districts")):
            f = ind / f"{lvl}_opportunities.csv"
            if not f.exists():
                continue
            o = pd.read_csv(f)
            iy = int(o.data_year.max())
            o3 = o[o["rank"] <= 3]
            k = [(product(name, i, 44), n) for name, i, n in most_common(o3, 8)]
            _barh([x for x, _ in k], [n for _, n in k], ORANGE, f"Most common top-3 opportunities, Indian {label}",
                  f"Number of {label} (of {o.place_id.nunique()}) where the activity is ranked 1 to 3. Census year {iy}.",
                  label, out / "img" / f"india_{lvl}_common_top3.png")
            w(f"![India {label}](img/india_{lvl}_common_top3.png)")
            w("")
            if lvl == "states":
                sf = ind / "states_strengths.csv"
                w("Every state and union territory, with its three highest-ranked opportunities.")
                w("")
                w(_md_table(_top3_table(o, pd.read_csv(sf) if sf.exists() else None, "State", 200)))
                w("")
        w(f"For India the lists are about **industries by number of workers**, not exports. They use the Economic Census of India (year {iy}) through SHRUG. "
          "They look ahead to the next census, 7 to 8 years later, so some of what they list may have happened already. Districts and talukas (sub-districts) are in the CSV files of this issue and on the live page. The source has no village-level table. "
          "The paid commercial licence does not cover the India files.")
        w("")
    w("## Limits (facts)")
    w("")
    w("- The model only sees trade or employment tables. It does not see laws, prices, wages, ports, power supply, skills or politics.")
    w("- A chance is learned from the past. If the world changes in a new way, past patterns can fail.")
    w(f"- Trade data arrive late: this issue uses data up to {year}.")
    w("- A product here is a group of the official customs list (HS 1992, 4 digits). One group can hold several products. The tables then show all their names when they are short. If not, they show the first words of each, such as \"Rangefinders; Surveying equipment (HS 9015)\", and the words that stand in every name, such as \"Meat: of bovine animals, frozen (HS 0202)\". \"…\" stands where a name was shortened. "
      f"The full official names of every group are in the [table of product names]({NAMES}). Under \"Builds on\" only short names are known: the first words of the first product in a group.")
    w("- Names of Indian industries are copied from the data source (SHRUG) as they are, also with its spelling mistakes (\"Pipline transport\").")
    w("- Trade through another country (re-exports) can make a small place look strong in a product it does not make.")
    if practice:
        w("- This is a practice issue: it will never be scored, so it says nothing about how good the method is.")
    w("")
    w("## Check it yourself")
    w("")
    w("```")
    w(f"cd live/{'practice' if practice else 'issues'}/{man['issue']}")
    w("sha256sum -c SHA256SUMS.txt                       # every sealed file is unchanged")
    w("cd report && sha256sum -c REPORT_SHA256SUMS.txt   # this report is unchanged")
    w("```")
    w("")
    w("On Windows use `certutil -hashfile <file> SHA256` and compare by eye. The issue fingerprint above is the SHA-256 of `SHA256SUMS.txt`.")
    w("")
    w("## Words used")
    w("")
    w(_md_table(pd.DataFrame([
        ("Activity", "An export product (countries) or an industry (India)."),
        ("Strong / strength", "On average over the last three years (India: in the census year), the activity has at least as big a share in the place as in the world (India: as in all of India). RCA of 1 or more."),
        ("Largest strength", "Among the products a country is strong in, the one with the highest export value; for Indian states, the industry with the most workers."),
        ("RCA", "Revealed comparative advantage: the activity's share in the place divided by its share in the world."),
        ("HS code", f"The official customs code of a group of products, the same in every country. All groups: [table of product names]({NAMES})."),
        ("Opportunity", "An activity the place is not strong in today, ranked by its chance."),
        ("Chance", f"The model's estimate that the activity becomes a strength within {hz} years (India: by the next census, 7 to 8 years later)."),
        ("Relatedness", "How close an activity is to the place's present strengths, from 0 to 1."),
        ("Method B", "Gradient boosting, a standard machine-learning model, trained only on past years."),
        ("Issue", "One dated, sealed set of lists."),
        ("Sealed", "Fingerprinted with SHA-256 so any later change is visible."),
        ("SHA-256", "A 64-character fingerprint of a file. Change one letter in the file and the fingerprint changes."),
        ("Practice issue", "An issue made before registration. Never counted or scored."),
        ("Taluka", "An Indian sub-district (also called tehsil or mandal)."),
    ], columns=["Word", "Meaning"])))
    w("")
    w("## Sources and licences")
    w("")
    w("- Countries: CEPII BACI (Gaulier and Zignago 2010), built from UN Comtrade. This report's country text, tables and charts: CC BY 4.0.")
    w("- India: Economic Census of India through SHRUG v2 (Development Data Lab). India tables and charts: CC BY-NC-SA 4.0.")
    w(f"- How to cite: PATEL, KEYUR SHAILESHKUMAR ({man['issue'][:4]}). *Regional Opportunity Finder: world report, issue {man['issue']}"
      + (" (practice)" if practice else "") + f"*. KP26 Research Lab. ORCID: {AUTHOR_ORCID}")
    w("")
    w(f"*{AI_ASSISTANCE}*")
    (out / "WORLD_REPORT.md").write_text("\n".join(L) + "\n", encoding="utf-8")

    _pdf(out, L, man, practice, widths={"Most common product": [130, 40], "Activity": [85, 55, 30], 6: [30, 24, 56, 16, 21, 23]})
    files = sorted(p for p in out.rglob("*") if p.is_file() and p.name != "REPORT_SHA256SUMS.txt")
    (out / "REPORT_SHA256SUMS.txt").write_text(
        "".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(out).as_posix()}\n" for p in files), encoding="utf-8")
    print(f"world report written: {out} ({len(files)} files)")
    return 0


def _pdf(out: Path, lines: list, man: dict, practice: bool, name: str = "WORLD_REPORT.pdf", title: str | None = None, widths: dict | None = None) -> None:
    from reportlab.lib import colors
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
    from reportlab.lib.units import mm
    from reportlab.lib.utils import ImageReader
    from reportlab.platypus import Image, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle
    import re

    ss = getSampleStyleSheet()
    B = ParagraphStyle("b", parent=ss["BodyText"], fontSize=9.5, leading=13)
    H1 = ParagraphStyle("h1", parent=ss["Title"], fontSize=18, textColor=colors.HexColor(BLUE), alignment=0)
    H2 = ParagraphStyle("h2", parent=ss["Heading2"], fontSize=13, keepWithNext=1, textColor=colors.HexColor(BLUE))
    H3 = ParagraphStyle("h3", parent=ss["Heading3"], fontSize=11, keepWithNext=1)
    C = ParagraphStyle("c", parent=B, fontSize=8, leading=10)

    def inline(t):
        t = t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("⚠", "(!)")
        t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
        t = re.sub(r"`(.+?)`", r"<font face='Courier' size='7'>\1</font>", t)
        t = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", rf"<link href='\2' color='{BLUE}'>\1</link>", t)      # web links can be clicked
        t = re.sub(r"\[([^\]]+)\]\([^)\s]+\)", r"\1", t)                                                   # links to files: the name only
        return re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<i>\1</i>", t)

    story, rows = [], []

    def flush():
        if rows:
            n = len(rows[0])
            known = {2: [45, 125], 5: [30, 37, 37, 37, 29], **(widths or {})}       # by the first heading or the number of columns
            wd = [w * mm for w in known.get(rows[0][0], known.get(n, [170 / n] * n))]
            t = Table([[Paragraph(inline(c), C) for c in r] for r in rows], colWidths=wd, repeatRows=1)
            t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#e8f1fc")), ("GRID", (0, 0), (-1, -1), 0.3, colors.HexColor("#c9ced6")), ("VALIGN", (0, 0), (-1, -1), "TOP")]))
            story.extend([t, Spacer(1, 6)])
            rows.clear()

    code = False
    for ln in "\n".join(lines).split("\n"):
        if ln.startswith("```"):
            code = not code
            continue
        if code:
            story.append(Paragraph(ln.replace("&", "&amp;").replace("<", "&lt;").replace(" ", "&nbsp;"), ParagraphStyle("k", parent=C, fontName="Courier")))
            continue
        if re.match(r"\d+\. ", ln):
            flush()
            story.append(Paragraph(inline(ln), B))
            continue
        if ln.startswith("|"):
            cells = [c.strip() for c in ln.strip("|").split("|")]
            if not all(set(c) <= {"-"} for c in cells):
                rows.append(cells)
            continue
        flush()
        m = re.match(r"!\[.*?\]\((.+?)\)", ln)
        if m:
            p = out / m.group(1)
            iw, ih = ImageReader(str(p)).getSize()
            pic, gap = Image(str(p), width=165 * mm, height=165 * mm * ih / iw), Spacer(1, 6)
            pic.keepWithNext = gap.keepWithNext = 1         # a picture stays with the caption under it
            story.extend([pic, gap])
        elif ln.startswith("# "):
            story.append(Paragraph(inline(ln[2:]), H1))
        elif ln.startswith("## "):
            story.append(Paragraph(inline(ln[3:]), H2))
        elif ln.startswith("### "):
            story.append(Paragraph(inline(ln[4:]), H3))
        elif ln.startswith("- "):
            story.append(Paragraph("• " + inline(ln[2:]), B))
        elif ln.startswith("> "):
            story.append(Table([[Paragraph(inline(ln[2:]), B)]], colWidths=[170 * mm], style=TableStyle([("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#fff4d6"))])))
        elif ln.strip():
            story.append(Paragraph(inline(ln.rstrip()).replace("  ", "<br/>"), B))
        elif not (story and (getattr(story[-1], "style", None) in (H1, H2, H3) or getattr(story[-1], "keepWithNext", 0))):
            # no extra gap after a heading or a picture: they stay with the text under them
            story.append(Spacer(1, 4))
    flush()
    doc = SimpleDocTemplate(str(out / name), pagesize=A4, leftMargin=20 * mm, rightMargin=20 * mm, topMargin=16 * mm, bottomMargin=16 * mm,
                            title=title or f"World report, issue {man['issue']}" + (" (PRACTICE)" if practice else ""), author=AUTHOR_NAME, invariant=1)
    doc.build(story)


if __name__ == "__main__":
    raise SystemExit(main())
