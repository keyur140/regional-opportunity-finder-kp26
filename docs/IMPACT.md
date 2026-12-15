# Impact: facts only

**Author:** KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent) · ORCID https://orcid.org/0009-0008-5261-043X
**Affiliations:** 1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; 2) KP26 Research Lab, London, UK
*Conducted independently; not an official Brunel University London project.*

This document is not part of the preregistration. The preregistration describes methods only.

> **In easy words:** today this project is a tested tool and a fair test plan. It has early, limited signs on real data. It has **not** yet shown that the AI method works. This page says exactly what is proven, what is not, and what would change that.

![The project in eight numbers.](img/key_numbers.png)

## 1. What exists today (checked facts)

| Fact | Value | Where to check |
|---|---|---|
| Working software | 6 methods, rolling history test, reports, web app | this repository |
| Automatic tests | 25 pass | `tests/`, the tests badge |
| Known-answer checks on real data | 43 of 43 passed | `results/exploratory_countries/known_answer_checks_summary.csv` |
| Real-data history test so far | countries, 'today' years 2002 to 2009 only (exploratory) | `docs/BENCHMARK.md` section 7 |
| Machine learning against the classic formula, countries, 2007 to 2009 | mean AUC 0.729 against 0.671 (difference +0.057, 95% range 0.046 to 0.068), 222 countries | `results/exploratory_countries/comparisons.csv` |
| AI method (C) on real data | **not run yet** | - |
| Registered tests (2012, 2015; India 2005 to 2013) | **sealed, not looked at** | `OSF_REGISTRATION.md` |
| Preregistration | **registered on OSF, 14 December 2026**: https://doi.org/10.17605/OSF.IO/CSDQ5 | `prereg/`, `OSF_REGISTRATION.md` |

## 2. What these numbers mean, and do not mean

- An AUC of 0.73 means: pick one product a country later became strong in and one it did not; the method ranks the right one higher about 73 times in 100. Guessing gives 50.
- It is a ranking score. It does **not** mean 73% of suggestions succeed. In the same run, about 14 in 100 of the top-10 suggestions came true within five years (precision at 10 = 0.144), against about 3 in 100 for random picks.
- New strengths are rare, so even a good method is wrong about most single suggestions. The lists are a first screen.
- These are early years. Results on the sealed years may be weaker or stronger.

![AUC by year, countries.](img/countries_auc_by_year.png)

![Top-10 hits by year, countries.](img/countries_topk_by_year.png)

## 3. Who it is for, and the evidence today

| Who | What the tool gives them | Evidence today |
|---|---|---|
| Researchers | A fixed, open test: same places, labels, scores and seeds for every method | Exists now; 38 tests pass; reruns free |
| Builders of AI advice tools | A design where the AI may only use numbers that code computed and a checker verified | The checker passes its known-answer checks (3 of 3). Effect on accuracy: not tested yet (H2, H3) |
| Countries and policy teams | Ranked options with plain plans and traceable numbers | Countries, early years only: AUC 0.729 (B) and 0.671 (A) |
| Indian states, districts, talukas | The same at local level | Exploratory run (1998 census as today): B minus A in AUC was +0.003 for districts, -0.001 for talukas and -0.031 for states; every 95% range includes zero. Tables are with the OSF project. Data ends in 2013 |
| Small towns and villages | Not covered yet | No data at this level in the study |

## 4. What it will not do

It will not promise success, replace local knowledge, or hide weak results. If the AI method does not beat the baselines on the registered years, that is reported in full.

## 5. What each registered result would show

| Result on the sealed years | What it shows |
|---|---|
| H1 supported | Machine learning ranks better than the classic formula on years never seen before |
| H2 or H3 supported | A number-restricted AI adds ranking skill over the baselines |
| H2 and H3 not supported | The AI method adds no ranking skill here; reported in full |

## 6. Authorship

The author designed the study and made every key decision. An AI assistant (Claude, by Anthropic) helped write code and drafts; the author reviewed everything and takes full responsibility. No claim of novelty is made here; a prior-art check is part of the paper.
