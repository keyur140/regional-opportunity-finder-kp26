# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""Checks the practice run of 2 November 2026 (plan, section 2.2) against the registered plan and the registered run.

    python tools/recheck_exploratory.py --practice <its run folder> --registered <run folder of the registered run>

The practice run is on branch exploratory-run, the registered run on branch sealed-run-result.
1. The registered plan names the SHA-256 of the practice run's list of files. results/exploratory_run/ keeps this list and
   the run's manifest, so nobody can exchange them later.
2. Every file of the practice run must have the SHA-256 on that list. Four data tables are not on the branch: they are the
   tables of the registered run without the Indian census of 2013. They are made again here, and must match too. This shows
   that the answers of the registered test for India were not in the data of the practice run.
3. Every score that both runs have must be the same number: the software changed between them (0.3.0 to 0.5.0), the methods
   did not.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from recheck_from_data import open_file  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
KEEP = ROOT / "results" / "exploratory_run"
PLAN = ROOT / "prereg" / "OSF_preregistration.md"


def sha256_file(p: Path) -> str:
    with open(p, "rb") as fh:
        return hashlib.file_digest(fh, "sha256").hexdigest()


def list_in_the_plan() -> dict[str, str]:
    """File name -> SHA-256 for every file of the practice run. Stops if the list is not the one that the plan names."""
    root = sha256_file(KEEP / "SHA256SUMS.txt")
    if root not in PLAN.read_text(encoding="utf-8"):
        raise SystemExit(f"The registered plan does not name this list of files (SHA-256 {root}).")
    files = {name: h for h, name in (x.split("  ", 1) for x in (KEEP / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines())}
    if sha256_file(KEEP / "manifest.json") != files["manifest.json"]:
        raise SystemExit("results/exploratory_run/manifest.json is not the manifest on the list.")
    print(f"list of {len(files):,} files: the registered plan names its SHA-256, {root}")
    return files


def table_without_later_census(registered: Path, name: str, last_census: int) -> tuple[str, int]:
    """SHA-256 of a data table of the registered run without the lines of later censuses, and how many lines these are."""
    import gzip

    p, h, left_out = open_file(registered, name), hashlib.sha256(), 0
    with (gzip.open if p.suffix == ".gz" else open)(p, "rb") as fh:
        for i, line in enumerate(fh):
            if i and "employment" in name and int(line.rsplit(b",", 2)[1]) > last_census:        # the last two columns are year and value
                left_out += 1
            else:
                h.update(line)
    return h.hexdigest(), left_out


def check_files(practice: Path, registered: Path, files: dict[str, str]) -> list[str]:
    stated = json.loads((KEEP / "manifest.json").read_text(encoding="utf-8"))["exploratory"]
    wrong, here, again, left_out = [], 0, 0, 0
    for name, h in files.items():
        if (practice / name).exists():
            here, mine = here + 1, sha256_file(practice / name)
        elif name.startswith("data/prepared_"):
            mine, n = table_without_later_census(registered, name, int(stated["census_last_year"]))
            again, left_out = again + 1, left_out + n
        else:
            mine = "missing"
        if mine != h:
            wrong.append(f"{name}: {'missing' if mine == 'missing' else 'not the file on the list'}")
    print(f"files: {here:,} are here and compared; {again} data tables made again from the registered run")
    if again and left_out != stated["rows_removed"]:
        wrong.append(f"{left_out:,} lines of later censuses left out, but the manifest says {stated['rows_removed']:,}")
    elif again:
        print(f"lines of later censuses left out: {left_out:,}, as the manifest says")
    return wrong


def check_scores(practice: Path, registered: Path) -> list[str]:
    key, name = ["group", "cutoff", "method", "place_id"], "backtest/results_per_place.csv"
    a, b = (pd.read_csv(run / name, dtype={"place_id": str}, keep_default_na=False, na_values=[""], float_precision="round_trip", low_memory=False)
            for run in (practice, registered))
    both = a.merge(b, on=key, how="left", suffixes=("", "_registered"), indicator=True, validate="one_to_one")
    alone = int((both["_merge"] != "both").sum())
    wrong = [f"scores: {alone:,} of {len(both):,} rows are not in the registered run"] if alone else []
    for c in ("horizon", "n", "positives", "auc", "ap", "p_at_10"):
        n = int((~np.isclose(both[c].astype(float), both[c + "_registered"].astype(float), rtol=0, atol=0, equal_nan=True)).sum())
        if n and not alone:
            wrong.append(f"scores: {c} differs in {n:,} of {len(both):,} rows")
    print(f"scores per place: {len(both):,} rows compared")
    return wrong


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--practice", required=True, type=Path)
    ap.add_argument("--registered", required=True, type=Path)
    a = ap.parse_args(argv)
    files = list_in_the_plan()
    wrong = check_files(a.practice, a.registered, files) + check_scores(a.practice, a.registered)
    print("\n".join("WRONG  " + w for w in wrong) or "Everything agrees.")
    return 1 if wrong else 0


if __name__ == "__main__":
    sys.exit(main())
