# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""The complete country forecast behind a live issue: the scores of methods A and B for every candidate.

    python tools/all_candidates.py --run-dir outputs/runs/<run id> --out all_candidates.csv.gz

A run writes only the 10 best products of each country. An issue is scored later with the metrics of the history test
(plan, sections 4.1 and 4.9: AUC, average precision, precision at 10), and these need a score for every candidate. So this
tool calls the study's own forecast function (rof.opportunities.forecast_group) on the run's prepared data, with the
settings file of the run, and keeps the whole table. Then it compares the table with the lists that the run wrote: every
chance, relatedness, strength and rank must be the same, and every held-back product too (numbers may differ after the 9th
digit, because two computers round differently). If anything else differs, it stops.

Columns: place_id, activity_id, data_year, score_A (relatedness density), score_B (chance from method B), rank_B, and
safety_level (1 = weapons, ammunition, explosives: never shown as an opportunity; in this table only because the metrics
count every candidate, as in the history test).
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from rof.backtest import GroupData  # noqa: E402
from rof.opportunities import forecast_group  # noqa: E402
from rof.safety import SafetyPolicy  # noqa: E402

GROUP = "exports_country"
KEY = ["place_id", "activity_id"]


class KeepAll:
    """The run's safety policy, unchanged. It also keeps the table of all candidates that the study code hands to it."""

    def __init__(self, policy: SafetyPolicy):
        self.policy, self.version, self.table = policy, policy.version, None

    def classify(self, tab: pd.DataFrame) -> pd.DataFrame:
        levels = self.policy.classify(tab)
        self.table = pd.concat([tab, levels], axis=1)
        return levels


class NoRecord:
    """Takes the notes that the study code writes into a run manifest."""

    def stage(self, *a, **k):
        pass


def read(path: Path, **k) -> pd.DataFrame:
    return pd.read_csv(path, float_precision="round_trip", low_memory=False, **k)


def complete_scores(run: Path) -> pd.DataFrame:
    """All candidates of the newest data year with their scores; checked against the run's own lists."""
    cfg = yaml.safe_load((run / "config_used.yaml").read_text(encoding="utf-8"))
    used = run / "safety_policy_used.yaml"
    keep = KeepAll(SafetyPolicy.load(used, cfg["data"]["source"] == "synthetic") if used.exists() else SafetyPolicy.empty())
    data = read(run / "data" / f"prepared_{GROUP}.csv", dtype={c: str for c in KEY}, keep_default_na=False, na_values=[""])
    top, _, held = forecast_group(GROUP, GroupData(data, cfg["features"]), cfg, None, NoRecord(), keep)
    t = keep.table
    wrong = differences(run, t, top, held)
    if wrong:
        raise SystemExit("The complete table is not the forecast of this run, so nothing is written:\n  " + "\n  ".join(wrong))
    return pd.DataFrame({**{c: t[c] for c in KEY}, "data_year": t["cutoff"].astype(int), "score_A": t["density"], "score_B": t["ml_prob"],
                         "rank_B": t["rank_all"].astype(int), "safety_level": t["safety_level"].astype(int)}).reset_index(drop=True)


def differences(run: Path, table: pd.DataFrame, top: pd.DataFrame, held: pd.DataFrame) -> list[str]:
    """What is not the same number here and in the run's own files (empty = everything agrees)."""
    lists, log = (read(run / "forecast" / f"{name}.csv") for name in ("opportunities", "safety_exclusions_log"))
    lists, log = lists[lists["group"] == GROUP], log[log["group"] == GROUP]
    by_b = bool((lists["method_used"] == "B_ml").all())     # when an AI model re-ordered the lists, B's chances are compared, not the ranks
    wrong = []

    def same(what: str, mine: pd.DataFrame, theirs: pd.DataFrame, columns: list[str], every_row: bool) -> None:
        both = mine[KEY + columns].merge(theirs[KEY + columns], on=KEY, how="outer" if every_row else "right",
                                         suffixes=("", "_run"), indicator=True)
        alone = int((both["_merge"] != "both").sum())
        if alone or not len(theirs):
            wrong.append(f"{what}: {alone} rows are in one of the two only, {len(theirs)} rows in the run")
        for c in columns if not alone else []:
            n = int((~np.isclose(both[c].astype(float), both[c + "_run"].astype(float), rtol=1e-9, atol=1e-12, equal_nan=True)).sum())
            if n:
                wrong.append(f"{what}: {c} differs in {n} of {len(both)} rows")

    same("chances and features", table, lists, ["ml_prob", "density", "rca_now", "pci"], False)
    if by_b:
        same("lists", top, lists, ["final_score", "rank_all", "rank"], True)
    if len(log) or len(held):
        same("held-back products", held, log, ["final_score", "rank_if_shown"] if by_b else [], True)
    return wrong


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--run-dir", required=True, type=Path)
    ap.add_argument("--out", required=True, type=Path)
    a = ap.parse_args(argv)
    t = complete_scores(a.run_dir)
    t.to_csv(a.out, index=False, lineterminator="\n")
    print(f"{len(t):,} candidates of {t['place_id'].nunique()} countries, data year {int(t['data_year'].iloc[0])}: same numbers as the run's lists")
    return 0


if __name__ == "__main__":
    sys.exit(main())
