# Sealed run on GitHub: progress

Plan: https://doi.org/10.17605/OSF.IO/CSDQ5 · workflow `.github/workflows/sealed-run.yml` · bookkeeping `tools/sealed_state.py`.
Answers: `llm_cache.jsonl` (round 1) and `answers/` (one file per lane job; one answer per AI task, sorted by key). The final run reads all of them.

**Now:** phase 1 · **answers so far: 10,158** (llama3.1:8b: 4,244, qwen2.5:7b-instruct: 5,914) · updated 2026-12-16T09:39:21+00:00 UTC

## Lanes (at most 15 jobs at once)

| Phase | Lane | Model | State | Jobs | Answers added | Last job ended (UTC) | Last decision |
|---|---|---|---|---|---|---|---|
| 1 | qwen:0 | qwen2.5:7b-instruct | running | 4 | 854 | 2026-12-16T06:53:43+00:00 | time budget used, 267 new answers: next job goes on |
| 1 | qwen:1 | qwen2.5:7b-instruct | running | 2 | 330 | 2026-12-16T01:43:08+00:00 | time budget used, 157 new answers: next job goes on |
| 1 | qwen:2 | qwen2.5:7b-instruct | running | 4 | 718 | 2026-12-16T06:46:56+00:00 | time budget used, 131 new answers: next job goes on |
| 1 | qwen:3 | qwen2.5:7b-instruct | running | 4 | 503 | 2026-12-16T07:01:41+00:00 | time budget used, 116 new answers: next job goes on |
| 1 | qwen:4 | qwen2.5:7b-instruct | running | 4 | 394 | 2026-12-16T07:01:10+00:00 | time budget used, 90 new answers: next job goes on |
| 1 | qwen:5 | qwen2.5:7b-instruct | running | 4 | 709 | 2026-12-16T06:42:12+00:00 | time budget used, 156 new answers: next job goes on |
| 1 | qwen:6 | qwen2.5:7b-instruct | running | 2 | 182 | 2026-12-16T06:20:01+00:00 | time budget used, 91 new answers: next job goes on |
| 1 | qwen:7 | qwen2.5:7b-instruct | running | 2 | 428 | 2026-12-16T01:42:35+00:00 | time budget used, 273 new answers: next job goes on |
| 1 | qwen:8 | qwen2.5:7b-instruct | running | 2 | 353 | 2026-12-16T06:11:53+00:00 | time budget used, 199 new answers: next job goes on |
| 1 | llama:0 | llama3.1:8b | running | 4 | 572 | 2026-12-16T09:39:21+00:00 | time budget used, 166 new answers: next job goes on |
| 1 | llama:1 | llama3.1:8b | running | 4 | 627 | 2026-12-16T06:49:48+00:00 | time budget used, 167 new answers: next job goes on |
| 1 | llama:2 | llama3.1:8b | running | 4 | 678 | 2026-12-16T07:00:11+00:00 | time budget used, 214 new answers: next job goes on |
| 1 | llama:3 | llama3.1:8b | running | 4 | 919 | 2026-12-16T07:32:19+00:00 | time budget used, 293 new answers: next job goes on |
| 1 | llama:4 | llama3.1:8b | running | 4 | 604 | 2026-12-16T09:38:16+00:00 | time budget used, 168 new answers: next job goes on |
| 1 | llama:5 | llama3.1:8b | running | 3 | 365 | 2026-12-16T02:13:49+00:00 | time budget used, 98 new answers: next job goes on |

## Round mode (before lanes)

| Phase | Round | Finished (UTC) | Jobs | Finished jobs | New answers | Next |
|---|---|---|---|---|---|---|
| 1 | 1 | 2026-12-15T09:22:05+00:00 | 17 | 0 | 1031 | run  |
