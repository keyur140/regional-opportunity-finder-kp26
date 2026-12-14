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
import pandas as pd  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from rof.authorship import AI_ASSISTANCE, AUTHOR_NAME, AUTHOR_NOTE, AUTHOR_ORCID, AUTHOR_WITH_LAB, LAB_NOTE  # noqa: E402

BLUE, ORANGE, AQUA, YELLOW, MAGENTA, GREEN, VIOLET = "#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2"
CONT_COL = dict(zip(["Africa", "Asia", "Europe", "North America", "Oceania", "South America"], [BLUE, ORANGE, AQUA, YELLOW, MAGENTA, GREEN]))
INK, MUTED = "#1f1f1f", "#5f6670"


def _frame(ax):
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#c9ced6")
    ax.tick_params(colors=MUTED, length=0)


def _short(t, n=44):
    t = str(t)
    return t if len(t) <= n else t[: n - 1] + "…"


def _fix(t):
    """Repairs names that the source file stored with a broken encoding (display only)."""
    try:
        return str(t).encode("latin-1").decode("utf-8")
    except (UnicodeEncodeError, UnicodeDecodeError):
        return str(t)


def _barh(labels, values, color, title, sub, xlabel, path, fmt="{:.0f}", legend=None):
    import textwrap
    from matplotlib.patches import Patch

    sub = textwrap.fill(sub, 105)
    top = 0.95 + 0.22 * sub.count("\n") + (0.35 if legend else 0)
    h = 0.42 * len(labels) + 1.1 + top
    fig, ax = plt.subplots(figsize=(9, h), dpi=160)
    ax.barh(range(len(labels))[::-1], values, height=0.6, color=color)
    ax.set_yticks(range(len(labels))[::-1], [_short(_fix(x)) for x in labels], color=INK, fontsize=10)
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


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--issue-dir", required=True)
    a = ap.parse_args()
    d = Path(a.issue_dir)
    man = json.loads((d / "ISSUE_MANIFEST.json").read_text())
    import re as _re
    root = _re.search(r"[0-9a-f]{64}", (d / "ISSUE_ROOT.txt").read_text()).group(0)
    out = d / "report"
    (out / "img").mkdir(parents=True, exist_ok=True)
    practice = "PRACTICE" in man["kind"]
    opp = pd.read_csv(d / "countries" / "opportunities.csv")
    opp["place_name"] = opp.place_name.map(_fix)
    top3 = opp[opp["rank"] <= 3]
    top1 = opp[opp["rank"] == 1]
    n_c = opp.place_id.nunique()
    year = int(opp.data_year.max())

    common = top3.groupby("activity_name").place_id.nunique().sort_values(ascending=False).head(12)
    _barh(list(common.index), list(common.values), BLUE, "Most common top-3 opportunities, all countries",
          f"Number of countries (of {n_c}) where the activity is ranked 1 to 3. Trade data up to {year}.",
          "countries", out / "img" / "world_common_top3.png")

    cont = top1.groupby("continent").agg(countries=("place_id", "nunique"), median_top1=("ml_prob", "median")).sort_values("median_top1", ascending=False)
    _barh(list(cont.index), [100 * v for v in cont.median_top1], [CONT_COL.get(c, VIOLET) for c in cont.index],
          "Estimated chance of the rank-1 opportunity, by continent",
          "Median over the countries of each continent, model B (gradient boosting). An estimate, not a promise.",
          "median chance, %", out / "img" / "continent_top1_chance.png", "{:.1f}%")

    best = opp.sort_values("ml_prob", ascending=False).head(12)
    _barh([f"{r.place_name}: {r.activity_name}" for r in best.itertuples()], [100 * v for v in best.ml_prob],
          [CONT_COL.get(c, VIOLET) for c in best.continent], "Highest estimated chances in this issue",
          "Country and activity pairs with the highest model chance of becoming a new strength in 5 years.",
          "chance, %", out / "img" / "highest_chances.png", "{:.1f}%",
          legend={c: CONT_COL.get(c, VIOLET) for c in dict.fromkeys(best.continent)})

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
    w("## What this issue is")
    w("")
    w(_md_table(pd.DataFrame([
        ("Issue", man["issue"]), ("Kind", man["kind"]), ("Made from run", man["made_from_run"]),
        ("Software version of the run", man["software_version"]), ("Method", ", ".join(man["method_used"])),
        ("Looking ahead", f"{man['horizon_years']} years"), ("Issue fingerprint (SHA-256)", f"`{root}`"),
    ], columns=["Item", "Value"])))
    w("")
    w("## Places covered")
    w("")
    names = {"exports_country": "Countries", "employment_state": "Indian states", "employment_district": "Indian districts", "employment_taluka": "Indian talukas"}
    w(_md_table(pd.DataFrame([(names.get(k, k), g["places"], g["data_year"], g["source"], g["licence"]) for k, g in sorted(man["groups"].items(), key=lambda kv: list(names).index(kv[0]) if kv[0] in names else 9)],
                             columns=["Level", "Places", "Data year", "Source", "Licence"])))
    w("")
    w("## The world")
    w("")
    w("![Most common top-3 opportunities](img/world_common_top3.png)")
    w("")
    w("![Highest chances](img/highest_chances.png)")
    w("")
    t = best[["place_name", "continent", "activity_name", "ml_prob", "density", "growth_pct_per_year"]].copy()
    t["ml_prob"] = (100 * t.ml_prob).map("{:.1f}%".format)
    t["density"] = t.density.map("{:.2f}".format)
    t["growth_pct_per_year"] = t.growth_pct_per_year.map("{:+.1f}%".format)
    t.columns = ["Country", "Continent", "Activity", "Chance", "Relatedness", "World growth per year"]
    w(_md_table(t))
    w("")
    w("## By continent")
    w("")
    w("![Chance of rank-1 by continent](img/continent_top1_chance.png)")
    w("")
    for c in sorted(top3.continent.dropna().unique()):
        sub = top3[top3.continent == c]
        k = sub.groupby("activity_name").place_id.nunique().sort_values(ascending=False).head(5)
        w(f"### {c} ({sub.place_id.nunique()} countries)")
        w("")
        w(_md_table(pd.DataFrame({"Activity": k.index, "Countries with it in top 3": k.values})))
        w("")
    ind = d / "india-CC-BY-NC-SA"
    if ind.exists():
        w("## India (non-commercial licence, CC BY-NC-SA 4.0)")
        w("")
        for lvl, label in (("states", "states"), ("districts", "districts")):
            f = ind / f"{lvl}_opportunities.csv"
            if not f.exists():
                continue
            o = pd.read_csv(f)
            o3 = o[o["rank"] <= 3]
            k = o3.groupby("activity_name").place_id.nunique().sort_values(ascending=False).head(8)
            _barh(list(k.index), list(k.values), ORANGE, f"Most common top-3 opportunities, Indian {label}",
                  f"Number of {label} (of {o.place_id.nunique()}) where the activity is ranked 1 to 3. Census year {int(o.data_year.max())}.",
                  label, out / "img" / f"india_{lvl}_common_top3.png")
            w(f"![India {label}](img/india_{lvl}_common_top3.png)")
            w("")
        w("India lists come from the Economic Census of India through SHRUG. The paid commercial licence does not cover them.")
        w("")
    w("## How to read this report")
    w("")
    w("- **Chance** is the model's estimate that the place gains the activity as a new strength within 5 years. It is an estimate from past patterns.")
    w("- **Relatedness** (0 to 1) is how close the activity is to what the place already does well.")
    w("- A list is a starting point for local study. It is not advice to invest.")
    w("- Activities at safety level 1 (weapons, ammunition, explosives) are not listed. Risky legal goods keep their true rank and carry a warning on the live page.")
    w("- Full lists for every place: the CSV files in this issue folder, and the live page.")
    w("")
    w(f"*{AI_ASSISTANCE}*")
    w("")
    w("Text and charts: CC BY 4.0. India tables: CC BY-NC-SA 4.0.")
    (out / "WORLD_REPORT.md").write_text("\n".join(L) + "\n", encoding="utf-8")

    _pdf(out, L, man, practice)
    files = sorted(p for p in out.rglob("*") if p.is_file() and p.name != "REPORT_SHA256SUMS.txt")
    (out / "REPORT_SHA256SUMS.txt").write_text(
        "".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(out).as_posix()}\n" for p in files), encoding="utf-8")
    print(f"world report written: {out} ({len(files)} files)")
    return 0


def _pdf(out: Path, lines: list, man: dict, practice: bool) -> None:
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
        t = t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
        t = re.sub(r"`(.+?)`", r"<font face='Courier' size='7'>\1</font>", t)
        return re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<i>\1</i>", t)

    story, rows = [], []

    def flush():
        if rows:
            n = len(rows[0])
            wd = [170 * mm / n] * n if n != 2 else [50 * mm, 120 * mm]
            t = Table([[Paragraph(inline(c), C) for c in r] for r in rows], colWidths=wd, repeatRows=1)
            t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#e8f1fc")), ("GRID", (0, 0), (-1, -1), 0.3, colors.HexColor("#c9ced6")), ("VALIGN", (0, 0), (-1, -1), "TOP")]))
            story.extend([t, Spacer(1, 6)])
            rows.clear()

    for ln in "\n".join(lines).split("\n"):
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
            story.extend([Image(str(p), width=165 * mm, height=165 * mm * ih / iw), Spacer(1, 6)])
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
            story.append(Paragraph(inline(ln).replace("  ", "<br/>"), B))
        else:
            story.append(Spacer(1, 4))
    flush()
    doc = SimpleDocTemplate(str(out / "WORLD_REPORT.pdf"), pagesize=A4, leftMargin=20 * mm, rightMargin=20 * mm, topMargin=16 * mm, bottomMargin=16 * mm,
                            title=f"World report, issue {man['issue']}" + (" (PRACTICE)" if practice else ""), author=AUTHOR_NAME, invariant=1)
    doc.build(story)


if __name__ == "__main__":
    raise SystemExit(main())
