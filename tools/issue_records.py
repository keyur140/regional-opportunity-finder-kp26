# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""Permanent public records of each counted live issue: a GitHub release (Zenodo gives it a DOI) and its own OSF registration.

    python tools/issue_records.py check                               # settings, and what is missing for which issue
    python tools/issue_records.py missing osf|release                 # names of the counted issues without that record
    python tools/issue_records.py text  live/issues/2027-Q2           # shows what would go to OSF; sends nothing
    python tools/issue_records.py notes live/issues/2027-Q2           # text of the GitHub release
    python tools/issue_records.py add-release live/issues/2027-Q2     # writes the release into the issue's record file
    python tools/issue_records.py osf   live/issues/2027-Q2 --draft   # private draft on OSF, for the author to look at
    python tools/issue_records.py osf   live/issues/2027-Q2 --submit  # makes the registration public; cannot be undone

The pattern is the one of the author's EARLY-ACT KP26 study: OSF makes no new projects, so each issue is a registration of its
own (form "Open-Ended Registration", CC BY 4.0). It is written as a research plan: which predictions are fixed, which data will
judge them, when and how. OSF asks for a statement about this since 17 December 2026 (STATEMENT below). The tool gives it only
when live/OSF_STATEMENT.json shows that the author has confirmed these words for the issue.
Every file of the issue's folder goes to OSF, and a zip of the program code with the rules for the check.
Before it sends anything the tool checks the seal, and asks OSF whether the issue is registered already, so that no issue is
registered twice. Every upload is compared by SHA-256. The token is read from OSF_TOKEN and is never printed.
Records: live/issues/<issue>_records.json, next to the sealed folder, which is never changed.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import os
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import osf_upload  # noqa: E402
from score_issue import CANDIDATES, sealed_files  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
API = "https://api.osf.io/v2"
REPO = "https://github.com/keyur140/regional-opportunity-finder-kp26"
PAGE = "https://keyur140.github.io/regional-opportunity-finder-kp26/"
PLAN = "https://doi.org/10.17605/OSF.IO/CSDQ5"
STATEMENT = ("I understand and confirm that I am submitting a research plan, and I am not submitting a paper, preprint, or other "
             "research output that is not associated with a research plan.")
FORM = "6afb9b928dd335a001daa56c"                       # Open-Ended Registration, version 4
SUMMARY, FOREKNOWLEDGE = "432-2", "432-4"               # its two questions
NO_DATA_YET = ("Data does not yet exist. No part of the data that will be used for this analysis plan exists, and no part will be "
               "generated until after this plan is registered.")
CC_BY = "563c1cf88c5e4a3877f9e96a"                      # CC-By Attribution 4.0 International
CODE = ["rof", "tools", "prereg", "safety", "live/REGISTERED.json", "config_confirmatory.yaml", "requirements.txt", "docs/LIVE_PROTOCOL.md",
        "OSF_REGISTRATION.md", "REPRODUCE.md", "CITATION.cff", "AUTHORS.yaml", "LICENSE", "LICENSE-DOCS.md", "COMMERCIAL.md", "NOTICE.md"]
SUBJECTS = ["584240da54be81056cecac48", "584240da54be81056cecab8f",      # the subjects of the study plan (osf.io/csdq5):
            "584240d954be81056ceca84f", "584240d954be81056cecaa3c"]      # Economics, International Economics, Regional Economics


# ---------- what the issue says ----------
def record_file(folder: Path) -> Path:
    return folder.parent / f"{folder.name}_records.json"


def record(folder: Path) -> dict:
    f = record_file(folder)
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else {"issue": folder.name}


def add_record(folder: Path, **new) -> None:
    record_file(folder).write_text(json.dumps({**record(folder), **new}, indent=1) + "\n", encoding="utf-8")


def counted_issues() -> list[Path]:
    return sorted(d for d in (ROOT / "live" / "issues").glob("*/") if (d / "ISSUE_MANIFEST.json").exists())


def facts(folder: Path) -> dict:
    """Everything the texts say about an issue, read from its sealed manifest, its seal and its run record."""
    sealed_files(folder)                                                      # stops if a sealed file has changed
    man = json.loads((folder / "ISSUE_MANIFEST.json").read_text(encoding="utf-8"))
    if man["kind"] != "COUNTED":
        raise SystemExit(f"{folder.name} is a practice issue. It is never scored, so there is no check to register.")
    c, g = man["groups"]["exports_country"], man["groups"]
    with open(folder / "run-record" / "known_answer_checks.csv", encoding="utf-8", newline="") as fh:
        checks = list(csv.DictReader(fh))
    failed = [r for r in checks if r["passed"].lower() != "true"]
    return {"man": man, "issue": man["issue"], "root": (folder / "ISSUE_ROOT.txt").read_text(encoding="utf-8").split()[-1],
            "year": int(c["data_year"]), "last": int(c["data_year"]) + int(man["horizon_years"]), "countries": c["places"],
            "pairs": c["all_candidates"], "passed": len(checks) - len(failed), "checks": len(checks), "stamp": (folder / "ISSUE_ROOT.txt.ots").exists(),
            "failed": [f"{r['gate']} ({r['method']}) in the group {r['group']}" + ("" if r["group"] in g else ", which is not part of this forecast") for r in failed],
            "labelled": [k for k, v in g.items() if v.get("failed_checks")],
            "india": [(n, g[k]["places"], g[k]["data_year"]) for k, n in
                      (("employment_state", "states"), ("employment_district", "districts"), ("employment_taluka", "talukas")) if k in g]}


def title(f: dict) -> str:
    return f"Regional Opportunity Finder, live forecast {f['issue']}: sealed predictions and the plan to check them"


def plan_text(f: dict) -> str:
    """The registration: a plan for one check, with the predictions fixed before the outcome exists."""
    m, y, last = f["man"], f["year"], f["last"]
    india = " and ".join(", ".join(f"{n:,} {name}" for name, n, _ in f["india"]).rsplit(", ", 1))
    parts = [
        f"This registration is the plan for one check, and it fixes the predictions that will be checked. It belongs to section 4.9 (live stage) "
        f"of the registered study plan {PLAN} (Regional Opportunity Finder, Study 1).",
        f"1. What is predicted. For each of {f['countries']} countries: which export products, in which the country is not yet strong, will be strong "
        f"5 years after {y}. A product is a customs group (HS 1992, 4 digits). Strong means a revealed comparative advantage of 1.0 or more, on "
        f"average over {last - 1} and {last}, as defined in section 3.2 of the study plan.",
        f"2. The predictions. They were made by method B (machine learning) of the registered code with the registered settings, from trade data up to "
        f"{y}. The attached files hold them, sealed with SHA-256. {CANDIDATES} gives the chance of every one of {f['pairs']:,} pairs of a country and "
        f"a product, and the score of the comparison formula (method A, relatedness density). Nothing was changed by hand.",
        f"3. The data for the check. CEPII BACI, the first version that contains the year {last}. The trade of {last - 1} and {last} has not happened yet.",
        f"4. How it will be checked. Once, with the metrics of section 4.1 of the study plan: ROC AUC per country (main metric), average precision and "
        f"precision at 10, for method B against method A and against random order. The code for this check is public now (tools/score_issue.py in "
        f"{REPO}). The scores are descriptive and change no registered test. They will be shown on {PAGE} whether they are good or bad."]
    if india:
        parts.append(f"5. India. The folder india-CC-BY-NC-SA holds lists for {india}, made from the Economic Census of {f['india'][0][2]}. They look ahead to "
                     "the next census in the same source. No date for it is known, so no check of these lists is planned.")
    parts += [
        f"{len(parts)}. State of the study. The registered history test ended on 19 December 2026. Its results are public in the repository and are not part "
        "of this registration. No outcome of the predictions above has been seen, because it does not exist yet.",
        f"{len(parts) + 1}. Known-answer checks of the run (section 4.8 of the study plan): {f['passed']} of {f['checks']} passed."
        + (f" Not passed: {'; '.join(f['failed'])}." if f["failed"] else "")
        + (f" The lists of {' and '.join(f['labelled'])} carry this label." if f["labelled"] else ""),
        f"{len(parts) + 2}. Fingerprints (SHA-256). Seal of this forecast, which is the fingerprint of SHA256SUMS.txt, the list of all sealed files: {f['root']}. "
        f"Study code: {m['code_sha256']}. Settings: {m['config_sha256']}. Run {m['made_from_run']}: manifest {m['run_manifest_sha256']}, file list "
        f"{m['run_sha256sums_sha256']}.",
        f"{len(parts) + 3}. The files. SHA256SUMS.txt names the sealed files, and ISSUE_ROOT.txt holds the seal. "
        + ("ISSUE_ROOT.txt.ots is an independent time stamp of the seal (OpenTimestamps). " if f["stamp"] else "")
        + "The folder run-record holds the run's settings, manifest, known-answer checks and list of files. The folder report shows the same lists in words and "
        "pictures; it was made from the sealed files and is not part of the seal. The folder code holds the program code for the check.",
        "Licences: country files CC BY 4.0. Files in india-CC-BY-NC-SA: CC BY-NC-SA 4.0, because their source (SHRUG) requires it.",
        "Author: KEYUR SHAILESHKUMAR PATEL, ORCID https://orcid.org/0009-0008-5261-043X. MSc Artificial Intelligence student, Department of Computer Science, "
        "Brunel University London, UK; KP26 Research Lab, London, UK (the author's personal research name, not a registered company). Conducted independently; "
        "not an official Brunel University London project. An AI assistant (Claude, by Anthropic) helped to write the code and this text; the research "
        "idea, the study design and every key decision are the author's."]
    text = "\n\n".join(parts)
    if any(c in text for c in "<>&"):
        raise SystemExit("OSF changes the characters < > & in answers. Reword the text.")
    return text


def short(f: dict) -> str:
    """One paragraph for OSF's description field."""
    return (f"Predictions for {f['countries']} countries, fixed before the outcome exists: which export products will be strong {f['man']['horizon_years']} years after {f['year']}. "
            f"This plan says how they will be checked, once, when the trade data of {f['last']} exist. Part of the live stage (section 4.9) of the registered study plan {PLAN}.")


def notes(f: dict) -> str:
    """Text of the GitHub release."""
    return (f"Sealed forecast {f['issue']} of the Regional Opportunity Finder: {f['countries']} countries (trade data up to {f['year']})"
            + (f", and India: {', '.join(f'{n:,} {name}' for name, n, _ in f['india'])} (Economic Census {f['india'][0][2]})" if f["india"] else "") + ".\n\n"
            f"- Seal (SHA-256 of `SHA256SUMS.txt`): `{f['root']}`\n"
            f"- Scored once, when the trade data contain {f['last']}. Never edited. Rules: [LIVE_PROTOCOL.md]({REPO}/blob/main/docs/LIVE_PROTOCOL.md)\n"
            f"- Live page with the ledger and the track record: {PAGE}\n"
            f"- Study plan: {PLAN}\n"
            f"- To check the files: unpack the zip and run `sha256sum -c SHA256SUMS.txt` in the folder `{f['issue']}`\n\n"
            "The files in `india-CC-BY-NC-SA/` carry CC BY-NC-SA 4.0 (source SHRUG); the country files CC BY 4.0.\n\n"
            "Author: KEYUR SHAILESHKUMAR PATEL (ORCID 0009-0008-5261-043X), KP26 Research Lab. Conducted independently; not an official Brunel "
            "University London project.\n")


def files_for_osf(folder: Path) -> list[str]:
    """Every file of the issue's folder: the sealed files first, then the seal, its time stamp, the run record and the world report."""
    first = [*sealed_files(folder), "SHA256SUMS.txt", "ISSUE_ROOT.txt"]
    return first + sorted({p.relative_to(folder).as_posix() for p in folder.rglob("*") if p.is_file()} - set(first))


def code_zip(to: Path) -> Path:
    """The program code and the rules for the check, as they are in the repository now."""
    out = to / "regional-opportunity-finder-code.zip"
    subprocess.run(["git", "archive", "--format=zip", f"--output={out}", "HEAD", *CODE], cwd=ROOT, check=True)
    return out


# ---------- OSF ----------
def call(method: str, path: str, body: dict | None = None) -> dict:
    token = os.environ.get("OSF_TOKEN") or sys.exit("OSF_TOKEN is not set.")
    url = path if path.startswith("https://") else API + path
    rq = urllib.request.Request(url, data=json.dumps(body).encode() if body is not None else None, method=method,
                                headers={"Authorization": f"Bearer {token}", "Content-Type": "application/vnd.api+json"})
    try:
        with urllib.request.urlopen(rq, timeout=300) as r:
            raw = r.read()
            return json.loads(raw) if raw else {}
    except urllib.error.HTTPError as e:                          # no second try: a repeated POST could register an issue twice
        raise SystemExit(f"OSF {method} {url.split('?')[0]} failed ({e.code}): {e.read().decode('utf-8', 'ignore')[:400]}") from None


def every(path: str) -> list[dict]:
    rows, url = [], path
    while url:
        d = call("GET", url)
        rows, url = rows + d["data"], (d.get("links") or {}).get("next")
    return rows


def registered_already(f: dict) -> list[dict]:
    """The author's registrations, oldest first, that carry this seal and are not withdrawn."""
    hits = [r for r in every("/users/me/registrations/?page%5Bsize%5D=100") if not r["attributes"].get("withdrawn")
            and r["attributes"].get("title") == title(f) and f["root"] in json.dumps(r["attributes"].get("registration_responses") or {})]
    return sorted(hits, key=lambda r: r["attributes"].get("date_registered") or "")


def statement_confirmed(issue: str) -> None:
    """live/OSF_STATEMENT.json: the words, and the issues they are confirmed for: names, "first" (the first counted issue) or "all"."""
    f = ROOT / "live" / "OSF_STATEMENT.json"
    s = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}
    names, first = s.get("issues") or [], next((d.name for d in counted_issues()), None)
    if s.get("statement") != STATEMENT or not ("all" in names or issue in names or ("first" in names and issue == first)):
        raise SystemExit(f"The author has not confirmed OSF's statement for {issue} (live/OSF_STATEMENT.json). Nothing was sent. OSF asks: \"{STATEMENT}\"")


def osf(folder: Path, submit: bool) -> None:
    f = facts(folder)
    if f["last"] - 1 <= dt.datetime.now(dt.timezone.utc).year:
        raise SystemExit(f"The outcome years {f['last'] - 1} and {f['last']} have begun. This is no plan any more; nothing was sent.")
    old = registered_already(f)
    if old:
        save_registration(folder, old[0])
        print(f"{f['issue']} is registered already: https://osf.io/{old[0]['id']}/. Nothing was sent.")
        return
    statement_confirmed(f["issue"])
    name, text = title(f), plan_text(f)
    answers = {SUMMARY: text, FOREKNOWLEDGE: NO_DATA_YET}
    drafts = [d for d in every("/users/me/draft_registrations/?page%5Bsize%5D=100") if d["attributes"].get("title") == name]
    d = drafts[0] if drafts else call("POST", "/draft_registrations/", {"data": {
        "type": "draft_registrations", "attributes": {"acceptable_use_confirmed": True},
        "relationships": {"registration_schema": {"data": {"type": "registration-schemas", "id": FORM}}}}})["data"]
    draft, node = d["id"], d["relationships"]["branched_from"]["links"]["related"]["href"].rstrip("/").split("/")[-1]
    print(f"draft {draft}, files in draft node {node}")
    call("PATCH", f"/draft_registrations/{draft}/", {"data": {
        "id": draft, "type": "draft_registrations",
        "attributes": {"title": name, "description": short(f), "registration_responses": answers,
                       "tags": ["KP26 Research Lab", "economic complexity", "relatedness", "sealed forecast", "live forecast", f["issue"]],
                       "node_license": {"year": str(dt.datetime.now(dt.timezone.utc).year), "copyright_holders": ["KEYUR SHAILESHKUMAR PATEL"]}},
        "relationships": {"license": {"data": {"type": "licenses", "id": CC_BY}}}}})
    call("PUT", f"/draft_registrations/{draft}/relationships/subjects/", {"data": [{"type": "subjects", "id": i} for i in SUBJECTS]})
    with tempfile.TemporaryDirectory() as tmp:
        sent = [(folder / name, name) for name in files_for_osf(folder)]
        zipped = code_zip(Path(tmp))
        for p, name in [*sent, (zipped, f"code/{zipped.name}")]:
            at = "/"
            for part in Path(name).parts[:-1]:
                at = osf_upload.ensure_folder(f"draft:{node}", at, part)
            osf_upload.upload_file(f"draft:{node}", at, p)                                     # stops at a wrong SHA-256
    stored = call("GET", f"/draft_registrations/{draft}/")["data"]["attributes"]["registration_responses"]
    wrong = [k for k, v in answers.items() if stored.get(k) != v]
    if wrong:
        raise SystemExit(f"OSF did not store these answers word for word: {wrong}. The draft was not submitted.")
    print(f"{len(sent) + 1} files uploaded, each compared by SHA-256; answers stored word for word")
    if not submit:
        print(f"Private draft, not submitted: https://osf.io/registries/drafts/{draft}/")
        return
    r = call("POST", "/registrations/", {"data": {"type": "registrations", "attributes": {
        "draft_registration": draft, "registration_choice": "immediate"}}})["data"]
    save_registration(folder, r)
    print(f"submitted: https://osf.io/{r['id']}/ (OSF asks the author by email to approve; without an answer it becomes public after 48 hours)")


def save_registration(folder: Path, r: dict) -> None:
    add_record(folder, osf={"registration": r["id"], "url": f"https://osf.io/{r['id']}/", "registered_utc": (r["attributes"].get("date_registered") or "")[:19]})


# ---------- commands ----------
def check() -> None:
    issues = counted_issues()
    print(f"counted issues: {', '.join(d.name for d in issues) or 'none yet'}")
    for d in issues:
        facts(d)
        print(f"  {d.name}: seal correct; GitHub release: {'yes' if 'release' in record(d) else 'MISSING'}; OSF registration: {'yes' if 'osf' in record(d) else 'MISSING'}")
    f = ROOT / "live" / "OSF_STATEMENT.json"
    print(f"OSF statement confirmed by the author for: {json.loads(f.read_text(encoding='utf-8')).get('issues') if f.exists() else 'no issue yet'}")
    if not os.environ.get("OSF_TOKEN"):
        print("OSF_TOKEN: NOT SET (repository Settings, Secrets and variables, Actions)")
        return
    try:
        call("GET", "/users/me/")
        print("OSF_TOKEN: set, and OSF accepts it")
    except SystemExit as e:                                      # the sealed issue and its GitHub release do not wait for this
        print(f"OSF_TOKEN: set, but {e}")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("command", choices=["check", "missing", "text", "notes", "add-release", "osf"])
    ap.add_argument("what", nargs="?", help="issue folder; for 'missing': osf or release")
    ap.add_argument("--draft", action="store_true")
    ap.add_argument("--submit", action="store_true")
    a = ap.parse_args(argv)
    if a.command == "check":
        check()
    elif a.command == "missing":
        if a.what not in ("osf", "release"):
            ap.error("say what is missing: osf or release")
        print("\n".join(d.name for d in counted_issues() if a.what not in record(d)))
    elif not a.what:
        ap.error("name the issue folder")
    elif a.command == "osf":
        if a.draft == a.submit:
            ap.error("choose --draft or --submit")
        osf(Path(a.what).resolve(), a.submit)
    else:
        folder = Path(a.what).resolve()
        f = facts(folder)
        if a.command == "add-release":
            add_record(folder, release={"tag": f"live-{f['issue']}", "url": f"{REPO}/releases/tag/live-{f['issue']}"})
        elif a.command == "notes":
            print(notes(f))
        else:
            print(f"Title: {title(f)}\n\n{plan_text(f)}\n\nForeknowledge of data: {NO_DATA_YET}\n\nFiles:")
            print("\n".join(f"  {name}" for name in [*files_for_osf(folder), "code/regional-opportunity-finder-code.zip"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
