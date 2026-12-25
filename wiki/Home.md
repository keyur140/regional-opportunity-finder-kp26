# Regional Opportunity Finder

![Banner](https://capsule-render.vercel.app/api?type=waving&color=0:257DE0,50:00B894,100:F2A600&height=120&section=header&text=Regional%20Opportunity%20Finder&fontColor=ffffff&fontSize=34)

A KP26 Research Lab project by KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X).  
Affiliations: 1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; 2) KP26 Research Lab, London, UK.  
*Conducted independently; not an official Brunel University London project.*

[![Open the live page](https://img.shields.io/badge/LIVE%20PAGE-open%20the%20forecasts%2C%20track%20record%20and%20ledger-257DE0?style=for-the-badge)](https://keyur140.github.io/regional-opportunity-finder-kp26/)

**Live page:** <https://keyur140.github.io/regional-opportunity-finder-kp26/>

[![Preregistration](https://img.shields.io/badge/OSF%20preregistration-10.17605%2FOSF.IO%2FCSDQ5-2a9d8f)](https://doi.org/10.17605/OSF.IO/CSDQ5)
[![Results record](https://img.shields.io/badge/results%20record-10.5281%2Fzenodo.25602810-2a9d8f)](https://doi.org/10.5281/zenodo.25602810)
[![Zenodo DOI](https://zenodo.org/badge/1495845444.svg)](https://zenodo.org/badge/latestdoi/1495845444)
![Version](https://img.shields.io/badge/version-0.5.0-2a78d6)
[![Tests](https://github.com/keyur140/regional-opportunity-finder-kp26/actions/workflows/tests.yml/badge.svg)](https://github.com/keyur140/regional-opportunity-finder-kp26/actions/workflows/tests.yml)
[![Registered test](https://img.shields.io/badge/registered%20test-done%2C%20December%202026-0ca30c)](https://github.com/keyur140/regional-opportunity-finder-kp26/blob/main/docs/RESULTS.md)

**In easy words:** the tool reads free public data, finds what each place is already good at, and ranks the new products and industries it is most likely to grow next. Code computes every number; the AI may only use numbers that code computed.

```mermaid
flowchart LR
    A["Free public data"] --> B["Exact engine"]
    B --> C["6 methods"]
    C --> D["History test"]
    D --> E["Known-answer checks"]
    E --> F["Ranked lists and plans"]
    F --> G["Sealed with SHA-256"]
```

## Status (facts, 24 December 2026)

| What | Value |
|---|---|
| Software | version 0.5.0, 53 automatic tests pass |
| Preregistration | registered and public on OSF: https://doi.org/10.17605/OSF.IO/CSDQ5 |
| Registered test | done: run on 15 to 19 December 2026 ([results](https://github.com/keyur140/regional-opportunity-finder-kp26/blob/main/docs/RESULTS.md)) |
| Answers of the registered test | 25 comparisons: 4 supported, 13 not supported, 6 uninformative, 2 not testable. See [[Results so far]] |
| Robustness checks of the plan | done, 24 December 2026: 26 of the 27 answers that could be judged both times are the same ([report](https://github.com/keyur140/regional-opportunity-finder-kp26/blob/main/docs/ROBUSTNESS.md)) |
| Permanent record of the results | https://doi.org/10.5281/zenodo.25602810 (Zenodo, 24 December 2026); all files of the runs: GitHub release [`results-2026-12`](https://github.com/keyur140/regional-opportunity-finder-kp26/releases/tag/results-2026-12); linked on the OSF page of the plan since 25 December 2026 ([osf.io/csdq5](https://osf.io/csdq5/), "Resources") |
| AI method (C) on real data | done in the registered test; it did not beat machine learning in any data group that could be judged |

## Pages

| Page | What is in it |
|---|---|
| [[Guide for everyone]] | The project without technical words |
| [[Preregistration]] | What was fixed on OSF before the test |
| [[Data sources]] | The four public data sources, their licences, and an error found in one of them |
| [[The benchmark]] | The exact test and the methods |
| [[Known answer checks]] | The six checks every run must pass first |
| [[Safety policy]] | What is never recommended, and what carries a warning |
| [[Results so far]] | The registered test, the robustness checks and the earlier practice run |
| [[Live page and world report]] | The 3-month routine |
| [[Quick start]] | Run it in about 10 minutes |
| [[Reproduce and verify]] | Re-check every fingerprint |
| [[Licence and commercial use]] | AGPL, commercial licence, data licences |
| [[How to cite]] | Citation text |
| [[FAQ]] | Short answers |
