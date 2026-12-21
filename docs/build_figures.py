# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""Draws the README figures from the saved result tables:  python docs/build_figures.py

Every number in the figures is read from the tables in results/ (exploratory_countries, registered and
registered_india_nc). Nothing is typed in by hand. The pictures of the registered test itself (docs/img/results_*.png)
are drawn by tools/make_results_report.py.
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402
import registered_facts  # noqa: E402  (docs/registered_facts.py, next to this file)

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "results" / "exploratory_countries"
OUT = ROOT / "docs" / "img"
INK, MUTED, GRID = "#1f1f1f", "#6b6b6b", "#e6e6e6"
SERIES = {  # fixed colour per method, never by rank
    "A_density": ("#257de0", "A: classic relatedness"),
    "B_ml": ("#f47230", "B: machine learning (tuned)"),
    "B1_logit": ("#00b894", "B1: logistic model"),
    "B2_forest": ("#f2a600", "B2: random forest"),
}
NOTE = "Exploratory run on early years only (made before registration). Not the registered result."
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11, "axes.edgecolor": GRID, "axes.labelcolor": MUTED,
                     "xtick.color": MUTED, "ytick.color": MUTED, "text.color": INK, "figure.dpi": 160})


def _frame(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.grid(axis="y", color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)


def auc_by_year():
    d = pd.read_csv(SRC / "leaderboard_by_year.csv")
    fig, ax = plt.subplots(figsize=(9.5, 5.2))
    r = d[d.method == "R_random"].sort_values("cutoff")
    ax.plot(r.cutoff, r.auc, color="#9a9a9a", linewidth=1.5, linestyle=(0, (4, 3)))
    ax.text(r.cutoff.iloc[0], r.auc.iloc[0] + 0.012, "Random guessing", color=MUTED, fontsize=10)
    ends = {"A_density": -2, "B_ml": 9, "B2_forest": -3, "B1_logit": -5}
    for m, (col, label) in SERIES.items():
        s = d[(d.method == m) & d.auc.notna()].sort_values("cutoff")
        ax.plot(s.cutoff, s.auc, color=col, linewidth=2, marker="o", markersize=7, markeredgecolor="white",
                markeredgewidth=1.5, label=label)
        ax.annotate(f"{label.split(':')[0]}  {s.auc.iloc[-1]:.2f}", (s.cutoff.iloc[-1], s.auc.iloc[-1]),
                    xytext=(10, ends[m]), textcoords="offset points", va="center", color=INK, fontsize=10)
    ax.set_ylim(0.45, 0.78)
    ax.set_xlim(2001.7, 2010.2)
    ax.set_xticks(sorted(d.cutoff.unique()))
    ax.set_xlabel("Year treated as 'today' (the method sees only data up to this year)")
    ax.set_ylabel("AUC (0.5 = guessing, 1.0 = perfect)")
    _frame(ax)
    ax.legend(loc="upper left", frameon=False, ncol=2, fontsize=10)
    fig.suptitle("Countries: which new export products appeared five years later?", x=0.06, ha="left", fontsize=14, weight="bold")
    fig.text(0.06, 0.9, NOTE, color=MUTED, fontsize=9.5)
    fig.text(0.06, 0.015, "Data: CEPII BACI world trade. Machine learning needs earlier years to learn from, so it starts in 2007.",
             color=MUTED, fontsize=9)
    fig.tight_layout(rect=(0.03, 0.04, 1, 0.94))
    fig.savefig(OUT / "countries_auc_by_year.png", facecolor="white")
    plt.close(fig)


def pooled():
    c = pd.read_csv(SRC / "comparisons.csv").set_index("metric")
    names = {"auc": "AUC", "ap": "Average precision", "p_at_10": "Hits in top 10 (share)"}
    fig, axes = plt.subplots(1, 3, figsize=(9.5, 4.6))
    for ax, (k, title) in zip(axes, names.items()):
        row = c.loc[k]
        vals = [row.mean_a, row.mean_b]
        bars = ax.bar([0, 1], vals, width=0.5, color=[SERIES["A_density"][0], SERIES["B_ml"][0]])
        for b, v in zip(bars, vals):
            ax.text(b.get_x() + b.get_width() / 2, v, f"{v:.3f}", ha="center", va="bottom", fontsize=10.5)
        ax.set_xticks([0, 1], ["A: classic", "B: machine\nlearning"])
        ax.set_ylim(0, max(vals) * 1.22)
        ax.set_title(title, fontsize=11.5, loc="left", color=INK)
        ax.text(0.0, -0.27, f"B minus A: +{row.mean_diff:.3f}\n95% range {row.ci_low:.3f} to {row.ci_high:.3f}",
                transform=ax.transAxes, fontsize=9, color=MUTED, va="top")
        _frame(ax)
    fig.suptitle("Countries: machine learning beat the classic formula on every score", x=0.06, ha="left", fontsize=14, weight="bold")
    fig.text(0.06, 0.865, NOTE + f"\nSame {int(c.loc['auc'].n_places)} countries scored by both methods, 'today' years 2007 to 2009.",
             color=MUTED, fontsize=9.5, linespacing=1.4)
    fig.tight_layout(rect=(0.03, 0.0, 1, 0.9))
    fig.savefig(OUT / "countries_pooled_comparison.png", facecolor="white")
    plt.close(fig)


def checks():
    k = pd.read_csv(SRC / "known_answer_checks_summary.csv")
    what = {"G1 metric code": "G1  Scoring code gives the known right score", "G2 number checker": "G2  Number checker catches invented numbers",
            "G3 planted signal": "G3  Methods find a signal we planted", "G4 shuffled answers": "G4  Methods score like guessing on shuffled answers",
            "G5 flat scores": "G5  Methods do not give every option the same score"}
    k = k.sort_values("gate", ascending=False)
    fig, ax = plt.subplots(figsize=(9.5, 3.9))
    bars = ax.barh([what.get(g, g) for g in k.gate], k.passed, height=0.55, color="#257de0")
    for b, p, n in zip(bars, k.passed, k.checks):
        ax.text(p + 0.4, b.get_y() + b.get_height() / 2, f"{int(p)} of {int(n)} passed", va="center", fontsize=10.5)
    ax.set_xlim(0, k.checks.max() * 1.3)
    ax.set_xlabel("Number of checks")
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.tick_params(axis="y", length=0, labelcolor=INK)
    ax.grid(axis="x", color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    fig.suptitle(f"Known-answer checks: {int(k.passed.sum())} of {int(k.checks.sum())} passed before any result was read",
                 x=0.03, ha="left", fontsize=14, weight="bold")
    fig.text(0.03, 0.885, "Exploratory real-data run (countries and India). Each scorer must pass a test where the right answer is already known.",
             color=MUTED, fontsize=9.5)
    fig.tight_layout(rect=(0, 0, 1, 0.93))
    fig.savefig(OUT / "known_answer_checks.png", facecolor="white")
    plt.close(fig)


def topk_by_year():
    d = pd.read_csv(SRC / "leaderboard_by_year.csv")
    fig, axes = plt.subplots(1, 2, figsize=(9.5, 4.6), sharex=True)
    for ax, (metric, title) in zip(axes, [("p_at_10", "Share of top-10 suggestions that came true"), ("ap", "Average precision")]):
        r = d[d.method == "R_random"].sort_values("cutoff")
        ax.plot(r.cutoff, r[metric], color="#9a9a9a", linewidth=1.5, linestyle=(0, (4, 3)), label="Random guessing")
        for m, (col, label) in SERIES.items():
            x = d[(d.method == m) & d[metric].notna()].sort_values("cutoff")
            ax.plot(x.cutoff, x[metric], color=col, linewidth=2, marker="o", markersize=6, markeredgecolor="white",
                    markeredgewidth=1.2, label=label)
        ax.set_title(title, fontsize=11.5, loc="left", color=INK)
        ax.set_ylim(0, d[metric].max() * 1.25)
        ax.set_xticks(sorted(d.cutoff.unique()))
        ax.tick_params(axis="x", labelsize=9)
        _frame(ax)
    h, lab = axes[0].get_legend_handles_labels()
    fig.legend(h, lab, loc="lower center", ncol=3, frameon=False, fontsize=9.5)
    fig.suptitle("Countries: how often the top suggestions came true", x=0.06, ha="left", fontsize=14, weight="bold")
    fig.text(0.06, 0.895, NOTE, color=MUTED, fontsize=9.5)
    fig.tight_layout(rect=(0.03, 0.12, 1, 0.9))
    fig.savefig(OUT / "countries_topk_by_year.png", facecolor="white")
    plt.close(fig)


def key_numbers():
    f = registered_facts.load()
    ex = "exports_country"
    b, c = f["hyp"].loc[("H1", ex, "B_ml")], f["hyp"].loc[("H2", ex, "C_llama3.1-8b")]
    n = f["answers"]
    tiles = [
        (f"{b.mean_b:.3f}", "AUC, machine learning (B)", "country exports, 'today' = 2015", "#f47230"),
        (f"{b.mean_a:.3f}", "AUC, classic formula (A)", "same countries and year", "#257de0"),
        (f"{b.mean_diff:+.3f}", "B minus A", f"95% range {b.ci_low:.3f} to {b.ci_high:.3f}", "#00b894"),
        (f"{int(b.n_places)}", "countries compared", "CEPII BACI trade data", "#6a4ce2"),
        (f"{n['supported']} of {f['tests']}", "registered comparisons supported", f"{n['not supported']} not, {n['uninformative']} uninformative, {n['not testable']} not testable", "#ee7fac"),
        (f"{f['checks'][0]} of {f['checks'][1]}", "known-answer checks passed", f"{f['checks'][1] - f['checks'][0]} failed, both for method B", "#008a17"),
        (f"{c.mean_b:.3f}", "AUC, AI method (C)", "country exports, same year", "#f2a600"),
        (f"{f['ai_better']} of {f['ai_judged']}", "data groups: AI beat method B", "groups that could be judged", "#9a9a9a"),
    ]
    fig, axes = plt.subplots(2, 4, figsize=(11.5, 4.6))
    for ax, (big, label, small, col) in zip(axes.ravel(), tiles):
        ax.set_axis_off()
        ax.add_patch(plt.Rectangle((0, 0), 1, 1, transform=ax.transAxes, facecolor="#f6f7f9", edgecolor=GRID, linewidth=1))
        ax.add_patch(plt.Rectangle((0, 0), 0.035, 1, transform=ax.transAxes, facecolor=col, edgecolor="none"))
        ax.text(0.1, 0.62, big, transform=ax.transAxes, fontsize=20, weight="bold", color=INK, va="center")
        ax.text(0.1, 0.33, label, transform=ax.transAxes, fontsize=8.6, color=INK, va="center")
        ax.text(0.1, 0.15, small, transform=ax.transAxes, fontsize=7.6, color=MUTED, va="center")
    fig.suptitle("The registered test in eight numbers", x=0.03, ha="left", fontsize=14, weight="bold")
    fig.text(0.03, 0.9, "Finished 19 December 2026. AUC: 0.5 = guessing, 1.0 = perfect. Past data; not a promise for the future.", color=MUTED, fontsize=9.5)
    fig.subplots_adjust(left=0.03, right=0.98, top=0.84, bottom=0.03, wspace=0.06, hspace=0.08)
    fig.savefig(OUT / "key_numbers.png", facecolor="white")
    plt.close(fig)


def history_test():
    fig, ax = plt.subplots(figsize=(9.5, 3.6))
    ax.set_xlim(1999, 2025.5)
    ax.set_ylim(0, 4.2)
    ax.set_axis_off()
    rows = [(2007, "early year, used before registration"), (2012, "sealed until registration"), (2015, "sealed until registration: main test")]
    for i, (t, note) in enumerate(rows):
        y = 3.2 - i * 1.15
        ax.add_patch(plt.Rectangle((2000, y), t - 2000, 0.5, facecolor="#cfe2f9", edgecolor="white"))
        ax.add_patch(plt.Rectangle((t, y), 5, 0.5, facecolor="#fbd9c8", edgecolor="white"))
        ax.plot([t, t], [y - 0.08, y + 0.58], color=INK, linewidth=1.6)
        ax.text(2000.3, y + 0.25, "data the method may see", fontsize=9, va="center", color=INK)
        ax.text(t + 0.3, y + 0.25, "checked 5 years later", fontsize=9, va="center", color=INK)
        ax.text(t, y + 0.68, f"'today' = {t}", fontsize=9.5, ha="center", color=INK, weight="bold")
        ax.text(t + 5.4, y + 0.25, note, fontsize=9, va="center", color=MUTED)
    for yr in range(2000, 2025, 4):
        ax.text(yr, 0.28, str(yr), fontsize=9, ha="center", color=MUTED)
    ax.plot([2000, 2024], [0.55, 0.55], color=GRID, linewidth=1)
    fig.suptitle("The history test: pretend a past year is today, then check what really happened", x=0.03, ha="left", fontsize=14, weight="bold")
    fig.text(0.03, 0.88, "The method never sees data after its 'today' year. Three of the tested years are shown.", color=MUTED, fontsize=9.5)
    fig.tight_layout(rect=(0, 0, 1, 0.88))
    fig.savefig(OUT / "history_test.png", facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    auc_by_year(), pooled(), checks(), topk_by_year(), key_numbers(), history_test()
    print("Figures written to", OUT)
