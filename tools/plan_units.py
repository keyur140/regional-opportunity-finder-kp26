# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""Looks at the units in the AI-written plans of a run. The number checker of the study (rof/numcheck.py) compares the
digits with the facts; it does not look at the unit. This tool counts, among the plans that passed the checker:

1. wrong money sign: in a plan about jobs, a number with a currency sign or word next to it; in a plan about exports
   (US dollars), the sign or word of another currency;
2. wrong size word: a number followed by thousand, million, billion or trillion that, read with this word, is neither
   the size of the activity in this place nor its total size.

Other wrong units, such as "vehicles" for jobs, are not counted, so the counts are a lower limit.

    python tools/plan_units.py --run sealed/20261219T060431Z_real_7d8cc83b

Used by tools/make_results_report.py for docs/RESULTS.md. The plans belong to the forward-looking lists, not to any test.
"""
from __future__ import annotations

import argparse
import gzip
import json
import re
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from rof.numcheck import NUM_RE  # noqa: E402

SIZE = {"thousand": 1e3, "k": 1e3, "million": 1e6, "mn": 1e6, "m": 1e6, "billion": 1e9, "bn": 1e9, "b": 1e9, "trillion": 1e12}
WORD = r"(thousand|million|billion|trillion|bn|mn|[KMB])\b"
DOLLAR, OTHER = r"\$|USD|(?:US )?dollars?", r"€|£|₹|¥|EUR|GBP|INR|HKD|SEK|euros?|rupees?|Rs\.?"
ASKED = re.compile(r"Place: (.*?)\. Activity: (.*) \((employment|exports)\)\. Related existing strengths: .*\nFacts: (\[.*?\])\nWrite: ", re.S)


def unit_errors(text: str, facts: dict, about_jobs: bool) -> set[str]:
    """Which of the two unit errors a plan has."""
    out, money = set(), f"(?:{DOLLAR}|{OTHER})" if about_jobs else f"(?:{OTHER})"
    sizes = [float(facts[k]) for k in ("current_value", "world_market_size") if facts.get(k) is not None]
    for m in NUM_RE.finditer(text):
        raw = m.group(0).strip()
        if raw.endswith("%"):
            continue
        before, after = text[max(0, m.start() - 12):m.start()], text[m.end():m.end() + 24]
        word = re.match(r"\s*" + WORD, after)
        rest = after[word.end():] if word else after
        if re.search(rf"(?<![A-Za-z]){money}\s*$", before) or re.match(rf"\s*\(?{money}(?![A-Za-z])", rest):
            out.add("wrong money sign")
        if word:
            by = SIZE[word[1].lower()]
            value, decimals = float(raw.replace(",", "")) * by, len(raw.partition(".")[2])
            if not any(abs(value - s) <= max(0.011 * abs(s), 0.5 * 10 ** -decimals * by) for s in sizes):
                out.add("wrong size word")
    return out


def calls_file(run: Path) -> Path | None:
    """The log of all AI calls: inside the run, or compressed next to it (branch sealed-run-result)."""
    return next((p for p in (run / "logs" / "llm_calls.jsonl", run.parent / "big_files" / "llm_calls.jsonl.gz") if p.exists()), None)


def shown_plans(run: Path) -> pd.DataFrame:
    """One row per AI-written plan that passed the number checker and stands in a place report."""
    audit = pd.read_csv(run / "reports" / "plan_audit.csv", usecols=["group", "place_id", "activity_id", "status"])
    lists = pd.read_csv(run / "forecast" / "opportunities.csv", low_memory=False)
    d = audit[audit["status"] == "llm_checked"].merge(lists, on=["group", "place_id", "activity_id"])
    key = {}
    p = calls_file(run)
    with (gzip.open(p, "rt", encoding="utf-8") if p.suffix == ".gz" else open(p, encoding="utf-8")) as h:
        for line in h:                       # the last answer to a question is the one that was kept
            c = json.loads(line)
            m = ASKED.match(c["user"])
            if m:
                facts = {f["name"]: f["value"] for f in json.loads(m[4])}
                key[(m[1], m[2], m[3], facts["rank"], facts["data_year"], facts["world_market_size"])] = (c["response"], facts)
    rows = []
    for r in d.itertuples():
        what = r.group.split("_")[0]
        text, facts = key[(r.place_name, r.activity_name, what, float(r.rank), float(r.data_year), round(float(r.world_size), 4))]
        e = unit_errors(text, facts, what == "employment")
        rows.append({"group": r.group, "place_id": r.place_id, "activity_id": r.activity_id,
                     "wrong_money_sign": "wrong money sign" in e, "wrong_size_word": "wrong size word" in e,
                     "says_world": bool(re.search(r"\b(?:global|world|worldwide)", text, re.I)), "text": text})
    return pd.DataFrame(rows)


def counts(run: Path) -> pd.DataFrame:
    d = shown_plans(run)
    d["any_error"] = d["wrong_money_sign"] | d["wrong_size_word"]
    return d.groupby("group").agg(plans=("text", "size"), wrong_money_sign=("wrong_money_sign", "sum"), wrong_size_word=("wrong_size_word", "sum"),
                                  any_error=("any_error", "sum"), says_world=("says_world", "sum"))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", type=Path, required=True)
    t = counts(ap.parse_args().run)
    t.loc["all"] = t.sum()
    print(t.to_string())
