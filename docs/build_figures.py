# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""Draws the README figures from the saved result tables:  python docs/build_figures.py

Every number in the figures is read from results/exploratory_countries/*.csv. Nothing is typed in by hand.
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402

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


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    auc_by_year(), pooled(), checks()
    print("Figures written to", OUT)
