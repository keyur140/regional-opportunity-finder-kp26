# Sealed run on GitHub: progress

Plan: https://doi.org/10.17605/OSF.IO/CSDQ5 · workflow `.github/workflows/sealed-run.yml` · bookkeeping `tools/sealed_state.py`.
Answers: `llm_cache.jsonl` (round 1) and `answers/` (one file per lane job; one answer per AI task, sorted by key). The final run reads all of them.

**Now:** phase 2 · **answers so far: 24,506** (llama3.1:8b: 6,825, qwen2.5:7b-instruct: 17,681) · updated 2026-12-18T21:29:48+00:00 UTC

## Lanes (at most 15 jobs at once)

| Phase | Lane | Model | State | Jobs | Answers added | Last job ended (UTC) | Last decision |
|---|---|---|---|---|---|---|---|
| 1 | qwen:0 | qwen2.5:7b-instruct | done | 9 | 1,375 | 2026-12-17T09:17:43+00:00 | done: full pass, every task of this lane has an answer |
| 1 | qwen:1 | qwen2.5:7b-instruct | done | 9 | 1,482 | 2026-12-17T20:07:23+00:00 | done: full pass, every task of this lane has an answer |
| 1 | qwen:2 | qwen2.5:7b-instruct | done | 9 | 1,408 | 2026-12-17T08:03:43+00:00 | done: full pass, every task of this lane has an answer |
| 1 | qwen:3 | qwen2.5:7b-instruct | done | 11 | 1,443 | 2026-12-17T23:49:39+00:00 | done: full pass, every task of this lane has an answer |
| 1 | qwen:4 | qwen2.5:7b-instruct | done | 11 | 1,436 | 2026-12-17T20:56:44+00:00 | done: full pass, every task of this lane has an answer |
| 1 | qwen:5 | qwen2.5:7b-instruct | done | 8 | 1,459 | 2026-12-17T03:18:38+00:00 | done: full pass, every task of this lane has an answer |
| 1 | qwen:6 | qwen2.5:7b-instruct | done | 9 | 1,238 | 2026-12-18T11:53:22+00:00 | done: full pass, every task of this lane has an answer; every phase-1 lane is done: phase 2 (written plans) starts |
| 1 | qwen:7 | qwen2.5:7b-instruct | done | 9 | 1,407 | 2026-12-17T16:11:59+00:00 | done: full pass, every task of this lane has an answer |
| 1 | qwen:8 | qwen2.5:7b-instruct | done | 10 | 1,458 | 2026-12-18T01:25:24+00:00 | done: full pass, every task of this lane has an answer |
| 1 | llama:0 | llama3.1:8b | done | 7 | 1,088 | 2026-12-17T02:56:32+00:00 | done: full pass, every task of this lane has an answer |
| 1 | llama:1 | llama3.1:8b | done | 7 | 1,136 | 2026-12-16T21:41:23+00:00 | done: full pass, every task of this lane has an answer |
| 1 | llama:2 | llama3.1:8b | done | 7 | 1,104 | 2026-12-17T00:14:38+00:00 | done: full pass, every task of this lane has an answer |
| 1 | llama:3 | llama3.1:8b | done | 6 | 1,095 | 2026-12-16T17:03:21+00:00 | done: full pass, every task of this lane has an answer |
| 1 | llama:4 | llama3.1:8b | done | 7 | 1,064 | 2026-12-17T07:47:29+00:00 | done: full pass, every task of this lane has an answer |
| 1 | llama:5 | llama3.1:8b | done | 9 | 1,151 | 2026-12-17T10:43:39+00:00 | done: full pass, every task of this lane has an answer |
| 2 | qwen:0 | qwen2.5:7b-instruct | running | 5 | 254 | 2026-12-18T20:24:08+00:00 | full pass, but other lanes added answers meanwhile: one more pass |
| 2 | qwen:1 | qwen2.5:7b-instruct | running | 3 | 266 | 2026-12-18T20:53:42+00:00 | full pass, but other lanes added answers meanwhile: one more pass |
| 2 | qwen:2 | qwen2.5:7b-instruct | running | 5 | 243 | 2026-12-18T21:25:06+00:00 | full pass, but other lanes added answers meanwhile: one more pass |
| 2 | qwen:3 | qwen2.5:7b-instruct | running | 5 | 264 | 2026-12-18T21:15:20+00:00 | full pass, but other lanes added answers meanwhile: one more pass |
| 2 | qwen:4 | qwen2.5:7b-instruct | running | 4 | 249 | 2026-12-18T20:40:28+00:00 | full pass, but other lanes added answers meanwhile: one more pass |
| 2 | qwen:5 | qwen2.5:7b-instruct | running | 5 | 298 | 2026-12-18T21:00:05+00:00 | full pass, but other lanes added answers meanwhile: one more pass |
| 2 | qwen:6 | qwen2.5:7b-instruct | running | 5 | 266 | 2026-12-18T20:46:01+00:00 | full pass, but other lanes added answers meanwhile: one more pass |
| 2 | qwen:7 | qwen2.5:7b-instruct | running | 4 | 280 | 2026-12-18T21:20:47+00:00 | full pass, but other lanes added answers meanwhile: one more pass |
| 2 | qwen:8 | qwen2.5:7b-instruct | running | 6 | 279 | 2026-12-18T21:16:05+00:00 | full pass, but other lanes added answers meanwhile: one more pass |
| 2 | qwen:9 | qwen2.5:7b-instruct | running | 4 | 259 | 2026-12-18T20:43:04+00:00 | full pass, but other lanes added answers meanwhile: one more pass |
| 2 | qwen:10 | qwen2.5:7b-instruct | running | 4 | 273 | 2026-12-18T21:29:48+00:00 | full pass, but other lanes added answers meanwhile: one more pass |
| 2 | qwen:11 | qwen2.5:7b-instruct | running | 2 | 272 | 2026-12-18T20:28:36+00:00 | full pass, but other lanes added answers meanwhile: one more pass |
| 2 | qwen:12 | qwen2.5:7b-instruct | running | 4 | 261 | 2026-12-18T20:35:52+00:00 | full pass, but other lanes added answers meanwhile: one more pass |
| 2 | qwen:13 | qwen2.5:7b-instruct | running | 4 | 275 | 2026-12-18T21:29:06+00:00 | full pass, but other lanes added answers meanwhile: one more pass |
| 2 | qwen:14 | qwen2.5:7b-instruct | running | 3 | 270 | 2026-12-18T20:19:01+00:00 | full pass, but other lanes added answers meanwhile: one more pass |

## Round mode (before lanes)

| Phase | Round | Finished (UTC) | Jobs | Finished jobs | New answers | Next |
|---|---|---|---|---|---|---|
| 1 | 1 | 2026-12-15T09:22:05+00:00 | 17 | 0 | 1031 | run  |
