# The benchmark

The exact definition is in [`docs/BENCHMARK.md`](https://github.com/keyur140/regional-opportunity-finder-kp26/blob/main/docs/BENCHMARK.md).

In short: a candidate is an activity where a place has RCA below 0.5 today. The label is 1 if its RCA is at least 1.0 five years later. Methods rank the candidates; the primary score is AUC per place, averaged over places. Methods: random, relatedness density, logistic regression, random forest, gradient boosting, and a language model that may only use checked numbers with names hidden.
