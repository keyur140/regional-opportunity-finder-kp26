# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""Scores each counted live issue once, when its outcome is in the data (plan, section 4.9; docs/LIVE_PROTOCOL.md, rule 4).

    python tools/score_issue.py --run-dir outputs/runs/<run id>      # scores every counted issue that is due; often there is none

A country issue made from data year Y is due when the trade data contain year Y + 5.
- The candidates and their scores come from the sealed file countries/all_candidates.csv.gz.
- The outcome comes from the prepared data of the given run, by the study's own function: a product counts as newly strong
  when the country's average strength (RCA) over the years Y + 4 and Y + 5 is 1.0 or more.
- The metrics are the study's own: AUC, average precision and precision at 10 for each country, for method B (the lists),
  method A (relatedness density) and R (random order, with the seed rule of the history test).
A country or product that the new data no longer hold is left out and counted. The scores are descriptive and change no
registered test. Writes live/scores/<issue>.json and live/scores/<issue>_per_country.csv; an issue is never scored twice.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import sys
from pathlib import Path

import pandas as pd
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from rof.backtest import GroupData  # noqa: E402
from rof.features import cutoff_table  # noqa: E402
from rof.methods.baselines import score_random  # noqa: E402
from rof.stats import paired_compare, place_metrics  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
KEY = ["place_id", "activity_id"]
CANDIDATES = "countries/all_candidates.csv.gz"
METRICS = ("auc", "ap", "p_at_10")


def sealed_files(folder: Path) -> dict[str, str]:
    """File name -> SHA-256 of a sealed issue. Stops if one file is not the sealed one."""
    text = (folder / "SHA256SUMS.txt").read_bytes()
    root = (folder / "ISSUE_ROOT.txt").read_text(encoding="utf-8").split()[-1]
    if hashlib.sha256(text).hexdigest() != root:
        raise SystemExit(f"{folder}: SHA256SUMS.txt is not the sealed list.")
    files = {name: h for h, name in (line.split("  ", 1) for line in text.decode("utf-8").splitlines())}
    for name, h in files.items():
        if hashlib.sha256((folder / name).read_bytes()).hexdigest() != h:
            raise SystemExit(f"{folder}: {name} is not the sealed file.")
    return files


def score(folder: Path, data: pd.DataFrame, cfg: dict, seed: int) -> tuple[dict, pd.DataFrame]:
    """Scores of one issue against the prepared data `data` (which must contain the outcome years)."""
    man = json.loads((folder / "ISSUE_MANIFEST.json").read_text(encoding="utf-8"))
    ahead = int(man["horizon_years"])
    t = pd.read_csv(folder / CANDIDATES, dtype={c: str for c in KEY}, keep_default_na=False, float_precision="round_trip")
    year = int(t["data_year"].iloc[0])
    g = GroupData(data, {**cfg["features"], "candidate_max_rca": float("inf")})      # the outcome of every pair, not only of today's candidates
    seen = cutoff_table(g.years, g.places, g.acts, g.X, year, ahead, g.cfg)
    if seen.empty or int(seen["horizon"].iloc[0]) != ahead:
        raise SystemExit(f"{folder.name} is not due: the data do not contain {year + ahead}.")
    t["score_R"] = score_random(t, seed + year)
    t = t.merge(seen[KEY + ["label"]], on=KEY, how="left")
    known = t[t["label"].notna()]
    rows = [{"place_id": p, "method": m, **place_metrics(d["label"].to_numpy(), d[c].to_numpy())}
            for p, d in known.groupby("place_id") for m, c in (("R_random", "score_R"), ("A_density", "score_A"), ("B_ml", "score_B"))]
    per = pd.DataFrame(rows)
    wide = per.pivot(index="place_id", columns="method", values="auc")
    mean = {m: {k: round(float(d[k].mean()), 4) for k in METRICS} for m, d in per.groupby("method")}
    n = int(wide["B_ml"].notna().sum())

    def difference(other: str) -> dict:                                               # method B minus another method, over countries
        r = paired_compare(wide[other].to_numpy(), wide["B_ml"].to_numpy(), 10_000, seed)
        return {k: v if k in ("n_places", "p_value") else round(v, 4) for k, v in r.items()}

    out = {"issue": folder.name, "data_year": year, "outcome_years": [year + ahead - 1, year + ahead], "candidates": int(len(known)),
           "left_out_not_in_new_data": int(len(t) - len(known)), "became_strong": int(known["label"].sum()), "countries_with_auc": n, "mean": mean,
           "auc_B_minus_A": difference("A_density"), "auc_B_minus_R": difference("R_random"),
           "summary": f"Score (AUC) {mean['B_ml']['auc']:.3f}; classic formula {mean['A_density']['auc']:.3f}; random order "
                      f"{mean['R_random']['auc']:.3f} ({n} countries, outcome {year + ahead - 1} to {year + ahead})"}
    return out, per


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--run-dir", required=True, type=Path, help="a finished run whose data contain the outcome years")
    a = ap.parse_args(argv)
    cfg = yaml.safe_load((a.run_dir / "config_used.yaml").read_text(encoding="utf-8"))
    source, data, done = a.run_dir / "data" / "prepared_exports_country.csv", None, 0
    for folder in sorted((ROOT / "live" / "issues").glob("*/")):
        man = json.loads((folder / "ISSUE_MANIFEST.json").read_text(encoding="utf-8"))
        year, target = man["groups"]["exports_country"]["data_year"], ROOT / "live" / "scores" / f"{folder.name}.json"
        if target.exists():
            print(f"{folder.name}: already scored")
            continue
        if data is None:
            data = pd.read_csv(source, dtype={c: str for c in KEY}, keep_default_na=False, float_precision="round_trip", low_memory=False)
        if data["year"].max() < year + int(man["horizon_years"]):
            print(f"{folder.name}: not due; the data end in {data['year'].max()}, the outcome year is {year + int(man['horizon_years'])}")
            continue
        seal = sealed_files(folder)
        result, per = score(folder, data, cfg, int(cfg["seed"]))
        result.update(scored_utc=dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d"), outcome_data_run=a.run_dir.resolve().name,
                      outcome_data_sha256=hashlib.sha256(source.read_bytes()).hexdigest(), sealed_candidates_sha256=seal[CANDIDATES],
                      note="Descriptive (plan, section 4.9). Scored once; never changed afterwards.")
        target.parent.mkdir(parents=True, exist_ok=True)
        per.to_csv(target.with_name(f"{folder.name}_per_country.csv"), index=False, lineterminator="\n")
        target.write_text(json.dumps(result, indent=1) + "\n", encoding="utf-8")
        print(f"{folder.name}: {result['summary']}")
        done += 1
    print(f"{done} issue(s) scored")
    return 0


if __name__ == "__main__":
    sys.exit(main())
