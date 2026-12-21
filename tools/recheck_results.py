# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""Computes the registered comparisons a second time from a run's per-place scores and compares them with the run's
own table. It uses numpy, pandas and scipy only, not the study's statistics code (rof/stats.py).

    python tools/recheck_results.py --run <run folder>

Checked: number of places, mean difference, Wilcoxon p-value, Holm correction, 95% range (a new bootstrap with another
seed, so it agrees only closely), and the answer by the registered rule (Holm p < 0.05 and a positive difference).
Exit code 0 when everything agrees, 1 when something does not.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import wilcoxon

N_BOOT = 4000


def recompute(scores: pd.DataFrame, comp: pd.DataFrame) -> pd.DataFrame:
    """One row per registered comparison: the run's numbers (suffix _run) next to the recomputed ones."""
    p = comp[(comp["analysis"] == "primary") & (comp["metric"] == "auc")].reset_index(drop=True)
    main = scores[scores["is_primary"].astype(str).str.lower() == "true"]
    rows = []
    for _, q in p.iterrows():
        w = main[main["group"] == q["group"]].pivot_table(index="place_id", columns="method", values="auc")
        d = (w[q["method_b"]] - w[q["method_a"]]).dropna().to_numpy() if {q["method_a"], q["method_b"]} <= set(w.columns) else np.array([])
        row = {"group": q["group"], "method_a": q["method_a"], "method_b": q["method_b"], "n": len(d), "diff": np.nan, "low": np.nan,
               "high": np.nan, "p": np.nan, "n_run": q["n_places"], "diff_run": q["mean_diff"], "low_run": q["ci_low"],
               "high_run": q["ci_high"], "p_run": q["p_value"], "holm_run": q["p_holm"]}
        if len(d) >= 5:
            rng = np.random.default_rng(1)
            means = np.array([d[rng.integers(0, len(d), len(d))].mean() for _ in range(N_BOOT)])
            row.update(diff=d.mean(), low=np.quantile(means, 0.025), high=np.quantile(means, 0.975),
                       p=wilcoxon(d, zero_method="zsplit").pvalue if np.any(d != 0) else 1.0)
        rows.append(row)
    out = pd.DataFrame(rows)
    pv = out["p"].fillna(1.0).to_numpy()              # an impossible test counts in the family with p = 1
    holm, worst = np.empty(len(pv)), 0.0
    for i, k in enumerate(np.argsort(pv, kind="stable")):
        worst = max(worst, min(1.0, (len(pv) - i) * pv[k]))
        holm[k] = worst
    out["holm"] = holm
    return out


def problems(t: pd.DataFrame) -> list[str]:
    bad = []
    for _, r in t.iterrows():
        name = f"{r['group']}: {r['method_b']} minus {r['method_a']}"
        if int(r["n"]) != int(r["n_run"]):
            bad.append(f"{name}: {r['n']} places, the run says {r['n_run']}")
        if pd.isna(r["diff"]) != pd.isna(r["diff_run"]):
            bad.append(f"{name}: tested in only one of the two calculations")
            continue
        if pd.isna(r["diff"]):
            continue
        if abs(r["diff"] - r["diff_run"]) > 1e-9:
            bad.append(f"{name}: difference {r['diff']}, the run says {r['diff_run']}")
        width = max(r["high_run"] - r["low_run"], 1e-9)
        if max(abs(r["low"] - r["low_run"]), abs(r["high"] - r["high_run"])) > 0.1 * width + 1e-6:
            bad.append(f"{name}: 95% range {r['low']:.4f} to {r['high']:.4f}, the run says {r['low_run']:.4f} to {r['high_run']:.4f}")
        if (r["holm"] < 0.05 and r["diff"] > 0) != (r["holm_run"] < 0.05 and r["diff_run"] > 0) or (r["holm"] < 0.05) != (r["holm_run"] < 0.05):
            bad.append(f"{name}: another answer by the registered rule (Holm p {r['holm']:.3g}, the run says {r['holm_run']:.3g})")
    return bad


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--run", required=True)
    run = Path(ap.parse_args(argv).run)
    t = recompute(pd.read_csv(run / "backtest" / "results_per_place.csv", low_memory=False), pd.read_csv(run / "backtest" / "comparisons.csv"))
    print(t[["group", "method_a", "method_b", "n", "diff", "diff_run", "low", "low_run", "high", "high_run", "holm", "holm_run"]]
          .to_string(index=False, float_format=lambda v: f"{v:.4g}"))
    bad = problems(t)
    print("\n".join(bad) if bad else f"All {len(t)} registered comparisons agree with the run's table.")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
