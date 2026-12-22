# OSF registration

**Author:** KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent) · ORCID https://orcid.org/0009-0008-5261-043X  
**Affiliations:** 1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; 2) KP26 Research Lab, London, UK  
*Conducted independently; not an official Brunel University London project.*

> **In easy words:** the study plan is **registered and public on OSF** since 14 December 2026 (https://doi.org/10.17605/OSF.IO/CSDQ5). The sealed test years had not been looked at when it was registered. The registered test finished on 19 December 2026 with the registered configuration: [`docs/RESULTS.md`](docs/RESULTS.md).

| What | Value |
|---|---|
| Status | **REGISTERED** 14 December 2026, 16:05:27 UTC (approved by the author the same day; public) |
| Plan | `prereg/OSF_preregistration.md`, FINAL v0.5 for submission (all [CONFIRM] items fixed on 14 December 2026) |
| Registered configuration | `config_confirmatory.yaml` |
| Template | OSF "Preregistration for secondary data analysis" (OSF registry name: "Secondary Data Preregistration") |
| Registration link and DOI | https://osf.io/csdq5/ · https://doi.org/10.17605/OSF.IO/CSDQ5 |
| Fingerprints of the registered version (SHA-256) | code `d0a8cafce7c296b7bed0ea58777dddfb8dda2fbf21a369084f630347a381980b` (from `REPRODUCE.md` of that commit); settings `config_confirmatory.yaml` `001b69259768fde478e027acd31610b9616ebb5699283f30023863d29dcec960`; package zip `3bdea70633e4ba1df8de8c3ed47e956b4fd70443ee7f20914f262807facf0528` |
| Git commit registered | `fbd0605890ba22bd8b3dcd5d6305345b41cc609b` (software 0.5.0; package zip SHA-256 `3bdea70633e4ba1df8de8c3ed47e956b4fd70443ee7f20914f262807facf0528`) |
| Files deposited on OSF | 14 December 2026: 40 files in the private OSF registration draft (draft id `6b200bab6186ea90afe52b78`, draft node `mdsh6`), folder `regional-opportunity-finder-v0.5.0-fbd0605` (commit `fbd0605890ba22bd8b3dcd5d6305345b41cc609b`); OSF's SHA-256 matched the local file for every one. Package zip `regional-opportunity-finder-v0.5.0-fbd0605.zip` SHA-256 `3bdea70633e4ba1df8de8c3ed47e956b4fd70443ee7f20914f262807facf0528`; deposit list `DEPOSIT_SHA256SUMS.txt` SHA-256 `b972299532ab4af763a459ca42310982abba80c42ef490fa67399f39f132804a`; plan `OSF_preregistration.md` (v0.5) SHA-256 `a3cead0ef2e3f2190c753d35d4428f31a1d629f582213197ffe38a7fa5ac6aa9`; `config_confirmatory.yaml` SHA-256 `001b69259768fde478e027acd31610b9616ebb5699283f30023863d29dcec960`; `safety_policy.yaml` SHA-256 `6d16b891020441bbd6808223efc2825c162c968661a1f6e487a5315865f8a92d`; ILOSTAT and DGCI&S download list `DATA_DOWNLOADS_SHA256.txt` SHA-256 `37a335929bde8ea95a43638dda1b608439926b9a54594a07bde585de66aef908`. The draft became the public registration on the same day. |

## What was sealed until registration

- Countries (yearly trade data): the test windows for 'today' years **2012 and 2015**.
- India (Economic Census): the **2005 to 2013** test.
- Country employment (ILOSTAT, added 14 December 2026): no method has been run on it; only which country-years exist was looked at.

Before registration only early years were used (countries 2002 to 2009; India 1990 and 1998). This is disclosed in the plan, section 2.2.

## Steps to register (author)

1. Done 14 December 2026: every [CONFIRM] item fixed by the author (plan v0.5).
2. Done: `python tools/make_release.py`, commit.
3. Done: OSF no longer lets anyone create new projects, so a registration draft was made without a project (template "Secondary Data Preregistration"), and the deposit folder (`tools/make_osf_deposit.py`) was uploaded into it with `tools/osf_upload.py draft:<draft node id>`; OSF's SHA-256 matched for every file (table above). The form answers are filled from the plan.
4. Done 14 December 2026: the author gave the final go and the draft was submitted (https://osf.io/csdq5/). Registration cannot be undone.
5. Done 14 December 2026: the file `live/REGISTERED.json` (`{"config": "<registered config file>", "osf": "<registration link>"}`). From then on the 3-month routine makes counted issues with the registered configuration.
6. Done 14 December 2026: link, DOI, commit and fingerprints are in the table above and in `README.md`, `CITATION.cff` and `.zenodo.json`.
7. Done 19 December 2026: the sealed test years were run with the registered configuration (deviations 2 and 3 below describe how). Results: `docs/RESULTS.md`, `results/registered/`, `results/registered_india_nc/`; all files of the run: branch `sealed-run-result`.
8. Robustness checks of plan section 4.5 (deviation 4): methods A and B done 22 December 2026 (`docs/ROBUSTNESS.md`), method C in progress. Open: a results record on OSF (needs the author's approval).

Any change after registration is recorded in the deviations log below.

## Deviations log

| # | Date | What | Why | Effect |
|---|---|---|---|---|
| 1 | 2026-12-14 | Code fix before any sealed result was computed: each group is now tested at its registered main year (plan 1.2: 2015 for yearly data, 2005 for census data), and method C runs at that year. Before the fix, the code used 2015 for every group, so the India census test (2005 to 2013) was not in the confirmatory family and method C was not run on census data. New key `backtest.census_primary_cutoff` (default 2005; not in the registered configuration file, whose fingerprint is unchanged). | The registered plan governs; the code did not match it. Found while preparing the sealed run, before any sealed outcome was read. | Makes the run follow the registered plan. No method, metric or threshold changed. |
| 2 | 2026-12-15 | Where the sealed run is executed (no change of method). The plan names the models and Ollama, not the machine. Free Kaggle GPUs were not available (account limit of 2 GPU jobs, used by other work), so the author chose GitHub's free machines (CPU). The about 23,000 AI tasks are split over parallel jobs (`.github/workflows/sealed-run.yml`, `ROF_LLM_SHARD` in `rof/llm_client.py`): round 1 as 20 shard jobs, then 15 lanes that each start their own next job (`tools/sealed_state.py`), so at most 15 jobs run at once (the author's choice; GitHub allows 20 per account). Each task is answered once and kept in branch `sealed-run-state`; the final run reads every answer from there. Ollama 0.40.22; model ids qwen2.5:7b-instruct 845dbda0ea48, llama3.1:8b 46e0c10c039e; temperature 0, seed 20261028, prompts unchanged. Every input file is checked against `live/SEALED_INPUTS_SHA256.txt` (same list as on OSF) before use. | No free GPU; the author chose this path on 15 December 2026. | Same models, settings, prompts and data. On CPU instead of GPU a model can give slightly different words for the same prompt; each prompt is asked once, so the run is internally consistent. Two Kaggle start attempts stopped before any data was read into the study code or any result existed (logged in ISSUES.md). |
| 3 | 2026-12-19 | The final step was run twice (execution only). The first run finished but its files were lost to a failed copy command, and nobody read its scores. The second run, with the same code, data, settings and saved AI answers, gives the reported results. It asked 13 AI calls live (written plans for the forward-looking lists); every AI answer in the history test came from the saved file. After the run, the report tool was corrected to follow plan 4.8 (it had called the whole run not valid because of 2 failed G3 checks). | Without the second run no result would exist. The report tool did not match the plan. | No change of method, metric, threshold or score. The two runs cannot be compared, because the first one's files are lost. |
| 4 | 2026-12-21 | The robustness checks of plan section 4.5 (main year 2012; candidate limit 0.25; outcome after 3 years) are computed after the registered results were known, by a separate tool (`tools/robustness.py`, workflow `robustness`). | The plan names them, but the study code did not contain them; found when the plan was compared with the files of the finished run. | None on the registered results. What changes in each check was fixed in the registered plan. The tool calls the study's own functions with the registered settings file and changes one setting at a time, on the prepared data of the registered run (SHA-256 checked). Choices that the plan leaves open were written into the tool before any of these comparisons was computed: main year 2012 and the 3-year outcome apply to yearly data only (a census has neither), the training years are rebuilt with the changed setting, method C runs again with both AI models, and Holm's correction is made within each check. Reported as robustness only, in `docs/ROBUSTNESS.md`. |
| 5 | 2026-12-21 | Live stage (plan section 4.9; descriptive): the 3-month routine no longer stops when the method behind the lists fails a known-answer check in one data group. The lists of that group are sealed with the failed check written in the issue, and the live page labels them. The routine still stops when a check of the scoring code fails (G1, G2). | `docs/LIVE_PROTOCOL.md` said that any failed check stops the issue. With the registered settings, method B does not pass check G3 in two small data groups (Indian states, countries by jobs), so no counted issue could ever have been made. Section 4.8 of the plan says that a method which fails a check is reported in full and labelled. | None on any test. No counted issue had been made before this change. |
