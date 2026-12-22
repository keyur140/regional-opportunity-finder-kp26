# Exploratory results, Indian groups

**Author:** KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent) · ORCID https://orcid.org/0009-0008-5261-043X  
**Affiliations:** 1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; 2) KP26 Research Lab, London, UK  
*Conducted independently; not an official Brunel University London project.*  
Licence: CC BY-NC-SA 4.0 (non-commercial). Source data: Economic Census of India via SHRUG v2 (Asher, Lunt, Matsuura and Novosad 2021).

> **Not the registered result.** These tables come from the exploratory run `20261102T171906Z_real_7bd75ae9` (software 0.3.0), made before registration on early 'today' years only (census 1990 and 1998). The registered test (2005, with the answer from 2013) was sealed at that time; its results are in `results/registered_india_nc/`.

| File | What it holds |
|---|---|
| `leaderboard_by_year.csv` | Mean score of each method for each 'today' year (AUC, average precision, hits in top 10). Machine learning had no earlier census to learn from in 1990 |
| `comparisons.csv` | Paired comparison of method B (machine learning) with method A (classic relatedness), with 95% range and p-values |

In AUC, no Indian group shows a clear difference between the two methods. In talukas, machine learning was a little lower in average precision (0.273 against 0.281) and in the top 10 (21.1% against 21.5% came true).

The rows are copied unchanged from the run's own files (Indian groups only). The countries are in `results/exploratory_countries/`; all files of the run are on branch [`exploratory-run`](https://github.com/keyur140/regional-opportunity-finder-kp26/tree/exploratory-run).
