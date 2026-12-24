# Impact: facts only

**Author:** KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent) · ORCID https://orcid.org/0009-0008-5261-043X  
**Affiliations:** 1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; 2) KP26 Research Lab, London, UK  
*Conducted independently; not an official Brunel University London project.*

This document is not part of the preregistration. The preregistration describes methods only.

> **In easy words:** the registered test is done. For new export products of countries, and for jobs in Indian talukas, machine learning put the right activities higher than the classic formula did. The two AI models did **not** beat machine learning in any data group that could be judged. This page says what was measured and what was not.

![The registered test in eight numbers.](img/key_numbers.png)

## 1. What exists today (checked facts)

| Fact | Value | Where to check |
|---|---|---|
| Working software | 6 methods, rolling history test, reports, web app | this repository |
| Automatic tests | 52 tests pass | `tests/`, the tests badge |
| Known-answer checks on real data | 43 of 43 passed (early years); 76 of 78 passed (registered test) | `known_answer_checks_summary.csv` in `results/exploratory_countries/` and `results/registered/` |
| Machine learning against the classic formula, country exports, 'today' = 2015 (registered test) | mean AUC 0.756 against 0.691 (difference +0.065, 95% range 0.053 to 0.077), 225 countries | `results/registered/comparisons.csv` |
| The same on early years, 2007 to 2009 (exploratory) | mean AUC 0.729 against 0.671 (difference +0.057, 95% range 0.046 to 0.068), 222 countries | `results/exploratory_countries/comparisons.csv` |
| AI method (C) on real data | done in the registered test: it did not beat machine learning in any data group that could be judged | `docs/RESULTS.md` |
| Registered test | done, 19 December 2026: 25 comparisons, 4 supported, 13 not supported, 6 uninformative, 2 not testable | `docs/RESULTS.md` |
| Preregistration | **registered on OSF, 14 December 2026**: https://doi.org/10.17605/OSF.IO/CSDQ5 | `prereg/`, `OSF_REGISTRATION.md` |
| Permanent record of the results | Zenodo, 24 December 2026: https://doi.org/10.5281/zenodo.25602810; GitHub release `results-2026-12` with all files of the runs | `OSF_REGISTRATION.md` |

## 2. What these numbers mean, and do not mean

- An AUC of 0.76 means: pick one product a country later became strong in and one it did not; the method ranks the right one higher about 76 times in 100. Guessing gives 50.
- It is a ranking score. It does **not** mean 76% of suggestions succeed. In the registered test, about 16 in 100 of machine learning's top-10 export suggestions came true within five years (precision at 10 = 0.157), against about 1 in 100 for random picks (0.014).
- New strengths are rare, so even a good method is wrong about most single suggestions. The lists are a first screen.

![AUC by year, countries.](img/countries_auc_by_year.png)

![Top-10 hits by year, countries.](img/countries_topk_by_year.png)

## 3. Who it is for, and the evidence today

| Who | What the tool gives them | Evidence today |
|---|---|---|
| Researchers | A fixed, open test: same places, labels, scores and seeds for every method | Exists now; 52 tests pass; reruns free |
| Builders of AI advice tools | A design where the AI may only use numbers that code computed and a checker verified | The checker passes its known-answer checks (3 of 3). Registered test: the AI did not beat machine learning in any data group that could be judged (H2). It beat the classic formula for country exports only (H3) |
| Countries and policy teams | Ranked options with plain plans and traceable numbers | Country exports, registered test: AUC 0.756 (B) and 0.691 (A) |
| Indian states, districts, talukas | The same at local level | Registered test (2005 census as today, answers from 2013), B minus A in AUC: talukas +0.008 (supported), districts -0.005 (no clear difference), states uninformative. Tables: `results/registered_india_nc/` (non-commercial licence). Data ends in 2013 |
| Small towns and villages | Not covered yet | No data at this level in the study |

## 4. What it will not do

It will not promise success, replace local knowledge, or hide weak results. The AI method did not beat machine learning on the registered years; that is reported in full.

## 5. What the registered results show

| Result | Where | What it shows |
|---|---|---|
| H1 supported | country exports, Indian talukas | Machine learning ranks better than the classic formula on years that were sealed until the plan was registered. The gain is +0.065 for exports and +0.008 for talukas |
| H1 not supported | Indian districts | No clear difference between machine learning and the classic formula |
| H2 not supported in any group that could be judged | country exports, Indian districts and talukas | Re-ranking the top 25 with these two AI models adds no ranking skill over machine learning. For districts and talukas it lowers the score |
| H3 supported | country exports only | The AI's order is better than the classic formula there, but not better than the machine learning order it starts from |
| Robustness checks | country exports, Indian talukas | For exports, machine learning beat the classic formula in all three checks (+0.053 to +0.092). Both AI models did too, but they never beat machine learning. For talukas, the small gain of machine learning did not pass the rule when only candidates with a strength below 0.25 count (+0.004); both AI models are clearly lower than machine learning (-0.028 to -0.023) and clearly lower than the classic formula (-0.024 to -0.019). Report: `docs/ROBUSTNESS.md` |
| Jumps in the source data | all data groups | The four supported answers stay supported without the products and industries that jump. An error in the job data of countries spoils one robustness check and no registered answer. Report: `docs/DATA_BREAKS.md` |
| No answer | Indian states (H1, H2), countries by jobs | A known-answer check failed for machine learning, or only 2 countries have a score |

## 6. Authorship

The author designed the study and made every key decision. An AI assistant (Claude, by Anthropic) helped write code and drafts; the author reviewed everything and takes full responsibility. No claim of novelty is made here; a prior-art check is part of the paper.
