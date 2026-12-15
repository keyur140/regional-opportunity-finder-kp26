# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""Bookkeeping for the sealed run on GitHub (workflow sealed-run.yml). It never touches results.

The AI tasks of the run are split over parallel jobs ("shards", see rof/llm_client.py). Each round runs the shards
that are not finished yet; a shard is finished when its run of the pipeline ended normally, because then every task
it owns has an answer. Phase 1 answers the re-ranking tasks (both models); phase 2 the written plans (first model),
whose prompts need the phase 1 answers; phase 2 repeats until a round adds no new answer (a plan that fails the
number check is asked again with a corrected prompt). Then the final run reads all answers and makes the results.

    python tools/sealed_state.py plan    --phase 1 [--only qwen:3,llama:1]        -> matrix JSON for the round
    python tools/sealed_state.py collect --phase 1 --round 2 --shards DIR --state DIR [--max-round 12]
                                                                              -> merges answers, writes next.json
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

MODELS = {"qwen": "qwen2.5:7b-instruct", "llama": "llama3.1:8b"}
SHARDS = {"1": {"qwen": 13, "llama": 7}, "2": {"qwen": 20}}      # 20 jobs at a time (GitHub free plan)
ROOT = Path(__file__).resolve().parents[1]


def all_shards(phase: str) -> list[str]:
    return [f"{m}:{i}" for m, n in SHARDS[phase].items() for i in range(n)]


def plan(phase: str, only: str) -> dict:
    todo = [s for s in all_shards(phase) if not only or s in set(only.split(","))]
    inc = []
    for s in todo:
        m, i = s.split(":")
        inc.append({"short": m, "model": MODELS[m], "i": int(i), "n": SHARDS[phase][m], "json_only": "1" if phase == "1" else "0",
                    "name": f"p{phase}-{m}-{i}"})
    return {"include": inc}


def collect(phase: str, rnd: int, shards: Path, state: Path, max_round: int) -> dict:
    state.mkdir(parents=True, exist_ok=True)
    sp = state / "state.json"
    st = json.loads(sp.read_text()) if sp.exists() else {}
    done = set(st.get("finished", {}).get(phase, []))
    news, rows = [], []
    for status in sorted(shards.glob("*/status.json")):
        s = json.loads(status.read_text())
        news.append(status.parent / "shard_new.jsonl")
        rows.append(s)
        if s.get("complete"):
            done.add(s["shard"])
    cache = state / "llm_cache.jsonl"
    r = subprocess.run([sys.executable, str(ROOT / "tools" / "llm_cache_merge.py"), "--out", str(cache), str(cache),
                        *map(str, news)], capture_output=True, text=True)
    print(r.stdout, r.stderr)
    if r.returncode:
        nxt = {"action": "stop", "why": "two different answers for one task (see the log)"}
    elif not rows or all(str(s.get("exit_code")) not in ("0", "124") for s in rows):
        nxt = {"action": "stop", "why": "no shard job ended normally or by its time budget (see the job logs)"}
    else:
        left = [s for s in all_shards(phase) if s not in done]
        if left and rnd >= max_round:
            nxt = {"action": "stop", "why": f"round limit {max_round} reached with {len(left)} shard(s) unfinished"}
        elif left:
            nxt = {"action": "run", "phase": phase, "round": rnd + 1, "only": ",".join(left)}
        elif phase == "1":
            nxt = {"action": "run", "phase": "2", "round": 1, "only": ""}
        elif sum(int(s.get("new_answers", 0)) for s in rows) > 0 and rnd < max_round:
            # a plan whose numbers fail the check is asked again with a corrected prompt, which only exists once the
            # first answer is known: repeat phase 2 with every shard until a round adds no new answer
            done = set()
            nxt = {"action": "run", "phase": "2", "round": rnd + 1, "only": ""}
        else:
            nxt = {"action": "final"}
    st.setdefault("finished", {})[phase] = sorted(done)
    st.setdefault("rounds", []).append({
        "phase": phase, "round": rnd, "utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "shards_run": len(rows), "finished_now": sum(1 for s in rows if s.get("complete")),
        "new_answers": sum(int(s.get("new_answers", 0)) for s in rows), "merge": r.stdout.strip(), "next": nxt})
    sp.write_text(json.dumps(st, indent=1) + "\n")
    lines = ["# Sealed run on GitHub: progress", "",
             "Plan: https://doi.org/10.17605/OSF.IO/CSDQ5 · workflow `.github/workflows/sealed-run.yml` · "
             "answers in `llm_cache.jsonl` (one per AI task, sorted by key).", "",
             "| Phase | Round | Finished (UTC) | Jobs | Finished jobs | New answers | Next |", "|---|---|---|---|---|---|---|"]
    lines += [f"| {x['phase']} | {x['round']} | {x['utc']} | {x['shards_run']} | {x['finished_now']} | {x['new_answers']} | "
              f"{x['next'].get('action')} {x['next'].get('why', '')} |" for x in st["rounds"]]
    (state / "README.md").write_text("\n".join(lines) + "\n")
    (state / "next.json").write_text(json.dumps(nxt) + "\n")
    return nxt


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("action", choices=["plan", "collect"])
    ap.add_argument("--phase", default="1")
    ap.add_argument("--only", default="")
    ap.add_argument("--round", type=int, default=1)
    ap.add_argument("--shards")
    ap.add_argument("--state")
    ap.add_argument("--max-round", type=int, default=12)
    a = ap.parse_args()
    if a.action == "plan":
        print(json.dumps(plan(a.phase, a.only)))
    else:
        print(json.dumps(collect(a.phase, a.round, Path(a.shards), Path(a.state), a.max_round)))
