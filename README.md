<p align="center">
  <img src="https://raw.githubusercontent.com/keyur140/keyur140/main/assets/kp26-banner.png" alt="KP26 Research Lab — Keyur Patel" width="720"></p> <p align="center"><img src="https://capsule-render.vercel.app/api?type=waving&color=0:257DE0,50:00B894,100:F2A600&height=150&section=header&text=Regional%20Opportunity%20Finder&fontColor=ffffff&fontSize=40&desc=Checked-number%20AI%20for%20finding%20what%20a%20place%20can%20grow%20next&descSize=15&descAlignY=72" alt="Regional Opportunity Finder" width="100%"/>
</p>

# Regional Opportunity Finder

<p align="center"><a href="https://keyur140.github.io/regional-opportunity-finder-kp26/"><img alt="Open the live page" src="https://img.shields.io/badge/LIVE%20PAGE-open%20the%20forecasts%2C%20track%20record%20and%20ledger-257DE0?style=for-the-badge"></a></p>

**Live page:** <https://keyur140.github.io/regional-opportunity-finder-kp26/> (search any place, Easy or Expert view, track record, ledger)

**A KP26 Research Lab project**

**Checked-number AI for finding the new products and industries that countries and Indian states can grow next.**

**Author:** KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)  
**ORCID:** https://orcid.org/0009-0008-5261-043X  
**Affiliations:** 1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; 2) KP26 Research Lab, London, UK  
*Conducted independently; not an official Brunel University London project.*  
*KP26 Research Lab is the author's personal research name. It is not a registered company.*  
**Lab contact:** kp26.research.lab@gmail.com

**Use of AI assistance:** An AI assistant (Claude, by Anthropic) was used to help draft text, write and test code, and prepare documents. The research idea, the study design and every key decision were made by the author, who reviewed all outputs and takes full responsibility for the work.

Licence: code AGPL-3.0-only, or a paid commercial licence (see `COMMERCIAL.md`); documents and data outputs CC BY 4.0 with exceptions for Indian data (see `LICENSE-DOCS.md`). Version 0.5.0.

![Version](https://img.shields.io/badge/version-0.5.0-2a78d6)
![Python](https://img.shields.io/badge/python-3.11%2B-2a78d6)
![Code licence](https://img.shields.io/badge/code-AGPL--3.0%20%2B%20commercial-0ca30c)
![Earlier versions](https://img.shields.io/badge/v0.1%20to%20v0.3-MIT-0ca30c)
![Docs licence](https://img.shields.io/badge/docs-CC%20BY%204.0-0ca30c)
[![Preregistration](https://img.shields.io/badge/OSF%20preregistration-10.17605%2FOSF.IO%2FCSDQ5-2a9d8f)](https://doi.org/10.17605/OSF.IO/CSDQ5)
[![Results record](https://img.shields.io/badge/results%20record-10.5281%2Fzenodo.25602810-2a9d8f)](https://doi.org/10.5281/zenodo.25602810)
[![Zenodo DOI](https://zenodo.org/badge/1495845444.svg)](https://zenodo.org/badge/latestdoi/1495845444)
[![Registered test](https://img.shields.io/badge/registered%20test-done%2C%20December%202026-0ca30c)](docs/RESULTS.md)
[![Tests](https://github.com/keyur140/regional-opportunity-finder-kp26/actions/workflows/tests.yml/badge.svg)](https://github.com/keyur140/regional-opportunity-finder-kp26/actions/workflows/tests.yml)
![Known-answer checks](https://img.shields.io/badge/known--answer%20checks-76%20of%2078%20in%20the%20registered%20run-2a78d6)
[![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/keyur140/regional-opportunity-finder-kp26/badge)](https://scorecard.dev/viewer/?uri=github.com/keyur140/regional-opportunity-finder-kp26)
![ORCID](https://img.shields.io/badge/ORCID-0009--0008--5261--043X-a6ce39)

```mermaid
flowchart LR
    A["Free public data<br/>world trade, jobs by industry,<br/>Indian census and state exports"] --> B["Exact engine<br/>strengths, relatedness,<br/>complexity"]
    B --> C["6 methods<br/>classic formula,<br/>machine learning, checked AI"]
    C --> D["History test<br/>pretend a past year is today,<br/>check 5 years later"]
    D --> E["Known-answer checks<br/>and number checker"]
    E --> F["Ranked opportunities<br/>plain-language plans,<br/>safety warnings"]
    F --> G["Sealed<br/>SHA-256 on every file,<br/>OSF"]
```

```mermaid
timeline
    title Study timeline
    Oct 2026 : Software built (v0.1, v0.2) : Safety policy
    Nov 2026 : Known-answer checks (v0.3) : Exploratory run on early years only
    Dec 2026 : KP26 Research Lab, AGPL (v0.4) : GitHub
    14 Dec 2026 : OSF registration (doi 10.17605/OSF.IO/CSDQ5)
    15 to 19 Dec 2026 : Registered test run on GitHub : 4 of 25 comparisons supported
    22 to 24 Dec 2026 : Robustness checks of the plan : Source data checked for jumps
    24 Dec 2026 : Permanent public record of all result files (doi 10.5281/zenodo.25602810)
    25 Dec 2026 : The plan's page on OSF links the record of the results
```

---

> **New here?** Read [the guide for everyone](docs/GUIDE.md) ([PDF](docs/GUIDE.pdf)): part 1 needs no technical knowledge.

## What it does, in one paragraph

Every country, state and district asks the same question: *what new business or industry can we grow here?* This tool reads free public data, finds what each place is already good at, and ranks the new products and industries it is most likely to become strong in next. For each one it writes a plain-language plan: why it fits, how big the world market is, the first steps, and how reliable the suggestion is. **The AI may not invent numbers.** Exact code computes every number, a number checker rejects any AI text with a number that is not in the data, and every fact carries a SHA-256 fingerprint. The checker compares the digits, not the unit: in the registered run, most AI-written plans about jobs put a money sign on a number of jobs ([count](docs/RESULTS.md#the-ais-answers)). No test and no ranking depends on these texts.

![The registered test in eight numbers.](docs/img/key_numbers.png)

## In easy words

- **The question:** which new products or industries is a place most likely to grow next?
- **What we do:** pretend a past year is "today", let each method guess, then check what really happened 5 years later (8 years for the Indian census). The plan was fixed in public on OSF before the test years were opened.
- **What is compared:** the classic formula (A), machine learning (B), and two free open AI models (C) that may only re-order candidates using numbers that code computed.
- **What you get:** ranked lists and plain-language plans for every country and Indian state, district and taluka, with a safety label and a fingerprint on every file.
- **What it is not:** a promise. A high rank means "similar places often grew this", not "it will happen".

## Data sources

| Source | What | Places | Years | Licence | Role |
|---|---|---|---|---|---|
| CEPII BACI (HS92) | Exports by product (HS 4-digit) | 226 countries | 2000 to 2024 | Etalab 2.0 (open) | Tested (main year 2015) |
| ILOSTAT (ILO) | Jobs by industry (ISIC Rev.4, 2-digit, 89 industries) | 35 countries with every year | 2008 to 2020 | CC BY 4.0 | Tested (main year 2015) |
| Economic Census of India via SHRUG | Jobs in 90 industries | 35 states, 628 districts, 5,881 talukas | 1990, 1998, 2005, 2013 | CC BY-NC-SA 4.0 | Tested (main year 2005, answer 2013) |
| DGCI&S (Government of India) | Exports by state of origin (HS 4-digit) | 36 states and union territories | financial years 2017-18 to 2025-26 | © DGCI&S: only small parts, with credit, non-commercial | Forward lists only, never tested; the table is not published here |

An error in one source was found after the registered test: in the ILOSTAT table, Iran's jobs for 2008 to 2012 carry the codes of an older industry list. It changes no registered answer. What was found, and the same look at all other data: [`docs/DATA_BREAKS.md`](docs/DATA_BREAKS.md) ([PDF](docs/DATA_BREAKS.pdf)).

![What the registered test checks: data years, main 'today' year and outcome years for each source.](docs/img/registered_test.png)

## The registered test (fixed on OSF before any test year was opened)

| What | Facts |
|---|---|
| Registration | https://doi.org/10.17605/OSF.IO/CSDQ5 (14 December 2026, public) |
| Hypotheses | H1: B beats A. H2: C beats B. H3: C beats A. Mean per-place ROC AUC, two-sided, Holm-corrected, p < 0.05 and a positive difference |
| Groups tested | country exports, country jobs, Indian states, districts, talukas (5 groups) |
| AI models (method C) | Qwen2.5 7B Instruct and Llama 3.1 8B, open weights, run locally with Ollama, temperature 0, seed 20261028 |
| Checks before any result is read | 6 known-answer gates (G1 to G6); a failed gate marks the test "uninformative", nothing is swapped |
| Status | done, 19 December 2026, with `config_confirmatory.yaml` |
| Permanent record of the results | https://doi.org/10.5281/zenodo.25602810 (Zenodo, 24 December 2026); all files of the runs: GitHub release [`results-2026-12`](https://github.com/keyur140/regional-opportunity-finder-kp26/releases/tag/results-2026-12); linked on the OSF page of the plan since 25 December 2026 ([osf.io/csdq5](https://osf.io/csdq5/), "Resources") |
| Changes after registration | listed in the deviations log in `OSF_REGISTRATION.md` (8 so far: a code fix so each group uses its registered main year; the run on GitHub's free machines in parallel jobs; the final step ran twice; the robustness checks are computed after the results were known; the 3-month routine labels a group whose method failed a check instead of stopping; one robustness check is not used because of an error in the source data; a sealed live forecast also holds the scores of every candidate, and each one gets its own OSF registration; the files of the practice run became public on 22 December 2026, not with the registration) |

## Results of the registered test (19 December 2026)

**25 registered comparisons: 4 supported, 13 not supported, 6 uninformative, 2 not testable.** Full report: [`docs/RESULTS.md`](docs/RESULTS.md) ([PDF](docs/RESULTS.pdf)). Tables: [`results/registered/`](results/registered/) and, for India (CC BY-NC-SA 4.0), [`results/registered_india_nc/`](results/registered_india_nc/).

| Data group | H1: does machine learning beat the classic formula? | H2: does the AI beat machine learning? | H3: does the AI beat the classic formula? |
|---|---|---|---|
| Countries: new export products | **Yes**: 0.756 against 0.691 | No clear difference: 0.755 against 0.756 | **Yes**: 0.755 against 0.691 |
| Indian talukas: new industries by jobs | **Yes**: 0.683 against 0.675 | No, clearly lower: 0.665 (Qwen) and 0.667 (Llama) against 0.683 | No, clearly lower: 0.665 (Qwen) and 0.667 (Llama) against 0.675 |
| Indian districts: new industries by jobs | No clear difference: 0.656 against 0.661 | No, clearly lower: 0.631 (Qwen) and 0.633 (Llama) against 0.656 | No, clearly lower: 0.631 (Qwen) and 0.633 (Llama) against 0.661 |
| Indian states: new industries by jobs | Uninformative | Uninformative | No clear difference: 0.648 (Qwen) and 0.629 (Llama) against 0.561 |
| Countries: new industries by jobs | Uninformative | Uninformative | Not testable: only 2 countries have a score |

- **Yes** means supported by the registered rule. The numbers are mean AUC per place: 0.5 is guessing, 1.0 is perfect. H2 and H3 are tested for each AI model separately.
- **Uninformative:** machine learning failed one known-answer check in that data group, so by the plan (section 4.8) its tests there are reported but give no answer. 76 of 78 checks passed.
- The AI starts from machine learning's order and re-ranks only the top 25. Its win over the classic formula for exports (H3) comes with no gain over machine learning (H2).
- The four "Yes" answers stay "Yes" when all products and industries with a sudden jump in the source data are left out ([`docs/DATA_BREAKS.md`](docs/DATA_BREAKS.md); done after the results were known, not part of the plan).
- **Do the classic formula and machine learning give the same short list?** For countries, mostly not: of the 5 best products of each method, 0.33 are on both lists on average, and 169 of 226 countries have none in common. For Indian districts and talukas it is 2.26 and 2.33 of 5. Of its 5 products, machine learning got 0.83 right on average, the classic formula 0.49 and random order 0.06 (counted on 22 December 2026, after the results were known; not part of the plan). Table and chart: [live page](https://keyur140.github.io/regional-opportunity-finder-kp26/#same-list). One line for each place: [`results/top5_overlap/`](results/top5_overlap/) and, for India (CC BY-NC-SA 4.0), [`results/top5_overlap_india_nc/`](results/top5_overlap_india_nc/).

![Score of every method in the registered test year, per data group.](docs/img/results_scores.png)

## Robustness checks

Would the answers be the same if one choice of the study had been different? The plan named three such choices before any result was known (section 4.5): main year 2012 instead of 2015, only candidates with a strength below 0.25 instead of 0.5, and an outcome after 3 years instead of 5. These checks do not change the registered answers. Full report: [`docs/ROBUSTNESS.md`](docs/ROBUSTNESS.md) ([PDF](docs/ROBUSTNESS.pdf)). The numbers are differences in score (AUC).

<!-- robustness:start (written by tools/robustness.py report; do not edit by hand) -->
**26 of the 27 answers that could be judged both times are the same as in the registered test.** Changed:

- Candidates below 0.25, Indian talukas: new industries by jobs (census), H1 (B machine learning against A classic): no clear difference, +0.004 (+0.001 to +0.007), Holm p = 0.49. Registered test: yes, +0.008.

| Data group | H1: does machine learning beat the classic formula? | H2: does the AI beat machine learning? | H3: does the AI beat the classic formula? |
|---|---|---|---|
| Countries: new export products | Registered test: **Yes** (+0.065)<br/>Checks: **Yes** in all 3 (+0.053 to +0.092) | Registered test: No clear difference (0.000)<br/>Checks: No clear difference in all 6 (0.000) | Registered test: **Yes** (+0.065)<br/>Checks: **Yes** in all 6 (+0.053 to +0.092) |
| Indian talukas: new industries by jobs (census) | Registered test: **Yes** (+0.008)<br/>Check: No clear difference (+0.004) | Registered test: No, clearly lower (-0.018 to -0.016)<br/>Check: No, clearly lower in both (-0.028 to -0.023) | Registered test: No, clearly lower (-0.010 to -0.008)<br/>Check: No, clearly lower in both (-0.024 to -0.019) |
| Indian districts: new industries by jobs (census) | Registered test: No clear difference (-0.005)<br/>Check: No clear difference (-0.004) | Registered test: No, clearly lower (-0.025 to -0.022)<br/>Check: No, clearly lower in both (-0.049 to -0.041) | Registered test: No, clearly lower (-0.030 to -0.028)<br/>Check: No, clearly lower in both (-0.053 to -0.045) |
| Indian states: new industries by jobs (census) | Registered test: Uninformative<br/>Check: No clear difference (+0.057) | Registered test: Uninformative<br/>Check: No clear difference in both (-0.028 to -0.005) | Registered test: No clear difference (+0.069 to +0.087)<br/>Check: No clear difference in both (+0.030 to +0.052) |
| Countries: new industries by jobs (ILOSTAT) | Registered test: Uninformative<br/>Checks: Not testable in 1 of 3; Uninformative in 2 of 3 | Registered test: Uninformative<br/>Checks: Not testable in 2 of 6; Uninformative in 4 of 6 | Registered test: Not testable<br/>Checks: Not usable (error in the source data) in 2 of 6; Uninformative in 4 of 6 |

- In brackets: the difference in mean AUC, and the smallest and the largest one where there are several. Country groups have three checks; census data has only the check with stricter candidates, because there is no 2012 census and no answer after 3 years. For H2 and H3 each AI model counts as its own comparison.
- "Not usable (error in the source data)": explained in [DATA_BREAKS.md](https://github.com/keyur140/regional-opportunity-finder-kp26/blob/main/docs/DATA_BREAKS.md). It touches no registered answer.
<!-- robustness:end -->

![Difference in score with its 95% range: registered test and robustness checks.](docs/img/robustness.png)

## First signs (exploratory, early years only)

> **Not the registered result.** Before registration, the study was run once on early years only, to prove the pipeline and the checks work on real data. The registered test came later (section above). Tables: [`results/exploratory_countries/`](results/exploratory_countries/) and, for India (CC BY-NC-SA 4.0), [`results/exploratory_india_nc/`](results/exploratory_india_nc/).

For countries, in the 'today' years 2007 to 2009, machine learning (method B) scored a mean AUC of 0.729 against 0.671 for the classic relatedness formula (method A), over the same 222 countries. Both were far above guessing (0.5). For Indian places, the 'today' year 1998 showed no clear difference in AUC between the two: districts 0.618 for machine learning against 0.615 for the formula, talukas 0.664 against 0.664, states 0.527 against 0.558. The AI method (C) was not part of this run.

![Countries: AUC of each method for each 'today' year, 2002 to 2009. Exploratory.](docs/img/countries_auc_by_year.png)

![Countries: method B against method A on three scores, with 95% ranges. Exploratory.](docs/img/countries_pooled_comparison.png)

![Countries: share of top-10 suggestions that came true, and average precision, by year. Exploratory.](docs/img/countries_topk_by_year.png)

![How the history test works: the method sees data only up to its today year.](docs/img/history_test.png)

Every scorer must first pass tests where the right answer is already known. All 43 passed in this run.

![Known-answer checks: 43 of 43 passed.](docs/img/known_answer_checks.png)

## Impact: facts only

| Fact | Value |
|---|---|
| Working software | 6 methods, rolling history test, reports, web app; 53 automatic tests pass |
| Known-answer checks on real data | 43 of 43 passed (early years); 76 of 78 passed (registered test) |
| Machine learning against the classic formula (country exports, registered test, 'today' = 2015) | mean AUC 0.756 against 0.691; difference +0.065 (95% range 0.053 to 0.077); 225 countries |
| Top-10 suggestions that came true within 5 years (country exports, registered test) | about 16 in 100 (B), 14 in 100 (C, both AI models), 9 in 100 (A), 1 in 100 (random) |
| AI method (C) on real data | done in the registered test; it did not beat machine learning in any data group that could be judged |
| Speed of the AI step without a GPU (speed test, 4 CPUs) | 72.5 s per answer (Qwen2.5 7B), 87.2 s (Llama 3.1 8B); see [`docs/BENCHMARK.md`](docs/BENCHMARK.md), section 9 |
| Registered test | done, 19 December 2026: 4 of 25 comparisons supported ([report](docs/RESULTS.md)) |
| Second calculation of the registered test | a second program, written from the plan's text, starts from the data tables: all 626,324 candidates of the main years and all 25 comparisons agree ([`REPRODUCE.md`](REPRODUCE.md), step 4a) |
| Preregistration | registered on OSF, 14 December 2026: https://doi.org/10.17605/OSF.IO/CSDQ5 |

**What it will not do:** promise success, replace local knowledge or politics, or hide weak results. The AI method did not beat machine learning in any data group that could be judged; that is reported in full.

Exact benchmark definition: [`docs/BENCHMARK.md`](docs/BENCHMARK.md). Full impact page: [`docs/IMPACT.md`](docs/IMPACT.md) and `docs/impact-easy-language.pdf`. Problems found so far: [`ISSUES.md`](ISSUES.md).

## Safety and harm

**One rule: hold back only what a public growth tool must never promote, show everything else at its true rank with a warning when it carries risk, and never hide anything from the science.**

| Level | What it covers | What you see |
|---|---|---|
| 1. Not recommended | Weapons and ammunition (HS 93), armoured fighting vehicles (HS 8710), explosives and detonators (HS 3601 to 3603) | Never shown as an opportunity. Written to `forecast/safety_exclusions_log.csv` with the rank it would have had, so nothing is secretly hidden |
| 2. Shown with a warning | Legal but risky or controlled: radioactive materials, hazardous chemicals, tobacco, pollution-heavy activities (the author's own list) | Shown at its true rank with a warning, its source and the rule id |
| 3. Shown normally | Everything else | Shown at its true rank |

- The history test and every preregistered statistic use **all** products and industries. The policy only changes what is shown as a recommendation, never a score.
- The policy lives in `safety/safety_policy.yaml`. It is fingerprinted in every manifest and copied into every run folder.
- The warning is added by code, not by the AI, so the AI cannot drop it. The chat must repeat it and refuses to help with weapons or harm.
- The project uses no personal data and contains no technical information about making any weapon, pathogen or toxin.
- **The tool must not be used to plan harm to people.**
- The level 2 lists were **confirmed by the author** on 14 December 2026 and registered (see `docs/SAFETY.md`).

## Quick start (about 10 minutes)

You need Python 3.11 or newer.

**Mac or Linux:** open a terminal in this folder and run `bash run_demo.sh`, then `bash run_app.sh`.
**Windows:** double-click `run_demo.bat`, then `run_app.bat`.

Or by hand:

```bash
python -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m pytest -q tests                              # 53 tests (maths, leakage, AI paths, safety, self-tuning, known-answer checks, authorship, release files, reports, web app, full run)
python -m rof run                                      # full study on DEMO data
python -m rof verify                                   # re-check every SHA-256
streamlit run app/streamlit_app.py                     # opens the web app in your browser
```

The demo uses **synthetic (made-up) data** so you can test everything without downloads. Every demo report and the app show a yellow DEMO banner.

## Running the real study

1. The plan is registered on OSF (https://doi.org/10.17605/OSF.IO/CSDQ5); the registered configuration is `config_confirmatory.yaml`.
2. Download the data (free) as described in `docs/DATA_SOURCES.md` and put it in `data/raw/`.
3. Use the registered settings file `config_confirmatory.yaml`, or your own copy of `config.yaml` with `data.source: real`.
4. Turn on the free local AI: install [Ollama](https://ollama.com), run `ollama pull qwen2.5:7b-instruct` and `ollama pull llama3.1:8b` (the two preregistered models). In your own settings file set `llm.provider: ollama`. To use an API instead, set `llm.provider: openai_compatible`, `llm.base_url` and `llm.model`, and put your key in the environment variable `ROF_API_KEY`.
5. Run `python -m rof run --config config_confirmatory.yaml`. The AI step takes long: the registered run needed about 830 machine hours on 4-CPU machines without a GPU ([`docs/BENCHMARK.md`](docs/BENCHMARK.md), section 9.3). To repeat it without asking the AI again, reuse the saved answers: see [`REPRODUCE.md`](REPRODUCE.md), step 4.

## Reproduce or verify

Everything needed to check or rebuild the results is inside this package: see **`REPRODUCE.md`** (exact commands, fixed seeds, open-weight model names and digests) and check every file with `sha256sum -c SHA256SUMS.txt`.

## What every run saves

`outputs/runs/<run id>/` — **open `READ_ME_FIRST.html` first**: results at a glance, verdicts on the preregistered tests, safety counts, where every file is, and the words used.

| Path | Contents |
|---|---|
| `READ_ME_FIRST.html` / `.md` | Five-minute guide to the run: question, results at a glance, test verdicts, safety, file map, glossary |
| `DATA_DICTIONARY.md` / `.csv` | Every column of every table explained |
| `COMPARISON_WITH_PREVIOUS_RUN.md` | What changed since the last run (code, settings, data, policy), how each score moved, and things worth looking at |
| `manifest.json` | Author, config and its SHA-256, code SHA-256, inputs and outputs with SHA-256, Python and package versions, every stage, warnings |
| `SHA256SUMS.txt` | Fingerprint of every file in the run |
| `config_used.yaml` | Exact settings used |
| `logs/run.log`, `logs/llm_calls.jsonl` | Full log; every AI prompt and answer with fingerprints |
| `data/` | Prepared data per group |
| `backtest/` | Per-place scores for every method and year, leaderboard, paired tests, AI re-rank audit |
| `forecast/` | Opportunities (with `fact_sha256`, true rank and safety level) and current strengths for every place; `safety_exclusions_log.csv` and `safety_warnings_log.csv` |
| `safety_policy_used.yaml` | Exact copy of the safety policy used |
| `reports/` | Written reports (Markdown and HTML): world and study results, each continent, each country, each Indian state, figures, plan audit |

Across runs: `outputs/run_history.jsonl` and `outputs/run_history.csv` keep one line per run (fingerprints and key results), so you can see the project get better over time.

## Known-answer checks: a clean run is not proof

A scorer can run without any error and still measure nothing. In the author's earlier preregistered study (Patel 2026, doi:10.17605/OSF.IO/AMBGF), a widely used scoring model gave near-identical scores to every input and raised no error. So every run here first tests every scorer on cases where the right answer is known (`rof/checks.py`, results in `checks/known_answer_checks.md`):

| check | what must happen |
|---|---|
| G1 metric code | hand-worked cases give exactly the right AUC and precision |
| G2 number checker | true numbers pass, invented numbers are caught |
| G3 planted signal | with invented outcomes from a known rule, methods A and B find it (at least 80% of the way from 0.5 to the best possible AUC) |
| G4 shuffled answers | with shuffled outcomes, every method falls to chance (AUC ≈ 0.5); otherwise something leaks |
| G5 flat scores | no method gives the same score to everything |
| G6 AI known answer | the language model finds an obviously best option in made-up tasks (≥ 80%, chance 10%) and does not just copy its input |

A method that fails is still reported, marked "uninformative", and never quietly replaced.

## Exploratory run before registration

`python -m rof run --config config_exploratory.yaml` runs the whole study on real data but tests only early years (countries: 'today' years 2002 to 2009; India census: 1990 and 1998, with the 2013 census removed). The outcome years of the registered tests stayed unseen until the registered run of December 2026. Every report carries an EXPLORATORY banner. See prereg section 2.2. All files of that run are on branch [`exploratory-run`](https://github.com/keyur140/regional-opportunity-finder-kp26/tree/exploratory-run), and `tools/recheck_exploratory.py` compares them with the registered plan and the registered run ([`REPRODUCE.md`](REPRODUCE.md), step 4).

## How the project gets more accurate, safely

- **Learning from more data:** at every 'today' year the machine learning retrains on all earlier years, so it learns more as history grows.
- **Safe self-tuning:** at every 'today' year, method B tries four settings on **past years only** (the newest past year is held out to judge them), keeps the best, and refits. The years being tested are never seen, so the scores stay honest. Every choice is in the manifest. Turn off with `ml_tuning.enabled: false`.
- **Run history:** every run is logged and compared with the previous one, with rule-based suggestions of what to look at.
- **What it never does:** change itself based on the test results. That would let it learn the answers it is graded on and break the preregistration. You decide every other change; after OSF registration each one goes in the deviations table.

## The web app

Choose exports or industries, then world, continent, country or Indian state. Tabs:
**Overview** (world map, rankings) · **Opportunities** (charts, table with warnings, held-back list, download) · **Written report** · **Ask anything** (chat; every number checked, facts shown) · **Benchmark** (history test leaderboard and tests) · **Trust & fingerprints** (re-check every SHA-256 with one click).

## The web app in pictures

All screenshots show the demo run (made-up data, yellow DEMO banner). They are taken by `tools/make_screenshots.js`.

![Web app, Overview tab: world map coloured by economic complexity. Demo data.](docs/img/app_overview.png)

![Web app, Opportunities tab: ranked table with chance, relatedness, growth, complexity and safety warning. Demo data.](docs/img/app_opportunities.png)

![Web app, Written report tab. Demo data.](docs/img/app_report.png)

![Web app, Benchmark tab: scores of every method by year. Demo data.](docs/img/app_benchmark.png)

![Web app, Trust and fingerprints tab. Demo data.](docs/img/app_trust.png)

## Live page and 3-month world report

Every 3 months a workflow checks the public data sources. Only when the data changed, it downloads the data, runs the code, seals a new issue, writes the world report, registers the issue on OSF, makes a GitHub release of it and rebuilds the live page. Rules: [`docs/LIVE_PROTOCOL.md`](docs/LIVE_PROTOCOL.md).

| Fact | Value |
|---|---|
| Status | registered 14 December 2026. Issue 2026-Q4 was made before that day: it is a **practice** issue and is never scored. Every later issue is counted. The ledger on the live page lists them all |
| Practice issue | [`live/practice/2026-Q4/`](live/practice/2026-Q4/), from the exploratory run |
| Places | 226 countries, 35 Indian states, 628 districts, 5,881 talukas (no village data exists in the source) |
| Data year | countries 2024; India 2005 census |
| World report | [`WORLD_REPORT.md`](live/practice/2026-Q4/report/WORLD_REPORT.md) · [`WORLD_REPORT.pdf`](live/practice/2026-Q4/report/WORLD_REPORT.pdf) |
| Where each forecast is kept | every counted issue: its folder in `live/issues/`, its own GitHub release (Zenodo gives it a DOI) and its own registration on OSF with all its files, written as the plan for checking that forecast. The seal also gets an independent time stamp ([OpenTimestamps](https://opentimestamps.org)). The practice issue: [OSF](https://osf.io/csdq5/) (with the study plan) and [release v0.5.0](https://github.com/keyur140/regional-opportunity-finder-kp26/releases/tag/v0.5.0) |
| Live page link | <https://keyur140.github.io/regional-opportunity-finder-kp26/> (served by GitHub Pages from branch `gh-pages`) |
| Live page views | **Easy** (plain words: more likely than not, possible, less likely, unlikely) and **Expert** (every number and fingerprint) |
| Track record | on the page: registration status, the answer to every registered question, scores by year, and the score of every counted issue, good or bad |
| Ledger | on the page: every sealed issue with its type (practice or counted), status, links to its OSF registration and GitHub release, data year, places and SHA-256 seal |

![Live page, home: practice banner, number of places, search by level.](docs/img/live_home.png)

![Live page, Easy view for one country (India): top 10 with a plain word and a chance out of 100.](docs/img/live_easy.png)

![Live page, track record: the answers of the registered test (first question shown).](docs/img/live_track_record.png)

![Live page, ledger: every sealed issue.](docs/img/live_ledger.png)

![Live page, Expert view for one country (India): top 10 opportunities with chance, relatedness, world growth and what each builds on.](docs/img/live_country.png)

![Live page, one Indian district (Pune). India data: non-commercial licence.](docs/img/live_district.png)

![World report chart: most common top-3 opportunities across countries. Practice issue.](live/practice/2026-Q4/report/img/world_common_top3.png)

![World report chart: highest estimated chances, coloured by continent. Practice issue.](live/practice/2026-Q4/report/img/highest_chances.png)

## The benchmark

| Code | Method |
|---|---|
| R | Random order (floor) |
| A | Classic relatedness density (Hidalgo et al. 2007) |
| B1 | Logistic regression |
| B2 | Random forest |
| B | Gradient boosting |
| C | Language model re-ranking with checked numbers and hidden names, run separately with Qwen2.5 7B and Llama 3.1 8B |

Exact definitions, registered tests and scores: [`docs/BENCHMARK.md`](docs/BENCHMARK.md).

Primary metric: AUC per place in the main year (2015 with the answer 5 years later; for the Indian census 2005 with the answer from 2013); also average precision and top-10 hit rate, for every 'today' year. To add your own method, return one score per candidate row (see `rof/methods/baselines.py`).

## Project layout

```
rof/            the engine (data, maths, methods, history test, statistics, reports, chat, hashing)
app/            web app (Streamlit)
tests/          automatic checks
prereg/         OSF preregistration (methods only; registered as doi:10.17605/OSF.IO/CSDQ5)
safety/         safety policy (three levels; fingerprinted in every run)
docs/           GUIDE.md (the guide for everyone), RESULTS.md (the registered test), ROBUSTNESS.md,
                DATA_BREAKS.md (jumps in the source data), BENCHMARK.md, PRODUCT_NAMES.md (what each customs
                code stands for), data sources, data card, model card, safety policy guide, impact PDF, project brief
data/templates/ CSV template for Indian state and employment data
config.yaml     every setting, with the demo data (config_confirmatory.yaml: the registered settings;
                config_exploratory.yaml: the first look at early years)
LICENSE         AGPL-3.0-only (code); LICENSE-DOCS.md: documents, figures and data outputs
NOTICE.md       copyright, licences, third-party data and models
REPRODUCE.md    exact steps, seeds, models and fingerprints to check every result
SHA256SUMS.txt  SHA-256 of every file in this package
tools/          make_release.py (refreshes the files above); fetch_data.py, check_sources.py, make_issue.py,
                make_world_report.py, build_site.py + site_template.html (3-month routine and live page);
                all_candidates.py, score_issue.py (the later score of a sealed issue); issue_records.py (its
                GitHub release and OSF registration);
                display_names.py (official product names and customs codes for the pages and the app;
                makes docs/PRODUCT_NAMES.md);
                sealed_*.py, make_results_report.py (registered run and its report); recheck_from_data.py,
                recheck_results.py (second calculation of the registered test, from the data up);
                recheck_exploratory.py (the practice run against the plan and the registered run);
                robustness.py, robustness_report.py (plan section 4.5); data_breaks.py (jumps in the source data);
                top5_overlap.py (do two methods give the same short list?); plan_units.py (wrong units in the AI-written plans); make_osf_deposit.py, osf_upload.py (OSF);
                osf_resource.py (the links from the plan's OSF page to its outputs; the list is OSF_RESOURCES.json);
                make_screenshots.js (the pictures of the app and the live page)
live/           sealed issues: practice/ (never scored), issues/ (counted, after registration), sources.json,
                source_checks.csv (monthly look at the data sources), scores/ (scores of counted issues);
                names/ (official product names, from CEPII BACI)
results/        result tables: registered test, robustness checks, jumps in the source data and the same short lists
                (Indian groups in their own non-commercial folders), and the exploratory run; the figures are drawn from these
AUTHORS.yaml, CHANGELOG.md, ISSUES.md, RESPONSIBLE_USE.md, OSF_REGISTRATION.md, OSF_RESOURCES.json,
CONTRIBUTING.md, CODE_OF_CONDUCT.md, SECURITY.md, wiki/ (pages for the GitHub wiki)
COMMERCIAL.md   the paid licence option
```

Other branches: `sealed-run-result` (all files of the registered run), `sealed-run-state` (every AI answer of that run), `robustness-state` (work files of the robustness checks), `exploratory-run` (all files of the practice run before registration), `gh-pages` (the live page).

## Licence

- **Code, version 0.4.0 and later:** GNU AGPL-3.0-only. Free for research, teaching and open-source use. If you run a changed version as an online service, you must share your changed source code with its users.
- **Paid option:** a commercial licence for closed products or paid services, from the author. See `COMMERCIAL.md`.
- **Documents, reports, figures and data outputs:** CC BY 4.0. Tables built from SHRUG (India) data: CC BY-NC-SA 4.0. Lists built from the DGCI&S export figures of Indian states: small parts, with credit, not for commercial use (rules of DGCI&S). The full terms per source are in [`NOTICE.md`](NOTICE.md) and [`LICENSE-DOCS.md`](LICENSE-DOCS.md).
- **Earlier versions stay MIT forever.** These exact files were released under MIT and nothing here changes that:

| Version | File | SHA-256 |
|---|---|---|
| 0.1.0 | regional-opportunity-finder-v0.1.0.zip | bb0a998ef9169b43153b36a0e3fdc3d8d187146aa1710712f43629eedbc20d77 |
| 0.2.0 | regional-opportunity-finder-v0.2.0.zip | 6e05862d9659361c734d9f67c358c5d4eadcfa1acce1ff2b40e796c578e42a40 |
| 0.3.0 | regional-opportunity-finder-v0.3.0.zip | 8f908e792a0b55691dfa2956f76fcbc51fd17d2b207c39e8b17d951f71ad4060 |

(Computed on 3 December 2026 from the released files.)

## How to cite

PATEL, KEYUR SHAILESHKUMAR (2026). *Regional Opportunity Finder: checked-number AI for finding new industries in countries and Indian states* (Version 0.5.0) [Software]. KP26 Research Lab. ORCID: https://orcid.org/0009-0008-5261-043X

Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; (2) KP26 Research Lab, London, UK.
Conducted independently; not an official Brunel University London project.

Preregistration: PATEL, KEYUR SHAILESHKUMAR (2026). *Can a language model restricted to checked numbers predict regional diversification better than relatedness and machine learning? A rolling history test on countries and Indian states, 2000–2026.* OSF Registries. https://doi.org/10.17605/OSF.IO/CSDQ5

Results of the registered test, with the robustness checks, all result tables and the code: PATEL, KEYUR SHAILESHKUMAR (2026). *Regional Opportunity Finder: checked-number AI for finding new industries in countries and Indian states* (Version results-2026-12) [Software]. Zenodo. https://doi.org/10.5281/zenodo.25602810. The files of the runs are attached to the GitHub release: https://github.com/keyur140/regional-opportunity-finder-kp26/releases/tag/results-2026-12

Zenodo keeps every release of this repository. Version 0.5.0 (15 December 2026): https://doi.org/10.5281/zenodo.25218164. All versions (this DOI always leads to the newest one): https://doi.org/10.5281/zenodo.25218163

Machine-readable citation: `CITATION.cff`.

## Key references

Hidalgo, Klinger, Barabási & Hausmann (2007), *Science*; Hidalgo & Hausmann (2009), *PNAS*; Tacchella et al. (2021), arXiv:2103.06017; Gaulier & Zignago (2010), BACI, CEPII; Asher, Lunt, Matsuura & Novosad (2021), SHRUG, *World Bank Economic Review*; Patel (2026), preregistered study of AI music generation and the known-answer check, doi:10.17605/OSF.IO/AMBGF.
