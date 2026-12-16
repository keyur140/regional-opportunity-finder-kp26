# Sealed run on GitHub: progress

Plan: https://doi.org/10.17605/OSF.IO/CSDQ5 · workflow `.github/workflows/sealed-run.yml` · bookkeeping `tools/sealed_state.py`.
Answers: `llm_cache.jsonl` (round 1) and `answers/` (one file per lane job; one answer per AI task, sorted by key). The final run reads all of them.

**Now:** phase 1 · **answers so far: 14,788** (llama3.1:8b: 6,133, qwen2.5:7b-instruct: 8,655) · updated 2026-12-16T22:24:41+00:00 UTC

## Lanes (at most 15 jobs at once)

| Phase | Lane | Model | State | Jobs | Answers added | Last job ended (UTC) | Last decision |
|---|---|---|---|---|---|---|---|
| 1 | qwen:0 | qwen2.5:7b-instruct | running | 6 | 1,139 | 2026-12-16T18:10:03+00:00 | time budget used, 88 new answers: next job goes on |
| 1 | qwen:1 | qwen2.5:7b-instruct | running | 4 | 675 | 2026-12-16T17:22:18+00:00 | time budget used, 148 new answers: next job goes on |
| 1 | qwen:2 | qwen2.5:7b-instruct | running | 6 | 1,080 | 2026-12-16T17:45:41+00:00 | time budget used, 208 new answers: next job goes on |
| 1 | qwen:3 | qwen2.5:7b-instruct | running | 6 | 746 | 2026-12-16T21:39:59+00:00 | time budget used, 153 new answers: next job goes on |
| 1 | qwen:4 | qwen2.5:7b-instruct | running | 6 | 746 | 2026-12-16T20:16:39+00:00 | time budget used, 183 new answers: next job goes on |
| 1 | qwen:5 | qwen2.5:7b-instruct | running | 6 | 1,072 | 2026-12-16T17:42:14+00:00 | time budget used, 168 new answers: next job goes on |
| 1 | qwen:6 | qwen2.5:7b-instruct | running | 2 | 182 | 2026-12-16T06:20:01+00:00 | time budget used, 91 new answers: next job goes on |
| 1 | qwen:7 | qwen2.5:7b-instruct | running | 4 | 672 | 2026-12-16T17:04:04+00:00 | time budget used, 152 new answers: next job goes on |
| 1 | qwen:8 | qwen2.5:7b-instruct | running | 4 | 598 | 2026-12-16T17:40:28+00:00 | time budget used, 154 new answers: next job goes on |
| 1 | llama:0 | llama3.1:8b | running | 6 | 882 | 2026-12-16T22:24:41+00:00 | time budget used, 212 new answers: next job goes on |
| 1 | llama:1 | llama3.1:8b | done | 7 | 1,136 | 2026-12-16T21:41:23+00:00 | done: full pass, every task of this lane has an answer |
| 1 | llama:2 | llama3.1:8b | running | 6 | 1,053 | 2026-12-16T19:57:32+00:00 | time budget used, 165 new answers: next job goes on |
| 1 | llama:3 | llama3.1:8b | done | 6 | 1,095 | 2026-12-16T17:03:21+00:00 | done: full pass, every task of this lane has an answer |
| 1 | llama:4 | llama3.1:8b | running | 5 | 805 | 2026-12-16T14:58:20+00:00 | time budget used, 201 new answers: next job goes on |
| 1 | llama:5 | llama3.1:8b | running | 5 | 794 | 2026-12-16T17:42:58+00:00 | time budget used, 168 new answers: next job goes on |

## Round mode (before lanes)

| Phase | Round | Finished (UTC) | Jobs | Finished jobs | New answers | Next |
|---|---|---|---|---|---|---|
| 1 | 1 | 2026-12-15T09:22:05+00:00 | 17 | 0 | 1031 | run  |
