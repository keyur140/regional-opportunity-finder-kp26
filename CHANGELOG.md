# Changelog

**Author:** KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent) · ORCID 0009-0008-5261-043X

## Permanent record of the results (2026-12-24 and 2026-12-25, study code unchanged)
- GitHub release `results-2026-12` (https://github.com/keyur140/regional-opportunity-finder-kp26/releases/tag/results-2026-12): the reports, all result tables, the code and the files of the registered run, the robustness checks and the practice run, each with its SHA-256. Zenodo saved the release: https://doi.org/10.5281/zenodo.25602810.
- The DOI stands in `README.md`, `CITATION.cff`, `OSF_REGISTRATION.md`, `docs/GUIDE.md`, `docs/IMPACT.md`, the project brief, the impact PDF and the wiki.
- Checked: the file that Zenodo holds has the same MD5 as GitHub's source zip of the tag, and each of its 632 files equals commit `0e85311`.
- Zenodo also holds version 0.5.0 since 15 December 2026 (https://doi.org/10.5281/zenodo.25218164). This DOI and the one for all versions (https://doi.org/10.5281/zenodo.25218163) now stand in `CITATION.cff` and under "How to cite".
- New: `OSF_RESOURCES.json`, `tools/osf_resource.py` (with a test) and the workflow `osf-resource`. OSF never changes a public registration, but its author can add links from the page of the registration to outputs with a DOI ("Resources"). The file lists the links that belong on the page of the registered plan; the first one is the record of the results. The tool shows what the page links, checks it against the list and adds what is missing. It links nothing twice, and it sends nothing without `--write` and the author's token.
- 25 December 2026: the OSF page of the registered plan links the record of the results (https://osf.io/csdq5/, "Resources", type "Supplements"). The workflow `osf-resource` made the link with the author's token (run 51695101852) and then read the page without a token, as every reader sees it. Written in `OSF_REGISTRATION.md` (step 8), the README and the wiki.
- The repository secret `OSF_TOKEN` is set since 25 December 2026, and OSF accepts it (`live-records` with "write" off, run 51694943821). The permanent records of the counted forecasts need it too (`docs/LIVE_PROTOCOL.md`).
- 53 tests in total.
- The 3-month routine was tested twice more in full on GitHub (runs 51592517063 and 51641251062, nothing published). Both ended without an error although Harvard Dataverse refused GitHub's machines. In the second run the census table came from the files of the registered run, with the registered SHA-256. `docs/LIVE_PROTOCOL.md` has the facts.
- `live-quarterly` now writes its main facts as notices on the page of each run: the plan, where the census table came from, the known-answer checks and the seal. A test run publishes no files, so its facts could only be read by downloading them.
- `tools/check_sources.py`: the words of a server that refuses are now readable also when its page writes characters as codes (the "Access Denied" page of 24 December 2026 did).

## Robustness checks and pages updated (2026-12-22 to 2026-12-24, study code unchanged)
- `docs/ROBUSTNESS.md` and PDF, `results/robustness/`, `results/robustness_india_nc/`: the robustness checks of plan section 4.5 for methods A, B and C. The last AI answers, for Indian talukas, came on 23 December 2026: both AI models are clearly lower than machine learning (-0.028 to -0.023) and clearly lower than the classic formula (-0.024 to -0.019).
- New: `docs/DATA_BREAKS.md` and PDF, `results/data_breaks/`, `results/data_breaks_india_nc/`, `tools/data_breaks.py` (with a test): an error in the ILOSTAT job data, what it changes, and the same look at all other data. No registered answer changes; one robustness check is marked "not usable". `ISSUES.md` 25, `OSF_REGISTRATION.md` deviation 6.
- `tools/sealed_inputs.py` (step 4b of `REPRODUCE.md`): ILOSTAT adds rows to its table often, so the exact file of the registered run can no longer be downloaded there. It is now kept on branch `sealed-run-result` (`inputs/ilostat/`), and the tool takes it from there (one more test). `ISSUES.md` 26.
- New: `tools/plan_units.py` (with a test) counts wrong units in the AI-written plans: the number checker compares digits, not units, so most plans about jobs put a money sign on a number of jobs. Written in `docs/RESULTS.md` and wherever the pages speak of checked numbers. No test uses these texts. `ISSUES.md` 27.
- The live page and the web app no longer call a growth rate of India "world growth".
- `tools/make_osf_deposit.py --results` collects all result files for a permanent public record (with a test). New workflow `results-release`: it checks every file of the runs against their SHA-256 lists, calculates the 25 comparisons again, packs the files and makes the GitHub release, to which Zenodo gives a DOI.
- New: `tools/recheck_from_data.py` calculates the whole history test a second time, from the data tables up, without the study's code (tested inside the full-run test). Everything agrees with the registered run: 626,324 candidates, the scores per place of all 7 methods, and what the AI models saw and answered.
- Wrong descriptions in the registered run's own files, found by that calculation, are written in `docs/RESULTS.md` and `docs/DATA_CARD.md`; no number changes. `ISSUES.md` 28.
- The live page, the world report and the web app show the official product names and customs codes (HS) and count by code. Before, they showed a short name that several products share and that can cover only a part of a customs group (`tools/display_names.py`, one more test; names from CEPII in `live/names/`). A button on the live page opens the names of everything in a group. New table of all 1,241 groups: `docs/PRODUCT_NAMES.md`. The world report of practice issue 2026-Q4 was made again. `ISSUES.md` 29.
- The web app opens every level of the registered run, also Indian districts and talukas (one more test). `ISSUES.md` 30.
- The "most common" list of the live page follows the chosen level (countries, Indian states, districts, talukas).
- `NOTICE.md`: the licence of the model Qwen2.5 7B Instruct is the Apache License 2.0 (before: "Qwen licence"). The notes on Indian trade data (DGCI&S) also name the saved AI questions and answers.
- Live forecasts: every counted issue gets its own GitHub release, to which Zenodo gives a DOI, and its own registration on OSF, written as the plan for checking that forecast (new: `tools/issue_records.py`, workflow `live-records`; links in the ledger of the live page). The registration carries every file of the issue and the code for the check, and the seal gets an independent time stamp (OpenTimestamps). `docs/LIVE_PROTOCOL.md` rules 1 and 10.
- A sealed country issue now holds the scores of every candidate, not only the 10 best products, and a tool scores each counted issue once when its outcome is in the data (new: `tools/all_candidates.py`, `tools/score_issue.py`; tested on the past). `ISSUES.md` 31, `OSF_REGISTRATION.md` deviation 7.
- New workflow `live-watch`: a monthly look at the data sources, written into `live/source_checks.csv`. It also keeps the 3-month routine alive: GitHub switches off schedules after 60 quiet days. `ISSUES.md` 32.
- The checks of the data sources and the downloads try four times over about 8 minutes before they give up (one more test). `ISSUES.md` 36.
- The 3-month routine no longer depends on one server for the Indian census data. When Harvard Dataverse does not give the census files, the census table of the registered run is put together from that run's public files and used only with its registered SHA-256 (`tools/fetch_data.py`). One newer source is enough for an issue; a source page that could not be read is named in `live/sources.json`, and an error carries the first words of the server's answer. The versions recorded are the ones seen before the download. `ISSUES.md` 37.
- The practice run of 2 November 2026 is public: all its files on branch [`exploratory-run`](https://github.com/keyur140/regional-opportunity-finder-kp26/tree/exploratory-run), its manifest and its list of SHA-256 values in `results/exploratory_run/`, its Indian result tables in `results/exploratory_india_nc/` and in section 7 of `docs/BENCHMARK.md`. New: `tools/recheck_exploratory.py` (with a test) compares it with the registered plan and with the registered run. Everything agrees. `ISSUES.md` 35, `OSF_REGISTRATION.md` deviation 8.
- Small statements on the pages corrected after every page was read against its source. `ISSUES.md` 34.
- New on the live page (track record) and in the README: do the classic formula and machine learning give the same short list? `tools/top5_overlap.py` (with a test) counts what the five best opportunities of two methods have in common and how many came true. Tables: `results/top5_overlap/`, `results/top5_overlap_india_nc/`. Counted after the results were known; not part of the plan. A link to a part of the live page, such as `#same-list` or `#track`, now opens at that part.
- 52 tests in total.
- The PDF of the project brief names 52 tests (for two days it still said 51). `ISSUES.md` 38.
- The brief, the guide and the benchmark page give the exact number of places, products and tests; a test compares the number of tests on the pages with the real one.
- `docs/RESULTS.md`: one table with every question and answer, one row per data group.
- The 3-month routine labels a data group whose method failed a known-answer check instead of stopping (`tools/make_issue.py`, one more test). `OSF_REGISTRATION.md` deviation 5.
- The live page and the world report say that the India lists look ahead to the next census (7 to 8 years later), not 5 years.
- `REPRODUCE.md`: three ways to check or repeat the registered study, with the exact settings file and model weights.
- Guide, impact page and PDF, project brief, model card, notice and licence pages brought up to date with the registered results.
- `tools/make_screenshots.js` (before: `.py`) also takes the pictures of the live page; the pictures of the live page and of the web app are new.
- `outputs/runs/`: the demo run was made again with version 0.5.0 (before: 0.4.1).
- `LICENSE` holds the official AGPL-3.0 text with the author's copyright lines; the terms for documents and data are in `LICENSE-DOCS.md`, as before. No licence changed.
- New: `CODE_OF_CONDUCT.md`, templates for issues and pull requests.
- Terms of the Indian state export data (DGCI&S) are named on every licence and data page.
- The history of branch `sealed-run-result` starts on 22 December 2026: its older versions and two download archives still held the table of Indian state exports, which DGCI&S does not allow others to publish, so they were erased. All other files are the same (SHA-256 checked). `ISSUES.md` 22.

## Results of the registered test (2026-12-21, study code unchanged)
- `docs/RESULTS.md` and PDF, `results/registered/`, `results/registered_india_nc/`, `docs/BENCHMARK.md` section 8: the registered test of 19 December 2026. 25 comparisons: 4 supported, 13 not supported, 6 uninformative, 2 not testable.
- `tools/make_results_report.py` follows plan section 4.8 for failed known-answer checks; adds the answers per question, the secondary scores, and how many AI answers were valid.
- New: `tools/recheck_results.py` (second calculation of the registered comparisons), `docs/SEALED_RUN_NOTES.md`, workflow `sealed-run-files`.
- `OSF_REGISTRATION.md` deviation 3; `ISSUES.md` 18 to 20.
- The watchdog of the sealed run no longer starts by itself.
- New: robustness checks of plan section 4.5 (`tools/robustness.py`, `tools/robustness_report.py`, workflow `robustness`, one more test). They call the study code and change no study file. `OSF_REGISTRATION.md` deviation 4.

## 0.5.0 (2026-12-14)
- Plan FINAL v0.5 for OSF submission: every [CONFIRM] item fixed by the author (India main test census 2005 to 2013; ILOSTAT country employment added as a tested group; DGCI&S state exports for forward lists only; safety lists fixed; section 4.9 kept).
- New loaders `rof/data/ilostat.py` (ISIC Rev.4 2-digit, balanced panel 2008 to 2020, 35 countries) and `rof/data/dgcis.py` (exports by state of origin, HS4, financial years from 2017-18). `tools/fetch_data.py` downloads both.
- New setting `data.forecast_only_groups`: a group listed there gets forward lists and never enters the history test.
- New registered configuration `config_confirmatory.yaml`.
- Safety policy 0.3.0: confirmed; pollution list named as the author's own list and extended to the same ISIC divisions; empty child or forced labour row removed.
- Three new tests (28 in total). No change to methods, metrics, test years or checks.
- Files deposited in a private OSF registration draft (OSF no longer lets anyone create new projects).

## 0.4.1 (2026-12-14)
- First version on GitHub. Second affiliation is now "KP26 Research Lab, London, UK".
- README with banner, badges, flow diagram, timeline and three result figures drawn from the saved tables (`docs/build_figures.py`).
- New files: `AUTHORS.yaml`, `CHANGELOG.md`, `LICENSE-DOCS.md`, `RESPONSIBLE_USE.md`, `OSF_REGISTRATION.md`, `.zenodo.json`, a tests workflow.
- Country-level exploratory result tables in `results/exploratory_countries/`. India tables are not in this repository (source data is non-commercial).
- No change to study logic: the demo results are byte-for-byte the same as 0.3.0.
- Same day, documents only (code fingerprint unchanged): `docs/BENCHMARK.md` (exact definitions and year-by-year scores), `docs/IMPACT.md` and the README impact section rewritten as facts only, `docs/MODEL_CARD.md`, `ISSUES.md`, `CONTRIBUTING.md`, `SECURITY.md`, `wiki/`, Scorecard and wiki-sync workflows.

- Same day: impact PDF and project brief rewritten as facts only (`docs/build_impact.py`, `docs/build_brief.py`). These two scripts are part of the code fingerprint, so it changed; no study code changed.
- Same day: pictures in every document (`docs/img/`), web app screenshots (`tools/make_screenshots.py`).
- Same day: live page and 3-month world report, as practice. New: `tools/make_issue.py`, `tools/make_world_report.py`, `tools/build_site.py`, `tools/site_template.html`, `tools/check_sources.py`, workflows `live-quarterly` and `live-site`, `docs/LIVE_PROTOCOL.md`, practice issue `live/practice/2026-Q4/` (226 countries; 35 Indian states, 628 districts, 5,881 talukas under CC BY-NC-SA 4.0). Plan draft: new section 4.9 (live stage, descriptive). India practice lists are now in this repository in their own non-commercial folder; India exploratory score tables are still not. No study code changed.
- Same day: the 3-month routine is now automatic (`live-quarterly`: check, download with `tools/fetch_data.py`, run, known-answer gate, seal, world report, commit, page). Tested once in full on GitHub in test mode (run 49266166431). World report rewritten in depth (20 pages: summary, method in easy words, worked example, every country, every Indian state, limits, glossary). New `docs/GUIDE.md` and `docs/GUIDE.pdf` (guide for everyone). New OSF deposit tools (`tools/make_osf_deposit.py`, `tools/osf_upload.py`, workflow `osf-deposit`); nothing deposited yet. No study code changed.

## 0.4.0 (2026-12-11)
- KP26 Research Lab branding. Code licence AGPL-3.0-only, or a commercial licence (`COMMERCIAL.md`). Versions 0.1.0 to 0.3.0 stay MIT.
- `REPRODUCE.md`, `NOTICE.md`, `SHA256SUMS.txt`, and `tools/make_release.py` to refresh them; tests that fail if they are stale.
- `CITATION.cff` now passes the official validator.

## 0.3.0 (2026-11-02)
- Known-answer checks (G1 to G5) for every scorer, exploratory run mode, census mode and SHRUG loader for India.

## 0.2.0 (2026-10-29)
- Three-level safety policy, safe self-tuning of method B, run history, AI-assistance disclosure.

## 0.1.0 (2026-10-28)
- First complete version: data pipeline, six methods, rolling history test, reports, web app with chat, preregistration draft.
