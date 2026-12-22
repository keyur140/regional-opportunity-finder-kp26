# Comparison with the previous run

This run: `20261102T171906Z_real_7bd75ae9` (version 0.3.0, data: real)

Previous run with the same data source: `20261102T170352Z_real_fbdde3b6` (version 0.3.0)

## What changed

- The code changed (different code fingerprint).
- Setting `checks.planted_min_auc`: 0.7 → (none)
- Setting `checks.planted_min_share`: (none) → 0.8
- Setting `checks.planted_oracle_auc`: (none) → 0.85

## How the scores moved (AUC, main year 2015)

| group | method | previous | now | change |
|---|---|---|---|---|

If code, settings, data and policy are all the same, every change should be 0.0000 (the runs are deterministic).

## Things worth looking at

- No language model was connected, so method C and its hypotheses were not tested in this run.
- Manifest warning: Safety policy is PROVISIONAL: confirm the level 2 lists and sources before the real-data run.
- Manifest warning: No LLM configured (llm.provider: none); method C and AI-written text are skipped.

## How improvement works here

The system records and compares every run and points to problems, but it never changes itself. Tuning methods on the history-test results would let them learn from the answers they are graded on, which inflates scores and breaks the preregistration. You decide every change; after the OSF registration each change goes into the deviations table, and the full history is in `outputs/run_history.jsonl`.
