# Exploratory results, countries only

**Author:** KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent) · ORCID https://orcid.org/0009-0008-5261-043X  
**Affiliations:** 1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; 2) KP26 Research Lab, London, UK  
*Conducted independently; not an official Brunel University London project.*  
Licence: CC BY 4.0. Source data: CEPII BACI (own licence).

> **Not the registered result.** These tables come from the exploratory run `20261102T171906Z_real_7bd75ae9` (software 0.3.0), made before registration on early 'today' years only (2002 to 2009). The registered test years (2012 and 2015) were sealed at that time; their results are in `results/registered/`.

| File | What it holds |
|---|---|
| `leaderboard_by_year.csv` | Mean score of each method for each 'today' year (AUC, average precision, hits in top 10) |
| `comparisons.csv` | Paired comparison of method B (machine learning) with method A (classic relatedness), with 95% range and p-values |
| `known_answer_checks_summary.csv` | How many known-answer checks ran and passed, by check type (whole run) |

The rows are copied unchanged from the run's own files (country group only). The Indian groups are in `results/exploratory_india_nc/`, a folder of their own because their source data (SHRUG) is non-commercial. All files of the run are on branch [`exploratory-run`](https://github.com/keyur140/regional-opportunity-finder-kp26/tree/exploratory-run); its manifest and its list of SHA-256 values are also in `results/exploratory_run/`.

Figures in `docs/img/` are drawn from these files by `python docs/build_figures.py`.
