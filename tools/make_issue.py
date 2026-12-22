# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""Seals one live issue (a dated set of forward-looking opportunity lists) from a finished run.

    python tools/make_issue.py --run-dir outputs/runs/<run id> --issue 2026-Q4 --practice

Writes live/practice/<issue>/ (or live/issues/<issue>/ without --practice):
    countries/opportunities.csv, countries/strengths.csv           CC BY 4.0
    countries/all_candidates.csv.gz                                CC BY 4.0 (every candidate with its scores)
    india-CC-BY-NC-SA/{states,districts,talukas}_*.csv(.gz)        CC BY-NC-SA 4.0 (SHRUG source data)
    ISSUE_MANIFEST.json, SHA256SUMS.txt, ISSUE_ROOT.txt
The lists are copied from the run's forecast files without a change. They hold the 10 best products of each place. The
later score of the country lists needs every candidate, so tools/all_candidates.py adds the complete table: the study's
own forecast function on the run's data, checked against the run's lists. A sealed issue is never made again.

Known-answer checks (plan, section 4.8): when a check that affects every method failed (G1, G2), no issue is sealed. When
the method behind the lists failed a check in one data group, the lists of that group are sealed with this fact written
in the manifest ("failed_checks"), and the live page shows it on every place of the group.
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import io
import json
import sys
from pathlib import Path

import pandas as pd

from all_candidates import complete_scores

ROOT = Path(__file__).resolve().parents[1]
OPP_COLS = ["place_id", "place_name", "parent_id", "continent", "rank", "rank_all", "activity_id", "activity_name",
            "ml_prob", "final_score", "method_used", "density", "rca_now", "pci", "growth_pct_per_year", "world_size",
            "safety_level", "safety_label", "safety_warning", "safety_source", "related_strengths", "data_year", "fact_sha256"]
STR_COLS = ["place_id", "rank", "activity_id", "activity_name", "rca", "value_now", "data_year"]
INDIA = {"employment_state": "states", "employment_district": "districts", "employment_taluka": "talukas"}


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def failed_checks(run: Path) -> pd.DataFrame:
    """The known-answer checks that this run did not pass."""
    k = pd.read_csv(run / "checks" / "known_answer_checks.csv")
    return k[k["passed"].astype(str).str.lower() != "true"]


def write_csv(df: pd.DataFrame, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    data = df.to_csv(index=False, lineterminator="\n").encode("utf-8")
    if path.suffix == ".gz":
        buf = io.BytesIO()
        with gzip.GzipFile(fileobj=buf, mode="wb", mtime=0) as fh:  # mtime=0: same bytes every time
            fh.write(data)
        data = buf.getvalue()
    path.write_bytes(data)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--run-dir", required=True)
    ap.add_argument("--issue", required=True, help="for example 2026-Q4")
    ap.add_argument("--practice", action="store_true")
    ap.add_argument("--no-india", action="store_true")
    a = ap.parse_args()
    run = Path(a.run_dir)
    out = ROOT / "live" / ("practice" if a.practice else "issues") / a.issue
    if out.exists():
        print(f"{out} already exists. A sealed issue is never made again.")
        return 1
    man = json.loads((run / "manifest.json").read_text(encoding="utf-8"))
    if man["config"]["data"]["source"] != "real":
        print("This run uses demo data. Issues are made from real-data runs only.")
        return 1
    if not a.practice and man["config"].get("run_type", "confirmatory") == "exploratory":
        print("An exploratory run can only make a practice issue.")
        return 1
    bad = failed_checks(run)
    if (bad["method"] == "all").any():
        print("A known-answer check of the scoring code failed. No issue is sealed.\n" + bad.to_string())
        return 1
    opp = pd.read_csv(run / "forecast" / "opportunities.csv", low_memory=False)

    def failed(d: pd.DataFrame, g: str) -> list[str]:
        """Failed checks of the method behind these lists: B, and the AI model when it made the final order."""
        behind = {"B_ml", *d["method_used"].dropna().str.replace(":", "-")}
        return [f"{r.gate} ({r.method})" for r in bad.itertuples() if r.method in behind and r.group in (g, "probe")]
    stg = pd.read_csv(run / "forecast" / "strengths.csv", low_memory=False)
    groups = {}
    c = opp[opp.group == "exports_country"]
    if not a.practice and set(c["method_used"]) - {"B_ml"}:
        print("An AI model re-ordered these country lists. The complete table holds the scores of methods A and B only, so the "
              "lists could not be scored later. No counted issue is sealed; make the run without an AI model, as the 3-month routine does.")
        return 1
    if len(c):
        every = complete_scores(run)                                         # stops here, before a file is written, if it is not the run's forecast
        write_csv(every, out / "countries" / "all_candidates.csv.gz")
        write_csv(c[OPP_COLS], out / "countries" / "opportunities.csv")
        write_csv(stg[stg.group == "exports_country"][STR_COLS], out / "countries" / "strengths.csv")
        groups["exports_country"] = {"places": int(c.place_id.nunique()), "data_year": int(c.data_year.max()),
                                     "licence": "CC BY 4.0", "source": "CEPII BACI", "looks_ahead": "5 years", "failed_checks": failed(c, "exports_country"),
                                     "all_candidates": len(every)}
    if not a.no_india:
        for g, name in INDIA.items():
            d = opp[opp.group == g]
            if not len(d):
                continue
            ext = ".csv.gz" if name == "talukas" else ".csv"
            write_csv(d[OPP_COLS], out / "india-CC-BY-NC-SA" / f"{name}_opportunities{ext}")
            write_csv(stg[stg.group == g][STR_COLS], out / "india-CC-BY-NC-SA" / f"{name}_strengths{ext}")
            groups[g] = {"places": int(d.place_id.nunique()), "data_year": int(d.data_year.max()),
                         "licence": "CC BY-NC-SA 4.0", "source": "Economic Census of India via SHRUG v2",
                         "looks_ahead": "to the next census, 7 to 8 years later", "failed_checks": failed(d, g)}
        if (out / "india-CC-BY-NC-SA").exists():
            (out / "india-CC-BY-NC-SA" / "LICENCE.md").write_text(
                "# Licence of this folder\n\nThese tables are built from SHRUG (Economic Census of India) data and carry "
                "**CC BY-NC-SA 4.0** (non-commercial, share-alike), because the source data does. "
                "Credit: Asher, Lunt, Matsuura and Novosad (2021), SHRUG, Development Data Lab; and this project (see CITATION.cff).\n",
                encoding="utf-8")
    issue = {
        "issue": a.issue, "kind": "PRACTICE (never counted or scored)" if a.practice else "COUNTED",
        "made_from_run": man["run_id"], "run_type": man["config"].get("run_type", "confirmatory"),
        "software_version": man.get("software_version"), "code_sha256": man["code_sha256"]["combined"],
        "config_sha256": man["config_sha256"], "method_used": sorted(opp.method_used.dropna().unique().tolist()),
        "groups": groups, "horizon_years": 5,
        "run_manifest_sha256": sha256_bytes((run / "manifest.json").read_bytes()),
        "run_sha256sums_sha256": sha256_bytes((run / "SHA256SUMS.txt").read_bytes()),
        "author_name": man["author_name"], "author_orcid": man["author_orcid"],
        "publisher": "KP26 Research Lab (independent; not a registered company)",
        "note": "The lists are copied unchanged from the run's forecast files. Safety level 1 activities are not in the lists. countries/all_candidates.csv.gz "
                "holds every candidate with the scores of methods A and B, because the later score counts them all; level 1 is marked there.",
    }
    (out / "ISSUE_MANIFEST.json").write_text(json.dumps(issue, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    files = sorted(p for p in out.rglob("*") if p.is_file())
    sums = "".join(f"{sha256_bytes(p.read_bytes())}  {p.relative_to(out).as_posix()}\n" for p in files)
    (out / "SHA256SUMS.txt").write_text(sums, encoding="utf-8")
    root = sha256_bytes(sums.encode("utf-8"))
    (out / "ISSUE_ROOT.txt").write_text(f"{issue['kind']}\nissue {a.issue}\nroot {root}\n", encoding="utf-8")
    print(f"Sealed {out.relative_to(ROOT)}  root {root}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
