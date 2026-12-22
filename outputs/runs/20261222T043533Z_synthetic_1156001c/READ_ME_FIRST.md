# Read me first: run 20261222T043533Z_synthetic_1156001c

> **DEMO DATA.** This run uses synthetic (made-up) data to test the software. None of its results are about real places.

**KP26 Research Lab** · Regional Opportunity Finder  
**Author:** KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)  
**ORCID:** https://orcid.org/0009-0008-5261-043X  
**Affiliations:** 1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; 2) KP26 Research Lab, London, UK  
*Conducted independently; not an official Brunel University London project.*  
*KP26 Research Lab is the author's personal research name. It is not a registered company.*  
*Use of AI assistance: An AI assistant (Claude, by Anthropic) was used to help draft text, write and test code, and prepare documents. The research idea, the study design and every key decision were made by the author, who reviewed all outputs and takes full responsibility for the work.*

Software version 0.5.0 · written 2026-12-22 · data source: synthetic

This page explains the run in five minutes: what was asked, what was found, how far to trust it, and where every file is.

## 1. The question

Which new products and industries will each place become strong in, and does an AI that may only use checked numbers predict this better than the classic relatedness formula and machine learning?

## 2. Results at a glance (main year 2015)

| data group | best method | best AUC | classic formula AUC | random AUC | best top-10 hit rate | top-10 hit rate by chance |
|---|---|---|---|---|---|---|
| employment_country | B: gradient boosting | 0.801 | 0.598 | 0.512 | 0.192 | 0.081 |
| employment_state | B2: random forest | 0.731 | 0.526 | 0.491 | 0.203 | 0.103 |
| exports_country | B1: logistic regression | 0.765 | 0.636 | 0.516 | 0.259 | 0.117 |
| exports_state | B1: logistic regression | 0.791 | 0.628 | 0.438 | 0.270 | 0.111 |

AUC: 0.5 = guessing, 1.0 = perfect. Top-10 hit rate by chance = the share of candidates that really became strong, which is what a random top 10 would get on average.

### Preregistered tests

| group | comparison | n_places | gain (95% CI) | p (Holm) | checks | verdict |
|---|---|---|---|---|---|---|
| employment_country | B: gradient boosting vs A: classic formula | 42 | +0.202 (+0.135 to +0.273) | 0.0000 | passed | Supported: second method better |
| employment_state | B: gradient boosting vs A: classic formula | 25 | +0.196 (+0.118 to +0.261) | 0.0002 | passed | Supported: second method better |
| exports_country | B: gradient boosting vs A: classic formula | 45 | +0.124 (+0.089 to +0.159) | 0.0000 | passed | Supported: second method better |
| exports_state | B: gradient boosting vs A: classic formula | 30 | +0.151 (+0.094 to +0.216) | 0.0000 | passed | Supported: second method better |

A hypothesis counts as supported only if the gain is positive and p (Holm) is below 0.05.

Method C (the AI) did not run in this run because no language model was connected. Its hypotheses can only be tested on a run with a model.

## 3. Safety and checks

- **Known-answer checks:** all 43 passed. Every scorer found a known answer and fell to chance on shuffled answers (`checks/known_answer_checks.md`).
- **Held back (level 1, never recommended):** 80 candidates in total; 28 would have been in a top list. All are in `forecast/safety_exclusions_log.csv`.
- **Shown with a warning (level 2):** 28 opportunities. All are in `forecast/safety_warnings_log.csv`.
- **The science is not changed:** the history test and every statistic use all candidates.
- **Plans:** 1609 written; 0 by the AI with every number checked; the rest from checked facts by template.
- **Fingerprints:** every file is listed in `SHA256SUMS.txt`. Re-check with `python -m rof verify`.

## 4. Where to find what

| file | what it holds | best for |
|---|---|---|
| READ_ME_FIRST.html / .md | This guide: results at a glance and where everything is | Everyone |
| reports/world.html | Full study results, history-test charts, preregistered tests, safety summary, links to every report | Everyone |
| reports/continents/*.html | One report per continent | Policy teams |
| reports/countries/*.html | One report per country: strengths, top opportunities, plans, warnings, trust | Planners |
| reports/india_states/*.html | One report per Indian state, plus an all-states overview | Planners |
| forecast/opportunities.csv | Top opportunities per place with every fact and its fingerprint | Analysts |
| forecast/strengths.csv | Current strengths per place | Analysts |
| forecast/safety_exclusions_log.csv | Every weapons or explosives candidate held back, with its score and rank | Reviewers |
| forecast/safety_warnings_log.csv | Every shown opportunity that carries a warning | Reviewers |
| checks/known_answer_checks.md / .csv | Known-answer checks: every scorer tested on cases with a known answer before its results are read | Researchers, reviewers |
| backtest/results_per_place.csv | History-test scores per place, method and year | Researchers |
| backtest/comparisons.csv | Preregistered paired tests between methods | Researchers |
| backtest/leaderboard_by_year.csv | Average score per method and year | Researchers |
| backtest/predictions_primary_*.csv | Every candidate's score from every method at the main year | Researchers |
| data/prepared_*.csv | The exact data used, per group | Reviewers |
| logs/run.log, logs/llm_calls.jsonl | Full run log; every AI prompt and answer with fingerprints | Reviewers |
| reports/plan_audit.csv | How each plan was written and checked | Reviewers |
| manifest.json | Author, settings, code and data fingerprints, package versions, stages, warnings | Reviewers |
| SHA256SUMS.txt | Fingerprint of every file; re-check with python -m rof verify | Reviewers |
| config_used.yaml, safety_policy_used.yaml | Exact settings and safety policy used | Reviewers |
| DATA_DICTIONARY.md / .csv | Every column of every table explained | Analysts |

## 5. How to read a place report

1. **At a glance:** the top 3 opportunities per data group, warnings, and the track record.
2. **Where the place stands today:** current strengths.
3. **Top opportunities:** ranked table with chance, relatedness, growth, complexity and any warning.
4. **Plans:** why it fits, market size and growth, first steps, track record, and any safety warning.
5. **Safety and transparency:** anything held back or warned about, and why.
6. **How much to trust this,** limits, and the words used.

## 6. Words used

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

## How to cite

PATEL, KEYUR SHAILESHKUMAR (2026). *Regional Opportunity Finder: checked-number AI for finding new industries in countries and Indian states* (Version 0.5.0) [Software]. KP26 Research Lab. ORCID: https://orcid.org/0009-0008-5261-043X

Licence: text and tables CC BY 4.0; code AGPL-3.0-only or commercial licence (COMMERCIAL.md). KP26 Research Lab.
