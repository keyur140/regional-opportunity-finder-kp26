# World report and study results

<div class='demo'>EXPLORATORY RUN made before the study was registered: only early years were tested. These results guide the plan; they are not the study's confirmatory results.</div>

**Author:** KEYUR SHAILESHKUMAR PATEL  
**ORCID:** https://orcid.org/0009-0008-5261-043X  
**Affiliations:** 1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; 2) Independent researcher  
*Conducted independently; not an official Brunel University London project.*  
*Use of AI assistance: An AI assistant (Claude, by Anthropic) was used to help draft text, write and test code, and prepare documents. The research idea, the study design and every key decision were made by the author, who reviewed all outputs and takes full responsibility for the work.*

Run: `20261102T171906Z_real_7bd75ae9` · Software version 0.3.0 · Written 2026-11-02

## The question this report answers

Can an AI that is only allowed to use checked numbers predict which new products and industries countries and Indian states will grow into, better than the classic relatedness formula and a machine learning model? And what are the best opportunities for each place today?

_Start with `READ_ME_FIRST.html` in the run folder for results at a glance, where every file is, and what every column means (`DATA_DICTIONARY.md`)._

## How the test works

For every year from the start of the data, we pretend it is 'today', use only data up to that year, and predict which activities each place will become strong in (RCA of 1 or more) within 5 years. Then we check against what really happened. The main (preregistered) year is 2015.

Methods: R: random (floor); A: classic formula; B1: logistic regression; B2: random forest; B: gradient boosting; C: AI with checked numbers. The preregistered comparisons are A vs B, and B vs C and A vs C for each language model; the others are reference points.

## Results: employment district

![History test](figures/history_employment_district.png)

Average over places and every tested year (1990, 1998):

| method | auc | ap | p_at_10 |
|---|---|---|---|
| R: random (floor) | 0.50 | 0.18 | 0.11 |
| A: classic formula | 0.65 | 0.28 | 0.19 |
| B1: logistic regression | 0.62 | 0.27 | 0.19 |
| B2: random forest | 0.61 | 0.26 | 0.19 |
| B: gradient boosting | 0.62 | 0.26 | 0.19 |

Paired tests over places (preregistered):

| metric | comparison | n_places | difference (95% CI) | p (Holm) | checks |
|---|---|---|---|---|---|
| ap | B: gradient boosting minus A: classic formula | 625 | -0.008 (-0.017 to +0.001) | 0.1891 | passed |
| auc | B: gradient boosting minus A: classic formula | 625 | +0.003 (-0.005 to +0.011) | 0.4270 | passed |
| p_at_10 | B: gradient boosting minus A: classic formula | 630 | -0.004 (-0.013 to +0.005) | 0.5660 | passed |

A positive difference means the second method did better. If the confidence interval includes 0, we cannot say it is better.

## Results: employment state

![History test](figures/history_employment_state.png)

Average over places and every tested year (1990, 1998):

| method | auc | ap | p_at_10 |
|---|---|---|---|
| R: random (floor) | 0.50 | 0.23 | 0.11 |
| A: classic formula | 0.58 | 0.29 | 0.18 |
| B1: logistic regression | 0.55 | 0.29 | 0.17 |
| B2: random forest | 0.52 | 0.26 | 0.13 |
| B: gradient boosting | 0.53 | 0.25 | 0.14 |

Paired tests over places (preregistered):

| metric | comparison | n_places | difference (95% CI) | p (Holm) | checks |
|---|---|---|---|---|---|
| ap | B: gradient boosting minus A: classic formula | 32 | -0.041 (-0.097 to +0.014) | 0.1891 | passed |
| auc | B: gradient boosting minus A: classic formula | 32 | -0.031 (-0.108 to +0.047) | 1.0000 | passed |
| p_at_10 | B: gradient boosting minus A: classic formula | 35 | -0.029 (-0.080 to +0.023) | 0.5660 | passed |

A positive difference means the second method did better. If the confidence interval includes 0, we cannot say it is better.

## Results: employment taluka

![History test](figures/history_employment_taluka.png)

Average over places and every tested year (1990, 1998):

| method | auc | ap | p_at_10 |
|---|---|---|---|
| R: random (floor) | 0.50 | 0.15 | 0.09 |
| A: classic formula | 0.70 | 0.29 | 0.20 |
| B1: logistic regression | 0.66 | 0.28 | 0.22 |
| B2: random forest | 0.66 | 0.27 | 0.21 |
| B: gradient boosting | 0.66 | 0.27 | 0.21 |

Paired tests over places (preregistered):

| metric | comparison | n_places | difference (95% CI) | p (Holm) | checks |
|---|---|---|---|---|---|
| ap | B: gradient boosting minus A: classic formula | 5721 | -0.008 (-0.011 to -0.005) | 0.0000 | passed |
| auc | B: gradient boosting minus A: classic formula | 5721 | -0.001 (-0.002 to +0.001) | 1.0000 | passed |
| p_at_10 | B: gradient boosting minus A: classic formula | 5791 | -0.004 (-0.006 to -0.001) | 0.0116 | passed |

A positive difference means the second method did better. If the confidence interval includes 0, we cannot say it is better.

## Results: exports country

![History test](figures/history_exports_country.png)

Average over places and every tested year (2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009):

| method | auc | ap | p_at_10 |
|---|---|---|---|
| R: random (floor) | 0.50 | 0.04 | 0.03 |
| A: classic formula | 0.66 | 0.08 | 0.09 |
| B1: logistic regression | 0.71 | 0.10 | 0.13 |
| B2: random forest | 0.72 | 0.11 | 0.15 |
| B: gradient boosting | 0.73 | 0.11 | 0.14 |

Paired tests over places (preregistered):

| metric | comparison | n_places | difference (95% CI) | p (Holm) | checks |
|---|---|---|---|---|---|
| ap | B: gradient boosting minus A: classic formula | 222 | +0.033 (+0.026 to +0.039) | 0.0000 | passed |
| auc | B: gradient boosting minus A: classic formula | 222 | +0.057 (+0.046 to +0.068) | 0.0000 | passed |
| p_at_10 | B: gradient boosting minus A: classic formula | 223 | +0.049 (+0.034 to +0.063) | 0.0000 | passed |

A positive difference means the second method did better. If the confidence interval includes 0, we cannot say it is better.

## Known-answer checks

Before any result is read, every scorer is tested on cases where the right answer is known: invented outcomes with a planted signal (it must be found), shuffled outcomes (the score must fall to chance, 0.5), flat scores, and, for the AI, small made-up tasks with one obviously best answer. A run without errors does not prove a scorer works; these checks do. **All 43 checks passed.**

Full table: `checks/known_answer_checks.md`.

## Safety policy and transparency

One rule: hold back only what a public growth tool must never promote, show everything else at its true rank with a warning when it carries risk, and never hide anything from the science. The history test and all statistics above use every product and industry; the policy only changes what is shown as a recommendation.

Policy version 0.2.0. Status: PROVISIONAL - the author confirms the level 2 lists and their sources before OSF registration

| rule | level | what | codes | source |
|---|---|---|---|---|
| L1-ARMS | 1 | Arms and ammunition | HS93 | Harmonized System (WCO), chapter 93: arms and ammunition; parts and accessories thereof |
| L1-MILITARY-VEHICLES | 1 | Tanks and other armoured fighting vehicles | HS8710 | Harmonized System (WCO), heading 87.10 |
| L1-EXPLOSIVES | 1 | Explosives, propellant powders, detonators and fuses | HS3601, HS3602, HS3603 | Harmonized System (WCO), headings 36.01 to 36.03 |
| L2-NUCLEAR | 2 | Radioactive materials and isotopes | HS2844, HS2845 | Harmonized System (WCO), headings 28.44 and 28.45; nuclear export controls (Nuclear Suppliers Group guidelines) |
| L2-HAZARDOUS-CHEMICALS | 2 | Hazardous chemicals and pesticides | HS3808, HS2852, HS2805, HS2524 | Harmonized System (WCO); Rotterdam Convention (hazardous pesticides, asbestos); Minamata Convention (mercury) |
| L2-TOBACCO | 2 | Tobacco and tobacco products | HS24 | Harmonized System (WCO), chapter 24; WHO Framework Convention on Tobacco Control |
| L2-POLLUTION-HEAVY | 2 | Pollution-heavy and high-emission activities | HS2701, HS2702, HS2704, HS2709, HS2710, HS2523, NIC19, NIC23, NIC24 | PROVISIONAL author list of fossil fuel, cement and basic metal activities; a published classification is to be confirmed |
| L2-LABOUR-RISK | 2 | Goods with a known risk of child or forced labour | (none yet) | To be filled from a published international list of goods made with child or forced labour (open question) |

In this run, 2077 candidate activities across all places matched level 1; 21 of them would have been in a place's top 10 and were held back. 35 shown opportunities carry a level 2 warning. Logs: `forecast/safety_exclusions_log.csv`, `forecast/safety_warnings_log.csv`; policy copy: `safety_policy_used.yaml`.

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
- [Continent: Unknown](continents/unknown.html)
- [India: all states](india_states/_india_overview.html)
- [Country reports folder](countries/)

## How to cite

PATEL, KEYUR SHAILESHKUMAR (2026). *Regional Opportunity Finder: checked-number AI for finding new industries in countries and Indian states* (Version 0.3.0) [Software]. ORCID: https://orcid.org/0009-0008-5261-043X

Licence: text and tables CC BY 4.0, code MIT. Tables and reports on Indian states, districts and talukas use SHRUG data (Development Data Lab, Economic Census of India), licence CC BY-NC-SA 4.0.
