# Comparison with the previous run

This run: `20261214T051044Z_synthetic_1156001c` (version 0.4.1, data: synthetic)

This is the first recorded run with this data source, so there is nothing to compare yet.

## Things worth looking at

- No language model was connected, so method C and its hypotheses were not tested in this run.
- This is a demo run on synthetic data. Run with data.source: real for study results.
- Manifest warning: Safety policy is PROVISIONAL: confirm the level 2 lists and sources before the real-data run.
- Manifest warning: No LLM configured (llm.provider: none); method C and AI-written text are skipped.

## How improvement works here

The system records and compares every run and points to problems, but it never changes itself. Tuning methods on the history-test results would let them learn from the answers they are graded on, which inflates scores and breaks the preregistration. You decide every change; after the OSF registration each change goes into the deviations table, and the full history is in `outputs/run_history.jsonl`.
