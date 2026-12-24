# The guide for everyone

**KP26 Research Lab** · **Author:** KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent) · ORCID https://orcid.org/0009-0008-5261-043X  
Affiliations: 1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; 2) KP26 Research Lab, London, UK. *Conducted independently; not an official Brunel University London project.* *KP26 Research Lab is the author's personal research name. It is not a registered company.*

> **Who this is for.** Anyone. Part 1 needs no technical knowledge. Part 2 is for people who want the method. Part 3 is for people who want to check or rebuild everything. Every number here is copied from a file in this repository, and the file is named.

## Part 1. For everyone

### 1.1 The question

A country, a state or a district wants more good jobs. It cannot be good at everything. So: **which new product or industry is it most likely to become strong in next?**

### 1.2 The idea in one picture

Places grow into things that are close to what they already do well. A place that makes shirts can learn to make trousers more easily than aircraft engines. This idea is old and well tested (Hidalgo et al. 2007). This project measures it on public data, adds machine learning, and then asks a strict question: *does it really predict the future better than simpler methods?*

![The history test: pretend a past year is today, predict, then look at what really happened.](img/history_test.png)

### 1.3 What you get

| Output | What it is | Where |
|---|---|---|
| Ranked list | For each place, the 10 new activities with the highest chance | `forecast/opportunities.csv` in a run; `live/` for sealed issues |
| Written reports | World, continent, country and state reports in plain language | `reports/` in a run; `live/.../report/WORLD_REPORT.pdf` |
| Web app | Maps, tables, a chat that answers only with checked numbers | `app/` (start with `run_app.sh` or `run_app.bat`) |
| Live page | Search any country, Indian state, district or taluka | [keyur140.github.io/regional-opportunity-finder-kp26](https://keyur140.github.io/regional-opportunity-finder-kp26/) (built by `tools/build_site.py`) |
| Proof files | A SHA-256 fingerprint of every file, the settings, the code version | `manifest.json`, `SHA256SUMS.txt` in every run and issue |

![Live page: search a place and see its list.](img/live_home.png)

### 1.4 How to read a list

| Column | Meaning in easy words |
|---|---|
| Rank | 1 is the activity with the highest chance for this place |
| HS number | The official customs code of a group of export products. A group holds one product or several; the button "What is in this group" shows their official names. All 1,241 groups: [PRODUCT_NAMES.md](PRODUCT_NAMES.md) |
| Chance | Out of 100 past cases that looked like this one, how many became a new strength within 5 years (India lists: by the next census, 7 to 8 years later) |
| Relatedness | From 0 to 1. How close the activity is to what the place is strong in today |
| World growth per year | How fast the world market for it has been growing or shrinking. Lists for Indian places: growth in all of India |
| Builds on | The present strengths of the place that are closest to the activity |
| Warning | Shown for risky legal goods (for example tobacco, hazardous chemicals). The rank is not changed |

**Important:** new strengths are rare. In the registered test (country exports, 2015 to 2020), about 16 in 100 of the top-10 suggestions of machine learning came true within 5 years (0.157), against 9 in 100 for the classic formula (0.093) and 1 in 100 for random picks (0.014). Source: `results/registered/leaderboard_by_year.csv`. So a list is a **short list to study**, not a promise.

### 1.5 What is known today (facts)

![The registered test in eight numbers.](img/key_numbers.png)

| Fact | Value | Source file |
|---|---|---|
| Study registered on OSF | yes, 14 December 2026: https://doi.org/10.17605/OSF.IO/CSDQ5 | `OSF_REGISTRATION.md` |
| Registered test | done, 19 December 2026: 25 comparisons, 4 supported, 13 not supported, 6 uninformative, 2 not testable | `docs/RESULTS.md` |
| Permanent record of the results | https://doi.org/10.5281/zenodo.25602810 (Zenodo, 24 December 2026) | `OSF_REGISTRATION.md` |
| Machine learning (B) against the classic formula (A), country exports, registered test, AUC | 0.756 against 0.691; difference +0.065, 95% range 0.053 to 0.077 | `results/registered/comparisons.csv` |
| The AI (C) against machine learning (B) | not better in any data group that could be judged; lower for Indian districts and talukas | `docs/RESULTS.md` |
| Robustness checks (another main year, stricter candidates, 3 years instead of 5) | country exports: machine learning and both AI models beat the classic formula in all 3 checks (+0.053 to +0.092); the AI models beat machine learning in none. Indian talukas: with stricter candidates the small gain of machine learning (+0.004) no longer passes the rule; both AI models are clearly lower than machine learning (-0.028 to -0.023) and clearly lower than the classic formula (-0.024 to -0.019) | `docs/ROBUSTNESS.md` |
| Error found in a data source after the test | ILOSTAT: Iran's jobs for 2008 to 2012 carry old industry codes. No registered answer changes; one robustness check (countries by jobs, main year 2012) cannot be used | `docs/DATA_BREAKS.md` |
| Earlier practice test | exploratory, countries, early years (2007 to 2009 pooled), 222 countries | `results/exploratory_countries/` |
| Machine learning (B) against the classic formula (A) in that practice test, AUC | 0.7286 against 0.6714; difference +0.0572, 95% range 0.0463 to 0.0684 | `comparisons.csv` |
| Top-10 hit rate in that practice test, B / A / random | 0.144 / 0.095 / about 0.025 | `comparisons.csv` |
| Known-answer checks | 43 of 43 passed (practice test); 76 of 78 passed (registered test) | `known_answer_checks_summary.csv` |
| Live issues counted | 0. One practice issue exists | `docs/LIVE_PROTOCOL.md` |

AUC is a score from 0.5 (guessing) to 1 (perfect ranking). "Exploratory" means: done before the plan was registered, on early years only, to find mistakes. The final result is the registered test. The full report, with a picture for every question, is [`docs/RESULTS.md`](RESULTS.md).

### 1.6 What this tool cannot do

- It does not know laws, prices, wages, ports, electricity, skills or politics. It sees trade and jobs tables only.
- It does not say *why* something will work. It says what past patterns suggest.
- It cannot name a company or a person. The data are totals for places.
- India data stop at the 2013 census. The smallest unit is the taluka. There is no village table.
- It is not advice to invest public or private money on its own.

### 1.7 Safety

| Level | What | What you see |
|---|---|---|
| 1 | Weapons, ammunition, armoured fighting vehicles, explosives | Never shown as a recommendation. Logged in a file with its score |
| 2 | Risky legal goods (radioactive materials, hazardous chemicals, tobacco, pollution-heavy activities and others) | Shown at the true rank with a warning and its source |
| 3 | Everything else | Shown normally |

The scores are never changed by the safety rule. Details: `docs/SAFETY.md`, `RESPONSIBLE_USE.md`.

## Part 2. For people who want the method

### 2.1 Data

| Group | Source | Years | Unit | Licence |
|---|---|---|---|---|
| Countries | CEPII BACI, HS92, 4-digit products | 2000 to 2024 | export value, USD | CC BY 4.0 for our outputs |
| Countries by jobs | ILOSTAT (International Labour Organization), 35 countries with complete yearly data | 2008 to 2020 for the test | employed people in 89 industries | CC BY 4.0 for our outputs |
| India: states, districts, talukas | Economic Census of India through SHRUG v2 | 1990, 1998, 2005, 2013 | workers in 90 industry groups | CC BY-NC-SA 4.0 |
| India: state exports (forward lists only, never in a test) | DGCI&S, Ministry of Commerce and Industry | from financial year 2017-18 | export value | see `docs/DATA_SOURCES.md` |

Details and download steps: `docs/DATA_SOURCES.md`, `docs/DATA_CARD.md`.

### 2.2 Definitions

| Term | Definition |
|---|---|
| RCA | (place's value in activity / place's total) divided by (world value in activity / world total), averaged over 3 years. "World" means all places of the data group. Indian census: the census year alone |
| Strong | RCA of 1.0 or more |
| Candidate | An activity with RCA below 0.5 at the 'today' year |
| Success | The candidate reaches RCA of 1.0 or more, on average over the 4th and 5th year after 'today'. Indian census: in the next census |
| Proximity of two activities | The smaller of the two conditional probabilities that a place strong in one is strong in the other |
| Relatedness density | Sum of proximities to the place's strong activities divided by the sum of proximities to all activities |
| Complexity (ECI, PCI) | The standard eigenvector measures of Hidalgo and Hausmann (2009) |

Exact formulas and code locations: `docs/BENCHMARK.md` and section 3.2 of the plan (`prereg/OSF_preregistration.md`).

### 2.3 Methods compared

| Code | Method | Role |
|---|---|---|
| R | Random order | floor |
| A | Relatedness density | classic baseline |
| B1, B2 | Logistic regression, random forest | published machine-learning baselines |
| B | Gradient boosting on 10 computed features | main machine-learning method |
| C | A small open language model re-ranks B's top 25. It sees checked numbers only; names are replaced by codes | the new method under test |

### 2.4 The history test

For each 'today' year, the code uses only data up to that year, makes the lists, and then scores them against what really happened 5 years later. Training for B uses only earlier years whose outcome was already known. Scores: AUC per place (main), average precision, top-10 hit rate. Comparisons use paired differences with bootstrap 95% ranges over places.

![AUC by year, countries, exploratory run.](img/countries_auc_by_year.png)

![Pooled comparison, countries, exploratory run.](img/countries_pooled_comparison.png)

### 2.5 Why you can trust the scorer: known-answer checks

A scorer can run without errors and still measure nothing. So each run first passes tests where the right answer is known.

| Check | Easy meaning |
|---|---|
| G1 | The scoring maths gives the right mark on hand-made cases |
| G2 | The number checker accepts a right number and rejects a wrong one |
| G3 | When a known signal is planted in the data, each method finds it |
| G4 | When the answers are shuffled, each method scores like guessing |
| G5 | A method does not give the same score to everything |
| G6 | The language model picks the obviously best option when there is one |

![Known-answer checks passed in the exploratory run.](img/known_answer_checks.png)

After the registered test, a second program calculated the whole test again from the data tables up. It was written from the text of the plan and uses no code of the study. All 626,324 candidates of the main years, the scores of every method and all 25 comparisons agree (`tools/recheck_from_data.py`; `REPRODUCE.md`, step 4a). It was made in the same project, so it does not replace a check by other people.

### 2.6 What is registered and what is not

The plan fixes the main test in advance: cutoff year 2015 for countries (2012 only as a robustness check), census 2005 to 2013 for India. The plan was registered and made public on OSF on 14 December 2026 (https://doi.org/10.17605/OSF.IO/CSDQ5), before any outcome of these years was opened. The registered test ran from 15 to 19 December 2026; its results are in [`docs/RESULTS.md`](RESULTS.md). A second country group (jobs by industry, ILOSTAT, 35 countries) is tested at 2015 too.

![What the registered test checks: data years, main 'today' year and outcome years for each source.](img/registered_test.png)


## Part 3. For people who want to check or rebuild

### 3.1 Five-minute demo (made-up data)

```
pip install -r requirements.txt
python -m rof run                 # demo run, about 10 minutes
python -m rof verify              # re-checks every SHA-256 of the run
```

### 3.2 Real data

```
python tools/fetch_data.py                               # BACI, SHRUG, ILOSTAT and DGCI&S
python -m rof run --config config_exploratory.yaml        # early years only (the practice run)
python -m rof run --config config_confirmatory.yaml       # the registered settings (needs Ollama with the two models)
```

Exact versions, seeds and model names: `REPRODUCE.md`.

### 3.3 Check a file by hand

```
sha256sum -c SHA256SUMS.txt                               # Linux, macOS
certutil -hashfile README.md SHA256                       # Windows; compare with the line in SHA256SUMS.txt
```

### 3.4 The live routine

Every 3 months a GitHub workflow checks the data sources. If one changed, it downloads the data, runs the code, stops if a known-answer check of the scoring code fails, seals a new issue, writes the world report, registers the issue on OSF, makes a GitHub release of it (Zenodo gives it a DOI) and rebuilds the live page. When the method failed a check in one data group only, the lists of that group carry a label. Rules: `docs/LIVE_PROTOCOL.md`.

### 3.5 Where everything is

| You want | Open |
|---|---|
| The study plan | `prereg/OSF_preregistration.md` |
| The results of the registered test | `docs/RESULTS.md`, `docs/RESULTS.pdf` |
| The robustness checks | `docs/ROBUSTNESS.md`, `docs/ROBUSTNESS.pdf` |
| Errors and jumps in the source data | `docs/DATA_BREAKS.md`, `docs/DATA_BREAKS.pdf` |
| Exact definitions and scores | `docs/BENCHMARK.md` |
| Facts about impact | `docs/IMPACT.md` |
| Model facts | `docs/MODEL_CARD.md` |
| Data facts | `docs/DATA_CARD.md`, `docs/DATA_SOURCES.md` |
| Every problem found so far | `ISSUES.md` |
| Licence | `LICENSE`, `COMMERCIAL.md`, `LICENSE-DOCS.md`, `NOTICE.md` |
| How to cite | `CITATION.cff`, README section "How to cite" |

## Words used

| Word | Meaning |
|---|---|
| Activity | An export product, or an industry by jobs |
| AUC | A ranking score: 0.5 is guessing, 1 is perfect |
| Baseline | A simpler method used for comparison |
| Cutoff / 'today' year | The last year the method is allowed to see |
| Exploratory | Done before registration, to find mistakes. Not a final result |
| Horizon | How far ahead the forecast looks: 5 years for countries; for India from one census to the next, 7 to 8 years |
| Issue | One dated, sealed set of forward-looking lists |
| Preregistration | Writing the plan and the tests down publicly before looking at the results |
| RCA | Revealed comparative advantage; 1 or more means strong |
| Sealed | Fingerprinted with SHA-256 so any later change is visible |
| SHA-256 | A 64-character fingerprint of a file |
| Taluka | An Indian sub-district |

## Questions people ask

**Is this an AI that makes up answers?** No. Every number comes from an exact calculation. Text written by a language model is checked number by number; a text with a number that is not in the data is rejected. The checker compares the digits, not the unit, so AI-written plans can still put a money sign on a number of jobs (counted in [`docs/RESULTS.md`](RESULTS.md#the-ais-answers)). The live page and the world report show no AI-written plans.

**Can I use it for my country today?** Yes, as a short list to study. Read section 1.6 first.

**Can I use it in a business?** The code is AGPL-3.0-only, or a paid commercial licence (`COMMERCIAL.md`). The India tables and lists are non-commercial only.

**Why is my village not there?** The public source has no industry table below the taluka.

**Who made it?** One author, independently. An AI assistant helped with drafting and code; the author made every decision. See the README.

## Key references

- Hidalgo, Klinger, Barabási, Hausmann (2007). The product space conditions the development of nations. *Science* 317.
- Hidalgo, Hausmann (2009). The building blocks of economic complexity. *PNAS* 106.
- Gaulier, Zignago (2010). BACI: international trade database at the product level. CEPII working paper 2010-23.
- Asher, Lunt, Matsuura, Novosad (2021). Development research at high geographic resolution: an analysis of night-lights, firms, and poverty in India using the SHRUG open data platform. *World Bank Economic Review* 35.
