# Files of the practice run of 2 November 2026 (Study 1, Regional Opportunity Finder)

**Author:** KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent) · ORCID https://orcid.org/0009-0008-5261-043X  
Affiliations: 1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; 2) KP26 Research Lab, London, UK  
*Conducted independently; not an official Brunel University London project.*

> **Not the registered result.** This run was made before the study was registered, to see that the whole program works on real data. It tested early years only: countries 2002 to 2009, India 1990 and 1998. The years of the registered test stayed closed. The registered result is in [docs/RESULTS.md](https://github.com/keyur140/regional-opportunity-finder-kp26/blob/main/docs/RESULTS.md) on branch `main`, and its files are on branch [`sealed-run-result`](https://github.com/keyur140/regional-opportunity-finder-kp26/tree/sealed-run-result).

The registered plan (<https://doi.org/10.17605/OSF.IO/CSDQ5>, section 2.2) names this run and the SHA-256 of its list of files. Until 22 December 2026 only parts of the run were public: the result tables for countries, and its forward-looking lists in the practice issue 2026-Q4 of the live page. All its files are here now, as the run wrote them, so that anyone can compare them with the plan.

## What is here

| File or folder | What it is |
|---|---|
| `20261102T171906Z_real_7bd75ae9/` | the run folder, 2,709 files: settings, manifest, history test, known-answer checks, forward-looking lists, place reports, log. Start with its `READ_ME_FIRST.md`. Four data tables on its list of files are not here (see below) |
| `code/` | the program of that day, version 0.3.0: 38 of the 40 files that the manifest names, each with the SHA-256 written there, and the licence. The two others only built PDF documents about the project (`docs/build_brief.py`, `docs/build_impact.py`) and were changed after the run |
| `first_attempt_superseded/` | the first attempt of the same day, `20261102T170352Z_real_fbdde3b6`. Some of its known-answer checks failed; `WHY_SUPERSEDED.md` says why and what was changed |
| `SHA256SUMS.txt` | the SHA-256 of every file on this branch |

## Check the files

```bash
git clone --depth 1 --branch exploratory-run   https://github.com/keyur140/regional-opportunity-finder-kp26.git practice
git clone --depth 1 --branch sealed-run-result https://github.com/keyur140/regional-opportunity-finder-kp26.git sealed
(cd practice && sha256sum -c --quiet SHA256SUMS.txt)                    # silent when every file is unchanged
python tools/recheck_exploratory.py --practice practice/20261102T171906Z_real_7bd75ae9 --registered sealed/20261219T060431Z_real_7d8cc83b    # on branch main
```

The last command (a few seconds) shows that the registered plan names the list of files (SHA-256 `aa72b967b485026f66fb68063619c19c3e00bd80ea3bda74c744495a4bcf606c`), that every file is the one on the list, and that all 55,458 rows of scores are also in the registered run, number for number.

**The four data tables.** They are the prepared tables of the registered run without the Indian census of 2013, so they are not stored twice. The same command makes them again and compares their SHA-256. This also proves that the answers of the registered test for India were not in the data of this run: 589,500 lines of the 2013 census had been taken out.

## Read this before you use the files

- No AI model took part in this run. All 8,885 plans in the reports were filled in from checked facts by a template.
- `rca_now` is the strength of the newest year alone. `DATA_DICTIONARY` calls it a 3-year average that is "below 0.5 for every candidate"; the average is, the newest year can be higher.
- In the texts about Indian places, "world" and "worldwide" numbers cover India only.
- Product names are short: the first words of the first product in a customs group. The column `activity_id` holds the official code; [docs/PRODUCT_NAMES.md](https://github.com/keyur140/regional-opportunity-finder-kp26/blob/main/docs/PRODUCT_NAMES.md) on branch `main` lists the official names. Four country names have a broken encoding; use `place_id`.

## Licences

| Files | Licence |
|---|---|
| `reports/countries/` and `reports/continents/` of the run | CC BY 4.0. Source: CEPII BACI (Etalab 2.0) |
| All other files of the run. They hold results for Indian states, districts or talukas, alone or next to those for countries | CC BY-NC-SA 4.0, non-commercial. Source: Economic Census of India via SHRUG v2 (Asher, Lunt, Matsuura and Novosad 2021) |
| `code/` | MIT, as version 0.3.0 was. Newer versions of the program: AGPL-3.0-only (branch `main`) |

An AI assistant (Claude, by Anthropic) helped write code and text. The research idea, the study design and every key decision were made by the author.
