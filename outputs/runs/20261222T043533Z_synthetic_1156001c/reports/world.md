# World report and study results

<div class='demo'>DEMO DATA: these results come from synthetic (made-up) data used to test the software. They say nothing about real places.</div>

**KP26 Research Lab** · Regional Opportunity Finder  
**Author:** KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)  
**ORCID:** https://orcid.org/0009-0008-5261-043X  
**Affiliations:** 1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; 2) KP26 Research Lab, London, UK  
*Conducted independently; not an official Brunel University London project.*  
*KP26 Research Lab is the author's personal research name. It is not a registered company.*  
*Use of AI assistance: An AI assistant (Claude, by Anthropic) was used to help draft text, write and test code, and prepare documents. The research idea, the study design and every key decision were made by the author, who reviewed all outputs and takes full responsibility for the work.*

Run: `20261222T043533Z_synthetic_1156001c` · Software version 0.5.0 · Written 2026-12-22

## The question this report answers

Can an AI that is only allowed to use checked numbers predict which new products and industries countries and Indian states will grow into, better than the classic relatedness formula and a machine learning model? And what are the best opportunities for each place today?

_Start with `READ_ME_FIRST.html` in the run folder for results at a glance, where every file is, and what every column means (`DATA_DICTIONARY.md`)._

## How the test works

For every year from the start of the data, we pretend it is 'today', use only data up to that year, and predict which activities each place will become strong in (RCA of 1 or more) within 5 years. Then we check against what really happened. The main (preregistered) year is 2015.

Methods: R: random (floor); A: classic formula; B1: logistic regression; B2: random forest; B: gradient boosting; C: AI with checked numbers. The preregistered comparisons are A vs B, and B vs C and A vs C for each language model; the others are reference points.

## Results: employment country

![History test](figures/history_employment_country.png)

Average over places, main year 2015:

| method | auc | ap | p_at_10 |
|---|---|---|---|
| R: random (floor) | 0.51 | 0.19 | 0.08 |
| A: classic formula | 0.60 | 0.26 | 0.14 |
| B1: logistic regression | 0.79 | 0.39 | 0.19 |
| B2: random forest | 0.80 | 0.39 | 0.19 |
| B: gradient boosting | 0.80 | 0.40 | 0.18 |

Paired tests over places (preregistered):

| metric | comparison | n_places | difference (95% CI) | p (Holm) | checks |
|---|---|---|---|---|---|
| ap | B: gradient boosting minus A: classic formula | 42 | +0.139 (+0.067 to +0.213) | 0.0012 | passed |
| auc | B: gradient boosting minus A: classic formula | 42 | +0.202 (+0.135 to +0.273) | 0.0000 | passed |
| p_at_10 | B: gradient boosting minus A: classic formula | 51 | +0.041 (+0.018 to +0.069) | 0.0204 | passed |

A positive difference means the second method did better. If the confidence interval includes 0, we cannot say it is better.

## Results: employment state

![History test](figures/history_employment_state.png)

Average over places, main year 2015:

| method | auc | ap | p_at_10 |
|---|---|---|---|
| R: random (floor) | 0.49 | 0.20 | 0.10 |
| A: classic formula | 0.53 | 0.20 | 0.10 |
| B1: logistic regression | 0.72 | 0.36 | 0.19 |
| B2: random forest | 0.73 | 0.37 | 0.20 |
| B: gradient boosting | 0.72 | 0.36 | 0.20 |

Paired tests over places (preregistered):

| metric | comparison | n_places | difference (95% CI) | p (Holm) | checks |
|---|---|---|---|---|---|
| ap | B: gradient boosting minus A: classic formula | 25 | +0.154 (+0.078 to +0.239) | 0.0009 | passed |
| auc | B: gradient boosting minus A: classic formula | 25 | +0.196 (+0.118 to +0.261) | 0.0002 | passed |
| p_at_10 | B: gradient boosting minus A: classic formula | 30 | +0.100 (+0.057 to +0.143) | 0.0021 | passed |

A positive difference means the second method did better. If the confidence interval includes 0, we cannot say it is better.

## Results: exports country

![History test](figures/history_exports_country.png)

Average over places, main year 2015:

| method | auc | ap | p_at_10 |
|---|---|---|---|
| R: random (floor) | 0.52 | 0.19 | 0.14 |
| A: classic formula | 0.64 | 0.26 | 0.17 |
| B1: logistic regression | 0.76 | 0.36 | 0.26 |
| B2: random forest | 0.76 | 0.34 | 0.24 |
| B: gradient boosting | 0.76 | 0.35 | 0.25 |

Paired tests over places (preregistered):

| metric | comparison | n_places | difference (95% CI) | p (Holm) | checks |
|---|---|---|---|---|---|
| ap | B: gradient boosting minus A: classic formula | 45 | +0.088 (+0.039 to +0.136) | 0.0004 | passed |
| auc | B: gradient boosting minus A: classic formula | 45 | +0.124 (+0.089 to +0.159) | 0.0000 | passed |
| p_at_10 | B: gradient boosting minus A: classic formula | 51 | +0.082 (+0.045 to +0.122) | 0.0009 | passed |

A positive difference means the second method did better. If the confidence interval includes 0, we cannot say it is better.

## Results: exports state

![History test](figures/history_exports_state.png)

Average over places, main year 2015:

| method | auc | ap | p_at_10 |
|---|---|---|---|
| R: random (floor) | 0.44 | 0.14 | 0.09 |
| A: classic formula | 0.63 | 0.22 | 0.18 |
| B1: logistic regression | 0.79 | 0.35 | 0.27 |
| B2: random forest | 0.79 | 0.33 | 0.25 |
| B: gradient boosting | 0.78 | 0.30 | 0.24 |

Paired tests over places (preregistered):

| metric | comparison | n_places | difference (95% CI) | p (Holm) | checks |
|---|---|---|---|---|---|
| ap | B: gradient boosting minus A: classic formula | 30 | +0.076 (+0.023 to +0.130) | 0.0076 | passed |
| auc | B: gradient boosting minus A: classic formula | 30 | +0.151 (+0.094 to +0.216) | 0.0000 | passed |
| p_at_10 | B: gradient boosting minus A: classic formula | 30 | +0.060 (+0.007 to +0.113) | 0.0914 | passed |

A positive difference means the second method did better. If the confidence interval includes 0, we cannot say it is better.

## Known-answer checks

Before any result is read, every scorer is tested on cases where the right answer is known: invented outcomes with a planted signal (it must be found), shuffled outcomes (the score must fall to chance, 0.5), flat scores, and, for the AI, small made-up tasks with one obviously best answer. A run without errors does not prove a scorer works; these checks do. **All 43 checks passed.**

Full table: `checks/known_answer_checks.md`.

## Safety policy and transparency

One rule: hold back only what a public growth tool must never promote, show everything else at its true rank with a warning when it carries risk, and never hide anything from the science. The history test and all statistics above use every product and industry; the policy only changes what is shown as a recommendation.

Policy version 0.3.0. Status: CONFIRMED by the author on 14 December 2026 for the OSF registration (keep the lists, name every source honestly)

| rule | level | what | codes | source |
|---|---|---|---|---|
| L1-ARMS | 1 | Arms and ammunition | HS93 | Harmonized System (WCO), chapter 93: arms and ammunition; parts and accessories thereof |
| L1-MILITARY-VEHICLES | 1 | Tanks and other armoured fighting vehicles | HS8710 | Harmonized System (WCO), heading 87.10 |
| L1-EXPLOSIVES | 1 | Explosives, propellant powders, detonators and fuses | HS3601, HS3602, HS3603 | Harmonized System (WCO), headings 36.01 to 36.03 |
| DEMO-L1 | 1 | Demo held-back activity (synthetic) | P007, I005 | Demo only |
| L2-NUCLEAR | 2 | Radioactive materials and isotopes | HS2844, HS2845 | Harmonized System (WCO), headings 28.44 and 28.45; nuclear export controls (Nuclear Suppliers Group guidelines) |
| L2-HAZARDOUS-CHEMICALS | 2 | Hazardous chemicals and pesticides | HS3808, HS2852, HS2805, HS2524 | Harmonized System (WCO); Rotterdam Convention (hazardous pesticides, asbestos); Minamata Convention (mercury) |
| L2-TOBACCO | 2 | Tobacco and tobacco products | HS24 | Harmonized System (WCO), chapter 24; WHO Framework Convention on Tobacco Control |
| L2-POLLUTION-HEAVY | 2 | Pollution-heavy and high-emission activities | HS2701, HS2702, HS2704, HS2709, HS2710, HS2523, NIC19, NIC23, NIC24, ISICC19, ISICC23, ISICC24 | The author's own list (not a published classification): coal, coke, crude oil, refined petroleum and cement products (HS), and the same industries as industry divisions 19, 23 and 24 (coke and refined petroleum, non-metallic mineral products, basic metals) in NIC and ISIC Rev.4 |
| DEMO-L2 | 2 | Demo warned activity (synthetic) | P010, P011, I008 | Demo only |

In this run, 80 candidate activities across all places matched level 1; 28 of them would have been in a place's top 10 and were held back. 28 shown opportunities carry a level 2 warning. Logs: `forecast/safety_exclusions_log.csv`, `forecast/safety_warnings_log.csv`; policy copy: `safety_policy_used.yaml`.

## Words used in this report

- **RCA (strength score):** How unusually strong a place is in an activity: its share of that activity divided by the world's share. 1.00 or more = strong. Averaged over 3 years.
- **Candidate:** An activity the place is not yet strong in (average RCA below 0.5). Only candidates can be recommended.
- **Success:** A candidate that became strong (average RCA of 1.00 or more) at the end of the time window.
- **Relatedness (density):** 0 to 1. How close a new activity is to what the place already does well. Higher = easier move.
- **Complexity (ECI, PCI):** How sophisticated a place (ECI) or an activity (PCI) is. Above 0 = more complex than average; complex activities are usually better paid and harder to copy.
- **Chance %:** The machine learning model's estimate that the place becomes strong in the activity, based on what happened to similar places in the past. A chance, not a promise.
- **History test (backtest):** Pretend it is a past year, predict using only data known then, and check against what really happened.
- **Cutoff year:** The 'today' year in the history test. The main (preregistered) year is set in config.yaml.
- **Horizon:** How many years ahead the prediction is checked (5, shorter for the most recent cutoffs).
- **AUC:** 0.5 = guessing, 1.0 = perfect. How often a method ranks a candidate that came true above one that did not.
- **Average precision (AP):** How well the successes are concentrated at the top of the ranking (higher is better).
- **Top-10 hit rate (p_at_10):** Share of a place's top 10 suggestions that really became strong.
- **Mean difference and 95% CI:** Average gain of one method over another across places, with its uncertainty range. If the range includes 0, we cannot say the method is better.
- **p (Holm):** Chance of seeing such a difference if there were no real difference, corrected for running many tests. Below 0.05 = statistically significant.
- **Safety level:** 1 = never recommended (weapons, explosives; logged); 2 = shown at its true rank with a warning; 3 = normal.
- **True rank (rank_all):** Rank among all candidates before the safety policy. The shown rank skips level 1 items only.
- **SHA-256 fingerprint:** A 64-character code computed from a file or a row of facts. If anything changes, the code changes.
- **Method R / A / B1 / B2 / B / C:** R random; A classic relatedness formula; B1 logistic regression; B2 random forest; B gradient boosting; C language model re-ranking with checked numbers.

## Reports by area

- [Continent: Africa](continents/africa.html)
- [Continent: Asia](continents/asia.html)
- [Continent: Europe](continents/europe.html)
- [Continent: North America](continents/north-america.html)
- [Continent: Oceania](continents/oceania.html)
- [Continent: South America](continents/south-america.html)
- [India: all states](india_states/_india_overview.html)
- [Country reports folder](countries/)

## How to cite

PATEL, KEYUR SHAILESHKUMAR (2026). *Regional Opportunity Finder: checked-number AI for finding new industries in countries and Indian states* (Version 0.5.0) [Software]. KP26 Research Lab. ORCID: https://orcid.org/0009-0008-5261-043X

Licence: text and tables CC BY 4.0; code AGPL-3.0-only or commercial licence (COMMERCIAL.md). KP26 Research Lab.
