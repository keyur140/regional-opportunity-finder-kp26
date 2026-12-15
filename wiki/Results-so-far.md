# Results so far

**Exploratory only. Not the registered result.** Countries, 'today' years 2002 to 2009.

| Fact | Value |
|---|---|
| Machine learning (B) against relatedness (A), 2007 to 2009 | mean AUC 0.729 against 0.671 |
| Difference | +0.057, 95% range 0.046 to 0.068, 222 countries |
| Known-answer checks | 43 of 43 passed |
| Language-model method (C) | running: the sealed run started on 15 December 2026 ([progress](https://github.com/keyur140/regional-opportunity-finder-kp26/tree/sealed-run-state)) |
| Registered test years | sealed; plan registered on OSF (doi:10.17605/OSF.IO/CSDQ5); the one run is in progress, no result exists yet |

![Key numbers](https://raw.githubusercontent.com/keyur140/regional-opportunity-finder-kp26/main/docs/img/key_numbers.png)

![AUC by year](https://raw.githubusercontent.com/keyur140/regional-opportunity-finder-kp26/main/docs/img/countries_auc_by_year.png)

Tables: `results/exploratory_countries/`. Year-by-year scores: `docs/BENCHMARK.md`, section 7. Registered scores will be in section 8; measured speed is in section 9.

![B against A on three scores](https://raw.githubusercontent.com/keyur140/regional-opportunity-finder-kp26/main/docs/img/countries_pooled_comparison.png)

![Top-10 suggestions that came true](https://raw.githubusercontent.com/keyur140/regional-opportunity-finder-kp26/main/docs/img/countries_topk_by_year.png)
