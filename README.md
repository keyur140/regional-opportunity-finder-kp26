# Sealed run on GitHub: progress

Plan: https://doi.org/10.17605/OSF.IO/CSDQ5 · workflow `.github/workflows/sealed-run.yml` · bookkeeping `tools/sealed_state.py`.
Answers: `llm_cache.jsonl` (round 1) and `answers/` (one file per lane job; one answer per AI task, sorted by key). The final run reads all of them.

**Now:** phase 1 · **answers so far: 4,695** (llama3.1:8b: 1,595, qwen2.5:7b-instruct: 3,100) · updated 2026-12-15T20:04:23+00:00 UTC

## Lanes (at most 15 jobs at once)

| Phase | Lane | Model | State | Jobs | Answers added | Last job ended (UTC) | Last decision |
|---|---|---|---|---|---|---|---|
| 1 | qwen:0 | qwen2.5:7b-instruct | running | 2 | 498 | 2026-12-15T20:02:32+00:00 | time budget used, 233 new answers: next job goes on |
| 1 | qwen:1 | qwen2.5:7b-instruct | running | 1 | 173 | 2026-12-15T14:40:47+00:00 | time budget used, 173 new answers: next job goes on |
| 1 | qwen:2 | qwen2.5:7b-instruct | running | 2 | 495 | 2026-12-15T20:01:05+00:00 | time budget used, 243 new answers: next job goes on |
| 1 | qwen:3 | qwen2.5:7b-instruct | running | 2 | 296 | 2026-12-15T20:02:58+00:00 | time budget used, 205 new answers: next job goes on |
| 1 | qwen:4 | qwen2.5:7b-instruct | running | 1 | 122 | 2026-12-15T14:41:53+00:00 | time budget used, 122 new answers: next job goes on |
| 1 | qwen:5 | qwen2.5:7b-instruct | running | 2 | 359 | 2026-12-15T20:00:50+00:00 | time budget used, 266 new answers: next job goes on |
| 1 | qwen:6 | qwen2.5:7b-instruct | running | 0 | 0 |  |  |
| 1 | qwen:7 | qwen2.5:7b-instruct | running | 1 | 155 | 2026-12-15T14:41:27+00:00 | time budget used, 155 new answers: next job goes on |
| 1 | qwen:8 | qwen2.5:7b-instruct | running | 0 | 0 |  |  |
| 1 | llama:0 | llama3.1:8b | running | 1 | 208 | 2026-12-15T14:43:32+00:00 | time budget used, 208 new answers: next job goes on |
| 1 | llama:1 | llama3.1:8b | running | 2 | 360 | 2026-12-15T20:02:18+00:00 | time budget used, 242 new answers: next job goes on |
| 1 | llama:2 | llama3.1:8b | running | 2 | 367 | 2026-12-15T20:04:23+00:00 | time budget used, 199 new answers: next job goes on |
| 1 | llama:3 | llama3.1:8b | running | 1 | 189 | 2026-12-15T14:42:40+00:00 | time budget used, 189 new answers: next job goes on |
| 1 | llama:4 | llama3.1:8b | running | 1 | 168 | 2026-12-15T14:42:55+00:00 | time budget used, 168 new answers: next job goes on |
| 1 | llama:5 | llama3.1:8b | running | 1 | 136 | 2026-12-15T14:45:55+00:00 | time budget used, 136 new answers: next job goes on |

## Round mode (before lanes)

| Phase | Round | Finished (UTC) | Jobs | Finished jobs | New answers | Next |
|---|---|---|---|---|---|---|
| 1 | 1 | 2026-12-15T09:22:05+00:00 | 17 | 0 | 1031 | run  |
