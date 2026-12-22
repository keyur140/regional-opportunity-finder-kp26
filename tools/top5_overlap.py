# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""Do two methods give a place the same short list? Counts how many of the five best opportunities of one method are also among
the five best of another method, and how many of each list came true.

    python tools/top5_overlap.py --run <run folder>        (the registered run is on branch sealed-run-result)

- The order is the study's own: higher score first, equal scores in the order of the activity codes. "Came true" is the study's
  own outcome: the place was strong in the activity at the end of the test window.
- A run keeps its full ranking lists for the main test year only. For the practice years (2007 to 2009, countries) the tool makes
  the lists again from the run's data table with the registered code, and stops unless every score of every place is the one that
  the run saved.
- This count was made after the results were known. It describes the lists. It is not one of the registered tests.
Writes overlap.csv (one line for each data group, test and pair of methods), places.csv (one line for each place and test year)
and README.md into results/top5_overlap/ and, for India (non-commercial licence), results/top5_overlap_india_nc/.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
import make_results_report as R  # noqa: E402
from recheck_from_data import open_file  # noqa: E402

K = 5
YEAR = ["cutoff", "place_id"]
A, B = "A_density", "B_ml"
GROUPS = ["exports_country", "employment_taluka", "employment_district", "employment_state", "employment_country"]
PRACTICE = ("exports_country", [2007, 2008, 2009])            # the practice years in which both methods have a score
TEST = {"registered": "registered test", "exploratory": "practice years"}


def read(path) -> pd.DataFrame:
    return pd.read_csv(path, dtype={"place_id": str, "activity_id": str}, keep_default_na=False, na_values=[""], low_memory=False)


def short_lists(ranking: pd.DataFrame, k: int = K) -> pd.DataFrame:
    """One line for each place and test year: the k best of every method, best first, and how many of them came true."""
    out = ranking.groupby(YEAR).agg(candidates=("label", "size"), came_true=("label", "sum")).astype(int)
    for s in [c for c in ranking.columns if c.startswith("score_")]:
        best = ranking.sort_values([s, "activity_id"], ascending=[False, True]).groupby(YEAR).head(k).groupby(YEAR)
        out[s.replace("score_", "top5_")] = best["activity_id"].agg(";".join)
        out[s.replace("score_", "came_true_")] = best["label"].sum().astype(int)
    return out.reset_index()


def same(lists: pd.DataFrame, one: str, two: str) -> pd.Series:
    return pd.Series([len(set(a.split(";")) & set(b.split(";"))) for a, b in zip(lists["top5_" + one], lists["top5_" + two])], index=lists.index)


def summary(lists: pd.DataFrame, group: str, test: str, check: str) -> list[dict]:
    """One line for the classic formula against machine learning, and one for machine learning against each AI model."""
    pairs = [(A, B)] + [(B, c.replace("top5_", "")) for c in lists.columns if c.startswith("top5_C_")]
    rows = []
    for one, two in pairs:
        n = same(lists, one, two)
        rows.append({"group": group, "test": test, "years": " ".join(str(y) for y in sorted(lists["cutoff"].unique())), "method_1": one, "method_2": two,
                     "lists": len(n), "mean_same": n.mean(), **{f"same_{i}": int((n == i).sum()) for i in range(K + 1)},
                     "mean_jaccard": (n / (2 * K - n)).mean(), "mean_came_true_1": lists["came_true_" + one].mean(),
                     "mean_came_true_2": lists["came_true_" + two].mean(), "mean_came_true_random": lists["came_true_R_random"].mean(),
                     "known_answer_checks": check})
    return rows


def ranking_again(run: Path, table: pd.DataFrame, group: str, year: int) -> pd.DataFrame:
    """The ranking of a test year that the run did not keep, made with the registered code and compared with the run's scores."""
    from rof import backtest as study
    from rof.stats import place_metrics

    cfg = yaml.safe_load((run / "config_used.yaml").read_text(encoding="utf-8"))
    bt, seed = cfg["backtest"], int(cfg["seed"])
    data = study.GroupData(table, cfg["features"])
    out = data.table(year, int(bt["horizon"]))[["place_id", "activity_id", "cutoff", "horizon", "label", "density"]].reset_index(drop=True)
    full = data.table(year, int(bt["horizon"]))
    train = data.train_set(year, int(bt["horizon"]), int(bt["ml_max_train_rows"]), seed)
    settings, _ = study.ml_settings(cfg, train, seed)
    scores = {"R_random": study.score_random(full, seed + year), A: study.score_density(full), B: study.MLModel(seed, settings).fit(train).score(full)}
    saved = read(run / "backtest" / "results_per_place.csv")
    saved = saved[(saved["group"] == group) & (saved["cutoff"] == year)].set_index(["method", "place_id"])
    compared = 0
    for method, s in scores.items():
        out["score_" + method] = s
        for pid, i in out.groupby("place_id").indices.items():
            now = place_metrics(out["label"].to_numpy()[i], np.asarray(s)[i], int(bt["precision_k"]))
            for name, v in now.items():
                compared += 1
                if not np.isclose(v, saved.loc[(method, pid), name], rtol=0, atol=1e-12, equal_nan=True):
                    raise SystemExit(f"{group} {year}, {method}, {pid}: {name} is {v}, but the run saved {saved.loc[(method, pid), name]}")
    print(f"{group} {year}: ranking made again; {compared:,} scores compared with the run, all the same")
    return out


def share(a: int, b: int) -> str:
    return "under 1%" if 0 < a < b / 100 else f"{100 * a / b:.0f}%"


def page(rows: pd.DataFrame, india: bool, folder: Path) -> str:
    """README.md of a results folder: what was counted, the numbers as a table, and the SHA-256 of the files."""
    who = lambda m: R.SHORT.get(m, m)                                                                       # noqa: E731
    lines = [f"| {R.GROUP[r.group]}{'' if r.known_answer_checks == 'passed' else ' *'} | {r.years.split()[0]}{' to ' + r.years.split()[-1] if ' ' in r.years else ''}"
             f" ({TEST[r.test]}) | {who(r.method_1)} and {who(r.method_2)} | {r.lists:,} | {r.mean_same:.2f} | {share(r.same_0, r.lists)} | "
             f"{share(r.same_4 + r.same_5, r.lists)} | {r.mean_came_true_1:.2f} | {r.mean_came_true_2:.2f} | {r.mean_came_true_random:.2f} |" for r in rows.itertuples()]
    licence = ("CC BY-NC-SA 4.0 (non-commercial). Source data: Economic Census of India via SHRUG v2." if india else
               "CC BY 4.0. Source data: CEPII BACI (Etalab 2.0) and ILOSTAT (CC BY 4.0).")
    return "\n".join([
        f"# Do two methods give the same short list?{' (Indian groups)' if india else ''}", "", f"**Author:** {R.AUTHOR}", "", f"Licence: {licence}", "",
        "Not part of the registered plan; counted on 22 December 2026, after the results were known. It describes the lists and tests nothing. Made by `tools/top5_overlap.py`.", "",
        f"For each place, the {K} best opportunities of two methods are compared. \"On both lists\": how many of the {K} are the same. \"Came true\": how many of the {K} "
        "were strong in the place at the end of the test. All numbers are means over the places.", "",
        f"| Data group | 'Today' year | Two methods | Pairs of lists | On both lists, of {K} | None on both | 4 or 5 on both | Came true: first method | Came true: second method | Came true: random order |",
        "|---|---|---|---|---|---|---|---|---|---|", *lines, "",
        *(["\\* Machine learning failed one known-answer check in this data group (plan, section 4.8), so read this line with care.", ""]
          if (rows["known_answer_checks"] != "passed").any() else []),
        *(["In \"countries: new industries by jobs\", new industries came up in only 2 of the 35 countries, so its \"came true\" numbers say nothing.", ""] if not india else []),
        "| File | What it holds | SHA-256 |", "|---|---|---|",
        f"| `overlap.csv` | the table above with all its numbers: `same_0` to `same_{K}` count the places with that many on both lists | `{R.sha(folder / 'overlap.csv')}` |",
        f"| `places.csv` | one line for each place and test year: the {K} best of the classic formula and of machine learning, best first | `{R.sha(folder / 'places.csv')}` |", ""])


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--run", required=True, type=Path)
    ap.add_argument("--out", type=Path, default=ROOT / "results")
    a = ap.parse_args(argv)
    failed = R.checks_ok(a.run)[2]
    failed = set(failed[failed["method"] == B]["group"])
    rows, places = [], []
    for group in GROUPS:
        data = pd.read_csv(open_file(a.run, f"data/prepared_{group}.csv"))
        names = dict(data[["place_id", "place_name"]].drop_duplicates("place_id").to_numpy())
        lists = {"registered": short_lists(read(a.run / "backtest" / f"predictions_primary_{group}.csv"))}
        if group == PRACTICE[0]:
            lists["exploratory"] = pd.concat([short_lists(ranking_again(a.run, data, group, y)) for y in PRACTICE[1]], ignore_index=True)
        for test, t in lists.items():
            rows += summary(t, group, test, "B_ml failed one" if group in failed and test == "registered" else "passed")
            t = t.assign(group=group, test=test, place_name=t["place_id"].map(names), same_A_B=same(t, A, B))
            places.append(t[["group", "test", "cutoff", "place_id", "place_name", "candidates", "came_true", "same_A_B", f"came_true_{A}", f"came_true_{B}",
                             f"top5_{A}", f"top5_{B}"]])
    rows, places = pd.DataFrame(rows), pd.concat(places, ignore_index=True)
    for folder, india in ((a.out / "top5_overlap", False), (a.out / "top5_overlap_india_nc", True)):
        folder.mkdir(parents=True, exist_ok=True)
        mine = rows[rows["group"].map(R.is_india) == india]
        mine.to_csv(folder / "overlap.csv", index=False, float_format="%.6g", lineterminator="\n")
        places[places["group"].map(R.is_india) == india].to_csv(folder / "places.csv", index=False, lineterminator="\n")
        (folder / "README.md").write_text(page(mine, india, folder), encoding="utf-8")
    for r in rows.itertuples():
        print(f"{r.group:20} {r.test:11} {r.method_1:10} {r.method_2:26} lists {r.lists:5,}  same {r.mean_same:.2f} of {K}  none {r.same_0:5,}  "
              f"4 or 5: {r.same_4 + r.same_5:4,}  came true {r.mean_came_true_1:.2f} and {r.mean_came_true_2:.2f}, random {r.mean_came_true_random:.2f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
