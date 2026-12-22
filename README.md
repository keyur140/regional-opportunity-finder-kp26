# Every answer of the two AI models (registered run, Study 1)

**Author:** KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent) · ORCID https://orcid.org/0009-0008-5261-043X  
Affiliations: 1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; 2) KP26 Research Lab, London, UK  
*Conducted independently; not an official Brunel University London project.*

**The run is finished (19 December 2026).** The results are on branch `main`: [docs/RESULTS.md](https://github.com/keyur140/regional-opportunity-finder-kp26/blob/main/docs/RESULTS.md). The files of the run are on branch [`sealed-run-result`](https://github.com/keyur140/regional-opportunity-finder-kp26/tree/sealed-run-result). This branch keeps the bookkeeping: which machine job gave which answer, and when. How to use the saved answers: [REPRODUCE.md](https://github.com/keyur140/regional-opportunity-finder-kp26/blob/main/REPRODUCE.md), step 4.

Licence: the answers mix countries with Indian states, districts and talukas (Economic Census through SHRUG), so they are CC BY-NC-SA 4.0. Answers about Indian state exports use data of DGCI&S, Kolkata, which keeps the copyright: non-commercial use with credit only.

## The bookkeeping page as the workflow left it

Plan: https://doi.org/10.17605/OSF.IO/CSDQ5 · workflow `.github/workflows/sealed-run.yml` · bookkeeping `tools/sealed_state.py`.
Answers: `llm_cache.jsonl` (round 1) and `answers/` (one file per lane job; one answer per AI task, sorted by key). The final run reads all of them.

**Now:** final · **answers so far: 24,533** (llama3.1:8b: 6,825, qwen2.5:7b-instruct: 17,708) · updated 2026-12-19T03:54:17+00:00 UTC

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
| 2 | qwen:0 | qwen2.5:7b-instruct | done | 10 | 257 | 2026-12-19T02:52:34+00:00 | done: full pass, every task of this lane has an answer |
| 2 | qwen:1 | qwen2.5:7b-instruct | done | 8 | 268 | 2026-12-19T02:33:44+00:00 | done: full pass, every task of this lane has an answer |
| 2 | qwen:2 | qwen2.5:7b-instruct | done | 10 | 244 | 2026-12-19T03:26:35+00:00 | done: full pass, every task of this lane has an answer |
| 2 | qwen:3 | qwen2.5:7b-instruct | done | 10 | 264 | 2026-12-19T03:06:12+00:00 | done: full pass, every task of this lane has an answer |
| 2 | qwen:4 | qwen2.5:7b-instruct | done | 10 | 251 | 2026-12-19T03:13:37+00:00 | done: full pass, every task of this lane has an answer |
| 2 | qwen:5 | qwen2.5:7b-instruct | done | 10 | 298 | 2026-12-19T02:57:33+00:00 | done: full pass, every task of this lane has an answer |
| 2 | qwen:6 | qwen2.5:7b-instruct | done | 11 | 266 | 2026-12-19T03:14:10+00:00 | done: full pass, every task of this lane has an answer |
| 2 | qwen:7 | qwen2.5:7b-instruct | done | 9 | 282 | 2026-12-19T03:11:45+00:00 | done: full pass, every task of this lane has an answer |
| 2 | qwen:8 | qwen2.5:7b-instruct | done | 11 | 279 | 2026-12-19T02:45:08+00:00 | done: full pass, every task of this lane has an answer |
| 2 | qwen:9 | qwen2.5:7b-instruct | done | 10 | 262 | 2026-12-19T03:54:17+00:00 | done: full pass, every task of this lane has an answer; every phase-2 lane is done: the final run starts |
| 2 | qwen:10 | qwen2.5:7b-instruct | done | 10 | 277 | 2026-12-19T03:20:07+00:00 | done: full pass, every task of this lane has an answer |
| 2 | qwen:11 | qwen2.5:7b-instruct | done | 7 | 277 | 2026-12-19T01:47:31+00:00 | done: full pass, every task of this lane has an answer |
| 2 | qwen:12 | qwen2.5:7b-instruct | done | 10 | 264 | 2026-12-19T03:26:15+00:00 | done: full pass, every task of this lane has an answer |
| 2 | qwen:13 | qwen2.5:7b-instruct | done | 9 | 275 | 2026-12-19T02:54:48+00:00 | done: full pass, every task of this lane has an answer |
| 2 | qwen:14 | qwen2.5:7b-instruct | done | 8 | 272 | 2026-12-19T03:07:03+00:00 | done: full pass, every task of this lane has an answer |

## Round mode (before lanes)

| Phase | Round | Finished (UTC) | Jobs | Finished jobs | New answers | Next |
|---|---|---|---|---|---|---|
| 1 | 1 | 2026-12-15T09:22:05+00:00 | 17 | 0 | 1031 | run  |
