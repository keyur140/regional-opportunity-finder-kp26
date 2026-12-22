# Live rules: the 3-month world report and the live page

**Link:** <https://keyur140.github.io/regional-opportunity-finder-kp26/>

**Author:** KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent) · ORCID https://orcid.org/0009-0008-5261-043X  
**Affiliations:** 1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; 2) KP26 Research Lab, London, UK  
*Conducted independently; not an official Brunel University London project.*

> **In easy words:** every 3 months the project checks if the public data has changed. Only when it has, a new set of
> forward-looking lists (an "issue") is made, sealed with SHA-256, written up as a world report and shown on the live page.
> The study was registered on OSF on 14 December 2026 (https://doi.org/10.17605/OSF.IO/CSDQ5). The issue made before that day is a **practice** issue and is never counted or scored; issues made from now on use the registered configuration and are counted.

## Status on 22 December 2026 (facts)

| Item | Value |
|---|---|
| Counted issues | 0 (registered 14 December 2026; the first counted issue is made when a data source next changes). The ledger on the live page always shows the current list |
| Practice issues | 1: `live/practice/2026-Q4/` |
| Practice issue made from | exploratory run `20261102T171906Z_real_7bd75ae9`, software 0.3.0, method B (gradient boosting) |
| Places in the practice issue | 226 countries, 35 Indian states, 628 districts, 5,881 talukas |
| Data year, countries | 2024 (CEPII BACI, version V202601) |
| Data year, India | 2005 (Economic Census through SHRUG; the 2013 census was removed in that run to keep the registered test sealed) |
| Smallest Indian unit | taluka (sub-district). The source has no village-level industry table. |
| Live page link | <https://keyur140.github.io/regional-opportunity-finder-kp26/> (GitHub Pages, branch `gh-pages`) |
| 3-month routine (`live-quarterly`), test 1 | 14 December 2026 on GitHub, nothing published (run 49266166431): exploratory configuration, 43 of 43 known-answer checks passed, 2,712 run files re-checked by SHA-256, test issue sealed, world report written; about 46 minutes |
| 3-month routine (`live-quarterly`), test 2 | 22 December 2026 on GitHub, nothing published (run 50933334051): registered configuration, all four sources downloaded, 50 of 52 known-answer checks passed, test issue sealed with a label on the Indian states (rule 9), world report written; 1 hour 36 minutes. No AI model runs on that machine, so method B made the lists |
| Publishing a counted issue | rehearsed on 22 December 2026 on a copy of the repository: issue, world report, file list and live page were built without an error. Not yet done on GitHub |
| Not yet tested | the scheduled start (first date: 5 January 2027) |
| Page build workflow (`live-site`) | runs on GitHub after every change of an issue, a result or the page, and writes the page into the gh-pages branch |

## The calendar

| When | What | Who |
|---|---|---|
| 5 January, April, July, October, 06:00 UTC (retry on the 15th) | `live-quarterly` workflow runs `tools/check_sources.py` | automatic |
| Nothing changed | nothing is run and nothing is published | - |
| A source has a newer version than `live/sources.json` | the same workflow downloads the data (`tools/fetch_data.py`), runs the code, checks every fingerprint of the run, stops if a known-answer check of the scoring code failed (rule 9), seals the issue, writes the world report, commits it and rebuilds the live page | automatic |
| Any step fails | nothing is published; GitHub emails the author; the files of the failed attempt are not committed | automatic |

Which configuration runs: the file `live/REGISTERED.json` (added on 14 December 2026) names the registered configuration, `config_confirmatory.yaml`, so issues are counted. Without that file the run would use `config_exploratory.yaml` and make a practice issue.

A test without publishing: Actions, `live-quarterly`, "Run workflow", tick "force", leave "publish" off. The issue is then named `<quarter>-test-<number>`, is not committed, and can be downloaded from the run page for 90 days.

How often the sources change: BACI comes out about once a year, in January or February (versions 201901 to 202601). So the first counted issue is expected
at the check of 5 April 2027, or on 15 January if a new version is out by then. The Economic Census has no round after 2013 in SHRUG.
So about one new country issue per year is expected, and India lists stay the same until a new census table is published.

## Making an issue by hand (the same steps the workflow runs)

```
python tools/fetch_data.py                                               # download BACI, SHRUG, ILOSTAT and DGCI&S
python -m rof run --config config_confirmatory.yaml                      # the real run (registered configuration)
python tools/make_issue.py --run-dir outputs/runs/<run id> --issue 2027-Q1   # add --practice before registration
python tools/make_world_report.py --issue-dir live/issues/2027-Q1
python tools/check_sources.py --update                                   # records the source versions used
python tools/build_site.py --issue-dir live/issues/2027-Q1 --out site    # optional local preview
```

## Rules

1. **Sealed once.** `make_issue.py` copies the forecast rows of a finished run without changing them, writes `SHA256SUMS.txt` and one
   issue fingerprint (`ISSUE_ROOT.txt`), and refuses to overwrite an existing issue.
2. **Practice and counted are separate folders.** `live/practice/` is never scored. `live/issues/` is for counted issues;
   the tool refuses to make a counted issue from a demo run or an exploratory run.
3. **No counted issue before OSF registration.**
4. **Scoring.** A counted country issue made from data year Y is scored once, when BACI contains year Y + 5, with the same
   metrics as the history test (AUC, average precision, top-10 hit rate), against random order and method A. Results are
   descriptive. They are not part of the confirmatory tests.
5. **The world report is outside the seal.** `report/` has its own `REPORT_SHA256SUMS.txt`. Every number in it is counted
   from the sealed files. When it is made again, a note under its title says why.
6. **Safety.** Level 1 activities (weapons, ammunition, explosives) are never listed as opportunities; a place's present strengths can contain them. Level 2 activities keep their true rank and show a warning. Scores are never altered.
7. **Licences.** Country files: CC BY 4.0. Files in `india-CC-BY-NC-SA/`: CC BY-NC-SA 4.0 (SHRUG source). The paid commercial licence does not cover the India files.
8. **Mistakes.** A wrong issue is not edited. It is marked withdrawn in `ISSUES.md`, with the reason, and a new issue is made.
9. **Known-answer checks.** When a check of the scoring code fails (G1, G2), no issue is made. When the method behind the lists fails a check in one data group only, the lists of that group are sealed and labelled: the failed check is written in `ISSUE_MANIFEST.json`, and the live page shows "Less certain" on every place of that group. This follows section 4.8 of the plan (a method that fails a check is reported in full and labelled). Until 21 December 2026 any failed check stopped the issue; see `OSF_REGISTRATION.md`, deviation 5.

## Turning the live page on (author, once)

1. Make the repository public.
2. Settings, Pages, Source: "Deploy from a branch", branch `gh-pages`, folder `/`.
3. Actions, `live-site`, "Run workflow".

## Easy view, Expert view, track record and ledger

| Part of the live page | What it shows |
|---|---|
| Easy view (default) | Top 10 per place as cards. Fixed words: *more likely than not* (50 in 100 or more), *possible* (20 to 49), *less likely* (5 to 19), *unlikely* (under 5). |
| Expert view | Every number: chance, relatedness, world growth, what it builds on, row fingerprints. |
| Product names | The official names and the customs code, for example "Copper: waste and scrap HS 7404". A code can stand for several products: the button "What is in this group" shows all of them, and [PRODUCT_NAMES.md](PRODUCT_NAMES.md) lists every group. The sealed files hold a short name and the code; every count goes by the code. |
| Track record | Registration (DOI), the answers of the registered test (done on 19 December 2026), history test scores by year, and how many counted issues have been scored. Misses are shown like hits. |
| Ledger | One row per sealed issue: practice or counted, data year, number of places, status, SHA-256 seal. |

The words in Easy view are a fixed scale applied to the same numbers; they do not change any score or rank. The page is built by `tools/build_site.py`, which writes `data/ledger.json` and `data/track.json` from `live/`, `live/REGISTERED.json` and `results/`. Scores of counted issues are read from `live/scores/<issue>.json` when they exist (the first one is due about five years after the first counted issue).
