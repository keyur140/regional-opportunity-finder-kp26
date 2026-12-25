# Live rules: the 3-month world report and the live page

**Link:** <https://keyur140.github.io/regional-opportunity-finder-kp26/>

**Author:** KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent) · ORCID https://orcid.org/0009-0008-5261-043X  
**Affiliations:** 1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; 2) KP26 Research Lab, London, UK  
*Conducted independently; not an official Brunel University London project.*

> **In easy words:** every 3 months the project checks if the public data has changed. Only when it has, a new set of
> forward-looking lists (an "issue") is made, sealed with SHA-256, written up as a world report and shown on the live page.
> The study was registered on OSF on 14 December 2026 (https://doi.org/10.17605/OSF.IO/CSDQ5). The issue made before that day is a **practice** issue and is never counted or scored; issues made from now on use the registered configuration and are counted. Each counted issue also gets its own public registration on OSF and its own release on GitHub.

## Status on 25 December 2026 (facts)

| Item | Value |
|---|---|
| Counted issues | 0 (registered 14 December 2026; the first counted issue is made when a data source next changes). The ledger on the live page always shows the current list |
| Practice issues | 1: `live/practice/2026-Q4/` |
| Practice issue made from | exploratory run `20261102T171906Z_real_7bd75ae9`, software 0.3.0, method B (gradient boosting) |
| Places in the practice issue | 226 countries, 35 Indian states, 628 districts, 5,881 talukas |
| Data year, countries | 2024 (CEPII BACI, version V202601) |
| Data year, India | 2005 (Economic Census through SHRUG; the 2013 census was removed in that run to keep the registered test sealed) |
| Smallest Indian unit | taluka (sub-district). The source has no village-level industry table. |
| Where the practice issue is kept | this repository; OSF, in the registration of the study plan (<https://osf.io/csdq5/>, folder `regional-opportunity-finder-v0.5.0-fbd0605/live-practice-2026-Q4`); GitHub release [v0.5.0](https://github.com/keyur140/regional-opportunity-finder-kp26/releases/tag/v0.5.0) |
| Live page link | <https://keyur140.github.io/regional-opportunity-finder-kp26/> (GitHub Pages, branch `gh-pages`) |
| 3-month routine (`live-quarterly`), test 1 | 14 December 2026 on GitHub, nothing published (run 49266166431): exploratory configuration, 43 of 43 known-answer checks passed, 2,712 run files re-checked by SHA-256, test issue sealed, world report written; 35 minutes |
| 3-month routine (`live-quarterly`), test 2 | 22 December 2026 on GitHub, nothing published (run 50933334051): registered configuration, all four sources downloaded, 50 of 52 known-answer checks passed, test issue sealed with a label on the Indian states (rule 9), world report written; 1 hour 36 minutes. No AI model runs on that machine, so method B made the lists |
| 3-month routine (`live-quarterly`), test 3 | 24 December 2026 on GitHub, nothing published (run 51592517063): the routine as it stands since 23 December 2026, with the patient downloads, the second way for the census table and the time stamp of the seal. At the check of the sources Harvard Dataverse answered "HTTP Error 403: Forbidden" in all four tries, and the run went on, as the routine says for a forced run. Every step ended without an error: data downloaded, study code run, known-answer gate passed, test issue `2026-Q4-test-5` sealed, world report written, and no warning about the time stamp; 1 hour 38 minutes |
| 3-month routine (`live-quarterly`), test 4 | 24 December 2026 on GitHub, nothing published (run 51641251062): the first run that writes its main facts as notices on its own page. Harvard Dataverse refused the check of the sources and the census files ("HTTP Error 403: Forbidden", with a page that says "Access Denied"). The census table was taken from the files of the registered run and is the same table as in the registered run (same SHA-256); the trade data are BACI V202601 from CEPII. 50 of 52 known-answer checks passed; the two that failed are the planted-signal check of method B in the groups countries by jobs and Indian states, the same two as in the registered run. Test issue `2026-Q4-test-6` sealed, time stamp file made, world report written; 1 hour 17 minutes |
| Publishing a counted issue | rehearsed on 22 December 2026 on a copy of the repository: issue, world report, file list, text for OSF, text of the release and live page were built without an error. Not yet done on GitHub |
| Settings for the permanent records (`live-records`) | 25 December 2026: the repository secret `OSF_TOKEN` is set, and OSF accepts it (run 51694943821 with "write" off; nothing was sent). On the same day a workflow on GitHub wrote to OSF with this token for the first time: `osf-resource` added the link from the page of the registered plan to the record of the results (run 51695101852). Zenodo is switched on: it saved the releases `v0.5.0` and `results-2026-12`. OSF's statement is confirmed for the first counted issue (rule 10) |
| Scoring a counted issue | tested on the past on 22 December 2026: an issue made with the trade data up to 2019 and scored with the data of 2024 gives exactly the scores of the registered history test for 2019, for each of the 226 countries and all three methods |
| Census data server | On 22 December 2026 Harvard Dataverse answered GitHub's machines in the test run of the morning, could not be read at 17:26 UTC, and at 21:25 UTC did not give the page in four tries over about 8 minutes (its last answer: "HTTP Error 403: Forbidden"). The reason is not known. Since 23 December 2026 the routine has a second way for the census table (see the calendar). It was tried that day on a machine that cannot reach Harvard Dataverse: all four sources were downloaded with the changed tools, and the trade data file and the three tables built from the other sources (census, jobs, Indian state exports) had the SHA-256 values of the registered run (`live/SEALED_INPUTS_SHA256.txt`). On 24 December 2026 Harvard Dataverse refused GitHub's machines again (tests 3 and 4). In test 4 the routine took the second way on GitHub: the census table came from the files of the registered run and had the registered SHA-256 |
| Not yet tested | the scheduled starts (first dates: 1 January 2027 for `live-watch`, 5 January 2027 for `live-quarterly`) |
| Page build workflow (`live-site`) | runs on GitHub after every change of an issue, a result or the page, and writes the page into the gh-pages branch |

## The calendar

| When | What | Who |
|---|---|---|
| 5 January, April, July, October, 06:00 UTC (retry on the 15th) | `live-quarterly` workflow runs `tools/check_sources.py` | automatic |
| Nothing changed | nothing is run and nothing is published | - |
| A source has a newer version than `live/sources.json` | the same workflow downloads the data (`tools/fetch_data.py`), runs the code, checks every fingerprint of the run, scores the counted issues that are due (rule 4), stops if a known-answer check of the scoring code failed (rule 9), seals the issue, writes the world report, commits it, makes its permanent records (rule 10) and rebuilds the live page | automatic |
| The page of a source cannot be read (it is asked four times over about 8 minutes) | its version is not guessed. If the other source is newer, the routine goes on to the download, and `live/sources.json` then names the source that could not be read. If no newer version was seen, nothing is made: the check of the 5th ends with a warning, because the check of the 15th asks again; that one ends with an error, and GitHub emails the author | automatic |
| Harvard Dataverse does not give the census files | the census table of the registered run is put together from that run's public files (branch `sealed-run-result`) and used only if its SHA-256 is the registered one (`live/SEALED_INPUTS_SHA256.txt`). The study reads six fixed files of SHRUG, so this table is the same in every run. The record of the download (`run-record/FETCHED.json` in the issue) says which way was taken | automatic |
| A step before the commit fails | nothing is published; GitHub emails the author; the files of the failed attempt are not committed | automatic |
| The registration on OSF fails | the issue stays sealed and public on GitHub; GitHub emails the author; the next scheduled run, or `live-records` started by hand with "write", makes the missing record | automatic |
| 1st of every month, 06:00 UTC | `live-watch` writes the version numbers of the two sources into `live/source_checks.csv` and completes the time stamps of the counted issues. It makes no forecast. GitHub switches off the schedules of a public repository in which nothing has happened for 60 days; this row keeps them on | automatic |

Which configuration runs: the file `live/REGISTERED.json` (added on 14 December 2026) names the registered configuration, `config_confirmatory.yaml`, so issues are counted. Without that file the run would use `config_exploratory.yaml` and make a practice issue.

A test without publishing: Actions, `live-quarterly`, "Run workflow", tick "force", leave "publish" off. The issue is then named `<quarter>-test-<number>`, is not committed, and can be downloaded from the run page for 90 days.

How often the sources change: BACI comes out about once a year, in January or February (versions 201901 to 202601). So the first counted issue is expected
at the check of 5 April 2027, or on 15 January if a new version is out by then. The Economic Census has no round after 2013 in SHRUG.
So about one new country issue per year is expected, and India lists stay the same until a new census table is published.

## Making an issue by hand (the same steps the workflow runs)

```
python tools/fetch_data.py                                               # download BACI, SHRUG, ILOSTAT and DGCI&S
python -m rof run --config config_confirmatory.yaml                      # the real run (registered configuration)
python tools/score_issue.py --run-dir outputs/runs/<run id>              # scores the counted issues that are due
python tools/make_issue.py --run-dir outputs/runs/<run id> --issue 2027-Q1   # add --practice before registration
python tools/make_world_report.py --issue-dir live/issues/2027-Q1
pip install opentimestamps-client==0.7.2 && ots stamp live/issues/2027-Q1/ISSUE_ROOT.txt   # independent time stamp of the seal
mkdir live/issues/2027-Q1/run-record                                     # the run's own record goes next to the sealed files
cp outputs/runs/<run id>/{manifest.json,SHA256SUMS.txt,config_used.yaml,checks/known_answer_checks.csv} data/raw/FETCHED.json live/issues/2027-Q1/run-record/
python tools/check_sources.py --update                                   # records the source versions used (the workflow keeps the ones it saw before the download)
python tools/issue_records.py text live/issues/2027-Q1                   # shows what goes to OSF; sends nothing
python tools/build_site.py --issue-dir live/issues/2027-Q1 --out site    # optional local preview
```

Run the study on a machine without Ollama, as GitHub's is: then method B makes the lists. `make_issue.py` refuses to seal a counted issue whose country lists were re-ordered by an AI model, because the sealed table of candidates holds the scores of methods A and B only and such lists could not be scored later.

## Rules

1. **Sealed once.** `make_issue.py` copies the forecast rows of a finished run without changing them, writes `SHA256SUMS.txt` and one
   issue fingerprint (`ISSUE_ROOT.txt`), and refuses to overwrite an existing issue. The fingerprint of a counted issue gets an
   independent time stamp (`ISSUE_ROOT.txt.ots`, [OpenTimestamps](https://opentimestamps.org)). It proves, without GitHub or OSF,
   that the seal existed on that day. To check it, drop both files on the OpenTimestamps page or run `ots verify`.
2. **Practice and counted are separate folders.** `live/practice/` is never scored. `live/issues/` is for counted issues;
   the tool refuses to make a counted issue from a demo run or an exploratory run.
3. **No counted issue before OSF registration.**
4. **Scoring.** A counted country issue made from data year Y is scored once, when BACI contains year Y + 5, with the same
   metrics as the history test (AUC, average precision, top-10 hit rate), against random order and method A. The candidates and
   their scores are read from the sealed table `countries/all_candidates.csv.gz`; only the outcome comes from the new release
   of the trade data. A pair of country and product that the new release no longer holds is left out, and the number of such pairs
   is published with the score. The code is `tools/score_issue.py`; the routine runs it before it seals a new issue. Results are
   descriptive. They are not part of the confirmatory tests.
5. **The world report is outside the seal.** `report/` has its own `REPORT_SHA256SUMS.txt`. Every number in it is counted
   from the sealed files. When it is made again, a note under its title says why.
6. **Safety.** Level 1 activities (weapons, ammunition, explosives) are never listed as opportunities; a place's present strengths can contain them. Level 2 activities keep their true rank and show a warning. Scores are never altered.
7. **Licences.** Country files: CC BY 4.0. Files in `india-CC-BY-NC-SA/`: CC BY-NC-SA 4.0 (SHRUG source). The paid commercial licence does not cover the India files.
8. **Mistakes.** A wrong issue is not edited. It is marked withdrawn in `ISSUES.md`, with the reason, and a new issue is made.
9. **Known-answer checks.** When a check of the scoring code fails (G1, G2), no issue is made. When the method behind the lists fails a check in one data group only, the lists of that group are sealed and labelled: the failed check is written in `ISSUE_MANIFEST.json`, and the live page shows "Less certain" on every place of that group. This follows section 4.8 of the plan (a method that fails a check is reported in full and labelled). Until 21 December 2026 any failed check stopped the issue; see `OSF_REGISTRATION.md`, deviation 5.
10. **Permanent records.** Right after sealing, each counted issue gets two public records outside this repository's files (workflow `live-records`, tool `tools/issue_records.py`):
    - a GitHub release `live-<issue>` with the sealed files. Zenodo saves the repository at every release and gives it a DOI;
    - its own registration on OSF, written as the plan for checking that forecast: what is predicted, the sealed predictions, the data that will judge them, when and how. The outcome does not exist yet at that time. The registration carries every file of the issue: the sealed files, the seal and its time stamp, the record of the run and the world report, plus a zip of the program code for the check. Every uploaded file is compared by SHA-256.

    Both links stand in the ledger and in `live/issues/<issue>_records.json`, next to the sealed folder, which is never changed. No issue is registered twice: the tool first asks OSF whether a registration with the same seal exists. OSF takes research plans only and asks for a statement about it; the tool gives this statement only when `live/OSF_STATEMENT.json` shows that the author has confirmed the words for the issue. Confirmed so far: the first counted issue (22 December 2026).

## Turning the live page on (author, once)

1. Make the repository public.
2. Settings, Pages, Source: "Deploy from a branch", branch `gh-pages`, folder `/`.
3. Actions, `live-site`, "Run workflow".

## Turning the permanent records on (author, once)

1. OSF: on osf.io, Settings, Personal access tokens, make a token with the scope `osf.full_write`. On GitHub: Settings, Secrets and variables, Actions, "New repository secret", name `OSF_TOKEN`.
2. Zenodo: on <https://zenodo.org/account/settings/github/> switch on `regional-opportunity-finder-kp26`. Only releases made after that get a DOI.
3. Check: Actions, `live-records`, "Run workflow", leave "write" off. The page of that run says what is set and what is missing. Nothing is sent.

## Easy view, Expert view, track record and ledger

| Part of the live page | What it shows |
|---|---|
| Easy view (default) | Top 10 per place as cards. Fixed words: *more likely than not* (50 in 100 or more), *possible* (20 to 49), *less likely* (5 to 19), *unlikely* (under 5). |
| Expert view | Every number: chance, relatedness, world growth, what it builds on, row fingerprints. |
| Product names | The official names and the customs code, for example "Copper: waste and scrap HS 7404". A code can stand for several products: the button "What is in this group" shows all of them, and [PRODUCT_NAMES.md](PRODUCT_NAMES.md) lists every group. The sealed files hold a short name and the code; every count goes by the code. |
| Track record | Registration (DOI), the answers of the registered test (done on 19 December 2026), history test scores by year, and how many counted issues have been scored. Misses are shown like hits. |
| Ledger | One row per sealed issue: practice or counted, status, links to its OSF registration and its GitHub release, data year, number of places, SHA-256 seal. |

The words in Easy view are a fixed scale applied to the same numbers; they do not change any score or rank. The page is built by `tools/build_site.py`, which writes `data/ledger.json` and `data/track.json` from `live/`, `live/REGISTERED.json` and `results/`. Scores of counted issues are read from `live/scores/<issue>.json` when they exist (the first one is due about five years after the first counted issue).
