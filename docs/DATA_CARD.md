# Data card: Regional Opportunity Finder outputs

**KP26 Research Lab** · **Author:** KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent) · ORCID https://orcid.org/0009-0008-5261-043X  
Affiliations: 1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; 2) KP26 Research Lab, London, UK. *Conducted independently; not an official Brunel University London project.* *KP26 Research Lab is the author's personal research name. It is not a registered company.*  
Licence: CC BY 4.0 (outputs). Input data keep their own licences.

## What the outputs are
- `forecast/opportunities.csv`: for each place and group, the top 10 activities ranked by the chosen method, with features (relatedness density, strength in the newest year `rca_now`, product complexity PCI, model chance, world market size and growth), the activities it is linked to, and `fact_sha256`, a fingerprint of the facts in that row.
- `forecast/strengths.csv`: the 10 largest activities (by value) that each place is strong in (RCA ≥ 1; average of the last three years, census data: the census year).
- Safety columns in `forecast/opportunities.csv`: `rank_all` (rank among all candidates, before the safety policy), `safety_level` (2 = shown with a warning, 3 = normal), `safety_rule`, `safety_label`, `safety_warning`, `safety_source`.
- `forecast/safety_exclusions_log.csv`: every level 1 candidate (weapons, explosives) held back from the recommendations, with its score, the rank it would have had, and the rule.
- `forecast/safety_warnings_log.csv`: every shown opportunity that carries a level 2 warning.
- `backtest/results_per_place.csv`: AUC, average precision and top-10 hit rate per place, method and cutoff year.
- `backtest/comparisons.csv`: paired tests between methods (bootstrap CI, Wilcoxon p, Holm-adjusted p).
- `backtest/leaderboard_by_year.csv`: mean scores per method and year.

## How they were made
Public statistics only; no personal data; no human participants. Every number is computed by deterministic code in `rof/`. Language-model output is limited to re-ranking and plan text, and the plan text passes a number checker (digits, not units) or is replaced by a template.

## Known limits
- AI-written plans: the number checker compares the digits with the facts, not the unit. In the registered run most plans about jobs put a money sign on a number of jobs, and many add a wrong size word such as "million" (counted in `docs/RESULTS.md`, "The AI's answers"). Do not quote these plans.
- "World" numbers (`world_size`, `growth_pct_per_year`) are totals over all places of the data group: for Indian groups all of India, for countries by jobs the 35 countries with complete data.
- `rca_now` is the strength (RCA) of the newest year alone. Whether a place is strong, or an activity is a candidate, is decided with the average of three years. So a candidate can have `rca_now` of 0.5 or more: in the registered run 1,294 of the 2,260 country export rows, and 178 of them 1.00 or more. The run's own `DATA_DICTIONARY` describes this column wrongly (`ISSUES.md` 28). For census data both are the census year.
- Product names are short: the first words of the first product in a customs group (HS 1992, 4 digits). Several groups share one name (15 different codes are called "Wood"), and in 378 of the 1,241 groups the name covers only a part ("Rangefinders", HS 9015, stands for all surveying equipment). Use `activity_id`, the customs code, to tell them apart and to count. The official names of every group are in `docs/PRODUCT_NAMES.md`. In the sealed files four country names have a broken encoding (such as "TÃ¼rkiye") and Sudan is called "Sudan (...2011)"; use `place_id`. Names of industries are copied from SHRUG as they are, also with its spelling mistakes ("Pipline transport", "Sale and of motor vehicles").
- RCA measures relative strength, not absolute size or welfare. A high-chance opportunity can still be small or low paid.
- Trade data record where goods are exported from, which can differ from where they are made (re-exports).
- State-level data cover fewer years and may change definitions over time.
- Job data of countries (ILOSTAT): Iran's jobs for 2008 to 2012 carry the codes of an older industry list, and Slovakia has years with up to 75% of its jobs under "not elsewhere classified". Do not use the lists for countries by jobs (`employment_country`). Facts: `docs/DATA_BREAKS.md`.
- India's Economic Census (via SHRUG) is taken every 7 to 8 years (1990, 1998, 2005, 2013), counts jobs in establishments (not exports), and its 1990 round covers fewer districts. For India, "the next few years" means "by the next census".
- **Licence of India outputs:** tables and reports built from SHRUG data carry CC BY-NC-SA 4.0 (non-commercial, share-alike), not CC BY. Lists for Indian state exports are made from DGCI&S data: non-commercial use with credit only, and the data table itself may not be published.
- Results are chances based on past patterns; shocks (pandemics, wars, policy) can break them.
- Synthetic demo outputs are tagged "(synthetic)" and say nothing about real places.

## Reader guides and run history
Each run folder has `READ_ME_FIRST` (results at a glance), `DATA_DICTIONARY` (every column explained) and `COMPARISON_WITH_PREVIOUS_RUN.md`. `outputs/run_history.jsonl` keeps one line per run. Method B is tuned at each cutoff on past years only (`ml_tuning` in `config.yaml`); the choices are in the manifest.

## Known-answer checks
Every run tests every scorer on cases with a known answer before its results are read (`checks/known_answer_checks.md`). A method that fails is reported as uninformative, not replaced. Exploratory runs made before registration (`config_exploratory.yaml`) test only early years and carry an EXPLORATORY banner.

## Safety
The safety policy (`safety/safety_policy.yaml`, see `docs/SAFETY.md`) changes only what is shown as a recommendation, never a score. All history-test outputs include every activity. The level 2 lists were confirmed by the author on 14 December 2026 and are part of the OSF registration.

## Use of AI assistance
An AI assistant (Claude, by Anthropic) was used to help draft text, write and test code, and prepare documents. The research idea, the study design and every key decision were made by the author, who reviewed all outputs and takes full responsibility for the work.

## Intended use
Research, teaching and first-stage screening by planners. Not for automatic decisions about funding or people. Must not be used to plan harm to people.
