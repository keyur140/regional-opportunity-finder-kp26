# Sealed run on GitHub: progress

Plan: https://doi.org/10.17605/OSF.IO/CSDQ5 · workflow `.github/workflows/sealed-run.yml` · bookkeeping `tools/sealed_state.py`.
Answers: `llm_cache.jsonl` (round 1) and `answers/` (one file per lane job; one answer per AI task, sorted by key). The final run reads all of them.

**Now:** phase 2 · **answers so far: 24,533** (llama3.1:8b: 6,825, qwen2.5:7b-instruct: 17,708) · updated 2026-12-19T02:18:40+00:00 UTC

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
| 2 | qwen:0 | qwen2.5:7b-instruct | running | 9 | 257 | 2026-12-19T02:00:39+00:00 | full pass, but other lanes added answers meanwhile: one more pass |
| 2 | qwen:1 | qwen2.5:7b-instruct | running | 7 | 268 | 2026-12-19T01:32:05+00:00 | done: full pass, every task of this lane has an answer |
| 2 | qwen:2 | qwen2.5:7b-instruct | running | 9 | 244 | 2026-12-19T02:18:40+00:00 | full pass, but other lanes added answers meanwhile: one more pass |
| 2 | qwen:3 | qwen2.5:7b-instruct | running | 9 | 264 | 2026-12-19T01:57:21+00:00 | full pass, but other lanes added answers meanwhile: one more pass |
| 2 | qwen:4 | qwen2.5:7b-instruct | running | 9 | 251 | 2026-12-19T02:04:51+00:00 | full pass, but other lanes added answers meanwhile: one more pass |
| 2 | qwen:5 | qwen2.5:7b-instruct | running | 9 | 298 | 2026-12-19T02:00:04+00:00 | full pass, but other lanes added answers meanwhile: one more pass |
| 2 | qwen:6 | qwen2.5:7b-instruct | running | 10 | 266 | 2026-12-19T02:09:23+00:00 | full pass, but other lanes added answers meanwhile: one more pass |
| 2 | qwen:7 | qwen2.5:7b-instruct | running | 8 | 282 | 2026-12-19T02:17:42+00:00 | full pass, but other lanes added answers meanwhile: one more pass |
| 2 | qwen:8 | qwen2.5:7b-instruct | running | 10 | 279 | 2026-12-19T01:29:03+00:00 | done: full pass, every task of this lane has an answer |
| 2 | qwen:9 | qwen2.5:7b-instruct | running | 8 | 262 | 2026-12-19T01:21:46+00:00 | full pass, but other lanes added answers meanwhile: one more pass |
| 2 | qwen:10 | qwen2.5:7b-instruct | running | 9 | 277 | 2026-12-19T02:17:26+00:00 | full pass, but other lanes added answers meanwhile: one more pass |
| 2 | qwen:11 | qwen2.5:7b-instruct | done | 7 | 277 | 2026-12-19T01:47:31+00:00 | done: full pass, every task of this lane has an answer |
| 2 | qwen:12 | qwen2.5:7b-instruct | running | 8 | 264 | 2026-12-19T01:07:08+00:00 | full pass, but other lanes added answers meanwhile: one more pass |
| 2 | qwen:13 | qwen2.5:7b-instruct | running | 8 | 275 | 2026-12-19T01:49:21+00:00 | full pass, but other lanes added answers meanwhile: one more pass |
| 2 | qwen:14 | qwen2.5:7b-instruct | running | 7 | 272 | 2026-12-19T01:27:59+00:00 | done: full pass, every task of this lane has an answer |

## Round mode (before lanes)

| Phase | Round | Finished (UTC) | Jobs | Finished jobs | New answers | Next |
|---|---|---|---|---|---|---|
| 1 | 1 | 2026-12-15T09:22:05+00:00 | 17 | 0 | 1031 | run  |
