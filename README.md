# Sealed run on GitHub: progress

Plan: https://doi.org/10.17605/OSF.IO/CSDQ5 · workflow `.github/workflows/sealed-run.yml` · bookkeeping `tools/sealed_state.py`.
Answers: `llm_cache.jsonl` (round 1) and `answers/` (one file per lane job; one answer per AI task, sorted by key). The final run reads all of them.

**Now:** phase 1 · **answers so far: 7,097** (llama3.1:8b: 2,873, qwen2.5:7b-instruct: 4,224) · updated 2026-12-16T01:22:43+00:00 UTC

## Lanes (at most 15 jobs at once)

| Phase | Lane | Model | State | Jobs | Answers added | Last job ended (UTC) | Last decision |
|---|---|---|---|---|---|---|---|
| 1 | qwen:0 | qwen2.5:7b-instruct | running | 2 | 498 | 2026-12-15T20:02:32+00:00 | time budget used, 233 new answers: next job goes on |
| 1 | qwen:1 | qwen2.5:7b-instruct | running | 1 | 173 | 2026-12-15T14:40:47+00:00 | time budget used, 173 new answers: next job goes on |
| 1 | qwen:2 | qwen2.5:7b-instruct | running | 2 | 495 | 2026-12-15T20:01:05+00:00 | time budget used, 243 new answers: next job goes on |
| 1 | qwen:3 | qwen2.5:7b-instruct | running | 2 | 296 | 2026-12-15T20:02:58+00:00 | time budget used, 205 new answers: next job goes on |
| 1 | qwen:4 | qwen2.5:7b-instruct | running | 2 | 212 | 2026-12-15T20:05:04+00:00 | time budget used, 90 new answers: next job goes on |
| 1 | qwen:5 | qwen2.5:7b-instruct | running | 3 | 553 | 2026-12-16T01:22:43+00:00 | time budget used, 194 new answers: next job goes on |
| 1 | qwen:6 | qwen2.5:7b-instruct | running | 1 | 91 | 2026-12-15T22:58:26+00:00 | time budget used, 91 new answers: next job goes on |
| 1 | qwen:7 | qwen2.5:7b-instruct | running | 1 | 155 | 2026-12-15T14:41:27+00:00 | time budget used, 155 new answers: next job goes on |
| 1 | qwen:8 | qwen2.5:7b-instruct | running | 1 | 154 | 2026-12-15T21:56:34+00:00 | time budget used, 154 new answers: next job goes on |
| 1 | llama:0 | llama3.1:8b | running | 2 | 307 | 2026-12-15T20:11:08+00:00 | time budget used, 99 new answers: next job goes on |
| 1 | llama:1 | llama3.1:8b | running | 2 | 360 | 2026-12-15T20:02:18+00:00 | time budget used, 242 new answers: next job goes on |
| 1 | llama:2 | llama3.1:8b | running | 2 | 367 | 2026-12-15T20:04:23+00:00 | time budget used, 199 new answers: next job goes on |
| 1 | llama:3 | llama3.1:8b | running | 2 | 459 | 2026-12-15T20:04:59+00:00 | time budget used, 270 new answers: next job goes on |
| 1 | llama:4 | llama3.1:8b | running | 2 | 337 | 2026-12-15T20:06:27+00:00 | time budget used, 169 new answers: next job goes on |
| 1 | llama:5 | llama3.1:8b | running | 2 | 267 | 2026-12-15T20:38:26+00:00 | time budget used, 131 new answers: next job goes on |

## Round mode (before lanes)

| Phase | Round | Finished (UTC) | Jobs | Finished jobs | New answers | Next |
|---|---|---|---|---|---|---|
| 1 | 1 | 2026-12-15T09:22:05+00:00 | 17 | 0 | 1031 | run  |
