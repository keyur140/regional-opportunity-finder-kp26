# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""Builds the public live page (a static website) from one sealed issue.

    python tools/build_site.py --issue-dir live/practice/2026-Q4 --out site

The page lets anyone search a country, Indian state, district or taluka and see its ranked opportunities.
Every number shown is copied from the sealed issue files; the page computes nothing.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
LEVELS = [("country", "countries/opportunities.csv", "countries/strengths.csv"),
          ("state", "india-CC-BY-NC-SA/states_opportunities.csv", "india-CC-BY-NC-SA/states_strengths.csv"),
          ("district", "india-CC-BY-NC-SA/districts_opportunities.csv", "india-CC-BY-NC-SA/districts_strengths.csv"),
          ("taluka", "india-CC-BY-NC-SA/talukas_opportunities.csv.gz", "india-CC-BY-NC-SA/talukas_strengths.csv.gz")]


def _num(v, nd):
    return None if v is None or (isinstance(v, float) and math.isnan(v)) else round(float(v), nd)


def _fix(t):
    """Repairs names that the source file stored with a broken encoding (display only)."""
    try:
        return str(t).encode("latin-1").decode("utf-8")
    except (UnicodeEncodeError, UnicodeDecodeError):
        return str(t)


def _txt(v):
    return None if v is None or (isinstance(v, float) and math.isnan(v)) else str(v)


def place_records(opp: pd.DataFrame, stg: pd.DataFrame) -> dict:
    out = {}
    top_strengths = {k: g.sort_values("rank").head(8) for k, g in stg.groupby("place_id")}
    for pid, g in opp.groupby("place_id"):
        g = g.sort_values("rank")
        first = g.iloc[0]
        out[pid] = {
            "n": _fix(first.place_name), "y": int(first.data_year), "m": _txt(first.method_used),
            "o": [[int(r["rank"]), r.activity_name, _num(r.ml_prob, 4), _num(r.density, 4), _num(r.growth_pct_per_year, 1),
                   _num(r.pci, 2), int(r.safety_level), _txt(r.safety_warning), _txt(r.safety_source), _txt(r.related_strengths),
                   r.fact_sha256] for _, r in g.iterrows()],
            "s": [[r.activity_name, _num(r.rca, 2)] for _, r in top_strengths.get(pid, pd.DataFrame()).iterrows()],
        }
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--issue-dir", required=True)
    ap.add_argument("--out", default="site")
    a = ap.parse_args()
    issue_dir, out = Path(a.issue_dir), Path(a.out)
    man = json.loads((issue_dir / "ISSUE_MANIFEST.json").read_text(encoding="utf-8"))
    root = (issue_dir / "ISSUE_ROOT.txt").read_text(encoding="utf-8").strip().splitlines()[-1].split()[-1]
    (out / "data").mkdir(parents=True, exist_ok=True)
    index, common = [], {}
    for level, of, sf in LEVELS:
        if not (issue_dir / of).exists():
            continue
        opp = pd.read_csv(issue_dir / of, low_memory=False)
        stg = pd.read_csv(issue_dir / sf, low_memory=False)
        recs = place_records(opp, stg)
        if level in ("country", "state"):
            chunks = {level: recs}
            chunk_of = {pid: level for pid in recs}
        else:  # one file per Indian state, so a phone only downloads the state it needs
            state_of = {pid: pid.split("-")[1][1:3] for pid in recs}
            chunks, chunk_of = {}, {}
            for pid, r in recs.items():
                key = f"{level}_S{state_of[pid]}"
                chunks.setdefault(key, {})[pid] = r
                chunk_of[pid] = key
        for key, d in chunks.items():
            (out / "data" / f"{key}.json").write_text(json.dumps(d, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        for pid, r in sorted(recs.items(), key=lambda kv: kv[1]["n"]):
            index.append([pid, r["n"], level[0], chunk_of[pid]])
        top3 = opp[opp["rank"] <= 3].activity_name.value_counts().head(8)
        common[level] = [[k, int(v)] for k, v in top3.items()]
    meta = {"issue": man["issue"], "kind": man["kind"], "practice": man["kind"].startswith("PRACTICE"), "root": root,
            "run": man["made_from_run"], "software": man["software_version"], "method": man["method_used"],
            "groups": man["groups"], "common": common, "horizon": man["horizon_years"],
            "report": (issue_dir / "report" / "WORLD_REPORT.pdf").exists()}
    if meta["report"]:
        import shutil

        shutil.copytree(issue_dir / "report", out / "report", dirs_exist_ok=True)
    (out / "data" / "index.json").write_text(json.dumps(index, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    (out / "data" / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
    (out / "index.html").write_text((ROOT / "tools" / "site_template.html").read_text(encoding="utf-8"), encoding="utf-8")
    (out / ".nojekyll").write_text("", encoding="utf-8")
    size = sum(p.stat().st_size for p in out.rglob("*") if p.is_file())
    print(f"Site written to {out}: {len(index)} places, {size / 1e6:.1f} MB")
    return 0


if __name__ == "__main__":
    sys.exit(main())
