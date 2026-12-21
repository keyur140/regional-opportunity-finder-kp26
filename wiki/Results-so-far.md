# Results so far

## Registered test (19 December 2026)

**25 registered comparisons: 4 supported, 13 not supported, 6 uninformative, 2 not testable.** Full report: [RESULTS.md](https://github.com/keyur140/regional-opportunity-finder-kp26/blob/main/docs/RESULTS.md).

| Question | Countries: new export products | Indian talukas: jobs | Indian districts: jobs | Indian states: jobs | Countries: jobs |
|---|---|---|---|---|---|
| **H1** Machine learning (B) beats the classic formula (A) | **supported**: 0.756 against 0.691 | **supported**: 0.683 against 0.675 | not supported: 0.656 against 0.661 | uninformative | uninformative |
| **H2** The AI (C) beats machine learning (B) | not supported: 0.755 against 0.756 | not supported, the AI is clearly lower: 0.665 (Qwen) and 0.667 (Llama) against 0.683 | not supported, the AI is clearly lower: 0.631 and 0.633 against 0.656 | uninformative | uninformative |
| **H3** The AI (C) beats the classic formula (A) | **supported**: 0.755 against 0.691 | not supported, the AI is clearly lower: 0.665 and 0.667 against 0.675 | not supported, the AI is clearly lower: 0.631 and 0.633 against 0.661 | not supported: 0.648 and 0.629 against 0.561, no clear difference | not testable: only 2 countries have a score |

- The numbers are mean AUC per place: 0.5 is guessing, 1.0 is perfect. H2 and H3 are tested for each AI model separately.
- **Uninformative:** machine learning failed one known-answer check in that data group, so by the plan (section 4.8) its tests there are reported but give no answer. 76 of 78 checks passed.
- The AI starts from machine learning's order and re-ranks only the top 25. Its win over the classic formula for exports (H3) comes with no gain over machine learning (H2).

![Score of every method in the registered test year](https://raw.githubusercontent.com/keyur140/regional-opportunity-finder-kp26/main/docs/img/results_scores.png)

![Each registered hypothesis with its 95% range](https://raw.githubusercontent.com/keyur140/regional-opportunity-finder-kp26/main/docs/img/results_hypotheses.png)

Tables: `results/registered/` (CC BY 4.0) and `results/registered_india_nc/` (CC BY-NC-SA 4.0). Every score of every method: `docs/BENCHMARK.md`, section 8. Measured speed: section 9.

## Exploratory run on early years (2 November 2026, before registration)

Countries, 'today' years 2002 to 2009. Not the registered result.

| Fact | Value |
|---|---|
| Machine learning (B) against relatedness (A), 2007 to 2009 | mean AUC 0.729 against 0.671 |
| Difference | +0.057, 95% range 0.046 to 0.068, 222 countries |
| Known-answer checks | 43 of 43 passed |

![AUC by year](https://raw.githubusercontent.com/keyur140/regional-opportunity-finder-kp26/main/docs/img/countries_auc_by_year.png)

Tables: `results/exploratory_countries/`. Year-by-year scores: `docs/BENCHMARK.md`, section 7.

![B against A on three scores](https://raw.githubusercontent.com/keyur140/regional-opportunity-finder-kp26/main/docs/img/countries_pooled_comparison.png)

![Top-10 suggestions that came true](https://raw.githubusercontent.com/keyur140/regional-opportunity-finder-kp26/main/docs/img/countries_topk_by_year.png)
