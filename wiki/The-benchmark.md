# The benchmark

The exact definition is in [`docs/BENCHMARK.md`](https://github.com/keyur140/regional-opportunity-finder-kp26/blob/main/docs/BENCHMARK.md).

In short: a candidate is an activity where a place has RCA below 0.5 today. The label is 1 if its RCA is at least 1.0 five years later (average of the 4th and 5th year; Indian census: the next census). Methods rank the candidates; the primary score is AUC per place, averaged over places. Methods: random, relatedness density, logistic regression, random forest, gradient boosting, and a language model that may only use checked numbers with names hidden.

![How the history test works](https://raw.githubusercontent.com/keyur140/regional-opportunity-finder-kp26/main/docs/img/history_test.png)

| Code | Method |
|---|---|
| R | random order (floor) |
| A | relatedness density (classic formula) |
| B1, B2 | logistic regression, random forest (extra baselines) |
| B | gradient boosting, tuned on past years only |
| C | language model re-ranks B's top 25 using checked numbers, names hidden |

For Indian census data the 'today' year is a census year and the answer is the next census.

Scores: exploratory scores by year are in section 7 of that page, the registered scores of every method are in section 8, and measured speed (seconds per AI answer, run times, the sealed run in numbers) is in section 9.
