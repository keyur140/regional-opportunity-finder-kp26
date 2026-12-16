# Sealed run on GitHub: progress

Plan: https://doi.org/10.17605/OSF.IO/CSDQ5 · workflow `.github/workflows/sealed-run.yml` · bookkeeping `tools/sealed_state.py`.
Answers: `llm_cache.jsonl` (round 1) and `answers/` (one file per lane job; one answer per AI task, sorted by key). The final run reads all of them.

**Now:** phase 1 · **answers so far: 12,012** (llama3.1:8b: 5,108, qwen2.5:7b-instruct: 6,904) · updated 2026-12-16T14:31:23+00:00 UTC

## Lanes (at most 15 jobs at once)

| Phase | Lane | Model | State | Jobs | Answers added | Last job ended (UTC) | Last decision |
|---|---|---|---|---|---|---|---|
| 1 | qwen:0 | qwen2.5:7b-instruct | running | 5 | 1,051 | 2026-12-16T12:23:11+00:00 | time budget used, 197 new answers: next job goes on |
| 1 | qwen:1 | qwen2.5:7b-instruct | running | 3 | 527 | 2026-12-16T11:30:20+00:00 | time budget used, 197 new answers: next job goes on |
| 1 | qwen:2 | qwen2.5:7b-instruct | running | 5 | 872 | 2026-12-16T12:20:37+00:00 | time budget used, 154 new answers: next job goes on |
| 1 | qwen:3 | qwen2.5:7b-instruct | running | 4 | 503 | 2026-12-16T07:01:41+00:00 | time budget used, 116 new answers: next job goes on |
| 1 | qwen:4 | qwen2.5:7b-instruct | running | 5 | 563 | 2026-12-16T12:51:24+00:00 | time budget used, 169 new answers: next job goes on |
| 1 | qwen:5 | qwen2.5:7b-instruct | running | 5 | 904 | 2026-12-16T12:11:48+00:00 | time budget used, 195 new answers: next job goes on |
| 1 | qwen:6 | qwen2.5:7b-instruct | running | 2 | 182 | 2026-12-16T06:20:01+00:00 | time budget used, 91 new answers: next job goes on |
| 1 | qwen:7 | qwen2.5:7b-instruct | running | 3 | 520 | 2026-12-16T10:59:23+00:00 | time budget used, 92 new answers: next job goes on |
| 1 | qwen:8 | qwen2.5:7b-instruct | running | 3 | 444 | 2026-12-16T12:08:46+00:00 | time budget used, 91 new answers: next job goes on |
| 1 | llama:0 | llama3.1:8b | running | 4 | 572 | 2026-12-16T09:39:21+00:00 | time budget used, 166 new answers: next job goes on |
| 1 | llama:1 | llama3.1:8b | running | 5 | 839 | 2026-12-16T12:21:34+00:00 | time budget used, 212 new answers: next job goes on |
| 1 | llama:2 | llama3.1:8b | running | 5 | 888 | 2026-12-16T12:28:22+00:00 | time budget used, 210 new answers: next job goes on |
| 1 | llama:3 | llama3.1:8b | running | 5 | 1,076 | 2026-12-16T14:31:23+00:00 | time budget used, 157 new answers: next job goes on |
| 1 | llama:4 | llama3.1:8b | running | 4 | 604 | 2026-12-16T09:38:16+00:00 | time budget used, 168 new answers: next job goes on |
| 1 | llama:5 | llama3.1:8b | running | 4 | 626 | 2026-12-16T12:08:54+00:00 | time budget used, 261 new answers: next job goes on |

## Round mode (before lanes)

| Phase | Round | Finished (UTC) | Jobs | Finished jobs | New answers | Next |
|---|---|---|---|---|---|---|
| 1 | 1 | 2026-12-15T09:22:05+00:00 | 17 | 0 | 1031 | run  |
