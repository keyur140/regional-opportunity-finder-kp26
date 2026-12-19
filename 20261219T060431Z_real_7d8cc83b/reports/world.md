# World report and study results

**KP26 Research Lab** · Regional Opportunity Finder  
**Author:** KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)  
**ORCID:** https://orcid.org/0009-0008-5261-043X  
**Affiliations:** 1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; 2) KP26 Research Lab, London, UK  
*Conducted independently; not an official Brunel University London project.*  
*KP26 Research Lab is the author's personal research name. It is not a registered company.*  
*Use of AI assistance: An AI assistant (Claude, by Anthropic) was used to help draft text, write and test code, and prepare documents. The research idea, the study design and every key decision were made by the author, who reviewed all outputs and takes full responsibility for the work.*

Run: `20261219T060431Z_real_7d8cc83b` · Software version 0.5.0 · Written 2026-12-19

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
| R: random (floor) | 0.55 | 0.10 | 0.00 |
| A: classic formula | 0.76 | 0.21 | 0.00 |
| B1: logistic regression | 0.62 | 0.08 | 0.00 |
| B2: random forest | 0.62 | 0.08 | 0.00 |
| B: gradient boosting | 0.47 | 0.06 | 0.00 |
| C: AI with checked numbers (llama3.1-8b) | 0.77 | 0.12 | 0.01 |
| C: AI with checked numbers (qwen2.5-7b-instruct) | 0.77 | 0.12 | 0.00 |

Paired tests over places (preregistered):

| metric | comparison | n_places | difference (95% CI) | p (Holm) | checks |
|---|---|---|---|---|---|
| ap | B: gradient boosting minus A: classic formula | 2 | +nan (+nan to +nan) | 1.0000 | FAILED: uninformative |
| ap | C: AI with checked numbers (llama3.1-8b) minus B: gradient boosting | 2 | +nan (+nan to +nan) | 1.0000 | FAILED: uninformative |
| ap | C: AI with checked numbers (llama3.1-8b) minus A: classic formula | 2 | +nan (+nan to +nan) | 1.0000 | passed |
| ap | C: AI with checked numbers (qwen2.5-7b-instruct) minus B: gradient boosting | 2 | +nan (+nan to +nan) | 1.0000 | FAILED: uninformative |
| ap | C: AI with checked numbers (qwen2.5-7b-instruct) minus A: classic formula | 2 | +nan (+nan to +nan) | 1.0000 | passed |
| auc | B: gradient boosting minus A: classic formula | 2 | +nan (+nan to +nan) | 1.0000 | FAILED: uninformative |
| auc | C: AI with checked numbers (llama3.1-8b) minus B: gradient boosting | 2 | +nan (+nan to +nan) | 1.0000 | FAILED: uninformative |
| auc | C: AI with checked numbers (llama3.1-8b) minus A: classic formula | 2 | +nan (+nan to +nan) | 1.0000 | passed |
| auc | C: AI with checked numbers (qwen2.5-7b-instruct) minus B: gradient boosting | 2 | +nan (+nan to +nan) | 1.0000 | FAILED: uninformative |
| auc | C: AI with checked numbers (qwen2.5-7b-instruct) minus A: classic formula | 2 | +nan (+nan to +nan) | 1.0000 | passed |
| p_at_10 | B: gradient boosting minus A: classic formula | 35 | -0.003 (-0.009 to +0.000) | 1.0000 | FAILED: uninformative |
| p_at_10 | C: AI with checked numbers (llama3.1-8b) minus B: gradient boosting | 35 | +0.006 (+0.000 to +0.014) | 1.0000 | FAILED: uninformative |
| p_at_10 | C: AI with checked numbers (llama3.1-8b) minus A: classic formula | 35 | +0.003 (+0.000 to +0.009) | 1.0000 | passed |
| p_at_10 | C: AI with checked numbers (qwen2.5-7b-instruct) minus B: gradient boosting | 35 | +0.003 (+0.000 to +0.009) | 1.0000 | FAILED: uninformative |
| p_at_10 | C: AI with checked numbers (qwen2.5-7b-instruct) minus A: classic formula | 35 | +0.000 (-0.009 to +0.009) | 1.0000 | passed |

A positive difference means the second method did better. If the confidence interval includes 0, we cannot say it is better.

## Results: employment district

![History test](figures/history_employment_district.png)

Average over places, main year 2015:

| method | auc | ap | p_at_10 |
|---|---|---|---|
| R: random (floor) | 0.49 | 0.19 | 0.13 |
| A: classic formula | 0.66 | 0.31 | 0.23 |
| B1: logistic regression | 0.65 | 0.29 | 0.21 |
| B2: random forest | 0.65 | 0.31 | 0.22 |
| B: gradient boosting | 0.66 | 0.31 | 0.22 |
| C: AI with checked numbers (llama3.1-8b) | 0.63 | 0.28 | 0.19 |
| C: AI with checked numbers (qwen2.5-7b-instruct) | 0.63 | 0.27 | 0.19 |

Paired tests over places (preregistered):

| metric | comparison | n_places | difference (95% CI) | p (Holm) | checks |
|---|---|---|---|---|---|
| ap | B: gradient boosting minus A: classic formula | 626 | -0.003 (-0.015 to +0.009) | 1.0000 | passed |
| ap | C: AI with checked numbers (llama3.1-8b) minus B: gradient boosting | 626 | -0.030 (-0.040 to -0.019) | 0.0000 | passed |
| ap | C: AI with checked numbers (llama3.1-8b) minus A: classic formula | 626 | -0.033 (-0.046 to -0.020) | 0.0000 | passed |
| ap | C: AI with checked numbers (qwen2.5-7b-instruct) minus B: gradient boosting | 626 | -0.040 (-0.051 to -0.030) | 0.0000 | passed |
| ap | C: AI with checked numbers (qwen2.5-7b-instruct) minus A: classic formula | 626 | -0.044 (-0.057 to -0.031) | 0.0000 | passed |
| auc | B: gradient boosting minus A: classic formula | 626 | -0.005 (-0.017 to +0.006) | 1.0000 | passed |
| auc | C: AI with checked numbers (llama3.1-8b) minus B: gradient boosting | 626 | -0.022 (-0.029 to -0.015) | 0.0000 | passed |
| auc | C: AI with checked numbers (llama3.1-8b) minus A: classic formula | 626 | -0.028 (-0.039 to -0.016) | 0.0000 | passed |
| auc | C: AI with checked numbers (qwen2.5-7b-instruct) minus B: gradient boosting | 626 | -0.025 (-0.032 to -0.018) | 0.0000 | passed |
| auc | C: AI with checked numbers (qwen2.5-7b-instruct) minus A: classic formula | 626 | -0.030 (-0.042 to -0.018) | 0.0000 | passed |
| p_at_10 | B: gradient boosting minus A: classic formula | 628 | -0.008 (-0.018 to +0.001) | 1.0000 | passed |
| p_at_10 | C: AI with checked numbers (llama3.1-8b) minus B: gradient boosting | 628 | -0.032 (-0.041 to -0.022) | 0.0000 | passed |
| p_at_10 | C: AI with checked numbers (llama3.1-8b) minus A: classic formula | 628 | -0.040 (-0.050 to -0.030) | 0.0000 | passed |
| p_at_10 | C: AI with checked numbers (qwen2.5-7b-instruct) minus B: gradient boosting | 628 | -0.029 (-0.038 to -0.020) | 0.0000 | passed |
| p_at_10 | C: AI with checked numbers (qwen2.5-7b-instruct) minus A: classic formula | 628 | -0.037 (-0.048 to -0.026) | 0.0000 | passed |

A positive difference means the second method did better. If the confidence interval includes 0, we cannot say it is better.

## Results: employment state

![History test](figures/history_employment_state.png)

Average over places, main year 2015:

| method | auc | ap | p_at_10 |
|---|---|---|---|
| R: random (floor) | 0.58 | 0.27 | 0.14 |
| A: classic formula | 0.56 | 0.23 | 0.14 |
| B1: logistic regression | 0.66 | 0.34 | 0.16 |
| B2: random forest | 0.65 | 0.32 | 0.17 |
| B: gradient boosting | 0.65 | 0.33 | 0.16 |
| C: AI with checked numbers (llama3.1-8b) | 0.63 | 0.40 | 0.16 |
| C: AI with checked numbers (qwen2.5-7b-instruct) | 0.65 | 0.33 | 0.16 |

Paired tests over places (preregistered):

| metric | comparison | n_places | difference (95% CI) | p (Holm) | checks |
|---|---|---|---|---|---|
| ap | B: gradient boosting minus A: classic formula | 34 | +0.102 (+0.031 to +0.180) | 0.0650 | FAILED: uninformative |
| ap | C: AI with checked numbers (llama3.1-8b) minus B: gradient boosting | 34 | +0.066 (-0.000 to +0.133) | 1.0000 | FAILED: uninformative |
| ap | C: AI with checked numbers (llama3.1-8b) minus A: classic formula | 34 | +0.168 (+0.088 to +0.258) | 0.0155 | passed |
| ap | C: AI with checked numbers (qwen2.5-7b-instruct) minus B: gradient boosting | 34 | +0.000 (-0.049 to +0.047) | 1.0000 | FAILED: uninformative |
| ap | C: AI with checked numbers (qwen2.5-7b-instruct) minus A: classic formula | 34 | +0.102 (+0.036 to +0.178) | 0.0519 | passed |
| auc | B: gradient boosting minus A: classic formula | 34 | +0.090 (+0.010 to +0.171) | 0.5560 | FAILED: uninformative |
| auc | C: AI with checked numbers (llama3.1-8b) minus B: gradient boosting | 34 | -0.022 (-0.079 to +0.032) | 1.0000 | FAILED: uninformative |
| auc | C: AI with checked numbers (llama3.1-8b) minus A: classic formula | 34 | +0.069 (-0.025 to +0.163) | 1.0000 | passed |
| auc | C: AI with checked numbers (qwen2.5-7b-instruct) minus B: gradient boosting | 34 | -0.003 (-0.046 to +0.040) | 1.0000 | FAILED: uninformative |
| auc | C: AI with checked numbers (qwen2.5-7b-instruct) minus A: classic formula | 34 | +0.087 (-0.006 to +0.180) | 0.9736 | passed |
| p_at_10 | B: gradient boosting minus A: classic formula | 35 | +0.014 (-0.014 to +0.043) | 1.0000 | FAILED: uninformative |
| p_at_10 | C: AI with checked numbers (llama3.1-8b) minus B: gradient boosting | 35 | +0.003 (-0.023 to +0.031) | 1.0000 | FAILED: uninformative |
| p_at_10 | C: AI with checked numbers (llama3.1-8b) minus A: classic formula | 35 | +0.017 (-0.020 to +0.054) | 1.0000 | passed |
| p_at_10 | C: AI with checked numbers (qwen2.5-7b-instruct) minus B: gradient boosting | 35 | -0.000 (-0.023 to +0.026) | 1.0000 | FAILED: uninformative |
| p_at_10 | C: AI with checked numbers (qwen2.5-7b-instruct) minus A: classic formula | 35 | +0.014 (-0.023 to +0.054) | 1.0000 | passed |

A positive difference means the second method did better. If the confidence interval includes 0, we cannot say it is better.

## Results: employment taluka

![History test](figures/history_employment_taluka.png)

Average over places, main year 2015:

| method | auc | ap | p_at_10 |
|---|---|---|---|
| R: random (floor) | 0.50 | 0.18 | 0.12 |
| A: classic formula | 0.68 | 0.31 | 0.24 |
| B1: logistic regression | 0.67 | 0.31 | 0.23 |
| B2: random forest | 0.68 | 0.32 | 0.24 |
| B: gradient boosting | 0.68 | 0.32 | 0.24 |
| C: AI with checked numbers (llama3.1-8b) | 0.67 | 0.29 | 0.21 |
| C: AI with checked numbers (qwen2.5-7b-instruct) | 0.67 | 0.28 | 0.21 |

Paired tests over places (preregistered):

| metric | comparison | n_places | difference (95% CI) | p (Holm) | checks |
|---|---|---|---|---|---|
| ap | B: gradient boosting minus A: classic formula | 5801 | +0.014 (+0.010 to +0.017) | 0.0000 | passed |
| ap | C: AI with checked numbers (llama3.1-8b) minus B: gradient boosting | 5801 | -0.034 (-0.037 to -0.031) | 0.0000 | passed |
| ap | C: AI with checked numbers (llama3.1-8b) minus A: classic formula | 5801 | -0.021 (-0.024 to -0.017) | 0.0000 | passed |
| ap | C: AI with checked numbers (qwen2.5-7b-instruct) minus B: gradient boosting | 5801 | -0.039 (-0.042 to -0.036) | 0.0000 | passed |
| ap | C: AI with checked numbers (qwen2.5-7b-instruct) minus A: classic formula | 5801 | -0.025 (-0.029 to -0.022) | 0.0000 | passed |
| auc | B: gradient boosting minus A: classic formula | 5801 | +0.008 (+0.006 to +0.011) | 0.0000 | passed |
| auc | C: AI with checked numbers (llama3.1-8b) minus B: gradient boosting | 5801 | -0.016 (-0.017 to -0.014) | 0.0000 | passed |
| auc | C: AI with checked numbers (llama3.1-8b) minus A: classic formula | 5801 | -0.008 (-0.010 to -0.005) | 0.0000 | passed |
| auc | C: AI with checked numbers (qwen2.5-7b-instruct) minus B: gradient boosting | 5801 | -0.018 (-0.020 to -0.017) | 0.0000 | passed |
| auc | C: AI with checked numbers (qwen2.5-7b-instruct) minus A: classic formula | 5801 | -0.010 (-0.013 to -0.007) | 0.0000 | passed |
| p_at_10 | B: gradient boosting minus A: classic formula | 5881 | +0.004 (+0.001 to +0.007) | 0.2861 | passed |
| p_at_10 | C: AI with checked numbers (llama3.1-8b) minus B: gradient boosting | 5881 | -0.026 (-0.029 to -0.023) | 0.0000 | passed |
| p_at_10 | C: AI with checked numbers (llama3.1-8b) minus A: classic formula | 5881 | -0.022 (-0.025 to -0.019) | 0.0000 | passed |
| p_at_10 | C: AI with checked numbers (qwen2.5-7b-instruct) minus B: gradient boosting | 5881 | -0.032 (-0.035 to -0.029) | 0.0000 | passed |
| p_at_10 | C: AI with checked numbers (qwen2.5-7b-instruct) minus A: classic formula | 5881 | -0.027 (-0.031 to -0.024) | 0.0000 | passed |

A positive difference means the second method did better. If the confidence interval includes 0, we cannot say it is better.

## Results: exports country

![History test](figures/history_exports_country.png)

Average over places, main year 2015:

| method | auc | ap | p_at_10 |
|---|---|---|---|
| R: random (floor) | 0.50 | 0.03 | 0.01 |
| A: classic formula | 0.69 | 0.07 | 0.09 |
| B1: logistic regression | 0.72 | 0.10 | 0.13 |
| B2: random forest | 0.75 | 0.11 | 0.15 |
| B: gradient boosting | 0.76 | 0.12 | 0.16 |
| C: AI with checked numbers (llama3.1-8b) | 0.76 | 0.11 | 0.14 |
| C: AI with checked numbers (qwen2.5-7b-instruct) | 0.76 | 0.11 | 0.14 |

Paired tests over places (preregistered):

| metric | comparison | n_places | difference (95% CI) | p (Holm) | checks |
|---|---|---|---|---|---|
| ap | B: gradient boosting minus A: classic formula | 225 | +0.044 (+0.034 to +0.055) | 0.0000 | passed |
| ap | C: AI with checked numbers (llama3.1-8b) minus B: gradient boosting | 225 | -0.005 (-0.012 to +0.000) | 1.0000 | passed |
| ap | C: AI with checked numbers (llama3.1-8b) minus A: classic formula | 225 | +0.038 (+0.029 to +0.047) | 0.0000 | passed |
| ap | C: AI with checked numbers (qwen2.5-7b-instruct) minus B: gradient boosting | 225 | -0.006 (-0.013 to +0.000) | 1.0000 | passed |
| ap | C: AI with checked numbers (qwen2.5-7b-instruct) minus A: classic formula | 225 | +0.038 (+0.030 to +0.047) | 0.0000 | passed |
| auc | B: gradient boosting minus A: classic formula | 225 | +0.065 (+0.053 to +0.077) | 0.0000 | passed |
| auc | C: AI with checked numbers (llama3.1-8b) minus B: gradient boosting | 225 | -0.000 (-0.000 to +0.000) | 1.0000 | passed |
| auc | C: AI with checked numbers (llama3.1-8b) minus A: classic formula | 225 | +0.065 (+0.053 to +0.077) | 0.0000 | passed |
| auc | C: AI with checked numbers (qwen2.5-7b-instruct) minus B: gradient boosting | 225 | -0.000 (-0.000 to +0.000) | 1.0000 | passed |
| auc | C: AI with checked numbers (qwen2.5-7b-instruct) minus A: classic formula | 225 | +0.065 (+0.053 to +0.077) | 0.0000 | passed |
| p_at_10 | B: gradient boosting minus A: classic formula | 226 | +0.063 (+0.046 to +0.081) | 0.0000 | passed |
| p_at_10 | C: AI with checked numbers (llama3.1-8b) minus B: gradient boosting | 226 | -0.016 (-0.029 to -0.003) | 0.2633 | passed |
| p_at_10 | C: AI with checked numbers (llama3.1-8b) minus A: classic formula | 226 | +0.047 (+0.029 to +0.065) | 0.0001 | passed |
| p_at_10 | C: AI with checked numbers (qwen2.5-7b-instruct) minus B: gradient boosting | 226 | -0.015 (-0.027 to -0.003) | 0.4840 | passed |
| p_at_10 | C: AI with checked numbers (qwen2.5-7b-instruct) minus A: classic formula | 226 | +0.048 (+0.031 to +0.065) | 0.0000 | passed |

A positive difference means the second method did better. If the confidence interval includes 0, we cannot say it is better.

## Known-answer checks

Before any result is read, every scorer is tested on cases where the right answer is known: invented outcomes with a planted signal (it must be found), shuffled outcomes (the score must fall to chance, 0.5), flat scores, and, for the AI, small made-up tasks with one obviously best answer. A run without errors does not prove a scorer works; these checks do. **2 of 78 checks FAILED.** The affected methods are still reported, marked uninformative, and are not replaced:

| gate | group | method | what | measured | expected |
|---|---|---|---|---|---|
| G3 planted signal | employment_country | B_ml | mean AUC after training on invented past outcomes (year 2015; best possible 0.867) | 0.769 | >= 0.794 |
| G3 planted signal | employment_state | B_ml | mean AUC after training on invented past outcomes (year 2005; best possible 0.871) | 0.7554 | >= 0.797 |

Full table: `checks/known_answer_checks.md`.

## Safety policy and transparency

One rule: hold back only what a public growth tool must never promote, show everything else at its true rank with a warning when it carries risk, and never hide anything from the science. The history test and all statistics above use every product and industry; the policy only changes what is shown as a recommendation.

Policy version 0.3.0. Status: CONFIRMED by the author on 14 December 2026 for the OSF registration (keep the lists, name every source honestly)

| rule | level | what | codes | source |
|---|---|---|---|---|
| L1-ARMS | 1 | Arms and ammunition | HS93 | Harmonized System (WCO), chapter 93: arms and ammunition; parts and accessories thereof |
| L1-MILITARY-VEHICLES | 1 | Tanks and other armoured fighting vehicles | HS8710 | Harmonized System (WCO), heading 87.10 |
| L1-EXPLOSIVES | 1 | Explosives, propellant powders, detonators and fuses | HS3601, HS3602, HS3603 | Harmonized System (WCO), headings 36.01 to 36.03 |
| L2-NUCLEAR | 2 | Radioactive materials and isotopes | HS2844, HS2845 | Harmonized System (WCO), headings 28.44 and 28.45; nuclear export controls (Nuclear Suppliers Group guidelines) |
| L2-HAZARDOUS-CHEMICALS | 2 | Hazardous chemicals and pesticides | HS3808, HS2852, HS2805, HS2524 | Harmonized System (WCO); Rotterdam Convention (hazardous pesticides, asbestos); Minamata Convention (mercury) |
| L2-TOBACCO | 2 | Tobacco and tobacco products | HS24 | Harmonized System (WCO), chapter 24; WHO Framework Convention on Tobacco Control |
| L2-POLLUTION-HEAVY | 2 | Pollution-heavy and high-emission activities | HS2701, HS2702, HS2704, HS2709, HS2710, HS2523, NIC19, NIC23, NIC24, ISICC19, ISICC23, ISICC24 | The author's own list (not a published classification): coal, coke, crude oil, refined petroleum and cement products (HS), and the same industries as industry divisions 19, 23 and 24 (coke and refined petroleum, non-metallic mineral products, basic metals) in NIC and ISIC Rev.4 |

In this run, 2359 candidate activities across all places matched level 1; 34 of them would have been in a place's top 10 and were held back. 41 shown opportunities carry a level 2 warning. Logs: `forecast/safety_exclusions_log.csv`, `forecast/safety_warnings_log.csv`; policy copy: `safety_policy_used.yaml`.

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

PATEL, KEYUR SHAILESHKUMAR (2026). *Regional Opportunity Finder: checked-number AI for finding new industries in countries and Indian states* (Version 0.5.0) [Software]. KP26 Research Lab. ORCID: https://orcid.org/0009-0008-5261-043X

Licence: text and tables CC BY 4.0; code AGPL-3.0-only or commercial licence (COMMERCIAL.md). KP26 Research Lab. Tables and reports on Indian states, districts and talukas use SHRUG data (Development Data Lab, Economic Census of India), licence CC BY-NC-SA 4.0.
