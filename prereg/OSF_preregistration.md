# Preregistration: Can a language model restricted to checked numbers predict regional diversification better than relatedness and machine learning? A rolling history test on countries and Indian states, 2000–2026

**Author:** KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
**ORCID:** https://orcid.org/0009-0008-5261-043X
**Affiliations:** 1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; 2) KP26 Research Lab, London, UK
*Conducted independently; not an official Brunel University London project.*
*KP26 Research Lab is the author's personal research name. It is not a registered company.*

Template: OSF "Preregistration for secondary data analysis". Status: FINAL v0.5 for submission (14 December 2026). v0.5 fixes every item that was marked [CONFIRM], as decided by the author on 14 December 2026: the India main test is census 2005 to census 2013; ILOSTAT country employment is added as a tested group (section 2.1, item 4); Indian state exports from DGCI&S are used for forward-looking lists only (item 3); the safety lists are fixed (section 4.7); section 4.9 is kept. Software version 0.5.0 adds the two data loaders and the forecast-only setting; no method, metric, test year or check changed. v0.4.1 changes the second affiliation (KP26 Research Lab, London, UK) and adds section 4.9 (live stage after registration; descriptive only, marked [CONFIRM]). v0.4 changes only branding (KP26 Research Lab) and the code licence (AGPL-3.0-only from software 0.4.0); there is no change to methods, data, test years, scoring or checks. v0.2 added safe self-tuning of method B (section 3.3) and the safety policy for displayed recommendations (section 4.7). v0.3 adds known-answer checks for every scorer (section 4.8), Indian state, district and taluka data from the Economic Census (sections 2.1, 3.1, 3.2), and discloses an exploratory run on early years made before registration (section 2.2). The registered configuration file is `config_confirmatory.yaml`.
Licence: CC BY 4.0.

---

## 1. Study information

### 1.1 Research questions
RQ1. Does a supervised machine learning model (gradient boosting) predict which activities a place will newly develop a revealed comparative advantage (RCA) in better than the classic relatedness-density measure?
RQ2. Does a language model that may only re-rank candidates using computed, checked features (no free-form numbers) improve on the machine learning ranking?
RQ3. Does the language-model method improve on relatedness density?
RQ4 (descriptive). How stable are these differences across all cutoff years from 2002 to the latest year with an observable outcome?

### 1.2 Hypotheses (confirmatory)
For each data group (outcome × level, see 3.1), at the primary cutoff year 2015 for yearly data, and 2005 for census data (outcome = the 2013 Economic Census; see 3.2), with mean per-place ROC AUC as the primary metric:
- **H1:** AUC(B, gradient boosting) > AUC(A, relatedness density).
- **H2:** AUC(C, language model with checked numbers) > AUC(B), tested separately for each preregistered model.
- **H3:** AUC(C) > AUC(A), tested separately for each preregistered model.

Tests are two-sided; a hypothesis is supported only if the Holm-adjusted p < 0.05 **and** the mean difference is positive.

## 2. Data description

### 2.1 Datasets
1. CEPII BACI, HS92 revision, bilateral trade flows aggregated to exporter × HS 4-digit product × year, 2000 to the latest released year (expected 2023 or 2024). Exports of each country = sum over all importers.
2. **Economic Census of India**, rounds 1990, 1998, 2005 and 2013, as harmonised in SHRUG v2 (Development Data Lab; Asher, Lunt, Matsuura and Novosad 2021; Harvard Dataverse doi:10.7910/DVN/DPESAK). Employment in 90 harmonised industry groups (SHRIC, the same categories in every round), added up from villages and towns to 2011 census states, districts and sub-districts (talukas/tehsils) so that places are comparable across rounds (`rof/data/shrug.py`). Licence of SHRUG data: CC BY-NC-SA 4.0; every table derived from it carries that licence.
3. **Indian exports by state of origin**, HS 4-digit products, in US$, by financial year (April to March), from DGCI&S (Directorate General of Commercial Intelligence and Statistics, Kolkata), Foreign Trade Data Dissemination Portal, guest report "State Of Origin By Commodity" (https://ftddp.dgciskol.gov.in/dgcis/guestindex.html; the same DGCI&S figures as the NIRYAT portal, whose website could not be reached with a valid security certificate on 14 December 2026). Financial years from 2017-18 to the latest complete year (`rof/data/dgcis.py`). This series is too short for the history test, so it is used **only for forward-looking opportunity lists** for Indian states (group exports_state; `data.forecast_only_groups`). It is not part of any hypothesis, test or metric. DGCI&S notes that the state of origin is reported by exporters and not checked; rows with an unspecified state are dropped.
4. **Country employment by industry**: ILOSTAT indicator EMP_TEMP_SEX_EC2_NB_A (employment by economic activity, ISIC Rev.4 2-digit divisions, both sexes, annual; International Labour Organization, licence CC BY 4.0), downloaded from https://rplumber.ilo.org (`rof/data/ilostat.py`). Regional aggregates and ISIC Rev.3 rows are dropped. **Balanced panel:** a missing year would look like "no jobs" and create invented new industries, so only countries with data in every year from 2008 to 2020 are used, and only those years (35 countries, 89 industries; 28 of the 35 are in Europe). Within these countries, industries missing in some years (2,339 of the country-industry-year values) are filled by a straight line between reported years, or by the nearest reported year at the start or end; industries never reported for a country count as 0. This group (employment_country) is tested like the others, with primary cutoff 2015 (outcome years 2019 and 2020). Because the panel starts in 2008, method B has one past cutoff (2010) to learn from at 2015, so its self-tuning (3.3) falls back to the default settings there; this is a property of the data, fixed in advance.

Any group with fewer than 10 places is not analysed.

### 2.2 Prior knowledge of the data
The software was developed and tested on synthetic data generated by `rof/data/synthetic.py`. **Exploratory run before registration (decided by the author, 2 November 2026):** to check that the full pipeline and every known-answer check work on real data, the author ran the study once on real data with `run_type: exploratory` (`config_exploratory.yaml`). That run tested only early 'today' years: yearly data (BACI) cutoffs 2002 to 2009, whose outcomes end by 2014, and census data (Economic Census) cutoffs 1990 and 1998, with the 2013 census removed from the data. The outcome years of the confirmatory tests (2012 and 2015 for yearly data, the 2013 census for census data) were therefore not looked at. The exploratory run id, its manifest and its SHA-256 sums are deposited with this registration (run `20261102T171906Z_real_7bd75ae9`, software 0.3.0; SHA-256 of its SHA256SUMS.txt: `aa72b967b485026f66fb68063619c19c3e00bd80ea3bda74c744495a4bcf606c`; all 2,712 files verified), and its results are reported as exploratory only. Forward-looking opportunity lists for today were also produced; they contain no measure of predictive accuracy. **What the exploratory run changed:** its first version showed that two of the known-answer checks (4.8) were badly designed: G3 used a fixed pass mark (AUC 0.70) that even a perfect method could not reach on the real data (best possible 0.67 to 0.76), and G4 trained B on shuffled outcomes, which need not give exactly 0.5. Both were redesigned as written in 4.8 before this registration. It also showed a bug in the pooled comparison (methods compared over different sets of years), which was fixed. These changes depend only on invented or shuffled outcomes and on code correctness, not on how well any method predicted. **Looked at before registration for the two sources added on 14 December 2026:** for ILOSTAT, only which country-years exist (to choose the balanced panel; counts of countries per year and per year range); for DGCI&S, the number of rows and the state names in financial years 2017-18 and 2023-24 (to write the loader). No relation between any feature and any later outcome was computed for these sources, and no method was run on them before registration. The author is aware of the published literature on relatedness (Hidalgo et al. 2007; Hausmann & Hidalgo 2009; Tacchella et al. 2021) and its general finding that relatedness predicts diversification.

### 2.3 Data access and timing
Real data were downloaded on 2 November 2026 for the exploratory run described in 2.2 (BACI HS92 V202601, zip SHA-256 43259580…4faf; SHRUG v2 files, SHA-256 in `data/raw/shrug/SHA256SUMS_download.txt`). ILOSTAT and DGCI&S data were downloaded on 14 December 2026 (SHA-256 of each file in `data/raw/FETCHED.json` and in the run manifest). The confirmatory run uses `config_confirmatory.yaml` (`run_type: confirmatory`, language-model provider Ollama) and starts only after registration. The SHA-256 of every input file is recorded in the run manifest.

## 3. Variables

### 3.1 Units and groups
Unit of analysis: place × activity × cutoff year. Tested groups: exports_country (BACI); employment_country (ILOSTAT); employment_state, employment_district and employment_taluka (Economic Census). Forecast-only group (no test): exports_state (DGCI&S).

### 3.2 Definitions (all computed in `rof/features.py`, `rof/complexity.py`)
- RCA(p,a,t) = (x_pa / x_p) / (x_a / x), Balassa index within the group.
- Smoothed RCA = mean RCA over years t−2..t.
- Strong: smoothed RCA ≥ 1.0. Candidate: smoothed RCA < 0.5 at the cutoff and positive total value of the place and of the activity.
- **Outcome (label):** candidate becomes strong: mean RCA over years [t+h−1, t+h] ≥ 1.0, with h = 5. For cutoffs where t+5 is beyond the data, h = last year − t (rolling analysis only).
- Proximity φ_ab = Σ_p M_pa M_pb / max(u_a, u_b) computed from the strong-matrix M at the cutoff. Density = Σ_b M_pb φ_ab / Σ_b φ_ab.
- **Census data (years with gaps, here 1990, 1998, 2005, 2013):** each census is one 'today' year; strength is RCA in that census year (no 3-year smoothing); RCA trend and activity growth compare with the previous census (growth per year); the outcome is strength (RCA ≥ 1.0) in the next census. The ML model is trained only on earlier census pairs whose outcome census is on or before the cutoff.
- ECI/PCI: second eigenvector method, standardised (computed on the smaller side of the place × activity matrix and mapped to the other side; mathematically identical).
- Features for ML methods: density, current RCA, RCA trend, PCI, ECI, log place size, log activity size, activity world growth, place diversity, activity ubiquity.

### 3.3 Methods compared
- **R** random ordering (sanity floor; descriptive).
- **A** relatedness density (score = density).
- **B1** logistic regression and **B2** random forest on the same features (descriptive benchmarks).
- **B** histogram gradient boosting (scikit-learn; parameters in `config.yaml`), trained only on earlier cutoffs whose outcome window ended on or before the prediction cutoff (no look-ahead; enforced by an assertion and a unit test). **Safe self-tuning (decided by the author, 29 October 2026):** at each cutoff, B's settings are chosen from a fixed grid of four settings (listed in `config.yaml`, `ml_tuning.grid`) by holding out the newest training cutoff as a validation year, training each setting on the older training cutoffs, and keeping the setting with the highest validation AUC; the chosen setting is then refit on all training rows. Only rows whose outcome window ended on or before the prediction cutoff are used, so the tested years are never seen. Every choice and its validation scores are recorded in the run manifest. B1 and B2 use fixed settings. Method C re-ranks the tuned B.
- **C** language model re-ranks the top 25 candidates of B for each place, using only the computed features, given in random order with **names hidden** (anonymous codes) to prevent use of memorised post-cutoff history. Models (decided by the author, 28 October 2026): **Qwen2.5 7B Instruct (`qwen2.5:7b-instruct`) and Llama 3.1 8B Instruct (`llama3.1:8b`)**, both open-weight, run locally via Ollama, temperature 0, seed 20261028. Each model is a separate method (`C_qwen2.5-7b-instruct`, `C_llama3.1-8b`). The exact model digests reported by Ollama are recorded in the run manifest (`llm_models_used`). Candidates outside the top 25 keep B's order. If the model fails or returns invalid output, B's order is used and the failure is logged.

## 4. Analysis plan

### 4.1 Metrics
Per place: ROC AUC (primary), average precision, and precision at 10 (secondary). Places with no positive or no negative candidates have undefined AUC/AP and are excluded from those metrics only.

### 4.2 Confirmatory tests
At the primary cutoff 2015, for each group: paired comparison over places of per-place AUC, for pairs (A,B), and (B,C) and (A,C) for each of the two models (five comparisons per group). Statistic: mean difference; 95% CI from 10,000 bootstrap resamples of places (seed 20261028); p-value from the Wilcoxon signed-rank test (zero_method = "zsplit"). Holm correction across all pairs and groups within the AUC family.

### 4.3 Secondary and exploratory analyses
- Same tests for AP and P@10 (separate Holm families).
- Pooled: per-place metric averaged over all cutoffs, same tests (labelled secondary).
- Leaderboard by cutoff year for all methods (descriptive).
- Plans: the share of AI-written plans that pass the number checker (descriptive).

### 4.4 Inference criteria
α = 0.05 after Holm. Effect sizes with 95% CIs are reported regardless of significance. Null results will be reported in full.

### 4.5 Robustness
Alternative primary year 2012 (avoids COVID years in the outcome window); thresholds candidate < 0.25 and success ≥ 1.0; horizon 3. All reported as robustness, not confirmatory.

### 4.6 Deviations
Any deviation from this plan will be listed in a "Deviations" table in the paper with reasons.

### 4.7 Safety policy for displayed recommendations (does not affect any analysis)
A fixed policy file (`safety/safety_policy.yaml`, SHA-256 recorded in every run manifest) assigns each activity to one of three levels. Level 1 (arms and ammunition, HS 93; armoured fighting vehicles, HS 8710; explosives and detonators, HS 3601 to 3603) is never shown as a recommendation in the forecasts, reports or app; every held-back candidate is written to `forecast/safety_exclusions_log.csv` with its score and the rank it would have had. Level 2 (radioactive materials, hazardous chemicals, tobacco, pollution-heavy activities) is shown at its unchanged rank with a warning label and source. Level 3 is shown normally.
The policy is applied only after scoring and only to the forward-looking recommendation lists. All confirmatory, secondary, exploratory and robustness analyses in sections 4.1 to 4.5 use every candidate activity, including levels 1 and 2. The lists were fixed by the author on 14 December 2026: radioactive materials, hazardous chemicals and tobacco carry their HS and treaty sources; the pollution-heavy list is the author's own list (not a published classification), covering coal, coke, crude oil, refined petroleum and cement products and industry divisions 19, 23 and 24 (NIC and ISIC Rev.4); a planned row for goods with child or forced labour risk was removed because it had no codes and no published source. Any change to the policy after registration is listed as a deviation.

### 4.8 Known-answer checks (validity gates), run before any result is read
Why: an automatic scorer can run without errors and still measure nothing. In the author's earlier preregistered study (Patel 2026), a widely used scoring model returned near-identical scores for every input and only a known-answer check, added after the results, exposed it. Here the checks are fixed in advance and run inside every run, on the study's own data (`rof/checks.py`; thresholds in `config.yaml`, section `checks`; results in `checks/known_answer_checks.csv` and `.md`).
- **G1 metric code:** on hand-made cases, perfect scores give AUC 1, reversed scores AUC 0, constant scores AUC 0.5, and precision at k is exact.
- **G2 number checker:** a correct number passes; a wrong number, alone or among correct ones, is rejected.
- **G3 planted signal:** at the primary cutoff (or the latest tested cutoff), outcomes are replaced by invented outcomes drawn from a known rule on features standardised within each place (for A: density; for B: 1.0·density + 0.8·current RCA − 0.6·ubiquity, planted in the past training years and in the test year). The strength of the rule is chosen from a fixed list so that the best possible mean AUC (scoring by the true probabilities) is about 0.85. Each method must reach at least 0.5 + 0.8 × (best possible − 0.5).
- **G4 shuffled answers:** the real outcomes are shuffled within each place while the scores of A and B stay as they are; both must give mean AUC within 0.5 ± max(0.03, 3 standard errors). Anything else means scores and outcomes are linked inside the evaluation code.
- **G5 flat scores:** a method may give the same score to every candidate in at most 50% of places.
- **G6 AI known answer** (each language model): on 20 made-up places with 10 candidates and one obviously best code (method B's score is equal for all, so only the numbers reveal it), the model must pick the best code in ≥ 80% (chance 10%), must not repeat the shown order in more than 50%, and must give a valid answer in ≥ 80%. In the history test, the model must change method B's top 25 in more than 5% of places.
None of the gates measures accuracy on real outcomes (G3 uses invented outcomes, G4 shuffled outcomes, G5 and G6 no outcomes). **Consequence of a failure:** the affected method is still run, and its registered tests are reported in full but labelled "uninformative"; it is not replaced by another model or setting. A failure of G1 makes every test uninformative until fixed; such a fix is listed as a deviation.

### 4.9 Live stage after registration (descriptive; not a confirmatory test)
After registration, forward-looking recommendation lists are published as sealed "issues" (`docs/LIVE_PROTOCOL.md`). On 5 January, April, July and October the public data sources are checked; an issue is made only when a source has a newer version than the previous issue used. Each issue copies the forecast files of one run of the registered code and configuration without change (method B; method C where its gates pass), is sealed with SHA-256 before any outcome exists, and is never edited. A country issue made from data year Y is scored once, when BACI contains year Y + 5, with the metrics of section 4.1 against R and A. These scores are reported as descriptive results; they do not change any confirmatory test in section 4.2. Issues made before registration are labelled "practice", are kept in a separate folder and are never scored. One practice issue (2026-Q4) exists; it was made from the exploratory run of section 2.2 (countries: data year 2024; India: census 2005 with the 2013 census removed) and no outcome for it has been looked at.

## 5. Reproducibility
- Open source code: AGPL-3.0-only from software version 0.4.0 (versions 0.1.0 to 0.3.0 remain MIT); outputs CC BY 4.0.
- Fixed seeds; pinned package versions (`requirements.txt`); Dockerfile.
- Each run writes `manifest.json` (config, inputs and outputs with SHA-256, environment, stages, warnings), `SHA256SUMS.txt`, full logs, and every language-model prompt and response with their SHA-256 (`logs/llm_calls.jsonl`).
- `python -m rof verify` re-checks every file fingerprint.
- Each run writes `READ_ME_FIRST` (results at a glance), `DATA_DICTIONARY` (every column explained) and `COMPARISON_WITH_PREVIOUS_RUN.md`; every run is appended to `outputs/run_history.jsonl`. The run history is descriptive only: nothing in the methods is changed automatically between runs.
- Each run also stores a copy of the safety policy used (`safety_policy_used.yaml`) and the exclusions and warnings logs.

## 6. Other
No human participants. No personal data. Computational study only.

**Use of AI assistance:** An AI assistant (Claude, by Anthropic) was used to help draft text, write and test code, and prepare documents. The research idea, the study design and every key decision were made by the author, who reviewed all outputs and takes full responsibility for the work. (This is separate from method C, the language models being tested in the study.)

## References
- Patel, K. S. (2026). Structured, score-like input conditioning for full-ensemble AI music generation: a preregistered computational study. Preprint, version 1. Preregistration: https://doi.org/10.17605/OSF.IO/AMBGF
- Asher, S., Lunt, T., Matsuura, R., & Novosad, P. (2021). Development research at high geographic resolution: an analysis of night-lights, firms, and poverty in India using the SHRUG open data platform. *The World Bank Economic Review*, 35(4).
- Balassa, B. (1965). Trade liberalisation and revealed comparative advantage. *The Manchester School*.
- Hidalgo, C. A., Klinger, B., Barabási, A.-L., & Hausmann, R. (2007). The product space conditions the development of nations. *Science*.
- Hidalgo, C. A., & Hausmann, R. (2009). The building blocks of economic complexity. *PNAS*.
- Tacchella, A., Zaccaria, A., Miccheli, M., & Pietronero, L. (2021). Relatedness in the era of machine learning. arXiv:2103.06017.
- Gaulier, G., & Zignago, S. (2010). BACI: International trade database at the product-level. CEPII Working Paper 2010-23.
