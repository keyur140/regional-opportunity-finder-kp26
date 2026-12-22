# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""Measured facts about how the sealed run was executed, for docs/BENCHMARK.md (section "The sealed run in numbers").

It reads only the bookkeeping of the run (a copy of branch sealed-run-state: state.json and the answer files): how
many jobs, how long, how many AI answers, which machines, how many failed calls. It reads no result of the study.

    git clone --depth 1 --branch sealed-run-state <repository> state
    python tools/make_run_facts.py --state-dir state [--docs docs] [--print]
"""
from __future__ import annotations

import argparse
import json
import statistics
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from sealed_state import MODELS, answer_files, load_answers  # noqa: E402

MARK = ("<!-- sealed-run-facts:start -->", "<!-- sealed-run-facts:end -->")
FULL_BUDGET = "124"          # exit code of a job that used its whole time budget


def facts(state: Path) -> dict:
    st = json.loads((state / "state.json").read_text())
    ln = st.get("lanes") or {}
    log = [e for e in ln.get("log", []) if "lane" in e]
    recs, _ = load_answers(answer_files(state))
    by_model = Counter(r["model"] for r in recs.values())
    speed = defaultdict(list)                       # (model, cpu) -> seconds of pipeline time per new answer, per job
    for e in log:
        n, secs = int(e.get("new_answers") or 0), float(e.get("seconds") or 0)
        if e.get("exit_code") == FULL_BUDGET and n > 0 and secs > 0:
            cpu = (e.get("diag") or {}).get("cpu") or "not recorded"
            speed[(MODELS[e["lane"].split(":")[0]], cpu)].append((secs / n, n, secs))
    restarts = sum(len(e.get("started", [])) for e in ln.get("log", []) if e.get("event") == "start" and e.get("restart"))
    return {
        "as_of": datetime.now(timezone.utc).isoformat(timespec="minutes"),
        "phase": ln.get("phase", "round mode"),
        "answers": len(recs), "by_model": dict(sorted(by_model.items())),
        "round_jobs": sum(int(r.get("shards_run") or 0) for r in st.get("rounds", [])),
        "round_answers": sum(int(r.get("new_answers") or 0) for r in st.get("rounds", [])),
        "lane_jobs": len(log),
        "lane_hours": sum(float(e.get("seconds") or 0) for e in log) / 3600,
        "failed_calls": sum(int(e.get("ai_errors") or 0) for e in log),
        "restarted_lanes": restarts,
        "speed": {k: v for k, v in sorted(speed.items())},
    }


def block(f: dict) -> list[str]:
    done = f["phase"] == "final"
    L = [f"*{'The sealed run is finished.' if done else 'The sealed run is in progress (phase ' + str(f['phase']) + ').'} "
         f"Numbers as of {f['as_of'].replace('T', ' ').replace('+00:00', '')} UTC, made by `tools/make_run_facts.py` from the "
         "bookkeeping in branch `sealed-run-state`. They describe the execution only; no result of the study is read.*", "",
         "| Fact | Value |", "|---|---|",
         f"| AI answers kept (one per task) | {f['answers']:,} ("
         + "; ".join(f"`{m}` {n:,}" for m, n in f["by_model"].items()) + ") |",
         f"| Jobs in round 1 (round mode) | {f['round_jobs']} jobs, {f['round_answers']:,} answers |",
         f"| Lane jobs{'' if done else ' ended so far'} | {f['lane_jobs']} |",
         f"| Pipeline time of those lane jobs | {f['lane_hours']:,.1f} hours on 4-CPU machines without a GPU |",
         f"| AI calls that failed and were asked again later | {f['failed_calls']:,} |",
         f"| Lanes started again by the watchdog or by hand (job lost by GitHub) | {f['restarted_lanes']} |", ""]
    if f["speed"]:
        L += ["**Speed in the run** (lane jobs that used their whole time budget; the time includes the non-AI parts of the "
              "pipeline that every job repeats)", "",
              "| Model | CPU of the machine | Jobs | Answers | Seconds per answer: median job | fastest job | slowest job |",
              "|---|---|---|---|---|---|---|"]
        for (model, cpu), rows in f["speed"].items():
            per = [r[0] for r in rows]
            L.append(f"| `{model}` | {cpu} | {len(rows)} | {sum(r[1] for r in rows):,} | {statistics.median(per):.0f} | "
                     f"{min(per):.0f} | {max(per):.0f} |")
        L.append("")
    return L


def update(docs: Path, lines: list[str]) -> bool:
    p = docs / "BENCHMARK.md"
    if not p.exists():
        return False
    s = p.read_text(encoding="utf-8")
    a, b = MARK
    if a not in s or b not in s:
        return False
    head, rest = s.split(a, 1)
    tail = rest.split(b, 1)[1]
    p.write_text(head + a + "\n" + "\n".join(lines).rstrip() + "\n" + b + tail, encoding="utf-8")
    return True


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--state-dir", required=True, help="a copy of branch sealed-run-state")
    ap.add_argument("--docs", default="docs")
    ap.add_argument("--print", action="store_true", help="only print the block")
    a = ap.parse_args(argv)
    lines = block(facts(Path(a.state_dir)))
    if a.print:
        print("\n".join(lines))
    elif not update(ROOT / a.docs, lines):
        print("BENCHMARK.md has no sealed-run-facts markers: nothing written")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
