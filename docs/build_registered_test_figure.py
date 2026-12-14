# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""Draws docs/img/registered_test.png: the years each data source covers, and for each tested group the
registered main 'today' year and its outcome years (plan sections 1.2, 2.1, 3.2). Facts from the plan only.

    python docs/build_registered_test_figure.py
"""
from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.patches import Patch  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
INK, MUTED, GRID, SURF = "#1f1f1f", "#6b6b6b", "#e6e6e6", "#ffffff"
DATA, OUTCOME = "#84b9f3", "#f47230"

# (label, source note, data years [spans or single census years], main 'today' year, outcome years, tested)
ROWS = [
    ("Countries: exports", "CEPII BACI, HS 4-digit, 226 countries", [(2000, 2024)], 2015, (2019, 2020), True),
    ("Countries: jobs by industry", "ILOSTAT, ISIC 2-digit, 35 countries", [(2008, 2020)], 2015, (2019, 2020), True),
    ("India: states, districts, talukas", "Economic Census via SHRUG, 90 industries", [1990, 1998, 2005, 2013], 2005, (2013, 2013), True),
    ("India: state exports", "DGCI&S, HS 4-digit, 36 states", [(2017, 2025)], None, None, False),
]


def main() -> Path:
    fig, ax = plt.subplots(figsize=(11, 4.6), dpi=160)
    fig.patch.set_facecolor(SURF)
    for i, (lab, note, spans, main_y, out, tested) in enumerate(ROWS):
        y = len(ROWS) - 1 - i
        for s in spans:
            if isinstance(s, tuple):
                ax.barh(y, s[1] - s[0] + 1, left=s[0] - 0.5, height=0.42, color=DATA, edgecolor=SURF, linewidth=2)
            else:
                ax.barh(y, 1, left=s - 0.5, height=0.42, color=DATA, edgecolor=SURF, linewidth=2)
        if out:
            ax.barh(y, out[1] - out[0] + 1, left=out[0] - 0.5, height=0.42, color=OUTCOME, edgecolor=SURF, linewidth=2)
        if main_y:
            ax.plot([main_y], [y], marker="D", markersize=9, color=INK, markeredgecolor=SURF, markeredgewidth=2, zorder=5)
            ax.annotate(f"today = {main_y}", (main_y, y + 0.3), ha="center", va="bottom", fontsize=8.5, color=INK)
        ax.text(1988.6, y + 0.05, lab, ha="right", va="bottom", fontsize=9.5, color=INK, weight="bold")
        ax.text(1988.6, y - 0.05, note + ("" if tested else " (forward lists only, not tested)"), ha="right", va="top", fontsize=8, color=MUTED)
    ax.set_xlim(1988.5, 2026.5)
    ax.set_ylim(-0.7, len(ROWS) - 0.3)
    ax.set_yticks([])
    ax.set_xticks(range(1990, 2027, 5))
    ax.tick_params(axis="x", colors=MUTED, labelsize=9, length=0)
    ax.grid(axis="x", color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    for sp in ax.spines.values():
        sp.set_visible(False)
    ax.legend(handles=[Patch(color=DATA, label="years of data"), Line2D([], [], marker="D", color=INK, linestyle="",
                       markersize=8, label="registered main 'today' year"), Patch(color=OUTCOME, label="outcome years checked")],
              loc="upper center", bbox_to_anchor=(0.5, -0.1), ncol=3, frameon=False, fontsize=9, labelcolor=INK)
    ax.set_title("What the registered test checks (OSF, doi:10.17605/OSF.IO/CSDQ5)", loc="left", fontsize=12, color=INK, pad=12)
    fig.subplots_adjust(left=0.3, right=0.98, top=0.88, bottom=0.2)
    out = ROOT / "docs" / "img" / "registered_test.png"
    fig.savefig(out, facecolor=SURF)
    print(out)
    return out


if __name__ == "__main__":
    main()
