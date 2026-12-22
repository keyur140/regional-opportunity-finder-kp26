# The benchmark, stated exactly

**Author:** KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent) · ORCID https://orcid.org/0009-0008-5261-043X
**Affiliations:** 1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; 2) KP26 Research Lab, London, UK
*Conducted independently; not an official Brunel University London project.*
Licence of this document: CC BY 4.0. The binding text is the preregistration (`prereg/OSF_preregistration.md`); this page restates it and adds nothing.

> **In easy words:** pretend a past year is "today". Each method ranks the things a place does not yet do well. Five years later we check which ones the place really became strong in. A method is better when the real winners sit higher in its ranking.

![How the history test works.](img/history_test.png)

## 1. The task

| Item | Exact definition |
|---|---|
| Unit | place × activity × 'today' year (cutoff) |
| Strength | RCA = (x_pa / x_p) / (x_a / x), Balassa index. Yearly data: mean RCA over the 3 years ending at the cutoff |
| Strong | smoothed RCA ≥ 1.0 |
| Candidate | smoothed RCA < 0.5 at the cutoff, with positive totals for the place and the activity |
| Outcome (label = 1) | the candidate becomes strong: mean RCA over years [t+4, t+5] ≥ 1.0 (horizon 5 years) |
| Census data (India) | each census (1990, 1998, 2005, 2013) is one 'today' year; outcome = strong in the next census |
| Minimum size | a group with fewer than 10 places is not analysed |

## 2. Data groups

| Group | Source | Places | Activities | In this repository |
|---|---|---|---|---|
| `exports_country` | CEPII BACI, HS92, 2000 to latest year | about 220 countries | HS 4-digit products | exploratory tables: yes |
| `employment_state`, `_district`, `_taluka` | Economic Census of India via SHRUG v2 | 2011 borders | 90 SHRIC industry groups | no (source is CC BY-NC-SA; kept with the OSF project) |

## 3. Methods to beat

| Code | Method | Role |
|---|---|---|
| R | Random order | floor (AUC about 0.5) |
| A | Relatedness density (Hidalgo et al. 2007) | classic baseline |
| B1 | Logistic regression, fixed settings | descriptive |
| B2 | Random forest, fixed settings | descriptive |
| B | Histogram gradient boosting, tuned on past years only from a fixed grid of 4 settings | strong baseline |
| C | Language model re-ranks B's top 25 using only computed features, names hidden; run separately with `qwen2.5:7b-instruct` and `llama3.1:8b`, temperature 0, seed 20261028 | the method under test |

No look-ahead: B is trained only on earlier cutoffs whose outcome window ended on or before the prediction cutoff. An assertion and a unit test enforce this.

## 4. Scoring

| Item | Exact definition |
|---|---|
| Primary metric | ROC AUC per place, then the mean over places |
| Secondary | average precision; precision at 10 |
| Excluded | places with no positive or no negative candidate (for AUC and AP only) |
| Comparison | paired over places: mean difference, 95% range from 10,000 bootstrap resamples of places (seed 20261028), Wilcoxon signed-rank p-value, Holm correction |
| Supported when | Holm-adjusted p < 0.05 **and** the mean difference is positive |

## 5. Registered tests (registered on OSF, 14 December 2026, doi:10.17605/OSF.IO/CSDQ5; run once)

| Hypothesis | Test | Primary year |
|---|---|---|
| H1 | AUC(B) > AUC(A) | countries: 2015; India: 2005 (outcome = 2013 census) |
| H2 | AUC(C) > AUC(B), each language model separately | same |
| H3 | AUC(C) > AUC(A), each language model separately | same |

Robustness, not confirmatory: primary year 2012; candidate threshold 0.25; horizon 3.

## 6. Validity gates (run inside every run, before results are read)

G1 metric code, G2 number checker, G3 planted signal, G4 shuffled answers, G5 flat scores, G6 AI known answer. A method that fails a gate is still reported in full but labelled "uninformative". Thresholds are in `config.yaml`, section `checks`.

## 7. Scores so far (exploratory, countries, early years only)

**Not the registered result.** Run `20261102T171906Z_real_7bd75ae9`, software 0.3.0, 222 or 223 countries per year. Every number below is copied from `results/exploratory_countries/`. Method C was not run in that run. "not run" means machine learning had too few past years to learn from.

**AUC**

| 'Today' year | R random | A relatedness | B1 logistic | B2 forest | B boosting |
|---|---|---|---|---|---|
| 2002 | 0.5067 | 0.6630 | not run | not run | not run |
| 2003 | 0.4994 | 0.6582 | not run | not run | not run |
| 2004 | 0.4976 | 0.6472 | not run | not run | not run |
| 2005 | 0.5014 | 0.6574 | not run | not run | not run |
| 2006 | 0.4963 | 0.6630 | not run | not run | not run |
| 2007 | 0.5025 | 0.6674 | 0.7138 | 0.7232 | 0.7293 |
| 2008 | 0.5091 | 0.6734 | 0.7102 | 0.7312 | 0.7287 |
| 2009 | 0.4948 | 0.6734 | 0.6995 | 0.7189 | 0.7278 |

**Average precision**

| 'Today' year | R random | A relatedness | B1 logistic | B2 forest | B boosting |
|---|---|---|---|---|---|
| 2002 | 0.0399 | 0.0778 | not run | not run | not run |
| 2003 | 0.0419 | 0.0773 | not run | not run | not run |
| 2004 | 0.0411 | 0.0744 | not run | not run | not run |
| 2005 | 0.0414 | 0.0764 | not run | not run | not run |
| 2006 | 0.0375 | 0.0772 | not run | not run | not run |
| 2007 | 0.0358 | 0.0770 | 0.1078 | 0.1156 | 0.1191 |
| 2008 | 0.0335 | 0.0724 | 0.0990 | 0.1085 | 0.1038 |
| 2009 | 0.0315 | 0.0700 | 0.0915 | 0.0998 | 0.0945 |

**Precision at 10**

| 'Today' year | R random | A relatedness | B1 logistic | B2 forest | B boosting |
|---|---|---|---|---|---|
| 2002 | 0.0377 | 0.0996 | not run | not run | not run |
| 2003 | 0.0410 | 0.0946 | not run | not run | not run |
| 2004 | 0.0257 | 0.0955 | not run | not run | not run |
| 2005 | 0.0450 | 0.0910 | not run | not run | not run |
| 2006 | 0.0242 | 0.0924 | not run | not run | not run |
| 2007 | 0.0318 | 0.1004 | 0.1444 | 0.1650 | 0.1659 |
| 2008 | 0.0251 | 0.0906 | 0.1390 | 0.1502 | 0.1404 |
| 2009 | 0.0188 | 0.0946 | 0.1103 | 0.1399 | 0.1251 |

**B against A, pooled over 2007 to 2009 (same countries)**

| Metric | Countries | A | B | B minus A | 95% range | Holm p |
|---|---|---|---|---|---|---|
| ap | 222 | 0.0731 | 0.1057 | +0.0326 | 0.0259 to 0.0393 | 6.1e-19 |
| auc | 222 | 0.6714 | 0.7286 | +0.0572 | 0.0463 to 0.0684 | 6.0e-19 |
| p_at_10 | 223 | 0.0952 | 0.1438 | +0.0486 | 0.0344 to 0.0626 | 7.2e-10 |

![AUC by year.](img/countries_auc_by_year.png)

![Top-10 hits and average precision by year.](img/countries_topk_by_year.png)

![B against A on three scores.](img/countries_pooled_comparison.png)

![Known-answer checks.](img/known_answer_checks.png)

Known-answer checks in that run: 43 of 43 passed (G6 not run, because method C was not run).

## 8. Registered scores (the sealed run)

<!-- registered-scores:start -->
Run `20261219T060431Z_real_7d8cc83b` · software 0.5.0 · finished 2026-12-19 07:32 UTC · plan https://doi.org/10.17605/OSF.IO/CSDQ5. Every number below is a copy from `leaderboard_by_year.csv` and `comparisons.csv` in `results/registered/` (Indian groups: `results/registered_india_nc/`, licence CC BY-NC-SA 4.0). The same results in words and pictures: [RESULTS.md](RESULTS.md).

**The known-answer checks did not all pass, so this run is NOT VALID and no score is listed** (plan, section 4.8).
<!-- registered-scores:end -->

## 9. Speed and cost (measured)

Computing paid for so far: none. The runs use GitHub's free machines for public repositories (4 CPUs, 15 GB memory, no GPU), open-weight models run by Ollama, and open data.

### 9.1 Speed test of the AI step, before the sealed run

Run [49440786631](https://github.com/keyur140/regional-opportunity-finder-kp26/actions/runs/49440786631) on 15 December 2026: `tools/llm_cpu_bench.py`, 6 re-ranking tasks per model on invented numbers (no study data), Ollama 0.40.22, same prompt shape as the study (25 candidates).

| Model (Ollama id) | CPU of the machine | Seconds per answer, 6 tasks | Median after the first task | Prompt tokens | Answer tokens |
|---|---|---|---|---|---|
| `qwen2.5:7b-instruct` (845dbda0ea48) | AMD EPYC 9V45, 4 CPUs | 70.7 to 78.3 | 72.5 | 2,300 | 129 |
| `llama3.1:8b` (46e0c10c039e) | Intel Xeon 6975P-C, 4 CPUs | 86.5 to 93.2 | 87.2 | 1,944 | 108 |

Each model was tested on one machine, so this table does not say which model or which CPU is faster.

### 9.2 The pipeline without the AI step

| What | Measured | Where |
|---|---|---|
| Download of the public data (trade and census tables) | 4 min 10 s | run [49266166431](https://github.com/keyur140/regional-opportunity-finder-kp26/actions/runs/49266166431), 14 December 2026, practice mode of the 3-month routine |
| The study code on that data: countries and India, methods R, A, B1, B2, B, 43 known-answer checks | 30 min 20 s | same run |
| Sealing the issue and writing the world report | 7 s | same run |
| Whole job | 35 min 24 s | same run |
| Download of every input of the sealed run and check of 15 files against the registered SHA-256 | 21 min 59 s | run [49443886167](https://github.com/keyur140/regional-opportunity-finder-kp26/actions/runs/49443886167), 15 December 2026 |

### 9.3 The sealed run in numbers

<!-- sealed-run-facts:start -->
*The sealed run is finished. Numbers as of 2026-12-19 07:32 UTC, made by `tools/make_run_facts.py` from the bookkeeping in branch `sealed-run-state`. They describe the execution only; no result of the study is read.*

| Fact | Value |
|---|---|
| AI answers kept (one per task) | 24,533 (`llama3.1:8b` 6,825; `qwen2.5:7b-instruct` 17,708) |
| Jobs in round 1 (round mode) | 17 jobs, 1,031 answers |
| Lane jobs ended so far | 271 |
| Pipeline time of those lane jobs | 828.9 hours on 4-CPU machines without a GPU |
| AI calls that failed and were asked again later | 824 |
| Lanes started again by the watchdog or by hand (job lost by GitHub) | 7 |

**Speed in the run** (lane jobs that used their whole time budget; the time includes the non-AI parts of the pipeline that every job repeats)

| Model | CPU of the machine | Jobs | Answers | Seconds per answer: median job | fastest job | slowest job |
|---|---|---|---|---|---|---|
| `llama3.1:8b` | AMD EPYC 7763 64-Core Processor | 7 | 680 | 193 | 189 | 210 |
| `llama3.1:8b` | AMD EPYC 9V45 96-Core Processor | 2 | 554 | 68 | 65 | 72 |
| `llama3.1:8b` | AMD EPYC 9V74 80-Core Processor | 10 | 1,595 | 113 | 111 | 193 |
| `llama3.1:8b` | INTEL(R) XEON(R) PLATINUM 8573C | 1 | 177 | 107 | 107 | 107 |
| `llama3.1:8b` | Intel(R) Xeon(R) 6973P-C | 1 | 201 | 94 | 94 | 94 |
| `llama3.1:8b` | Intel(R) Xeon(R) 6975P-C | 4 | 848 | 89 | 88 | 90 |
| `llama3.1:8b` | not recorded | 12 | 2,097 | 112 | 70 | 191 |
| `qwen2.5:7b-instruct` | AMD EPYC 7763 64-Core Processor | 21 | 2,118 | 208 | 90 | 228 |
| `qwen2.5:7b-instruct` | AMD EPYC 9V45 96-Core Processor | 9 | 2,293 | 75 | 69 | 80 |
| `qwen2.5:7b-instruct` | AMD EPYC 9V74 80-Core Processor | 14 | 2,108 | 124 | 120 | 144 |
| `qwen2.5:7b-instruct` | INTEL(R) XEON(R) PLATINUM 8573C | 9 | 1,258 | 151 | 104 | 180 |
| `qwen2.5:7b-instruct` | Intel(R) Xeon(R) 6973P-C | 7 | 1,368 | 96 | 91 | 103 |
| `qwen2.5:7b-instruct` | Intel(R) Xeon(R) 6975P-C | 5 | 985 | 97 | 93 | 97 |
| `qwen2.5:7b-instruct` | Intel(R) Xeon(R) Platinum 8370C CPU @ 2.80GHz | 2 | 213 | 178 | 175 | 180 |
| `qwen2.5:7b-instruct` | not recorded | 12 | 2,188 | 101 | 71 | 210 |
<!-- sealed-run-facts:end -->

## 10. How to add your own method

1. Write a function that returns one score per candidate row (see `rof/methods/baselines.py`). Use only data up to the cutoff.
2. Run `python -m rof run`. Your method is scored with the same places, labels, metrics and tests as the others.
3. Report the run's `manifest.json` and `SHA256SUMS.txt` with your scores, so anyone can check them.
