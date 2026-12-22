# Comparison with the previous run

This run: `20261219T060431Z_real_7d8cc83b` (version 0.5.0, data: real)

This is the first recorded run with this data source, so there is nothing to compare yet.

## Things worth looking at

- employment_country: method B_ml is barely better than random (AUC 0.465 vs 0.549). Check the data for this group.
- employment_state: method A_density is barely better than random (AUC 0.561 vs 0.576). Check the data for this group.

## How improvement works here

The system records and compares every run and points to problems, but it never changes itself. Tuning methods on the history-test results would let them learn from the answers they are graded on, which inflates scores and breaks the preregistration. You decide every change; after the OSF registration each change goes into the deviations table, and the full history is in `outputs/run_history.jsonl`.
