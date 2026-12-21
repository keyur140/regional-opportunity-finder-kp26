# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""The robustness checks of the registered plan (section 4.5), with the study's own functions and settings.

Each check changes one setting; everything else stays as registered. The training rows are rebuilt with the changed
setting too. "registered" changes nothing: it shows that this tool gives the scores of the registered run.

    registered      nothing changed
    year_2012       main year 2012 instead of 2015              yearly data only (there is no 2012 census)
    candidate_0.25  a candidate has RCA below 0.25, not 0.5     every group; success stays RCA of 1.0 or more
    horizon_3       outcome after 3 years, not 5                yearly data only (a census is followed by the next census)

The AI prompts are made once, so every job answers exactly the same text. Workflow robustness.yml does all steps but the
last on GitHub's machines. Steps:

    prepare --run-files DIR --out WORK [--only year_2012/exports_country ...]
        reads the prepared data of the registered run (branch sealed-run-result, SHA-256 checked), scores A and B,
        runs the known-answer checks and writes down the AI tasks of method C without asking the AI
    keep    --work WORK --repo OWNER/NAME   puts the prepared files in branch robustness-state, with their SHA-256 values
    plan    --state DIR                     how many tasks are open, and the jobs of the next round (workflow robustness.yml)
    answer  --state DIR --model NAME --share 3/15 --new FILE [--minutes 300]
        answers this share of the open tasks with the registered model (Ollama on this machine), country groups first
    save    --new FILE --name r1-qwen-3 --repo OWNER/NAME        adds a job's answers to branch robustness-state
    report  --work WORK [--answers DIR]     scores method C, makes the comparisons and writes the tables and the report
        (tools/robustness_report.py; without --answers: methods A and B only)

DIR of --state is a copy of branch robustness-state: folder work/ (made by prepare) and folder answers/. "prepare" with
"--list" prints the 14 parts (check/group) that together are the whole set.
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import io
import json
import os
import shutil
import sys
import tempfile
import time
from pathlib import Path

import numpy as np
import pandas as pd
import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from rof import checks as kac  # noqa: E402
from rof.backtest import GroupData, c_name, run_group  # noqa: E402
from rof.llm_client import LLMClient, LLMUnavailable  # noqa: E402
from rof.methods.llm_rank import SYSTEM  # noqa: E402

CONFIG = ROOT / "config_confirmatory.yaml"
CONFIG_SHA256 = "001b69259768fde478e027acd31610b9616ebb5699283f30023863d29dcec960"      # the registered file, as used in the registered run
CHECKS = {
    "registered": {"name": "Registered settings, computed again", "change": {}, "yearly_only": False},
    "year_2012": {"name": "Main year 2012 instead of 2015", "change": {"backtest.primary_cutoff": 2012}, "yearly_only": True},
    "candidate_0.25": {"name": "Candidates only below RCA 0.25 instead of 0.5", "change": {"features.candidate_max_rca": 0.25}, "yearly_only": False},
    "horizon_3": {"name": "Outcome after 3 years instead of 5", "change": {"backtest.horizon": 3}, "yearly_only": True},
}
YEARLY = ["exports_country", "employment_country"]
CENSUS = ["employment_state", "employment_district", "employment_taluka"]
AI_CHECKS = ["year_2012", "horizon_3", "candidate_0.25"]       # the registered answers of the AI exist already
SHORT = {"qwen2.5:7b-instruct": "qwen", "llama3.1:8b": "llama"}
MAX_JOBS = 15           # the author's choice of 15 December 2026: 5 of GitHub's 20 free job places stay free
BRANCH = "robustness-state"
ID_COLS = ["outcome", "place_level", "place_id", "place_name", "parent_id", "continent", "activity_id", "activity_name"]


def jobs() -> list[tuple[str, str]]:
    return [(c, g) for c, d in CHECKS.items() for g in YEARLY + ([] if d["yearly_only"] else CENSUS)]


def settings(check: str) -> dict:
    """The registered settings with the one change of this check."""
    raw = CONFIG.read_bytes()
    if hashlib.sha256(raw).hexdigest() != CONFIG_SHA256:
        raise SystemExit(f"{CONFIG.name} is not the registered file")
    cfg = yaml.safe_load(raw)
    for path, value in CHECKS[check]["change"].items():
        part, key = path.split(".")
        assert key in cfg[part], path
        cfg[part][key] = value
    cfg["backtest"]["extra_baselines"] = False         # B1 and B2 are descriptive only and not part of section 4.5
    return cfg


class MainYear(GroupData):
    """One data group, tested at its main year only."""

    def cutoffs(self, bt: dict) -> list[int]:
        return [self.primary(bt)]


class Notes:
    """Takes the place of the run manifest: keeps what the study code reports about the test year."""

    def __init__(self):
        self.stages = []

    def stage(self, name, **kw):
        self.stages.append({"stage": name, **kw})

    def add_output(self, *a, **k):
        pass


class Recorder:
    """Takes the place of an AI model: writes down the exact prompt the study code sends, and asks nothing."""

    def __init__(self, client: LLMClient):
        self.client, self.tasks = client, []

    def chat(self, system: str, user: str, json_mode: bool = False) -> str:
        assert system == SYSTEM and json_mode
        self.tasks.append({"key": self.client._cache_key(system, user, json_mode), "user": user})
        raise LLMUnavailable("written down, not asked")


def run_file(files: Path, name: str) -> tuple[bytes, str]:
    """One file of the registered run, checked against the SHA-256 list the run wrote itself."""
    run = next(p for p in sorted(files.iterdir()) if p.is_dir() and "_real_" in p.name)
    want = {ln.split(maxsplit=1)[1].strip(): ln.split()[0] for ln in (run / "SHA256SUMS.txt").read_text().splitlines() if ln.strip()}
    p, z = run / name, files / "big_files" / (Path(name).name + ".gz")
    raw = p.read_bytes() if p.exists() else gzip.decompress(z.read_bytes())
    sha = hashlib.sha256(raw).hexdigest()
    if sha != want[name]:
        raise SystemExit(f"{name}: SHA-256 differs from the registered run")
    return raw, sha


def prepared(files: Path, group: str) -> tuple[pd.DataFrame, str]:
    raw, sha = run_file(files, f"data/prepared_{group}.csv")
    return pd.read_csv(io.BytesIO(raw), dtype={c: str for c in ID_COLS}, keep_default_na=False, float_precision="round_trip"), sha


def prepare(check: str, group: str, files: Path, out: Path) -> dict:
    t0 = time.time()
    cfg = settings(check)
    df, sha = prepared(files, group)
    df["value"] = pd.to_numeric(df["value"])
    g = MainYear(df, cfg["features"])
    seed, top_k = int(cfg["seed"]), int(cfg["backtest"]["llm_top_k"])
    rec = {m: Recorder(LLMClient({**cfg["llm"], "model": m})) for m in cfg["llm"]["models"]} if check in AI_CHECKS else {}
    notes = Notes()
    known = kac.data_checks(group, g, cfg, seed)
    # check G6 asks the AI models made-up questions that no setting here changes: its result is taken from the registered run
    out.mkdir(parents=True, exist_ok=True)
    seen = pd.read_csv(io.BytesIO(run_file(files, "checks/known_answer_checks.csv")[0]))
    seen[seen["group"] == "probe"].to_csv(out / "registered_ai_checks.csv", index=False)
    with tempfile.TemporaryDirectory() as tmp:
        res, preds = run_group(group, g, cfg, rec, Path(tmp), notes)
    preds = preds[[c for c in preds.columns if not c.startswith("score_C_")]].copy()
    known += kac.flat_checks(group, preds, cfg, top_k)
    # what method C starts from: B's score, or A's when B had no past years to learn from (as in the study code)
    preds["base"] = preds["score_A_density"] if preds["score_B_ml"].isna().all() else preds["score_B_ml"]
    d = out / check / group
    d.mkdir(parents=True, exist_ok=True)
    res[~res["method"].str.startswith("C_")].to_csv(d / "per_place.csv", index=False)
    pd.DataFrame(known, columns=kac.COLS).to_csv(d / "known_answer_checks.csv", index=False)
    preds.to_csv(d / "predictions.csv.gz", index=False, compression={"method": "gzip", "mtime": 0})
    places = list(preds.groupby("place_id").indices)
    n_tasks = 0
    if rec:
        with gzip.GzipFile(d / "tasks.jsonl.gz", "wb", mtime=0) as f:
            for m, r in rec.items():
                assert len(r.tasks) == len(places)
                for j, (pid, t) in enumerate(zip(places, r.tasks)):
                    f.write((json.dumps({"key": t["key"], "model": m, "check": check, "group": group, "j": j, "place_id": pid,
                                         "user": t["user"]}) + "\n").encode())
                    n_tasks += 1
    st = next(s for s in notes.stages if s["stage"] == "backtest_cutoff")
    facts = {"check": check, "group": group, "changed": CHECKS[check]["change"], "main_year": st["cutoff"], "horizon": st["horizon"],
             "places": len(places), "candidates": st["candidates"], "came_true": int(preds["label"].sum()),
             "ml_trained": st["ml_trained"], "ml_train_years": [int(y) for y in st["ml_train_cutoffs"] or []], "ml_tuning": st["ml_tuning"],
             "ai_tasks": n_tasks, "data_sha256": sha, "config_sha256": CONFIG_SHA256, "seconds": round(time.time() - t0)}
    (d / "facts.json").write_text(json.dumps(facts, indent=1, default=str) + "\n")
    return facts


# ---------- the AI tasks
def tasks(work: Path):
    """Every AI task, the checks with few places first, so that whole results are ready early."""
    order = [(c, g) for g in YEARLY for c in AI_CHECKS] + [("candidate_0.25", g) for g in CENSUS]
    for c, g in order:
        p = work / c / g / "tasks.jsonl.gz"
        if p.exists():
            with gzip.open(p, "rt", encoding="utf-8") as f:
                for line in f:
                    yield json.loads(line)


def answers(folder: Path) -> dict:
    """task key -> answer text. One task must never have two different answers."""
    out = {}
    for f in sorted(folder.rglob("*.jsonl")) if folder.exists() else []:
        for line in f.read_text(encoding="utf-8").splitlines():
            try:
                r = json.loads(line)
                k, t = r["key"], r["text"]
            except (ValueError, KeyError):
                continue            # a line that was cut off when a machine was lost
            if out.setdefault(k, t) != t:
                raise SystemExit(f"STOP: task {k} has two different answers")
    return out


def answer(state: Path, model: str, share: str, new: Path, minutes: float) -> dict:
    """Asks the registered model (Ollama, registered settings) for this share of the open tasks."""
    i, n = (int(x) for x in share.split("/"))
    have = answers(state / "answers")
    todo = [t for t in tasks(state / "work") if t["model"] == model and t["key"] not in have][i::n]
    os.environ["ROF_LLM_CACHE"] = str(new)
    LLMClient._cache = None
    client = LLMClient({**settings("registered")["llm"], "model": model})
    start, asked, failed, in_a_row = time.time(), 0, 0, 0
    for t in todo:
        if time.time() - start > 60 * minutes or in_a_row >= 12:     # out of time, or this machine's AI server is gone
            break
        assert client._cache_key(SYSTEM, t["user"], True) == t["key"]
        try:
            client.chat(SYSTEM, t["user"], json_mode=True)
            asked, in_a_row = asked + 1, 0
        except LLMUnavailable as e:
            failed, in_a_row = failed + 1, in_a_row + 1
            print(f"no answer: {e}"[:300], flush=True)
    return {"model": model, "share": share, "open_tasks_of_this_share": len(todo), "answered": asked, "failed": failed,
            "seconds_per_answer": round((time.time() - start) / asked, 1) if asked else None}


def plan(state: Path) -> dict:
    """Open tasks per part, and the jobs of the next round: at most 15, shared between the models by open tasks."""
    have, parts, left = answers(state / "answers"), {}, {m: 0 for m in SHORT}
    for t in tasks(state / "work"):
        k = f"{t['check']}/{t['group']}/{SHORT[t['model']]}"
        a, b = parts.get(k, (0, 0))
        parts[k] = (a + (t["key"] in have), b + 1)
        left[t["model"]] += t["key"] not in have
    total = sum(left.values())
    n_jobs = min(MAX_JOBS, -(-total // 10))              # a job with fewer than 10 tasks is mostly waiting time
    jobs_of = {m: (max(1, round(n_jobs * v / total)) if v else 0) for m, v in left.items()}
    while sum(jobs_of.values()) > MAX_JOBS:
        jobs_of[max(jobs_of, key=jobs_of.get)] -= 1
    return {"tasks": sum(b for _, b in parts.values()), "answered": sum(a for a, _ in parts.values()), "left": total,
            "parts": {k: f"{a} of {b}" for k, (a, b) in parts.items()}, "stopped": (state / "STOP").exists(),
            "matrix": {"include": [{"model": m, "short": SHORT[m], "share": f"{i}/{n}", "i": i} for m, n in jobs_of.items() for i in range(n)]}}


def progress_page(p: dict) -> str:
    return "\n".join([
        "# Robustness checks: work files", "",
        "Plan section 4.5 of https://doi.org/10.17605/OSF.IO/CSDQ5. Tool: `tools/robustness.py` and workflow `robustness` on branch `main`.", "",
        "- `work/`: for each check and data group the scores of methods A and B, the known-answer checks and the AI tasks (made once by "
        "`prepare`; SHA-256 of every file in `work/SHA256SUMS.txt`).", "- `answers/`: the answers of the two AI models, one file per job.", "- A file named `STOP` stops the rounds.", "",
        f"**AI answers so far: {p['answered']:,} of {p['tasks']:,}.**", "", "| Check / data group / model | Answered |", "|---|---|",
        *[f"| {k} | {v} |" for k, v in p["parts"].items()], "",
        "Licence: files of the Indian groups (`employment_state`, `employment_district`, `employment_taluka`) are CC BY-NC-SA 4.0, "
        "non-commercial (source: Economic Census of India via SHRUG v2). Other files: CC BY 4.0 (sources: CEPII BACI, ILOSTAT).", "",
        "Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent). ORCID https://orcid.org/0009-0008-5261-043X.", ""])


def commit(repo: str, change, message: str) -> dict:
    """One commit on the state branch, again from a fresh copy when another job was first. Returns the new plan."""
    import sealed_state as S

    S.BRANCH = BRANCH

    def put(copy: Path) -> dict:
        change(copy)
        p = plan(copy)
        (copy / "README.md").write_text(progress_page(p), encoding="utf-8")
        return p

    remote = repo if Path(repo).is_absolute() else f"https://x-access-token:{os.environ.get('GH_TOKEN')}@github.com/{repo}.git"
    with tempfile.TemporaryDirectory() as tmp:
        return S.transact(remote, Path(tmp) / "state", put, message)


def files_of(work: Path) -> dict:
    """relative path -> SHA-256 of every prepared file"""
    return {p.relative_to(work).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(work.rglob("*")) if p.is_file() and p.name != "SHA256SUMS.txt"}


def verify(work: Path) -> None:
    """Stops when a prepared file is not the one that was written down (work/SHA256SUMS.txt)."""
    if (p := work / "SHA256SUMS.txt").exists():
        want = {ln.split(maxsplit=1)[1]: ln.split()[0] for ln in p.read_text().splitlines()}
        if want != (have := files_of(work)):
            raise SystemExit(f"{work}: these files differ from SHA256SUMS.txt: {sorted(k for k in {*want, *have} if want.get(k) != have.get(k))[:5]}")


def keep(work: Path, repo: str) -> dict:
    """Puts the prepared files in the state branch. Refuses to replace files that AI answers already belong to."""
    missing = [f"{c}/{g}" for c, g in jobs() if not (work / c / g / "facts.json").exists()]
    if missing:
        raise SystemExit(f"not prepared yet: {', '.join(missing)}")
    (work / "SHA256SUMS.txt").write_text("".join(f"{h}  {n}\n" for n, h in files_of(work).items()))

    def put(copy: Path) -> None:
        if any((copy / "answers").rglob("*.jsonl")):
            raise SystemExit("the state branch holds AI answers already: the prepared files stay as they are")
        shutil.rmtree(copy / "work", ignore_errors=True)
        shutil.copytree(work, copy / "work")

    p = commit(repo, put, "Prepared files: methods A and B, known-answer checks, AI tasks")
    return {"tasks": p["tasks"], "left": p["left"]}


def save(new: Path, name: str, repo: str) -> dict:
    """Adds the answers of one job to the state branch (one file per job, so jobs never change each other's files)."""
    import sealed_state as S

    recs, conflicts = S.load_answers([new]) if new.exists() else ({}, [])
    assert not conflicts
    p = commit(repo, lambda copy: S.write_answers(copy / "answers" / f"{name}.jsonl", recs) if recs else None, f"Answers of job {name}")
    return {"saved": len(recs), "answered": p["answered"], "left": p["left"]}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("prepare")
    p.add_argument("--run-files")
    p.add_argument("--out")
    p.add_argument("--only", nargs="*")
    p.add_argument("--list", action="store_true")
    p = sub.add_parser("keep")
    for x in ("--work", "--repo"):
        p.add_argument(x, required=True)
    p = sub.add_parser("plan")
    p.add_argument("--state", required=True)
    p = sub.add_parser("answer")
    for x in ("--state", "--model", "--share", "--new"):
        p.add_argument(x, required=True)
    p.add_argument("--minutes", type=float, default=300)
    p = sub.add_parser("save")
    for x in ("--new", "--name", "--repo"):
        p.add_argument(x, required=True)
    p = sub.add_parser("report")
    p.add_argument("--work", required=True)
    p.add_argument("--answers")
    p.add_argument("--out", default=str(ROOT / "results" / "robustness"))
    p.add_argument("--docs", default=str(ROOT / "docs"))
    p.add_argument("--no-pdf", action="store_true")
    o = ap.parse_args(argv)
    if o.cmd == "prepare" and o.list:
        print(json.dumps([f"{c}/{g}" for c, g in jobs()]))
    elif o.cmd == "prepare":
        for check, group in jobs():
            if not o.only or f"{check}/{group}" in o.only:
                f = prepare(check, group, Path(o.run_files), Path(o.out))
                print(json.dumps({k: f[k] for k in ("check", "group", "main_year", "horizon", "places", "candidates", "came_true", "ml_trained", "ai_tasks", "seconds")}), flush=True)
    elif o.cmd == "keep":
        print(json.dumps(keep(Path(o.work), o.repo)))
    elif o.cmd == "plan":
        print(json.dumps(plan(Path(o.state))))
    elif o.cmd == "answer":
        print(json.dumps(answer(Path(o.state), o.model, o.share, Path(o.new), o.minutes)))
    elif o.cmd == "save":
        print(json.dumps(save(Path(o.new), o.name, o.repo)))
    else:
        import robustness_report

        robustness_report.write(Path(o.work), Path(o.answers) if o.answers else None, Path(o.out), Path(o.docs), pdf=not o.no_pdf)
    return 0


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    sys.exit(main())
