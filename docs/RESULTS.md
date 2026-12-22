# Results of the registered test

**Author:** KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent) · ORCID https://orcid.org/0009-0008-5261-043X  
Affiliations: 1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; 2) KP26 Research Lab, London, UK  
*Conducted independently; not an official Brunel University London project.*

**Use of AI assistance:** An AI assistant (Claude, by Anthropic) helped write code and text. The research idea, the study design and every key decision were made by the author.

**Plan:** registered on OSF before this run: https://doi.org/10.17605/OSF.IO/CSDQ5  
**Run:** `20261219T060431Z_real_7d8cc83b` · software 0.5.0 · finished 2026-12-19 07:32 UTC  
**Settings file, SHA-256:** `001b69259768fde478e027acd31610b9616ebb5699283f30023863d29dcec960` (the registered `config_confirmatory.yaml`, unchanged)  
**The same settings as the run read them** (`config_sha256` in the run's manifest): `cdf2ecfdd05ffa171a3af1de76a13e994b7e0c6efe12877fd855ba2a9f8db8b6`  
**AI models used:** qwen2.5:7b-instruct, llama3.1:8b

## In one minute

The study asked three questions for each data group. Out of 25 registered comparisons, **4 were supported** and **13 were not**, using the rule fixed before the run. **6 are uninformative**: a method in the pair failed a known-answer check in that data group, so its numbers are shown but give no answer (plan, section 4.8). **2 could not be tested**: too few places have a score.

| Data group | H1: does machine learning beat the classic formula? | H2: does the AI beat machine learning? | H3: does the AI beat the classic formula? |
|---|---|---|---|
| Countries: new export products | **Yes**: 0.756 against 0.691 | No clear difference: 0.755 against 0.756 | **Yes**: 0.755 against 0.691 |
| Indian talukas: new industries by jobs (census) | **Yes**: 0.683 against 0.675 | No, clearly lower: 0.667 (Llama 3.1 8B) and 0.665 (Qwen2.5 7B) against 0.683 | No, clearly lower: 0.667 (Llama 3.1 8B) and 0.665 (Qwen2.5 7B) against 0.675 |
| Indian districts: new industries by jobs (census) | No clear difference: 0.656 against 0.661 | No, clearly lower: 0.633 (Llama 3.1 8B) and 0.631 (Qwen2.5 7B) against 0.656 | No, clearly lower: 0.633 (Llama 3.1 8B) and 0.631 (Qwen2.5 7B) against 0.661 |
| Indian states: new industries by jobs (census) | Uninformative | Uninformative | No clear difference: 0.629 (Llama 3.1 8B) and 0.648 (Qwen2.5 7B) against 0.561 |
| Countries: new industries by jobs (ILOSTAT) | Uninformative | Uninformative | Not testable |

- **Yes:** supported by the registered rule: the first-named method scored higher, and the p-value after Holm's correction is below 0.05.
- **No clear difference** and **No, clearly lower:** not supported.
- **Uninformative:** a known-answer check of one of the two methods failed in that data group.
- **Not testable:** fewer than 5 places have a score.
- **The numbers** are scores (AUC): 0.5 means guessing, 1.0 means perfect. The score says how well a method put the activities that really grew later (five years later; in the 2013 census for the Indian groups) above those that did not.

## Known-answer checks (run before any result was read)

| Check | Ran | Passed |
|---|---|---|
| G1 metric code | 4 | 4 |
| G2 number checker | 3 | 3 |
| G6 AI known answer | 16 | 16 |
| G3 planted signal | 10 | 8 |
| G4 shuffled answers | 10 | 10 |
| G5 flat scores | 35 | 35 |

**Failed checks:**

- G3 planted signal, Countries: new industries by jobs (ILOSTAT), B machine learning: mean AUC after training on invented past outcomes (year 2015; best possible 0.867): measured 0.769, needed >= 0.794.
- G3 planted signal, Indian states: new industries by jobs (census), B machine learning: mean AUC after training on invented past outcomes (year 2005; best possible 0.871): measured 0.7554, needed >= 0.797.

## How the run was executed

- **The final step ran twice.** Its first run (GitHub run [50440219625](https://github.com/keyur140/regional-opportunity-finder-kp26/actions/runs/50440219625), study run `20261219T035821Z_real_7d8cc83b`, 19 December 2026) finished the study code, and all 24,464 AI calls were answered from the saved file. A copy command after it failed, so its files were not kept. The second run (GitHub run [50451952095](https://github.com/keyur140/regional-opportunity-finder-kp26/actions/runs/50451952095), study run `20261219T060431Z_real_7d8cc83b`) used the same study code, data, settings and saved answers. All results here come from the second run. No score of the first run was read.
- **The two runs were not identical.** The second run made 24,462 AI calls: 24,449 were answered from the saved file and 13 were asked live. All 13 are written plans for the forward-looking lists (Qwen2.5 7B), which are not part of any hypothesis. Every AI ranking in the history test came from the saved file. The likely cause is rounding in the machine learning step on a different machine; this was not tested.
- **The report tool was corrected after the run.** It first called the whole run "not valid" because 2 of the 78 known-answer checks failed. The registered plan (section 4.8) says something else: only the tests of the affected method are labelled "uninformative", and they are still reported in full. The tool now follows the plan. No score changed.
- **Method C in the two groups where method B failed its check:** C starts from B's order. The registered code labels only B's tests there, and this report keeps that. None of C's own registered tests in those two groups is supported.
- **Second calculation, from the data up (22 December 2026):** `tools/recheck_from_data.py` computes the history test again from the study's data tables. It was written from the text of the plan and uses no study code. It covers all 626,324 candidates of the main years one by one, method A in every 'today' year, the scores per place of all 7 methods, the numbers shown to the two AI models and their answers, and it trains method B again. Then `tools/recheck_results.py` computes the 25 registered comparisons from the scores per place, without the study's statistics code. Everything agrees.
- **The practice run before registration (2 November 2026; plan, section 2.2):** it tested early 'today' years only. `tools/recheck_exploratory.py` compares its 2,712 files with the list whose SHA-256 stands in the registered plan: they are unchanged, and the census of 2013, which holds the answers of the registered test for India, was not in its data. All 55,458 rows of scores of that run are the same in the registered run. Its files are on branch [`exploratory-run`](https://github.com/keyur140/regional-opportunity-finder-kp26/tree/exploratory-run).
- **Wrong descriptions in the run's own files (found on 22 December 2026; no score, rank or answer changes).** (1) `rca_now`, which the place reports call the "current strength score", is the strength of the newest year alone. The run's `DATA_DICTIONARY` calls it a 3-year average that is "below 0.5 for every candidate". The average is below 0.5; the newest year can be higher. So 143 of 7,365 sentences say that a place "does not yet have a strong position" next to a score of 1.00 or more. (2) `reports/world.md` prints "main year 2015" above the tables of the three Indian census groups. The numbers there are those of their own main year, 2005. "Results at a glance" in `READ_ME_FIRST` leaves these three groups out. (3) Export products carry a short name: the first words of the first product in a customs group (HS, 4 digits). Several groups share one name: "Copper" is copper scrap (HS 7404) in one row and another copper product in the next. In 378 of the 1,241 groups the name covers only a part: "Rangefinders" (HS 9015) stands for all surveying equipment. The column `activity_id` holds the official customs code, and [`docs/PRODUCT_NAMES.md`](PRODUCT_NAMES.md) lists the official names of every group. The counts in the continent reports go by name, so they mix such products. The AI wrote its plans from the short names: 25 of its 401 plans for country exports are about copper, glass, lead and so on, although the product is their waste and scrap. The history test used no names.
- **Robustness checks:** the plan also names them (section 4.5: main year 2012, a stricter candidate limit of 0.25, a 3-year horizon). The study code does not compute them, so they are not in this run. They are computed separately and reported in [`docs/ROBUSTNESS.md`](ROBUSTNESS.md).
- **An error in one data source, found after the run:** in the ILOSTAT job data, Iran's numbers for 2008 to 2012 carry the codes of an older industry list (found on 22 December 2026). The answers for countries by jobs stay as they are, uninformative or not testable: without Iran and Slovakia, the two countries with a problem, still only 2 countries have a score. The same look at all other data found no registered "yes" that depends on a jump in the source: [`docs/DATA_BREAKS.md`](DATA_BREAKS.md).
- **Files:** branch [`sealed-run-result`](https://github.com/keyur140/regional-opportunity-finder-kp26/tree/sealed-run-result) holds the run's files with their SHA-256. Three files over 95 MB are there in compressed form (`big_files/`). One data table was taken out on 22 December 2026, because its owner does not allow others to publish it: the exports of Indian states (DGCI&S), which only feed forward-looking lists. No test uses it. The older versions of the branch still held this table, so they were erased on the same day; the history of the branch starts on that day. All other files are the same (SHA-256 of every file checked).

## Pictures

![Each registered hypothesis: the difference in score with its 95% range. 5 comparisons have no number and are not drawn (too few places with a score).](img/results_hypotheses.png)

*Each registered hypothesis: the difference in score with its 95% range. 5 comparisons have no number and are not drawn (too few places with a score).*

![Score of every method in the registered test year, per data group.](img/results_scores.png)

*Score of every method in the registered test year, per data group.*

![Countries: new export products: score of every method for each 'today' year.](img/results_years_exports_country.png)

*Countries: new export products: score of every method for each 'today' year.*

## Every registered comparison

| Comparison | Data group | Places | Scores | Difference (95% range) | Holm p | Answer by the registered rule |
|---|---|---|---|---|---|---|
| **H1** B machine learning against A classic | Countries: new export products | 225 | 0.756 against 0.691 | +0.065 (+0.053 to +0.077) | 2.5e-19 | supported |
| **H2** C Llama 3.1 8B against B machine learning | Countries: new export products | 225 | 0.755 against 0.756 | -0.0001 (-0.0003 to 0.0000) | 1 | not supported (no clear difference) |
| **H2** C Qwen2.5 7B against B machine learning | Countries: new export products | 225 | 0.755 against 0.756 | -0.0002 (-0.0003 to 0.0000) | 1 | not supported (no clear difference) |
| **H3** C Llama 3.1 8B against A classic | Countries: new export products | 225 | 0.755 against 0.691 | +0.065 (+0.053 to +0.077) | 2.8e-19 | supported |
| **H3** C Qwen2.5 7B against A classic | Countries: new export products | 225 | 0.755 against 0.691 | +0.065 (+0.053 to +0.077) | 2.8e-19 | supported |
| **H1** B machine learning against A classic | Indian talukas: new industries by jobs (census) | 5,801 | 0.683 against 0.675 | +0.008 (+0.006 to +0.011) | 6.5e-09 | supported |
| **H2** C Llama 3.1 8B against B machine learning | Indian talukas: new industries by jobs (census) | 5,801 | 0.667 against 0.683 | -0.016 (-0.017 to -0.014) | 2.9e-97 | not supported (clear difference the other way) |
| **H2** C Qwen2.5 7B against B machine learning | Indian talukas: new industries by jobs (census) | 5,801 | 0.665 against 0.683 | -0.018 (-0.020 to -0.017) | 1e-132 | not supported (clear difference the other way) |
| **H3** C Llama 3.1 8B against A classic | Indian talukas: new industries by jobs (census) | 5,801 | 0.667 against 0.675 | -0.008 (-0.010 to -0.005) | 1.3e-12 | not supported (clear difference the other way) |
| **H3** C Qwen2.5 7B against A classic | Indian talukas: new industries by jobs (census) | 5,801 | 0.665 against 0.675 | -0.010 (-0.013 to -0.007) | 2.8e-19 | not supported (clear difference the other way) |
| **H1** B machine learning against A classic | Indian districts: new industries by jobs (census) | 626 | 0.656 against 0.661 | -0.005 (-0.017 to +0.006) | 1 | not supported (no clear difference) |
| **H2** C Llama 3.1 8B against B machine learning | Indian districts: new industries by jobs (census) | 626 | 0.633 against 0.656 | -0.022 (-0.029 to -0.015) | 3.9e-10 | not supported (clear difference the other way) |
| **H2** C Qwen2.5 7B against B machine learning | Indian districts: new industries by jobs (census) | 626 | 0.631 against 0.656 | -0.025 (-0.032 to -0.018) | 1.1e-11 | not supported (clear difference the other way) |
| **H3** C Llama 3.1 8B against A classic | Indian districts: new industries by jobs (census) | 626 | 0.633 against 0.661 | -0.028 (-0.039 to -0.016) | 1.7e-05 | not supported (clear difference the other way) |
| **H3** C Qwen2.5 7B against A classic | Indian districts: new industries by jobs (census) | 626 | 0.631 against 0.661 | -0.030 (-0.042 to -0.018) | 2.9e-06 | not supported (clear difference the other way) |
| **H1** B machine learning against A classic | Indian states: new industries by jobs (census) | 34 | 0.651 against 0.561 | +0.090 (+0.010 to +0.171) | 0.56 | uninformative (a known-answer check failed) |
| **H2** C Llama 3.1 8B against B machine learning | Indian states: new industries by jobs (census) | 34 | 0.629 against 0.651 | -0.022 (-0.079 to +0.032) | 1 | uninformative (a known-answer check failed) |
| **H2** C Qwen2.5 7B against B machine learning | Indian states: new industries by jobs (census) | 34 | 0.648 against 0.651 | -0.003 (-0.046 to +0.040) | 1 | uninformative (a known-answer check failed) |
| **H3** C Llama 3.1 8B against A classic | Indian states: new industries by jobs (census) | 34 | 0.629 against 0.561 | +0.069 (-0.025 to +0.163) | 1 | not supported (no clear difference) |
| **H3** C Qwen2.5 7B against A classic | Indian states: new industries by jobs (census) | 34 | 0.648 against 0.561 | +0.087 (-0.006 to +0.180) | 0.97 | not supported (no clear difference) |
| **H1** B machine learning against A classic | Countries: new industries by jobs (ILOSTAT) | 2 | - | - | - | uninformative (a known-answer check failed) |
| **H2** C Llama 3.1 8B against B machine learning | Countries: new industries by jobs (ILOSTAT) | 2 | - | - | - | uninformative (a known-answer check failed) |
| **H2** C Qwen2.5 7B against B machine learning | Countries: new industries by jobs (ILOSTAT) | 2 | - | - | - | uninformative (a known-answer check failed) |
| **H3** C Llama 3.1 8B against A classic | Countries: new industries by jobs (ILOSTAT) | 2 | - | - | - | not tested (too few places with a score) |
| **H3** C Qwen2.5 7B against A classic | Countries: new industries by jobs (ILOSTAT) | 2 | - | - | - | not tested (too few places with a score) |

**How to read a row, with H1 for "Countries: new export products" as the example:** B machine learning scored 0.756 and A classic scored 0.691 on average over 225 places. The difference is +0.065; with other places drawn from the same data it would mostly lie between +0.053 to +0.077 (95% range). The p-value after Holm's correction is 2.5e-19. By the registered rule (below 0.05 and a positive difference) the answer is: supported.

## Secondary scores

Differences in the other scores the plan names (section 4.3). They do not change the answers above. A star means a Holm p below 0.05 within that score's own family of tests. The AI ran in one test year per data group, so its last column repeats the main test.

| Comparison | Data group | AUC (main test) | Average precision | Hits in the top 10 | AUC, all test years together | Label |
|---|---|---|---|---|---|---|
| B machine learning minus A classic | Countries: new export products | +0.065* | +0.044* | +0.063* | +0.077* |  |
| C Llama 3.1 8B minus B machine learning | Countries: new export products | 0.000 | -0.005 | -0.016 | 0.000 |  |
| C Qwen2.5 7B minus B machine learning | Countries: new export products | 0.000 | -0.006 | -0.015 | 0.000 |  |
| C Llama 3.1 8B minus A classic | Countries: new export products | +0.065* | +0.038* | +0.047* | +0.065* |  |
| C Qwen2.5 7B minus A classic | Countries: new export products | +0.065* | +0.038* | +0.048* | +0.065* |  |
| B machine learning minus A classic | Indian talukas: new industries by jobs (census) | +0.008* | +0.014* | +0.004 | +0.004* |  |
| C Llama 3.1 8B minus B machine learning | Indian talukas: new industries by jobs (census) | -0.016* | -0.034* | -0.026* | -0.016* |  |
| C Qwen2.5 7B minus B machine learning | Indian talukas: new industries by jobs (census) | -0.018* | -0.039* | -0.032* | -0.018* |  |
| C Llama 3.1 8B minus A classic | Indian talukas: new industries by jobs (census) | -0.008* | -0.021* | -0.022* | -0.008* |  |
| C Qwen2.5 7B minus A classic | Indian talukas: new industries by jobs (census) | -0.010* | -0.025* | -0.027* | -0.010* |  |
| B machine learning minus A classic | Indian districts: new industries by jobs (census) | -0.005 | -0.003 | -0.008 | -0.002 |  |
| C Llama 3.1 8B minus B machine learning | Indian districts: new industries by jobs (census) | -0.022* | -0.030* | -0.032* | -0.022* |  |
| C Qwen2.5 7B minus B machine learning | Indian districts: new industries by jobs (census) | -0.025* | -0.040* | -0.029* | -0.025* |  |
| C Llama 3.1 8B minus A classic | Indian districts: new industries by jobs (census) | -0.028* | -0.033* | -0.040* | -0.028* |  |
| C Qwen2.5 7B minus A classic | Indian districts: new industries by jobs (census) | -0.030* | -0.044* | -0.037* | -0.030* |  |
| B machine learning minus A classic | Indian states: new industries by jobs (census) | +0.090 | +0.102 | +0.014 | +0.048 | uninformative |
| C Llama 3.1 8B minus B machine learning | Indian states: new industries by jobs (census) | -0.022 | +0.066 | +0.003 | -0.022 | uninformative |
| C Qwen2.5 7B minus B machine learning | Indian states: new industries by jobs (census) | -0.003 | 0.000 | 0.000 | -0.003 | uninformative |
| C Llama 3.1 8B minus A classic | Indian states: new industries by jobs (census) | +0.069 | +0.168* | +0.017 | +0.069 |  |
| C Qwen2.5 7B minus A classic | Indian states: new industries by jobs (census) | +0.087 | +0.102 | +0.014 | +0.087 |  |
| B machine learning minus A classic | Countries: new industries by jobs (ILOSTAT) | - | - | -0.003 | - | uninformative |
| C Llama 3.1 8B minus B machine learning | Countries: new industries by jobs (ILOSTAT) | - | - | +0.006 | - | uninformative |
| C Qwen2.5 7B minus B machine learning | Countries: new industries by jobs (ILOSTAT) | - | - | +0.003 | - | uninformative |
| C Llama 3.1 8B minus A classic | Countries: new industries by jobs (ILOSTAT) | - | - | +0.003 | - |  |
| C Qwen2.5 7B minus A classic | Countries: new industries by jobs (ILOSTAT) | - | - | 0.000 | - |  |

## The AI's answers

- **AI rankings in the history test:** 13,610 asked for (one per place and model), 13,610 valid. Method B's order was never needed as a replacement.
- **AI-written plans** (forward-looking lists; descriptive, plan section 4.3): of 2,889 plans the AI wrote, 2,265 (78.4%) passed the number checker, 1,813 at the first try and 452 at the second. The other 624 used a number that is not in the facts twice, so the report shows the plan made from the template instead.
- **Units in these plans** (a later look, `tools/plan_units.py`): the number checker compares the digits with the facts, not the unit. Of the 1,775 plans about jobs that passed, 1,463 (82%) put a money sign on a number of jobs, and 1,151 (65%) add a wrong size word, such as "million". Of the 490 plans about exports, 27 have another currency than the data (US dollars) or a wrong size word. In all texts about Indian places, AI-written or not, "world" and "global" numbers cover India only. Please do not quote these plans. No test uses them, and the rankings do not depend on them.

## What this does and does not mean

- A hypothesis that is not supported is a real result. It is reported in full, as the plan requires.
- Method C starts from method B's order and only re-ranks each place's top 25. So a win of C over A does not show that the AI adds anything to B; that question is H2.
- The AI re-orders only the top 25 of each place's list. Typical number of candidates per place (median): Countries: new export products: 1,087; Indian talukas: new industries by jobs (census): 62; Indian districts: new industries by jobs (census): 50; Indian states: new industries by jobs (census): 34. In a long list the AUC can hardly move, so there the hits in the top 10 say more about the AI.
- These are tests on the past (the history test). They show how well each method would have worked; they do not promise what happens next.
- Every number of the main and secondary tests, with its 95% range, is in `comparisons.csv`.
- Indian results use census data with a non-commercial licence; their tables are in a separate folder (`results/registered_india_nc/`).

## Files and fingerprints

| File | SHA-256 |
|---|---|
| run `backtest/comparisons.csv` | `8a23d49d7f2baffb977e471b1a4b38139c81fbee5710585e561b0ddc9517c69c` |
| run `backtest/leaderboard_by_year.csv` | `c1a9c5b79cf2913645c35fe8c1daf6c8bff9c580dbc08f3a0f47c233d89dc4c1` |
| run `checks/known_answer_checks.csv` | `1c93d18e134d572fcb8c302c52b531921e346cf50ee73a265cbb091dc6f4cd88` |
| run `manifest.json` | `049d0ed4a5e1772f95fad16f1d1b00842bb27c28ad062a079c03f0d5b0a9df32` |
| run `SHA256SUMS.txt` | `db06cea3ece915167f01d230d0ce07dd4019f680bdbe9026e5587a595836375c` |

Licence of this report: CC BY 4.0; numbers and pictures of the Indian groups: CC BY-NC-SA 4.0 (source: SHRUG v2).
