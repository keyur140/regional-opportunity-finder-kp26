# Results so far

## Registered test (19 December 2026)

**25 registered comparisons: 4 supported, 13 not supported, 6 uninformative, 2 not testable.** Full report: [RESULTS.md](https://github.com/keyur140/regional-opportunity-finder-kp26/blob/main/docs/RESULTS.md).

| Data group | H1: does machine learning beat the classic formula? | H2: does the AI beat machine learning? | H3: does the AI beat the classic formula? |
|---|---|---|---|
| Countries: new export products | **Yes**: 0.756 against 0.691 | No clear difference: 0.755 against 0.756 | **Yes**: 0.755 against 0.691 |
| Indian talukas: new industries by jobs | **Yes**: 0.683 against 0.675 | No, clearly lower: 0.665 (Qwen) and 0.667 (Llama) against 0.683 | No, clearly lower: 0.665 (Qwen) and 0.667 (Llama) against 0.675 |
| Indian districts: new industries by jobs | No clear difference: 0.656 against 0.661 | No, clearly lower: 0.631 (Qwen) and 0.633 (Llama) against 0.656 | No, clearly lower: 0.631 (Qwen) and 0.633 (Llama) against 0.661 |
| Indian states: new industries by jobs | Uninformative | Uninformative | No clear difference: 0.648 (Qwen) and 0.629 (Llama) against 0.561 |
| Countries: new industries by jobs | Uninformative | Uninformative | Not testable: only 2 countries have a score |

- **Yes** means supported by the registered rule. The numbers are mean AUC per place: 0.5 is guessing, 1.0 is perfect. H2 and H3 are tested for each AI model separately.
- **Uninformative:** machine learning failed one known-answer check in that data group, so by the plan (section 4.8) its tests there are reported but give no answer. 76 of 78 checks passed.
- The AI starts from machine learning's order and re-ranks only the top 25. Its win over the classic formula for exports (H3) comes with no gain over machine learning (H2).
- The four "Yes" answers stay "Yes" when all products and industries with a sudden jump in the source data are left out ([DATA_BREAKS.md](https://github.com/keyur140/regional-opportunity-finder-kp26/blob/main/docs/DATA_BREAKS.md); done after the results were known, not part of the plan).
- **Do the classic formula and machine learning give the same short list?** For countries, mostly not: of the 5 best products of each method, 0.33 are on both lists on average, and 169 of 226 countries have none in common. For Indian districts and talukas it is 2.26 and 2.33 of 5. Of its 5 products, machine learning got 0.83 right on average, the classic formula 0.49 and random order 0.06 (counted on 22 December 2026, after the results were known; not part of the plan). Table and chart: [live page](https://keyur140.github.io/regional-opportunity-finder-kp26/#same-list). One line for each place: `results/top5_overlap/` and `results/top5_overlap_india_nc/` (CC BY-NC-SA 4.0).

![Score of every method in the registered test year](https://raw.githubusercontent.com/keyur140/regional-opportunity-finder-kp26/main/docs/img/results_scores.png)

![Each registered hypothesis with its 95% range](https://raw.githubusercontent.com/keyur140/regional-opportunity-finder-kp26/main/docs/img/results_hypotheses.png)

Tables: `results/registered/` (CC BY 4.0) and `results/registered_india_nc/` (CC BY-NC-SA 4.0). Every score of every method: `docs/BENCHMARK.md`, section 8. Measured speed: section 9.

## Robustness checks (plan, section 4.5)

Would the answers be the same if one choice of the study had been different? Three such choices were named in the plan: main year 2012 instead of 2015, only candidates with a strength below 0.25 instead of 0.5, and an outcome after 3 years instead of 5. These checks do not change the registered answers. Full report: [ROBUSTNESS.md](https://github.com/keyur140/regional-opportunity-finder-kp26/blob/main/docs/ROBUSTNESS.md). The numbers are differences in score (AUC).

<!-- robustness:start (written by tools/robustness.py report; do not edit by hand) -->
**22 of the 23 answers that could be judged both times are the same as in the registered test.** Changed:

- Candidates below 0.25, Indian talukas: new industries by jobs (census), H1 (B machine learning against A classic): no clear difference, +0.004 (+0.001 to +0.007), Holm p = 0.63. Registered test: yes, +0.008.

| Data group | H1: does machine learning beat the classic formula? | H2: does the AI beat machine learning? | H3: does the AI beat the classic formula? |
|---|---|---|---|
| Countries: new export products | Registered test: **Yes** (+0.065)<br/>Checks: **Yes** in all 3 (+0.053 to +0.092) | Registered test: No clear difference (0.000)<br/>Checks: No clear difference in all 6 (0.000) | Registered test: **Yes** (+0.065)<br/>Checks: **Yes** in all 6 (+0.053 to +0.092) |
| Indian talukas: new industries by jobs (census) | Registered test: **Yes** (+0.008)<br/>Check: No clear difference (+0.004) | Registered test: No, clearly lower (-0.018 to -0.016)<br/>Check: AI answers still running | Registered test: No, clearly lower (-0.010 to -0.008)<br/>Check: AI answers still running |
| Indian districts: new industries by jobs (census) | Registered test: No clear difference (-0.005)<br/>Check: No clear difference (-0.004) | Registered test: No, clearly lower (-0.025 to -0.022)<br/>Check: No, clearly lower in both (-0.049 to -0.041) | Registered test: No, clearly lower (-0.030 to -0.028)<br/>Check: No, clearly lower in both (-0.053 to -0.045) |
| Indian states: new industries by jobs (census) | Registered test: Uninformative<br/>Check: No clear difference (+0.057) | Registered test: Uninformative<br/>Check: No clear difference in both (-0.028 to -0.005) | Registered test: No clear difference (+0.069 to +0.087)<br/>Check: No clear difference in both (+0.030 to +0.052) |
| Countries: new industries by jobs (ILOSTAT) | Registered test: Uninformative<br/>Checks: Not testable in 1 of 3; Uninformative in 2 of 3 | Registered test: Uninformative<br/>Checks: Not testable in 2 of 6; Uninformative in 4 of 6 | Registered test: Not testable<br/>Checks: Not usable (error in the source data) in 2 of 6; Uninformative in 4 of 6 |

- In brackets: the difference in mean AUC, and the smallest and the largest one where there are several. Country groups have three checks; census data has only the check with stricter candidates, because there is no 2012 census and no answer after 3 years. For H2 and H3 each AI model counts as its own comparison.
- "Not usable (error in the source data)": explained in [DATA_BREAKS.md](https://github.com/keyur140/regional-opportunity-finder-kp26/blob/main/docs/DATA_BREAKS.md). It touches no registered answer.
- "AI answers still running": Qwen and Llama are still working on these checks; this table is updated when they are done.
<!-- robustness:end -->

![Registered test and robustness checks](https://raw.githubusercontent.com/keyur140/regional-opportunity-finder-kp26/main/docs/img/robustness.png)

## Exploratory run on early years (2 November 2026, before registration)

Not the registered result. Countries, 'today' years 2002 to 2009:

| Fact | Value |
|---|---|
| Machine learning (B) against relatedness (A), 2007 to 2009 | mean AUC 0.729 against 0.671 |
| Difference | +0.057, 95% range 0.046 to 0.068, 222 countries |
| Known-answer checks | 43 of 43 passed |

![AUC by year](https://raw.githubusercontent.com/keyur140/regional-opportunity-finder-kp26/main/docs/img/countries_auc_by_year.png)

For Indian places, the 'today' year 1998 showed no clear difference in AUC between the two: districts 0.618 for machine learning against 0.615 for the formula, talukas 0.664 against 0.664, states 0.527 against 0.558.

Tables: `results/exploratory_countries/` and `results/exploratory_india_nc/` (CC BY-NC-SA 4.0). Year-by-year scores: `docs/BENCHMARK.md`, section 7. All files of the run: branch [`exploratory-run`](https://github.com/keyur140/regional-opportunity-finder-kp26/tree/exploratory-run).

![B against A on three scores](https://raw.githubusercontent.com/keyur140/regional-opportunity-finder-kp26/main/docs/img/countries_pooled_comparison.png)

![Top-10 suggestions that came true](https://raw.githubusercontent.com/keyur140/regional-opportunity-finder-kp26/main/docs/img/countries_topk_by_year.png)
