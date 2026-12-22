# Files of the registered run (Study 1, Regional Opportunity Finder)

**Author:** KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent) · ORCID https://orcid.org/0009-0008-5261-043X  
Affiliations: 1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; 2) KP26 Research Lab, London, UK  
*Conducted independently; not an official Brunel University London project.*

**The results in words and pictures are on branch `main`: [docs/RESULTS.md](https://github.com/keyur140/regional-opportunity-finder-kp26/blob/main/docs/RESULTS.md).** This branch keeps the files behind them, as the run wrote them on 19 December 2026. Plan: https://doi.org/10.17605/OSF.IO/CSDQ5. Code: branch `main`.

## What is here

| File or folder | What it is |
|---|---|
| `20261219T060431Z_real_7d8cc83b/` | the run folder: settings, manifest, prepared data, history test, known-answer checks, forward-looking lists, place reports, log. Start with its `READ_ME_FIRST.md` |
| `llm_cache.jsonl` | the 24,546 saved answers of the two AI models: 24,533 made before the final run (SHA-256 of these lines in `cache_sha.txt`), then 13 written plans that the final run asked again |
| `big_files/` | three files of the run that are too big for GitHub, compressed; `BIG_FILES.tsv` gives the SHA-256 of each original |
| `inputs/ilostat/` | the ILOSTAT table (`EMP_TEMP_SEX_EC2_NB_A.csv.gz`) and its industry names as downloaded for the run on 14 December 2026, added on 22 December 2026. ILOSTAT adds rows to this table often, so the exact file can no longer be downloaded. Their SHA-256 values are in `live/SEALED_INPUTS_SHA256.txt` on branch `main` |
| `SHA256SUMS.txt` | the SHA-256 of every file as the run left it |
| `answers.txt`, `cache_sha.txt`, `calls.txt`, `inputs_check.txt`, `ollama.txt`, `sealed_run_state.json`, `SEALED_RUN_PROGRESS.md`, `too_big.txt` | records of how the run was made |
| `RESULTS.md`, `RESULTS.pdf`, `BENCHMARK.md`, `results/` | the first report, written by the workflow. **Replaced: do not use it** (see below) |

## Read this before you use the files

- **The first report here is replaced.** `RESULTS.md` on this branch says that the run is "not valid" because 2 of the 78 known-answer checks failed. That sentence does not follow the plan: by section 4.8, a failed check labels only the tests of the affected method "uninformative". The corrected report is on branch `main`. No score changed.
- **Two labels differ.** For countries by jobs, the run's own page calls the AI against the classic formula "not supported: no clear difference". Only 2 countries have a score there, so no difference could be computed. The report on `main` calls these two comparisons "not testable".
- **An error in one data source was found on 22 December 2026.** In the ILOSTAT job data, the numbers of Iran for 2008 to 2012 carry the codes of an older industry list. No registered answer changes. Please do not use the forward-looking lists for countries by jobs (group `employment_country`). Details: [docs/DATA_BREAKS.md](https://github.com/keyur140/regional-opportunity-finder-kp26/blob/main/docs/DATA_BREAKS.md) on branch `main`.
- **Please do not quote the AI-written plans in the place reports.** Each one is labelled "AI-written, all numbers checked", but the checker compares the digits, not the unit (found on 22 December 2026). Of the 1,775 plans about jobs, 1,463 put a money sign on a number of jobs, and 1,151 add a wrong size word, such as "million". In all texts about Indian places, "world" and "global" numbers cover India only. No test uses these texts. Details: [docs/RESULTS.md](https://github.com/keyur140/regional-opportunity-finder-kp26/blob/main/docs/RESULTS.md#the-ais-answers) on branch `main`.
- **Some descriptions in these files are wrong (found on 22 December 2026; no number changes).** `rca_now`, the "current strength score" of the place reports, is the strength of the newest year alone. `DATA_DICTIONARY` calls it a 3-year average that is "below 0.5 for every candidate"; the average is, the newest year can be higher. So 143 of 7,365 sentences say "does not yet have a strong position" next to a score of 1.00 or more. `reports/world.md` prints "main year 2015" above the tables of the three Indian census groups, but their numbers are those of their own main year, 2005; "Results at a glance" in `READ_ME_FIRST.md` leaves these groups out.
- **Several export products share one short name.** "Copper" is copper scrap (HS 7404) in one row and another copper product in the next. In 378 of the 1,241 product groups the name covers only a part: "Rangefinders" (HS 9015) stands for all surveying equipment. The column `activity_id` holds the official customs code; [docs/PRODUCT_NAMES.md](https://github.com/keyur140/regional-opportunity-finder-kp26/blob/main/docs/PRODUCT_NAMES.md) on branch `main` lists the official names of every group. The counts in the continent reports go by name, so they mix such products. The AI wrote its plans from these names: 25 of its 401 plans for country exports are about copper, glass, lead and so on, although the product is their waste and scrap. Four country names have a broken encoding (such as "TÃ¼rkiye"); use `place_id`.
- **One file was taken out on 22 December 2026:** `20261219T060431Z_real_7d8cc83b/data/prepared_exports_state.csv` (187,350 rows, SHA-256 `b6d1090f3b8bf12da7907f43fc437968c003fcfd9f3cd13bb8f0a7a9949cd4f8`). It is made from data of DGCI&S (Government of India), whose [data policy](https://ftddp.dgciskol.gov.in/dgcis/resources/pdfs/Data_dissemination_policy.pdf) does not allow others to publish it without written permission. No test uses it: it only feeds the forward-looking export lists of Indian states. To make it again, download the data from DGCI&S yourself: `python -m rof.data.dgcis download`, then `python -m rof.data.dgcis` (branch `main`).
- **The history of this branch starts on 22 December 2026.** Its older versions still held that table, so they were erased. No other file of the run changed. You can check this: the run's own list of SHA-256 values, `20261219T060431Z_real_7d8cc83b/SHA256SUMS.txt`, still has the SHA-256 `db06cea3ece915167f01d230d0ce07dd4019f680bdbe9026e5587a595836375c` that `docs/RESULTS.md` on branch `main` has shown since the results were published.

## Check the files

```bash
git clone --depth 1 --branch sealed-run-result https://github.com/keyur140/regional-opportunity-finder-kp26.git sealed
cd sealed && sha256sum -c --quiet --ignore-missing SHA256SUMS.txt      # silent when every file is unchanged
```

Two programs on branch `main` calculate the test a second time, without the study's code. Both agree with the files here:

```bash
python tools/recheck_from_data.py --run sealed/20261219T060431Z_real_7d8cc83b --learn   # the whole history test, from the data tables up (2 minutes)
python tools/recheck_results.py --run sealed/20261219T060431Z_real_7d8cc83b             # the 25 registered comparisons
```

## Licences

| Files | Licence |
|---|---|
| Everything with data of Indian states, districts or talukas from the Economic Census (groups `employment_state`, `employment_district`, `employment_taluka`), and every file that mixes them with other groups, such as `results_per_place.csv`, `opportunities.csv` and `llm_cache.jsonl` | CC BY-NC-SA 4.0, non-commercial. Source: Economic Census of India via SHRUG v2 (Asher, Lunt, Matsuura and Novosad 2021) |
| Forward-looking lists, place reports, and saved AI questions and answers about exports of Indian states (group `exports_state`) | made from data of DGCI&S, Kolkata, which keeps the copyright; non-commercial use with credit only |
| Files with country data only | CC BY 4.0. Sources: CEPII BACI (Etalab 2.0) and ILOSTAT (CC BY 4.0) |
| `inputs/ilostat/` | unchanged data of the International Labour Organization (ILOSTAT, employment by economic activity), CC BY 4.0 |

An AI assistant (Claude, by Anthropic) helped write code and text. The research idea, the study design and every key decision were made by the author.
