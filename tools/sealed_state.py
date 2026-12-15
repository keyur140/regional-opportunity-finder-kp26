# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""Bookkeeping for the sealed run on GitHub (workflow sealed-run.yml). It never touches results.

The AI tasks of the run (method C) are split over parallel "lanes" (shards, see ROF_LLM_SHARD in rof/llm_client.py).
A lane is one job at a time. The job runs the whole registered pipeline for up to its time budget and answers only
the tasks the lane owns. It adds its new answers to branch sealed-run-state (folder answers/), then starts the lane's
next job by itself, until the lane's share is done. There are 15 lanes, so at most 15 jobs run at once (the
author's choice on 15 December 2026: GitHub allows 20 per account; 5 stay free for other work).

Phase 1: the re-ranking answers of both models (JSON answers). A lane is done when one full pass of the pipeline
ended normally with no failed AI call: then every task it owns has an answer. When every lane is done, phase 2 starts.
Phase 2: the written plans (first model). A plan that fails the number check is asked again with a corrected prompt.
That prompt exists only once the first answer is known, and it may belong to another lane. So a phase-2 lane is done
only when a full pass ended normally and no other lane added answers while it ran. New answers send the lanes that
were done through one more pass. When every lane is done, the final run starts (it reads every answer from the file).

    python tools/sealed_state.py lane-info --phase 1 --lane qwen:3        settings of one lane (lines for GITHUB_OUTPUT)
    python tools/sealed_state.py answers   --state DIR --out cache.jsonl  every answer so far, in one file
    python tools/sealed_state.py start     --phase 1 [--lanes qwen:3] [--restart] [--merge-dir DIR --merge-run ID]
                                           --repo OWNER/NAME [--dispatch]
    python tools/sealed_state.py lane-end  --phase 1 --lane qwen:3 --round 2 --status out/status.json
                                           --new out/shard_new.jsonl [--cancelled true] --repo OWNER/NAME [--dispatch]

    python tools/sealed_state.py checkpoint --phase 1 --lane qwen:3 --round 2 --new FILE   answers of a running job
    python tools/sealed_state.py lost-lanes --state DIR --active titles.txt   lanes whose job GitHub lost (watchdog)

start and lane-end change the state branch in one commit (with retries when another lane pushed first); with
--dispatch they then start the jobs that the new state asks for. A file named STOP in the state branch stops every
lane at the end of its job (delete it, then run stage "run" to go on).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import random
import shutil
import subprocess
import sys
import time
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path

MODELS = {"qwen": "qwen2.5:7b-instruct", "llama": "llama3.1:8b"}
# Round 1 (15 Dec 2026) ran in "round mode": 13 + 7 shards that all had to end before the next round. From then on:
LANES = {"1": {"qwen": 9, "llama": 6}, "2": {"qwen": 15}}   # 15 lanes per phase = at most 15 jobs at once
MAX_RUNS = 20           # most jobs one lane may use in one phase
MAX_FAILS = 3           # a lane stops after this many jobs in a row that failed or made no progress
BRANCH = "sealed-run-state"
WORKFLOW = "sealed-run.yml"
DOI = "https://doi.org/10.17605/OSF.IO/CSDQ5"


def now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def lane_ids(phase: str) -> list[str]:
    return [f"{m}:{i}" for m, n in LANES[phase].items() for i in range(n)]


def lane_info(phase: str, lane: str) -> dict:
    m, _, i = lane.partition(":")
    if phase not in LANES or m not in LANES[phase] or not i.isdigit() or int(i) >= LANES[phase][m]:
        raise SystemExit(f"there is no lane {lane!r} in phase {phase!r}")
    return {"short": m, "model": MODELS[m], "i": int(i), "n": LANES[phase][m],
            "json_only": "1" if phase == "1" else "0", "name": f"p{phase}-{m}-{i}"}


# ---------- answers: llm_cache.jsonl (round mode) plus answers/p<phase>/<lane>/r<job>.jsonl (one file per lane job)
def answer_files(state: Path) -> list[Path]:
    base = [state / "llm_cache.jsonl"] if (state / "llm_cache.jsonl").exists() else []
    return base + sorted(state.glob("answers/*/*/*.jsonl"))


def _records(path: Path):
    for line in path.read_text(encoding="utf-8").splitlines():
        try:
            r = json.loads(line)
            yield r["key"], {"key": r["key"], "model": r.get("model"), "text": r["text"]}
        except Exception:
            continue      # a line cut off when a job was stopped


def load_answers(files) -> tuple[dict, list]:
    """All answers by task key, and the keys that have two different answers (must never happen)."""
    merged, conflicts = {}, []
    for f in files:
        for k, r in _records(Path(f)):
            if k not in merged:
                merged[k] = r
            elif merged[k]["text"] != r["text"]:
                conflicts.append(k)
    return merged, conflicts


def write_answers(path: Path, recs: dict) -> str:
    """Sorted by key, so the same answers always give the same file and the same SHA-256."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(json.dumps(recs[k], ensure_ascii=False) + "\n" for k in sorted(recs)), encoding="utf-8")
    return hashlib.sha256(path.read_bytes()).hexdigest()


def answers(state: Path, out: Path) -> dict:
    recs, conflicts = load_answers(answer_files(state))
    if conflicts:
        raise SystemExit(f"STOP: {len(conflicts)} task(s) have two different answers, for example {conflicts[0]}")
    sha = write_answers(out, recs)
    by = Counter(r["model"] for r in recs.values())
    return {"answers": len(recs), "by_model": dict(sorted(by.items())), "sha256": sha}


# ---------- state.json and README.md of the state branch
def load_state(state: Path) -> dict:
    p = state / "state.json"
    return json.loads(p.read_text()) if p.exists() else {}


def _lanes(st: dict, phase: str) -> dict:
    ln = st.setdefault("lanes", {"layout": LANES, "phase": phase, "since": now(), "lanes": {}, "log": []})
    return ln["lanes"].setdefault(phase, {x: {"state": "todo", "runs": 0, "fails": 0} for x in lane_ids(phase)})


def save_state(state: Path, st: dict) -> None:
    (state / "state.json").write_text(json.dumps(st, indent=1) + "\n")
    recs, _ = load_answers(answer_files(state))
    by = Counter(r["model"] for r in recs.values())
    ln = st.get("lanes", {})
    lines = ["# Sealed run on GitHub: progress", "",
             f"Plan: {DOI} · workflow `.github/workflows/sealed-run.yml` · bookkeeping `tools/sealed_state.py`.",
             "Answers: `llm_cache.jsonl` (round 1) and `answers/` (one file per lane job; one answer per AI task, "
             "sorted by key). The final run reads all of them.", "",
             f"**Now:** {'phase ' + ln['phase'] if ln.get('phase') in ('1', '2') else ln.get('phase', 'round mode')}"
             f"{' · STOPPED: ' + ln['stopped'] if ln.get('stopped') else ''} · **answers so far: {len(recs):,}** "
             f"({', '.join(f'{m}: {n:,}' for m, n in sorted(by.items())) or 'none'}) · updated {now()} UTC", ""]
    if ln.get("lanes"):
        added = Counter()
        last = {}
        for e in ln.get("log", []):
            if "lane" in e:
                added[(e["phase"], e["lane"])] += int(e.get("new_answers") or 0)
                last[(e["phase"], e["lane"])] = e
        lines += ["## Lanes (at most 15 jobs at once)", "",
                  "| Phase | Lane | Model | State | Jobs | Answers added | Last job ended (UTC) | Last decision |",
                  "|---|---|---|---|---|---|---|---|"]
        for phase in sorted(ln["lanes"]):
            for lane, L in ln["lanes"][phase].items():
                e = last.get((phase, lane), {})
                lines.append(f"| {phase} | {lane} | {MODELS[lane.split(':')[0]]} | {L['state']} | {L['runs']} | "
                             f"{added[(phase, lane)]:,} | {e.get('utc', '')} | {e.get('decision', '')} |")
        lines.append("")
    if st.get("rounds"):
        lines += ["## Round mode (before lanes)", "",
                  "| Phase | Round | Finished (UTC) | Jobs | Finished jobs | New answers | Next |", "|---|---|---|---|---|---|---|"]
        lines += [f"| {x['phase']} | {x['round']} | {x['utc']} | {x['shards_run']} | {x['finished_now']} | "
                  f"{x['new_answers']} | {x['next'].get('action')} {x['next'].get('why', '')} |" for x in st["rounds"]]
    (state / "README.md").write_text("\n".join(lines) + "\n")


# ---------- decisions
def merge_round_artifacts(state: Path, shards: Path, run_id: str) -> dict:
    """Adds the answers kept by the shard jobs of a round-mode run (artifacts shard-*/shard_new.jsonl), for example a
    round that was cancelled to switch to lanes. Answers already in the state branch are skipped; two different
    answers for one task stop everything."""
    old, conflicts = load_answers(answer_files(state))
    new, conflicts_new = load_answers(sorted(shards.glob("*/shard_new.jsonl")))
    conflicts += conflicts_new + [k for k, r in new.items() if k in old and old[k]["text"] != r["text"]]
    if conflicts:
        raise SystemExit(f"STOP: {len(conflicts)} task(s) have two different answers, for example {conflicts[0]}")
    fresh = {k: r for k, r in new.items() if k not in old}
    if fresh:
        write_answers(state / "answers" / "p1" / "round-mode" / f"run-{run_id}.jsonl", fresh)
    st = load_state(state)
    st.setdefault("merged_round_runs", []).append({"utc": now(), "run_id": run_id, "answers_in_artifacts": len(new),
                                                    "added": len(fresh)})
    save_state(state, st)
    return {"answers_in_artifacts": len(new), "added": len(fresh)}


def start(state: Path, phase: str, lanes: list[str] | None = None, restart: bool = False) -> dict:
    """Starts the lanes of a phase that are not running (with restart: also lanes marked running whose job was lost)."""
    st = load_state(state)
    if (state / "STOP").exists():
        return {"dispatch": [], "final": False, "why": "the state branch has a STOP file: delete it first"}
    lanes_p = _lanes(st, phase)
    ln = st["lanes"]
    ln["phase"] = phase
    ln.pop("stopped", None)
    todo = []
    for lane, L in lanes_p.items():
        if lanes and lane not in lanes:
            continue
        if L["state"] in ("todo", "stopped", "failed") or (restart and L["state"] == "running"):
            L["state"], L["fails"] = "running", 0
            todo.append({"phase": phase, "lane": lane, "round": L["runs"] + 1})
    ln["log"].append({"utc": now(), "event": "start", "phase": phase, "restart": restart,
                      "started": [d["lane"] for d in todo]})
    save_state(state, st)
    return {"dispatch": todo, "final": False, "why": f"started {len(todo)} lane(s) of phase {phase}"}


def lane_end(state: Path, phase: str, lane: str, rnd: int, status: dict, new_file: Path | None,
             cancelled: bool = False) -> dict:
    """Adds one lane job's answers and decides what runs next."""
    st = load_state(state)
    ln = st.get("lanes")
    if not ln or lane not in ln["lanes"].get(phase, {}):
        raise SystemExit(f"lane {lane} of phase {phase} is not in state.json")
    L = ln["lanes"][phase][lane]
    info = lane_info(phase, lane)
    old, old_conflicts = load_answers(answer_files(state))
    new, _ = load_answers([new_file]) if new_file and Path(new_file).exists() else ({}, [])
    conflicts = old_conflicts + [k for k, r in new.items() if k in old and old[k]["text"] != r["text"]]
    fresh = {k: r for k, r in new.items() if k not in old}
    code = str(status.get("exit_code") or "")
    errors = int(status.get("ai_errors") or 0)
    start_count = status.get("start_count")
    entry = {"utc": now(), "phase": phase, "lane": lane, "round": rnd, "exit_code": code or None,
             "new_answers": len(new), "ai_errors": errors, "start_count": start_count, "answers_before": len(old),
             "seconds": status.get("seconds"), "runner": status.get("runner"), "run_id": status.get("run_id"),
             "commit": status.get("commit"), "diag": status.get("diag")}
    out = {"dispatch": [], "final": False, "why": ""}
    L["runs"] = max(int(L.get("runs", 0)), int(rnd))
    if conflicts:
        ln["stopped"] = f"two different answers for one task ({conflicts[0]})"
        L["state"] = "stopped"
        entry["decision"] = out["why"] = "STOP: " + ln["stopped"]
        ln["log"].append(entry)
        save_state(state, st)
        return out
    if fresh:
        p = state / "answers" / f"p{phase}" / f"{info['short']}-{info['i']}" / f"r{int(rnd):03d}.jsonl"
        keep, _ = load_answers([p]) if p.exists() else ({}, [])
        write_answers(p, {**keep, **fresh})
    own_saved = sum(1 for k in new if k in old)          # this job's answers already saved by its checkpoints
    stale = phase == "2" and start_count is not None and len(old) - own_saved > int(start_count)
    halt = ln.get("stopped") or (state / "STOP").exists()
    again = False
    if ln.get("phase") != phase:
        L["state"], why = "stopped", f"the run is in phase {ln.get('phase')} now"
    elif halt:
        L["state"], why = "stopped", "stopped (STOP file or an earlier stop)"
    elif cancelled:
        L["state"], why = "stopped", "job cancelled"
    elif code == "124":
        L["fails"] = 0 if new else L.get("fails", 0) + 1
        again, why = True, f"time budget used, {len(new)} new answers: next job goes on"
    elif code == "75":
        L["fails"] = 0 if new else L.get("fails", 0) + 1
        again, why = True, f"the AI server of that machine stopped answering, {len(new)} new answers: next job goes on"
    elif code == "0" and errors == 0 and not stale:
        L["fails"], L["state"] = 0, "done"
        why = "done: full pass, every task of this lane has an answer"
    elif code == "0":
        L["fails"] = 0 if (new or stale) else L.get("fails", 0) + 1
        again = True
        why = ("full pass, but other lanes added answers meanwhile: one more pass" if stale
               else f"full pass with {errors} failed AI call(s): asking those again")
    else:
        L["fails"] = L.get("fails", 0) + 1
        again, why = True, f"job failed (exit code {code or 'none'}): trying again"
    if again:
        if L["fails"] >= MAX_FAILS:
            L["state"], why = "failed", why.split(":")[0] + f"; {MAX_FAILS} jobs in a row without progress: lane stopped"
        elif L["runs"] >= MAX_RUNS:
            L["state"], why = "stopped", why.split(":")[0] + f"; limit of {MAX_RUNS} jobs reached: lane stopped"
        else:
            L["state"] = "running"
            out["dispatch"].append({"phase": phase, "lane": lane, "round": L["runs"] + 1})
    if phase == "2" and new and ln.get("phase") == "2" and not halt:
        # new answers may create corrected-plan tasks for lanes that had finished: one more pass for them
        for other, O in ln["lanes"]["2"].items():
            if other != lane and O["state"] == "done" and O["runs"] < MAX_RUNS:
                O["state"] = "running"
                out["dispatch"].append({"phase": "2", "lane": other, "round": O["runs"] + 1})
    if ln.get("phase") == phase and not halt and all(x["state"] == "done" for x in ln["lanes"][phase].values()):
        if phase == "1":
            ln["phase"] = "2"
            for lane2, L2 in _lanes(st, "2").items():
                L2["state"] = "running"
                out["dispatch"].append({"phase": "2", "lane": lane2, "round": L2["runs"] + 1})
            why += "; every phase-1 lane is done: phase 2 (written plans) starts"
        else:
            ln["phase"] = "final"
            out["final"] = True
            why += "; every phase-2 lane is done: the final run starts"
    entry["decision"] = out["why"] = why
    entry["next"] = [d["lane"] for d in out["dispatch"]] + (["final"] if out["final"] else [])
    ln["log"].append(entry)
    save_state(state, st)
    return out


def checkpoint(state: Path, phase: str, lane: str, rnd: int, new_file: Path) -> dict:
    """Saves the answers a running lane job has so far, so they are kept if GitHub loses the machine. No decision."""
    info = lane_info(phase, lane)
    old, _ = load_answers(answer_files(state))
    new, _ = load_answers([new_file]) if Path(new_file).exists() else ({}, [])
    if any(k in old and old[k]["text"] != r["text"] for k, r in new.items()):
        return {"saved": 0, "why": "a task has two different answers: left for the end of the job"}
    fresh = {k: r for k, r in new.items() if k not in old}
    if fresh:
        p = state / "answers" / f"p{phase}" / f"{info['short']}-{info['i']}" / f"r{int(rnd):03d}.jsonl"
        keep, _ = load_answers([p]) if p.exists() else ({}, [])
        write_answers(p, {**keep, **fresh})
    return {"saved": len(fresh)}


def lost_lanes(state: Path, active: list[str], grace_min: int = 20) -> list[str]:
    """Lanes marked running that have no job on GitHub (the machine was lost before the job's closing steps).
    active = titles of the sealed-run workflow runs that are not completed."""
    st = load_state(state)
    ln = st.get("lanes") or {}
    phase = ln.get("phase")
    if phase not in ("1", "2") or ln.get("stopped") or (state / "STOP").exists():
        return []
    if any(t.startswith("sealed-run run") for t in active):       # a start is already on its way
        return []
    last = {}
    for e in ln.get("log", []):
        for lane in ([e["lane"]] if "lane" in e else []) + list(e.get("started", [])) + list(e.get("next", [])):
            last[lane] = max(last.get(lane, ""), e["utc"])
    limit = (datetime.now(timezone.utc) - timedelta(minutes=grace_min)).isoformat(timespec="seconds")
    return [lane for lane, L in ln["lanes"][phase].items()
            if L["state"] == "running" and last.get(lane, "") < limit
            and not any(t.startswith(f"sealed-run lane p{phase} {lane} job ") for t in active)]


# ---------- git and GitHub
SLEEP = time.sleep


def _git(*args, cwd=None):
    return subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True)


def transact(remote: str, work: Path, fn, message: str, tries: int = 30):
    """Fresh copy of the state branch, apply fn, commit, push; again from a fresh copy when another lane pushed first."""
    secret = os.environ.get("GH_TOKEN", "") or "\0"
    for attempt in range(1, tries + 1):
        shutil.rmtree(work, ignore_errors=True)
        r = _git("clone", "-q", "--depth", "1", "--branch", BRANCH, remote, str(work))
        if r.returncode:
            print(f"clone failed (try {attempt}): {r.stderr.strip()[-300:].replace(secret, '***')}")
            SLEEP(min(60, 5 * attempt))
            continue
        result = fn(work)
        _git("add", "-A", cwd=work)
        if _git("diff", "--cached", "--quiet", cwd=work).returncode == 0:
            return result
        c = _git("commit", "-q", "-m", message, cwd=work)
        if c.returncode:
            raise SystemExit(f"commit failed: {c.stderr.strip()[-300:]}")
        p = _git("push", "-q", "origin", f"HEAD:{BRANCH}", cwd=work)
        if p.returncode == 0:
            return result
        print(f"push refused (try {attempt}), another job was first: trying again on the new state")
        SLEEP(min(60, random.uniform(2, 8) * attempt))
    raise SystemExit("could not update the state branch")


def dispatch(repo: str, ref: str, out: dict, inputs_run: str, dry: bool = False) -> list[str]:
    cmds = [["-f", "stage=lane", "-f", f"phase={d['phase']}", "-f", f"lane={d['lane']}", "-f", f"round={d['round']}",
             "-f", f"inputs_run={inputs_run}"] for d in out["dispatch"]]
    if out.get("final"):
        cmds.append(["-f", "stage=final", "-f", f"inputs_run={inputs_run}"])
    failed = []
    for c in cmds:
        cmd = ["gh", "workflow", "run", WORKFLOW, "-R", repo, "--ref", ref, *c]
        if dry:
            print("would run:", " ".join(cmd))
            continue
        for attempt in range(5):
            if subprocess.run(cmd).returncode == 0:
                print("started:", " ".join(c[1::2]))
                break
            SLEEP(15 * (attempt + 1))
        else:
            failed.append(" ".join(c[1::2]))
    return failed


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("action", choices=["lane-info", "answers", "start", "lane-end", "checkpoint", "lost-lanes"])
    ap.add_argument("--phase", default="1")
    ap.add_argument("--lane", default="")
    ap.add_argument("--lanes", default="", help="start: only these lanes (comma list)")
    ap.add_argument("--restart", action="store_true", help="start: also lanes marked running (their job was lost)")
    ap.add_argument("--round", type=int, default=1)
    ap.add_argument("--status")
    ap.add_argument("--new")
    ap.add_argument("--cancelled", default="false")
    ap.add_argument("--state", help="answers, lost-lanes: a copy of the state branch")
    ap.add_argument("--active", help="lost-lanes: file with the titles of the sealed-run runs that are not completed")
    ap.add_argument("--out")
    ap.add_argument("--repo", default=os.environ.get("GITHUB_REPOSITORY", ""))
    ap.add_argument("--ref", default=os.environ.get("GITHUB_REF_NAME", "main"))
    ap.add_argument("--remote", help="git remote of the state branch (default: GitHub with GH_TOKEN)")
    ap.add_argument("--inputs-run", default="")
    ap.add_argument("--merge-dir", help="start: folder with the shard-* artifacts of a round-mode run to add first")
    ap.add_argument("--merge-run", default="", help="start: id of that run")
    ap.add_argument("--dispatch", action="store_true", help="start the jobs the new state asks for")
    ap.add_argument("--dry-dispatch", action="store_true")
    a = ap.parse_args(argv)
    if a.action == "lane-info":
        for k, v in lane_info(a.phase, a.lane).items():
            print(f"{k}={v}")
        return 0
    if a.action == "answers":
        print(json.dumps(answers(Path(a.state), Path(a.out))))
        return 0
    if a.action == "lost-lanes":
        titles = [t.strip() for t in Path(a.active).read_text().splitlines() if t.strip()]
        print(",".join(lost_lanes(Path(a.state), titles)))
        return 0
    remote = a.remote or f"https://x-access-token:{os.environ['GH_TOKEN']}@github.com/{a.repo}.git"
    work = Path("state_rw")
    if a.action == "checkpoint":
        print(json.dumps(transact(remote, Path("state_ck"), lambda d: checkpoint(d, a.phase, a.lane, a.round, Path(a.new)),
                                  f"Phase {a.phase} lane {a.lane} job {a.round}: answers so far", tries=5)))
        return 0
    if a.action == "start":
        lanes = [x for x in a.lanes.split(",") if x]
        def _start(d):
            if a.merge_dir and Path(a.merge_dir).exists():
                print("answers from run", a.merge_run, json.dumps(merge_round_artifacts(d, Path(a.merge_dir), a.merge_run)))
            return start(d, a.phase, lanes, a.restart)
        out = transact(remote, work, _start, f"Start phase {a.phase} lanes (run {os.environ.get('GITHUB_RUN_ID', 'local')})")
    else:
        status = json.loads(Path(a.status).read_text()) if a.status and Path(a.status).exists() else {}
        out = transact(remote, work, lambda d: lane_end(d, a.phase, a.lane, a.round, status,
                                                         Path(a.new) if a.new else None, a.cancelled == "true"),
                       f"Phase {a.phase} lane {a.lane} job {a.round}: answers (run {os.environ.get('GITHUB_RUN_ID', 'local')})")
    print(json.dumps(out))
    inputs_run = a.inputs_run or load_state(work).get("inputs_run", "")
    if (out["dispatch"] or out["final"]) and (a.dispatch or a.dry_dispatch):
        failed = dispatch(a.repo, a.ref, out, inputs_run, dry=a.dry_dispatch)
        if failed:
            print("COULD NOT START:", "; ".join(failed), "- start them with stage run, --restart for those lanes")
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
