# Results of the registered test

**Author:** KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent) · ORCID https://orcid.org/0009-0008-5261-043X
Affiliations: 1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; 2) KP26 Research Lab, London, UK
*Conducted independently; not an official Brunel University London project.*

**Use of AI assistance:** An AI assistant (Claude, by Anthropic) helped write code and text. The research idea, the study design and every key decision were made by the author.

**Plan:** registered on OSF before this run: https://doi.org/10.17605/OSF.IO/CSDQ5  
**Run:** `20261219T060431Z_real_7d8cc83b` · software 0.5.0 · finished 2026-12-19 07:32 UTC  
**Config SHA-256:** `cdf2ecfdd05ffa171a3af1de76a13e994b7e0c6efe12877fd855ba2a9f8db8b6`  
**AI models used:** qwen2.5:7b-instruct, llama3.1:8b

## In one minute

The study asked three questions for each data group. Out of 25 registered comparisons, **4 were supported** and **13 were not**, using the rule fixed before the run. **6 are uninformative**: a method in the pair failed a known-answer check in that data group, so its numbers are shown but give no answer (plan, section 4.8). **2 could not be tested**: too few places have a score.

| Question | Data group | Answer | In numbers |
|---|---|---|---|
| **H1** Machine learning beats the classic formula | Countries: new industries by jobs (ILOSTAT) | **uninformative (a known-answer check failed)** | no number |
| **H2** The AI with checked numbers beats machine learning (Llama 3.1 8B) | Countries: new industries by jobs (ILOSTAT) | **uninformative (a known-answer check failed)** | no number |
| **H2** The AI with checked numbers beats machine learning (Qwen2.5 7B) | Countries: new industries by jobs (ILOSTAT) | **uninformative (a known-answer check failed)** | no number |
| **H3** The AI with checked numbers beats the classic formula (Llama 3.1 8B) | Countries: new industries by jobs (ILOSTAT) | **not tested (too few places with a score)** | no number |
| **H3** The AI with checked numbers beats the classic formula (Qwen2.5 7B) | Countries: new industries by jobs (ILOSTAT) | **not tested (too few places with a score)** | no number |
| **H1** Machine learning beats the classic formula | Indian districts: new industries by jobs (census) | **not supported (no clear difference)** | B 0.656, A 0.661 |
| **H2** The AI with checked numbers beats machine learning (Llama 3.1 8B) | Indian districts: new industries by jobs (census) | **not supported (clear difference the other way)** | C 0.633, B 0.656 |
| **H2** The AI with checked numbers beats machine learning (Qwen2.5 7B) | Indian districts: new industries by jobs (census) | **not supported (clear difference the other way)** | C 0.631, B 0.656 |
| **H3** The AI with checked numbers beats the classic formula (Llama 3.1 8B) | Indian districts: new industries by jobs (census) | **not supported (clear difference the other way)** | C 0.633, A 0.661 |
| **H3** The AI with checked numbers beats the classic formula (Qwen2.5 7B) | Indian districts: new industries by jobs (census) | **not supported (clear difference the other way)** | C 0.631, A 0.661 |
| **H1** Machine learning beats the classic formula | Indian states: new industries by jobs (census) | **uninformative (a known-answer check failed)** | B 0.651, A 0.561 |
| **H2** The AI with checked numbers beats machine learning (Llama 3.1 8B) | Indian states: new industries by jobs (census) | **uninformative (a known-answer check failed)** | C 0.629, B 0.651 |
| **H2** The AI with checked numbers beats machine learning (Qwen2.5 7B) | Indian states: new industries by jobs (census) | **uninformative (a known-answer check failed)** | C 0.648, B 0.651 |
| **H3** The AI with checked numbers beats the classic formula (Llama 3.1 8B) | Indian states: new industries by jobs (census) | **not supported (no clear difference)** | C 0.629, A 0.561 |
| **H3** The AI with checked numbers beats the classic formula (Qwen2.5 7B) | Indian states: new industries by jobs (census) | **not supported (no clear difference)** | C 0.648, A 0.561 |
| **H1** Machine learning beats the classic formula | Indian talukas: new industries by jobs (census) | **supported** | B 0.683, A 0.675 |
| **H2** The AI with checked numbers beats machine learning (Llama 3.1 8B) | Indian talukas: new industries by jobs (census) | **not supported (clear difference the other way)** | C 0.667, B 0.683 |
| **H2** The AI with checked numbers beats machine learning (Qwen2.5 7B) | Indian talukas: new industries by jobs (census) | **not supported (clear difference the other way)** | C 0.665, B 0.683 |
| **H3** The AI with checked numbers beats the classic formula (Llama 3.1 8B) | Indian talukas: new industries by jobs (census) | **not supported (clear difference the other way)** | C 0.667, A 0.675 |
| **H3** The AI with checked numbers beats the classic formula (Qwen2.5 7B) | Indian talukas: new industries by jobs (census) | **not supported (clear difference the other way)** | C 0.665, A 0.675 |
| **H1** Machine learning beats the classic formula | Countries: new export products | **supported** | B 0.756, A 0.691 |
| **H2** The AI with checked numbers beats machine learning (Llama 3.1 8B) | Countries: new export products | **not supported (no clear difference)** | C 0.755, B 0.756 |
| **H2** The AI with checked numbers beats machine learning (Qwen2.5 7B) | Countries: new export products | **not supported (no clear difference)** | C 0.755, B 0.756 |
| **H3** The AI with checked numbers beats the classic formula (Llama 3.1 8B) | Countries: new export products | **supported** | C 0.755, A 0.691 |
| **H3** The AI with checked numbers beats the classic formula (Qwen2.5 7B) | Countries: new export products | **supported** | C 0.755, A 0.691 |

**The same answers per question**

- **H1: Machine learning beats the classic formula?** **Supported** in: Indian talukas: new industries by jobs (census); Countries: new export products. No clear difference in: Indian districts: new industries by jobs (census). Uninformative (a known-answer check failed) in: Countries: new industries by jobs (ILOSTAT); Indian states: new industries by jobs (census).
- **H2: The AI with checked numbers beats machine learning?** Clear difference the other way in: Indian districts: new industries by jobs (census); Indian talukas: new industries by jobs (census). No clear difference in: Countries: new export products. Uninformative (a known-answer check failed) in: Countries: new industries by jobs (ILOSTAT); Indian states: new industries by jobs (census).
- **H3: The AI with checked numbers beats the classic formula?** **Supported** in: Countries: new export products. Clear difference the other way in: Indian districts: new industries by jobs (census); Indian talukas: new industries by jobs (census). No clear difference in: Indian states: new industries by jobs (census). Not testable (too few places with a score) in: Countries: new industries by jobs (ILOSTAT).

Score (AUC): 0.5 means guessing, 1.0 means perfect. It says how well a method put the activities that really grew later (five years later; in the 2013 census for the Indian groups) above those that did not.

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
- **Second calculation:** `tools/recheck_results.py` computes the 25 registered comparisons again from the per-place scores, without the study's statistics code. The number of places, the differences and every answer agree.
- **Not done yet:** the plan also names robustness checks (section 4.5: main year 2012, a stricter candidate limit of 0.25, a 3-year horizon). The study code does not compute them, so they are not in this run.
- **Files:** branch [`sealed-run-result`](https://github.com/keyur140/regional-opportunity-finder-kp26/tree/sealed-run-result) holds the run's files with their SHA-256. Three files over 95 MB are there in compressed form (`big_files/`).

## Pictures

![Each registered hypothesis: the difference in score with its 95% range. 5 comparisons have no number and are not drawn (too few places with a score).](img/results_hypotheses.png)

*Each registered hypothesis: the difference in score with its 95% range. 5 comparisons have no number and are not drawn (too few places with a score).*

![Score of every method in the registered test year, per data group.](img/results_scores.png)

*Score of every method in the registered test year, per data group.*

![Countries: new export products: score of every method for each 'today' year.](img/results_years_exports_country.png)

*Countries: new export products: score of every method for each 'today' year.*

## Every registered comparison in words

- **H1, Indian districts: new industries by jobs (census):** B machine learning scored 0.656 and A classic scored 0.661 over 626 places (difference -0.005, 95% range -0.017 to +0.006, Holm p = 1). **Not supported (no clear difference).**
- **H2, Indian districts: new industries by jobs (census):** C Llama 3.1 8B scored 0.633 and B machine learning scored 0.656 over 626 places (difference -0.022, 95% range -0.029 to -0.015, Holm p = 3.9e-10). **Not supported (clear difference the other way).**
- **H2, Indian districts: new industries by jobs (census):** C Qwen2.5 7B scored 0.631 and B machine learning scored 0.656 over 626 places (difference -0.025, 95% range -0.032 to -0.018, Holm p = 1.06e-11). **Not supported (clear difference the other way).**
- **H3, Indian districts: new industries by jobs (census):** C Llama 3.1 8B scored 0.633 and A classic scored 0.661 over 626 places (difference -0.028, 95% range -0.039 to -0.016, Holm p = 1.66e-05). **Not supported (clear difference the other way).**
- **H3, Indian districts: new industries by jobs (census):** C Qwen2.5 7B scored 0.631 and A classic scored 0.661 over 626 places (difference -0.030, 95% range -0.042 to -0.018, Holm p = 2.88e-06). **Not supported (clear difference the other way).**
- **H1, Indian states: new industries by jobs (census):** B machine learning scored 0.651 and A classic scored 0.561 over 34 places (difference +0.090, 95% range +0.010 to +0.171, Holm p = 0.556). **Uninformative (a known-answer check failed).**
- **H2, Indian states: new industries by jobs (census):** C Llama 3.1 8B scored 0.629 and B machine learning scored 0.651 over 34 places (difference -0.022, 95% range -0.079 to +0.032, Holm p = 1). **Uninformative (a known-answer check failed).**
- **H2, Indian states: new industries by jobs (census):** C Qwen2.5 7B scored 0.648 and B machine learning scored 0.651 over 34 places (difference -0.003, 95% range -0.046 to +0.040, Holm p = 1). **Uninformative (a known-answer check failed).**
- **H3, Indian states: new industries by jobs (census):** C Llama 3.1 8B scored 0.629 and A classic scored 0.561 over 34 places (difference +0.069, 95% range -0.025 to +0.163, Holm p = 1). **Not supported (no clear difference).**
- **H3, Indian states: new industries by jobs (census):** C Qwen2.5 7B scored 0.648 and A classic scored 0.561 over 34 places (difference +0.087, 95% range -0.006 to +0.180, Holm p = 0.974). **Not supported (no clear difference).**
- **H1, Indian talukas: new industries by jobs (census):** B machine learning scored 0.683 and A classic scored 0.675 over 5801 places (difference +0.008, 95% range +0.006 to +0.011, Holm p = 6.49e-09). **Supported.**
- **H2, Indian talukas: new industries by jobs (census):** C Llama 3.1 8B scored 0.667 and B machine learning scored 0.683 over 5801 places (difference -0.016, 95% range -0.017 to -0.014, Holm p = 2.92e-97). **Not supported (clear difference the other way).**
- **H2, Indian talukas: new industries by jobs (census):** C Qwen2.5 7B scored 0.665 and B machine learning scored 0.683 over 5801 places (difference -0.018, 95% range -0.020 to -0.017, Holm p = 1.03e-132). **Not supported (clear difference the other way).**
- **H3, Indian talukas: new industries by jobs (census):** C Llama 3.1 8B scored 0.667 and A classic scored 0.675 over 5801 places (difference -0.008, 95% range -0.010 to -0.005, Holm p = 1.32e-12). **Not supported (clear difference the other way).**
- **H3, Indian talukas: new industries by jobs (census):** C Qwen2.5 7B scored 0.665 and A classic scored 0.675 over 5801 places (difference -0.010, 95% range -0.013 to -0.007, Holm p = 2.84e-19). **Not supported (clear difference the other way).**
- **H1, Countries: new export products:** B machine learning scored 0.756 and A classic scored 0.691 over 225 places (difference +0.065, 95% range +0.053 to +0.077, Holm p = 2.48e-19). **Supported.**
- **H2, Countries: new export products:** C Llama 3.1 8B scored 0.755 and B machine learning scored 0.756 over 225 places (difference 0.000, 95% range 0.000 to 0.000, Holm p = 1). **Not supported (no clear difference).**
- **H2, Countries: new export products:** C Qwen2.5 7B scored 0.755 and B machine learning scored 0.756 over 225 places (difference 0.000, 95% range 0.000 to 0.000, Holm p = 1). **Not supported (no clear difference).**
- **H3, Countries: new export products:** C Llama 3.1 8B scored 0.755 and A classic scored 0.691 over 225 places (difference +0.065, 95% range +0.053 to +0.077, Holm p = 2.77e-19). **Supported.**
- **H3, Countries: new export products:** C Qwen2.5 7B scored 0.755 and A classic scored 0.691 over 225 places (difference +0.065, 95% range +0.053 to +0.077, Holm p = 2.77e-19). **Supported.**

## Secondary scores

Differences in the other scores the plan names (section 4.3). They do not change the answers above. A star means a Holm p below 0.05 within that score's own family of tests. The AI ran in one test year per data group, so its last column repeats the main test.

| Comparison | Data group | AUC (main test) | Average precision | Hits in the top 10 | AUC, all test years together | Label |
|---|---|---|---|---|---|---|
| B machine learning minus A classic | Countries: new industries by jobs (ILOSTAT) | - | - | -0.003 | - | uninformative |
| C Llama 3.1 8B minus B machine learning | Countries: new industries by jobs (ILOSTAT) | - | - | +0.006 | - | uninformative |
| C Qwen2.5 7B minus B machine learning | Countries: new industries by jobs (ILOSTAT) | - | - | +0.003 | - | uninformative |
| C Llama 3.1 8B minus A classic | Countries: new industries by jobs (ILOSTAT) | - | - | +0.003 | - |  |
| C Qwen2.5 7B minus A classic | Countries: new industries by jobs (ILOSTAT) | - | - | 0.000 | - |  |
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
| B machine learning minus A classic | Indian talukas: new industries by jobs (census) | +0.008* | +0.014* | +0.004 | +0.004* |  |
| C Llama 3.1 8B minus B machine learning | Indian talukas: new industries by jobs (census) | -0.016* | -0.034* | -0.026* | -0.016* |  |
| C Qwen2.5 7B minus B machine learning | Indian talukas: new industries by jobs (census) | -0.018* | -0.039* | -0.032* | -0.018* |  |
| C Llama 3.1 8B minus A classic | Indian talukas: new industries by jobs (census) | -0.008* | -0.021* | -0.022* | -0.008* |  |
| C Qwen2.5 7B minus A classic | Indian talukas: new industries by jobs (census) | -0.010* | -0.025* | -0.027* | -0.010* |  |
| B machine learning minus A classic | Countries: new export products | +0.065* | +0.044* | +0.063* | +0.077* |  |
| C Llama 3.1 8B minus B machine learning | Countries: new export products | 0.000 | -0.005 | -0.016 | 0.000 |  |
| C Qwen2.5 7B minus B machine learning | Countries: new export products | 0.000 | -0.006 | -0.015 | 0.000 |  |
| C Llama 3.1 8B minus A classic | Countries: new export products | +0.065* | +0.038* | +0.047* | +0.065* |  |
| C Qwen2.5 7B minus A classic | Countries: new export products | +0.065* | +0.038* | +0.048* | +0.065* |  |

## The AI's answers

- **AI rankings in the history test:** 13,610 asked for (one per place and model), 13,610 valid. Method B's order was never needed as a replacement.
- **AI-written plans** (forward-looking lists; descriptive, plan section 4.3): of 2,889 plans the AI wrote, 2,265 (78.4%) passed the number checker, 1,813 at the first try and 452 at the second. The other 624 used a number that is not in the facts twice, so the report shows the plan made from the template instead.

## What this does and does not mean

- A hypothesis that is not supported is a real result. It is reported in full, as the plan requires.
- Method C starts from method B's order and only re-ranks each place's top 25. So a win of C over A does not show that the AI adds anything to B; that question is H2.
- The AI re-orders only the top 25 of each place's list. Typical number of candidates per place (median): Indian districts: new industries by jobs (census): 50; Indian states: new industries by jobs (census): 34; Indian talukas: new industries by jobs (census): 62; Countries: new export products: 1,087. In a long list the AUC can hardly move, so there the hits in the top 10 say more about the AI.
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
