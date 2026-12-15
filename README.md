# Sealed run on GitHub: progress

Plan: https://doi.org/10.17605/OSF.IO/CSDQ5 · workflow `.github/workflows/sealed-run.yml` · bookkeeping `tools/sealed_state.py`.
Answers: `llm_cache.jsonl` (round 1) and `answers/` (one file per lane job; one answer per AI task, sorted by key). The final run reads all of them.

**Now:** phase 1 · **answers so far: 3,558** (llama3.1:8b: 1,154, qwen2.5:7b-instruct: 2,404) · updated 2026-12-15T20:00:50+00:00 UTC

## Lanes (at most 15 jobs at once)

| Phase | Lane | Model | State | Jobs | Answers added | Last job ended (UTC) | Last decision |
|---|---|---|---|---|---|---|---|
| 1 | qwen:0 | qwen2.5:7b-instruct | running | 1 | 265 | 2026-12-15T14:40:54+00:00 | time budget used, 265 new answers: next job goes on |
| 1 | qwen:1 | qwen2.5:7b-instruct | running | 1 | 173 | 2026-12-15T14:40:47+00:00 | time budget used, 173 new answers: next job goes on |
| 1 | qwen:2 | qwen2.5:7b-instruct | running | 1 | 252 | 2026-12-15T14:40:35+00:00 | time budget used, 252 new answers: next job goes on |
| 1 | qwen:3 | qwen2.5:7b-instruct | running | 1 | 91 | 2026-12-15T14:40:41+00:00 | time budget used, 91 new answers: next job goes on |
| 1 | qwen:4 | qwen2.5:7b-instruct | running | 1 | 122 | 2026-12-15T14:41:53+00:00 | time budget used, 122 new answers: next job goes on |
| 1 | qwen:5 | qwen2.5:7b-instruct | running | 2 | 359 | 2026-12-15T20:00:50+00:00 | time budget used, 266 new answers: next job goes on |
| 1 | qwen:6 | qwen2.5:7b-instruct | running | 0 | 0 |  |  |
| 1 | qwen:7 | qwen2.5:7b-instruct | running | 1 | 155 | 2026-12-15T14:41:27+00:00 | time budget used, 155 new answers: next job goes on |
| 1 | qwen:8 | qwen2.5:7b-instruct | running | 0 | 0 |  |  |
| 1 | llama:0 | llama3.1:8b | running | 1 | 208 | 2026-12-15T14:43:32+00:00 | time budget used, 208 new answers: next job goes on |
| 1 | llama:1 | llama3.1:8b | running | 1 | 118 | 2026-12-15T14:41:11+00:00 | time budget used, 118 new answers: next job goes on |
| 1 | llama:2 | llama3.1:8b | running | 1 | 168 | 2026-12-15T14:41:37+00:00 | time budget used, 168 new answers: next job goes on |
| 1 | llama:3 | llama3.1:8b | running | 1 | 189 | 2026-12-15T14:42:40+00:00 | time budget used, 189 new answers: next job goes on |
| 1 | llama:4 | llama3.1:8b | running | 1 | 168 | 2026-12-15T14:42:55+00:00 | time budget used, 168 new answers: next job goes on |
| 1 | llama:5 | llama3.1:8b | running | 1 | 136 | 2026-12-15T14:45:55+00:00 | time budget used, 136 new answers: next job goes on |

## Round mode (before lanes)

| Phase | Round | Finished (UTC) | Jobs | Finished jobs | New answers | Next |
|---|---|---|---|---|---|---|
| 1 | 1 | 2026-12-15T09:22:05+00:00 | 17 | 0 | 1031 | run  |
