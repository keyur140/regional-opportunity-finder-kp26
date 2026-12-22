# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""Collects the files of a public record into one folder, with a SHA-256 list.

    python tools/make_osf_deposit.py --out _deposit
    python tools/make_osf_deposit.py --results --run-files sealed --robustness-files robust --practice-files practice \
        --cite "<archive>. <address>" --out _deposit_results

Without --results (the plan, deposited on OSF on 14 December 2026) the folder holds: the full package as one zip (the files
tracked by git at the current commit), the plan, the guide, impact and brief PDFs, the citation, licence and reproduce
files, the fingerprint list of the package, and the newest live issue with its world report.

With --results it holds: the result reports as PDF, the result tables, the full package, the files of the registered
run (a clone of branch sealed-run-result), of the robustness checks (branch robustness-state) and of the practice run
before registration (branch exploratory-run), and READ_ME_FIRST.md, whose numbers are read from the result tables. There
are no folders inside, because not every archive keeps them. The forward-looking lists and place reports of the registered
run are left out: they are not part of any test, and they hold small parts of DGCI&S data, which has no open licence.
--cite gives the end of the citation: the name of the archive and the permanent address of the record.

DEPOSIT_SHA256SUMS.txt lists the SHA-256 of every file in the folder.
Nothing is sent anywhere by this tool; tools/osf_upload.py does the upload.
"""
from __future__ import annotations

import argparse
import hashlib
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "docs")]
from rof import __version__  # noqa: E402
from rof.authorship import AI_ASSISTANCE, AUTHOR_AFFILIATIONS, AUTHOR_NOTE, AUTHOR_ORCID, AUTHOR_WITH_LAB  # noqa: E402

FILES = ["prereg/OSF_preregistration.md", "docs/GUIDE.pdf", "docs/impact-easy-language.pdf", "docs/Project_Brief.pdf",
         "CITATION.cff", "LICENSE", "LICENSE-DOCS.md", "NOTICE.md", "REPRODUCE.md", "SHA256SUMS.txt", "README.md",
         "config_confirmatory.yaml", "safety/safety_policy.yaml", "docs/DATA_SOURCES.md", "OSF_REGISTRATION.md"]

REPORTS = ["docs/RESULTS.pdf", "docs/ROBUSTNESS.pdf", "docs/DATA_BREAKS.pdf", "docs/GUIDE.pdf", "docs/Project_Brief.pdf",
           "docs/impact-easy-language.pdf", "docs/PRODUCT_NAMES.md", "OSF_REGISTRATION.md", "REPRODUCE.md", "CITATION.cff", "LICENSE", "LICENSE-DOCS.md", "NOTICE.md"]
TABLES = ["registered", "robustness", "data_breaks", "top5_overlap"]                    # folders of results/, each also with _india_nc
PRACTICE = {"": ["exploratory_countries", "exploratory_run"], "_nc": ["exploratory_india_nc"]}   # the practice run before registration
TITLE = ("Results of the registered test: Can a language model restricted to checked numbers predict regional diversification better than relatedness "
         "and machine learning? (Study 1, Regional Opportunity Finder)")
LEFT_OUT = ["*/forecast", "*/reports", "RESULTS.md", "RESULTS.pdf", "BENCHMARK.md", "results"]     # of branch sealed-run-result


def git(folder: Path, *args: str) -> str:
    return subprocess.run(["git", *args], cwd=folder, check=True, capture_output=True, text=True).stdout.strip()


def archive(folder: Path, out: Path, name: str, left_out: list[str] = (), only: list[str] = (".",)) -> str:
    """Zips the files that git tracks in a clone (all, or only some folders), without the left-out paths. Returns the file name."""
    if git(folder, "status", "--porcelain", "--untracked-files=no"):
        raise SystemExit(f"{folder} has changes that are not committed; the zip would not match its commit.")
    full = f"{name}-{git(folder, 'rev-parse', 'HEAD')[:7]}"
    git(folder, "archive", "--format=zip", f"--prefix={full}/", "-o", str((out / f"{full}.zip").resolve()), "HEAD", "--", *only,
        *(f":(exclude,glob){p}/**" for p in left_out), *(f":(exclude,glob){p}" for p in left_out))
    return f"{full}.zip"


def write_list(out: Path) -> None:
    files = sorted(p for p in out.rglob("*") if p.is_file())
    (out / "DEPOSIT_SHA256SUMS.txt").write_text(
        "".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(out).as_posix()}\n" for p in files), encoding="utf-8")


def in_one_minute(robustness: str) -> list[str]:
    """The results in a few lines. Every number comes from the result tables; a sentence that no longer fits them stops the tool."""
    from registered_facts import AI, NAMES, answer_sentence, load

    f = load()
    h = f["hyp"]
    yes = {k: {g for g in NAMES if all(h.loc[(k, g, m)]["verdict"] == "supported" for m in ms)} for k, ms in
           (("H1", ["B_ml"]), ("H2", list(AI)), ("H3", list(AI)))}
    lower = {g for g in NAMES if all("other way" in h.loc[("H2", g, m)]["verdict"] for m in AI)}
    if yes != {"H1": {"exports_country", "employment_taluka"}, "H2": set(), "H3": {"exports_country"}} or lower != {"employment_district", "employment_taluka"}:
        raise SystemExit(f"The answers have changed; correct the text of in_one_minute(): {yes}, clearly lower {lower}")
    same = re.search(r"\*\*(\d+ of the \d+ answers that could be judged both times are the same as in the registered test)\.\*\*", robustness)
    if not same:
        raise SystemExit("docs/ROBUSTNESS.md has no line with the number of answers that stay the same.")
    a, b = h.loc[("H1", "exports_country", "B_ml")], h.loc[("H1", "employment_taluka", "B_ml")]
    c = min(h.loc[("H2", "exports_country", m)]["mean_b"] for m in AI)
    return [
        "The study asks: can an AI language model that sees only checked numbers predict which new export products and industries a place will grow, "
        "better than the classic formula (relatedness) and better than a machine learning model?",
        "",
        f"- **{answer_sentence(f).replace('comparisons', 'registered comparisons')}.**",
        f"- **Machine learning beats the classic formula** for new export products of countries (score {a['mean_b']:.3f} against {a['mean_a']:.3f}, "
        f"{int(a['n_places'])} countries) and, by a small step, for new industries of Indian talukas ({b['mean_b']:.3f} against {b['mean_a']:.3f}).",
        f"- **The AI beats machine learning in {f['ai_better'] or 'none'} of the {f['ai_judged']} data groups that could be judged.** Two free models were tested "
        f"({' and '.join(AI.values())}). In Indian districts and talukas both are clearly lower. They beat the classic formula only for country exports, "
        f"with almost the same score as machine learning, whose order they start from ({c:.3f} against {a['mean_b']:.3f}).",
        f"- **Known-answer checks:** {f['checks'][0]} of {f['checks'][1]} passed. The failed ones make {f['answers']['uninformative']} comparisons \"uninformative\".",
        f"- **Robustness checks:** {same[1]}.",
        "- **An error in one data source** was found after the run: in the ILOSTAT job data, Iran's numbers for 2008 to 2012 carry the codes of an older industry list. "
        "No registered answer changes.",
        "",
        "The score (AUC) says how well a method puts the activities that really grew above those that did not: 0.5 means guessing, 1.0 means perfect."]


def results_deposit(out: Path, run_files: Path, robustness_files: Path, practice_files: Path, cite: str) -> str:
    text = (ROOT / "docs" / "ROBUSTNESS.md").read_text(encoding="utf-8")
    if "AI answers still running" in text:
        raise SystemExit("The robustness checks are not finished: docs/ROBUSTNESS.md still says 'AI answers still running'.")
    for f in REPORTS:
        shutil.copy2(ROOT / f, out / Path(f).name)
    tables = archive(ROOT, out, "result-tables", only=[f"results/{t}" for t in TABLES + PRACTICE[""]])
    tables_nc = archive(ROOT, out, "result-tables-india-nc", only=[f"results/{t}" for t in [f"{t}_india_nc" for t in TABLES] + PRACTICE["_nc"]])
    package = archive(ROOT, out, f"regional-opportunity-finder-v{__version__}")
    run = archive(run_files, out, "registered-run-files", LEFT_OUT)
    rob = archive(robustness_files, out, "robustness-files")
    practice = archive(practice_files, out, "practice-run-files")
    commit, day = git(ROOT, "rev-parse", "HEAD"), git(ROOT, "log", "-1", "--format=%cd", "--date=format:%d %B %Y").lstrip("0")
    nc, mixed = "CC BY-NC-SA 4.0", "CC BY 4.0; Indian numbers and pictures CC BY-NC-SA 4.0"
    (out / "READ_ME_FIRST.md").write_text("\n".join([
        "# Results of the registered test: Regional Opportunity Finder (Study 1)", "",
        f"**Author:** {AUTHOR_WITH_LAB} · ORCID {AUTHOR_ORCID}  ",
        f"Affiliations: {'; '.join(f'{i}) {a}' for i, a in enumerate(AUTHOR_AFFILIATIONS, 1))}  ",
        f"*{AUTHOR_NOTE}*", "",
        "**AI that the study tests:** two free, open-weight language models, Qwen2.5 7B and Llama 3.1 8B. Their answers are data of this study. All of them are in this record, "
        "and the log of the registered run holds each question next to its answer.  ",
        f"**AI that helped with the work:** {AI_ASSISTANCE}", "",
        "**Registered plan:** https://doi.org/10.17605/OSF.IO/CSDQ5 (14 December 2026)  ",
        f"**This record:** the results of that plan, the files to check them, and the code. State of {day}, git commit `{commit}`.", "",
        "## In one minute", "", *in_one_minute(text), "",
        "## What is in this record", "",
        "| File | What it is | Licence |", "|---|---|---|",
        f"| `RESULTS.pdf` | the results of the registered test, in plain words, with every comparison | {mixed} |",
        f"| `ROBUSTNESS.pdf` | the three robustness checks that the plan names (section 4.5) | {mixed} |",
        f"| `DATA_BREAKS.pdf` | the error in the ILOSTAT table, and the same look at all other data | {mixed} |",
        "| `GUIDE.pdf`, `Project_Brief.pdf`, `impact-easy-language.pdf` | a guide for everyone, the project brief, and what the study can be used for | CC BY 4.0 |",
        "| `PRODUCT_NAMES.md` | what each customs code of the export products stands for (official names from CEPII BACI) | Etalab Open Licence 2.0 |",
        f"| `{tables}` | the result tables (CSV) without Indian data | CC BY 4.0 |",
        f"| `{tables_nc}` | the result tables (CSV) with Indian data | {nc} |",
        f"| `{package}` | the whole code repository, with all documents | code: AGPL-3.0-only; documents: `LICENSE-DOCS.md` |",
        f"| `{run}` | the registered run: prepared data, every prediction and score, all AI questions and answers, settings, log | {nc} for everything with Indian data; country data CC BY 4.0 |",
        f"| `{rob}` | the robustness checks: work files and AI answers | {nc} for everything with Indian data; country data CC BY 4.0 |",
        f"| `{practice}` | the practice run of 2 November 2026, made before the plan was registered (plan, section 2.2; not the registered result): all its files and the program of that day | "
        f"{nc} for everything with Indian data; country data CC BY 4.0; program MIT |",
        "| `OSF_REGISTRATION.md` | how the plan was registered, and every deviation from it | CC BY 4.0 |",
        "| `REPRODUCE.md` | how to check or repeat the study, step by step | CC BY 4.0 |",
        "| `CITATION.cff`, `LICENSE`, `LICENSE-DOCS.md`, `NOTICE.md` | citation, licences, and credit to the data sources | |",
        "| `DEPOSIT_SHA256SUMS.txt`, `DEPOSIT_INFO.txt` | the SHA-256 of every file, and the git commits they come from | |", "",
        "GitHub and Zenodo show one licence for the repository: AGPL-3.0-only. It holds for the code. Every other file has the licence named here and in `LICENSE-DOCS.md`.", "",
        "## What is not in this record", "",
        "- **The forward-looking lists and place reports of the registered run.** They are not part of any test. Some hold small parts of data from DGCI&S (Government of India), which has no open licence. "
        "They are on branch `sealed-run-result` of the code repository: https://github.com/keyur140/regional-opportunity-finder-kp26/tree/sealed-run-result. "
        "In this record, single numbers from DGCI&S stand only in the saved questions to the AI, and its answers, about exports of Indian states; use those with credit to DGCI&S and for non-commercial purposes only.",
        "- **The first report of the run**, which was replaced. `RESULTS.pdf` says why, under \"How the run was executed\".",
        "- **The raw downloads** from CEPII (BACI), SHRUG and DGCI&S. `REPRODUCE.md` shows how to get them, and `live/SEALED_INPUTS_SHA256.txt` in the code repository lists their SHA-256.", "",
        "## Check the files", "",
        "```bash", "sha256sum -c DEPOSIT_SHA256SUMS.txt", "```", "",
        "The archive of the practice run has its own list, `SHA256SUMS.txt`. The file of the same name inside the archive of the registered run lists every file as the run left it; use `sha256sum -c --quiet --ignore-missing SHA256SUMS.txt` there.", "",
        "## How to cite", "",
        f"PATEL, KEYUR SHAILESHKUMAR (2026). *{TITLE}*. {cite}", "",
        "To cite the software, see `CITATION.cff`.", "",
        "## Links", "",
        "- Code, documents and wiki: https://github.com/keyur140/regional-opportunity-finder-kp26",
        "- Live page: https://keyur140.github.io/regional-opportunity-finder-kp26/", ""]), encoding="utf-8")
    name = f"regional-opportunity-finder-results-{commit[:7]}"
    (out / "DEPOSIT_INFO.txt").write_text(
        f"version {__version__}\ngit commit {commit}\nbranch sealed-run-result {git(run_files, 'rev-parse', 'HEAD')}\n"
        f"branch robustness-state {git(robustness_files, 'rev-parse', 'HEAD')}\nbranch exploratory-run {git(practice_files, 'rev-parse', 'HEAD')}\nfolder name {name}\n", encoding="utf-8")
    write_list(out)
    return name


def plan_deposit(out: Path) -> str:
    commit = git(ROOT, "rev-parse", "HEAD")
    name = f"regional-opportunity-finder-v{__version__}-{commit[:7]}"
    git(ROOT, "archive", "--format=zip", f"--prefix={name}/", "-o", str(out.resolve() / f"{name}.zip"), "HEAD")
    for f in FILES:
        shutil.copy2(ROOT / f, out / Path(f).name)
    issues = sorted((ROOT / "live" / "issues").glob("*/")) or sorted((ROOT / "live" / "practice").glob("*/"))
    if issues:
        kind = issues[-1].parent.name
        shutil.copytree(issues[-1], out / f"live-{kind}-{issues[-1].name}")
    write_list(out)
    (out / "DEPOSIT_INFO.txt").write_text(f"version {__version__}\ngit commit {commit}\nfolder name {name}\n", encoding="utf-8")
    return name


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="_deposit")
    ap.add_argument("--results", action="store_true", help="the results record instead of the plan")
    ap.add_argument("--run-files", type=Path, help="with --results: a clone of branch sealed-run-result")
    ap.add_argument("--robustness-files", type=Path, help="with --results: a clone of branch robustness-state")
    ap.add_argument("--practice-files", type=Path, help="with --results: a clone of branch exploratory-run")
    ap.add_argument("--cite", help="with --results: the end of the citation, for example 'Zenodo. https://doi.org/...'")
    a = ap.parse_args()
    if a.results and not (a.run_files and a.robustness_files and a.practice_files and a.cite):
        ap.error("--results needs --run-files, --robustness-files, --practice-files and --cite")
    out = Path(a.out)
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    print(results_deposit(out, a.run_files, a.robustness_files, a.practice_files, a.cite) if a.results else plan_deposit(out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
