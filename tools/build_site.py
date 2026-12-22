# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""Builds the public live page (a static website) from one sealed issue.

    python tools/build_site.py --issue-dir live/practice/2026-Q4 --out site

The page lets anyone search a country, Indian state, district or taluka and see its ranked opportunities, in an
Easy view (plain sentences) or an Expert view (all numbers). It also shows the ledger (every sealed issue with its
seal and scoring status) and the track record (history-test scores from the result tables in the repository).
Every number shown is copied from the sealed issue files and result tables; the page computes nothing.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

import pandas as pd

from display_names import by_first_words, code, every_name, most_common, official, place, products, title

ROOT = Path(__file__).resolve().parents[1]
LEVELS = [("country", "countries/opportunities.csv", "countries/strengths.csv"),
          ("state", "india-CC-BY-NC-SA/states_opportunities.csv", "india-CC-BY-NC-SA/states_strengths.csv"),
          ("district", "india-CC-BY-NC-SA/districts_opportunities.csv", "india-CC-BY-NC-SA/districts_strengths.csv"),
          ("taluka", "india-CC-BY-NC-SA/talukas_opportunities.csv.gz", "india-CC-BY-NC-SA/talukas_strengths.csv.gz")]


def _num(v, nd):
    return None if v is None or (isinstance(v, float) and math.isnan(v)) else round(float(v), nd)


def _txt(v):
    return None if v is None or (isinstance(v, float) and math.isnan(v)) else str(v)


def _in_group(r) -> int:
    """How many products the customs group holds, when the name on the page does not show all their names (else 0)."""
    group = products(r.activity_name, r.activity_id)
    return len(group) if group and title(r.activity_name, r.activity_id, 120) != every_name(group) else 0


def place_records(opp: pd.DataFrame, stg: pd.DataFrame) -> dict:
    out = {}
    top_strengths = {k: g.sort_values("rank").head(8) for k, g in stg.groupby("place_id")}
    for pid, g in opp.groupby("place_id"):
        g = g.sort_values("rank")
        first = g.iloc[0]
        out[pid] = {
            "n": place(first.place_name), "y": int(first.data_year), "m": _txt(first.method_used),
            "o": [[int(r["rank"]), title(r.activity_name, r.activity_id, 120), _num(r.ml_prob, 4), _num(r.density, 4), _num(r.growth_pct_per_year, 1),
                   _num(r.pci, 2), int(r.safety_level), _txt(r.safety_warning), _txt(r.safety_source), _txt(r.related_strengths),
                   r.fact_sha256, code(r.activity_id), _in_group(r)] for _, r in g.iterrows()],
            "s": [[title(r.activity_name, r.activity_id, 60), _num(r.rca, 2), code(r.activity_id)] for _, r in top_strengths.get(pid, pd.DataFrame()).iterrows()],
        }
    return out


def ledger() -> list[dict]:
    """Every sealed issue in the repository (practice and counted), newest first, with its seal, scoring status and the
    links to its permanent records (<issue>_records.json next to the sealed folder, written by tools/issue_records.py).
    Scores are read from live/scores/<issue>.json when that file exists; nothing is computed here."""
    rows = []
    for kind_dir, counted in (("issues", True), ("practice", False)):
        for d in sorted((ROOT / "live" / kind_dir).glob("*/")):
            mf = d / "ISSUE_MANIFEST.json"
            if not mf.exists():
                continue
            man = json.loads(mf.read_text(encoding="utf-8"))
            root = (d / "ISSUE_ROOT.txt").read_text(encoding="utf-8").strip().splitlines()[-1].split()[-1]
            g = man.get("groups", {})
            cy = (g.get("exports_country") or {}).get("data_year")
            sf = ROOT / "live" / "scores" / f"{man['issue']}.json"
            score = json.loads(sf.read_text(encoding="utf-8")) if sf.exists() else None
            rf = d.parent / f"{d.name}_records.json"
            kept = json.loads(rf.read_text(encoding="utf-8")) if rf.exists() else {}
            if not counted:
                status = "Practice: never scored"
            elif score:
                status = "Scored"
            else:
                status = f"Waiting: scored once, when trade data for {cy + int(man.get('horizon_years', 5))} exist" if cy else "Waiting for outcome data"
            rows.append({"issue": man["issue"], "counted": counted, "kind": man["kind"], "status": status, "score": score,
                         "country_year": cy, "india_year": (g.get("employment_state") or {}).get("data_year"),
                         "places": int(sum(v.get("places", 0) for v in g.values())), "run": man.get("made_from_run"),
                         "software": man.get("software_version"), "methods": man.get("method_used"), "root": root,
                         "folder": f"live/{kind_dir}/{d.name}", "records": {k: kept[k]["url"] for k in ("osf", "release") if k in kept}})
    return sorted(rows, key=lambda r: (r["issue"], r["counted"]), reverse=True)


def track_record() -> dict:
    """History-test scores copied from the result tables in the repository: the registered test when its tables
    exist (results/registered/ and, for India, results/registered_india_nc/), and the exploratory early-years run. "five"
    counts what two methods have in common among their five best (tools/top5_overlap.py).
    Nothing is computed here except rounding. Yearly scores that rest on fewer than 5 places are left out."""
    out = {"registration": None, "registered": None, "exploratory": None}
    rj = ROOT / "live" / "REGISTERED.json"
    if rj.exists():
        out["registration"] = json.loads(rj.read_text(encoding="utf-8"))

    def table(folders, name):
        found = [ROOT / "results" / f / name for f in folders if (ROOT / "results" / f / name).exists()]
        return pd.concat([pd.read_csv(p) for p in found], ignore_index=True) if found else None

    for key, folders in (("registered", ("registered", "registered_india_nc")), ("exploratory", ("exploratory_countries",))):
        d = table(folders, "leaderboard_by_year.csv")
        if d is None:
            continue
        d = d[d["method"].isin(["R_random", "A_density", "B_ml"]) | d["method"].str.startswith("C_")]
        years = table(folders, "places_by_year.csv")
        few = set() if years is None else {(r.group, r.cutoff) for r in years.itertuples() if r.places_with_score < 5}
        rec = {"by_year": [[r.group, int(r.cutoff), r.method, _num(r.auc, 3), _num(r.p_at_10, 3)]
                           for r in d.itertuples() if (r.group, r.cutoff) not in few],
               "few": sorted({g for g, _ in few}), "tests": [], "answers": [], "five": []}
        c = table(folders, "comparisons.csv")
        if c is not None:
            c = c[c["metric"] == "auc"]
            rec["tests"] = [[r.analysis, r.group, r.method_a, r.method_b, int(r.n_places), _num(r.mean_a, 3), _num(r.mean_b, 3),
                             _num(r.mean_diff, 3), _num(r.ci_low, 3), _num(r.ci_high, 3), _num(r.p_holm, 4), _txt(getattr(r, "gate_status", None))]
                            for r in c.itertuples()]
        h = table(folders, "hypotheses.csv")
        if h is not None:
            rec["answers"] = [[r.hypothesis, r.group, r.method_a, r.method_b, _num(r.n_places, 0), _num(r.mean_a, 3), _num(r.mean_b, 3),
                               _num(r.mean_diff, 3), _num(r.ci_low, 3), _num(r.ci_high, 3), _num(r.p_holm, 4), r.verdict]
                              for r in h.itertuples()]
        o = table(("top5_overlap", "top5_overlap_india_nc"), "overlap.csv")
        if o is not None:
            rec["five"] = [[r.group, str(r.years), r.method_1, r.method_2, int(r.lists), _num(r.mean_same, 2), [int(getattr(r, f"same_{i}")) for i in range(6)],
                            [_num(r.mean_came_true_1, 2), _num(r.mean_came_true_2, 2)], str(r.years).isdigit() and (r.group, int(r.years)) in few]
                           for r in o.itertuples() if r.test == key]
        out[key] = rec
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
        common[level] = [[title(name, i, 100), n, code(i)] for name, i, n in most_common(opp[opp["rank"] <= 3], 8)]
    meta = {"issue": man["issue"], "kind": man["kind"], "practice": man["kind"].startswith("PRACTICE"), "root": root,
            "run": man["made_from_run"], "software": man["software_version"], "method": man["method_used"],
            "groups": man["groups"], "common": common, "horizon": man["horizon_years"],
            "report": (issue_dir / "report" / "WORLD_REPORT.pdf").exists()}
    if meta["report"]:
        import shutil

        shutil.copytree(issue_dir / "report", out / "report", dirs_exist_ok=True)
    (out / "data" / "index.json").write_text(json.dumps(index, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    names = {f"HS {h}": list(by_first_words(g).items()) for h, g in official().items()}                  # read only when a reader opens a group
    (out / "data" / "products.json").write_text(json.dumps(names, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    (out / "data" / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
    (out / "data" / "ledger.json").write_text(json.dumps(ledger(), ensure_ascii=False, indent=1), encoding="utf-8")
    (out / "data" / "track.json").write_text(json.dumps(track_record(), ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    (out / "index.html").write_text((ROOT / "tools" / "site_template.html").read_text(encoding="utf-8"), encoding="utf-8")
    (out / ".nojekyll").write_text("", encoding="utf-8")
    size = sum(p.stat().st_size for p in out.rglob("*") if p.is_file())
    print(f"Site written to {out}: {len(index)} places, {size / 1e6:.1f} MB")
    return 0


if __name__ == "__main__":
    sys.exit(main())
