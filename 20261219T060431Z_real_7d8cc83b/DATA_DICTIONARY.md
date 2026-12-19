# Data dictionary: every column of every table in this run

## `backtest/comparisons.csv`

| column | meaning |
|---|---|
| `analysis` | primary (main preregistered year) or pooled (all years averaged) |
| `group` | Data group: outcome and level, for example exports_country or employment_state ('all' or 'probe' = general known-answer checks) |
| `metric` | Score compared (auc, ap or p_at_10) |
| `method_a` | First method in the comparison |
| `method_b` | Second method; a positive difference means method_b did better |
| `n_places` | Number of places in the paired comparison |
| `mean_diff` | Average of (method_b minus method_a) over places |
| `ci_low` | Lower end of the 95% bootstrap interval of mean_diff |
| `ci_high` | Upper end of the 95% bootstrap interval of mean_diff |
| `p_value` | Wilcoxon signed-rank p-value before correction |
| `mean_a` | Average score of method_a |
| `mean_b` | Average score of method_b |
| `p_holm` | p-value after Holm correction (use this one) |
| `gate_status` | passed, or 'uninformative' if a method in the pair failed a known-answer check (see checks/) |

## `backtest/leaderboard_by_year.csv`

| column | meaning |
|---|---|
| `group` | Data group: outcome and level, for example exports_country or employment_state ('all' or 'probe' = general known-answer checks) |
| `cutoff` | 'Today' year: features use only data up to this year |
| `method` | Method code (R_random, A_density, B1_logit, B2_forest, B_ml, C_<model>) |
| `auc` | AUC for this place (0.5 = guessing, 1 = perfect) |
| `ap` | Average precision for this place |
| `p_at_10` | Share of this place's top 10 that came true (0 to 1) |

## `backtest/predictions_primary_employment_country.csv`

| column | meaning |
|---|---|
| `place_id` | Place code: ISO3 for countries, IN-xx for Indian states |
| `activity_id` | Product code (HSxxxx) or industry code (for example NIC13); demo data use P### and I### |
| `cutoff` | 'Today' year: features use only data up to this year |
| `horizon` | Years ahead the outcome is checked (5; shorter for recent cutoffs) |
| `label` | Outcome: 1 = became strong within the horizon, 0 = did not, empty = not yet known |
| `density` | Relatedness density, 0 to 1 |
| `score_R_random` | Score given by the method named after score_ (higher = more likely) (R_random) |
| `score_A_density` | Score given by the method named after score_ (higher = more likely) (A_density) |
| `score_B_ml` | Score given by the method named after score_ (higher = more likely) (B_ml) |
| `score_B1_logit` | Score given by the method named after score_ (higher = more likely) (B1_logit) |
| `score_B2_forest` | Score given by the method named after score_ (higher = more likely) (B2_forest) |
| `score_C_qwen2.5-7b-instruct` | Score given by the method named after score_ (higher = more likely) (C_qwen2.5-7b-instruct) |
| `score_C_llama3.1-8b` | Score given by the method named after score_ (higher = more likely) (C_llama3.1-8b) |

## `backtest/predictions_primary_employment_district.csv`

| column | meaning |
|---|---|
| `place_id` | Place code: ISO3 for countries, IN-xx for Indian states |
| `activity_id` | Product code (HSxxxx) or industry code (for example NIC13); demo data use P### and I### |
| `cutoff` | 'Today' year: features use only data up to this year |
| `horizon` | Years ahead the outcome is checked (5; shorter for recent cutoffs) |
| `label` | Outcome: 1 = became strong within the horizon, 0 = did not, empty = not yet known |
| `density` | Relatedness density, 0 to 1 |
| `score_R_random` | Score given by the method named after score_ (higher = more likely) (R_random) |
| `score_A_density` | Score given by the method named after score_ (higher = more likely) (A_density) |
| `score_B_ml` | Score given by the method named after score_ (higher = more likely) (B_ml) |
| `score_B1_logit` | Score given by the method named after score_ (higher = more likely) (B1_logit) |
| `score_B2_forest` | Score given by the method named after score_ (higher = more likely) (B2_forest) |
| `score_C_qwen2.5-7b-instruct` | Score given by the method named after score_ (higher = more likely) (C_qwen2.5-7b-instruct) |
| `score_C_llama3.1-8b` | Score given by the method named after score_ (higher = more likely) (C_llama3.1-8b) |

## `backtest/predictions_primary_employment_state.csv`

| column | meaning |
|---|---|
| `place_id` | Place code: ISO3 for countries, IN-xx for Indian states |
| `activity_id` | Product code (HSxxxx) or industry code (for example NIC13); demo data use P### and I### |
| `cutoff` | 'Today' year: features use only data up to this year |
| `horizon` | Years ahead the outcome is checked (5; shorter for recent cutoffs) |
| `label` | Outcome: 1 = became strong within the horizon, 0 = did not, empty = not yet known |
| `density` | Relatedness density, 0 to 1 |
| `score_R_random` | Score given by the method named after score_ (higher = more likely) (R_random) |
| `score_A_density` | Score given by the method named after score_ (higher = more likely) (A_density) |
| `score_B_ml` | Score given by the method named after score_ (higher = more likely) (B_ml) |
| `score_B1_logit` | Score given by the method named after score_ (higher = more likely) (B1_logit) |
| `score_B2_forest` | Score given by the method named after score_ (higher = more likely) (B2_forest) |
| `score_C_qwen2.5-7b-instruct` | Score given by the method named after score_ (higher = more likely) (C_qwen2.5-7b-instruct) |
| `score_C_llama3.1-8b` | Score given by the method named after score_ (higher = more likely) (C_llama3.1-8b) |

## `backtest/predictions_primary_employment_taluka.csv`

| column | meaning |
|---|---|
| `place_id` | Place code: ISO3 for countries, IN-xx for Indian states |
| `activity_id` | Product code (HSxxxx) or industry code (for example NIC13); demo data use P### and I### |
| `cutoff` | 'Today' year: features use only data up to this year |
| `horizon` | Years ahead the outcome is checked (5; shorter for recent cutoffs) |
| `label` | Outcome: 1 = became strong within the horizon, 0 = did not, empty = not yet known |
| `density` | Relatedness density, 0 to 1 |
| `score_R_random` | Score given by the method named after score_ (higher = more likely) (R_random) |
| `score_A_density` | Score given by the method named after score_ (higher = more likely) (A_density) |
| `score_B_ml` | Score given by the method named after score_ (higher = more likely) (B_ml) |
| `score_B1_logit` | Score given by the method named after score_ (higher = more likely) (B1_logit) |
| `score_B2_forest` | Score given by the method named after score_ (higher = more likely) (B2_forest) |
| `score_C_qwen2.5-7b-instruct` | Score given by the method named after score_ (higher = more likely) (C_qwen2.5-7b-instruct) |
| `score_C_llama3.1-8b` | Score given by the method named after score_ (higher = more likely) (C_llama3.1-8b) |

## `backtest/predictions_primary_exports_country.csv`

| column | meaning |
|---|---|
| `place_id` | Place code: ISO3 for countries, IN-xx for Indian states |
| `activity_id` | Product code (HSxxxx) or industry code (for example NIC13); demo data use P### and I### |
| `cutoff` | 'Today' year: features use only data up to this year |
| `horizon` | Years ahead the outcome is checked (5; shorter for recent cutoffs) |
| `label` | Outcome: 1 = became strong within the horizon, 0 = did not, empty = not yet known |
| `density` | Relatedness density, 0 to 1 |
| `score_R_random` | Score given by the method named after score_ (higher = more likely) (R_random) |
| `score_A_density` | Score given by the method named after score_ (higher = more likely) (A_density) |
| `score_B_ml` | Score given by the method named after score_ (higher = more likely) (B_ml) |
| `score_B1_logit` | Score given by the method named after score_ (higher = more likely) (B1_logit) |
| `score_B2_forest` | Score given by the method named after score_ (higher = more likely) (B2_forest) |
| `score_C_qwen2.5-7b-instruct` | Score given by the method named after score_ (higher = more likely) (C_qwen2.5-7b-instruct) |
| `score_C_llama3.1-8b` | Score given by the method named after score_ (higher = more likely) (C_llama3.1-8b) |

## `backtest/results_per_place.csv`

| column | meaning |
|---|---|
| `group` | Data group: outcome and level, for example exports_country or employment_state ('all' or 'probe' = general known-answer checks) |
| `cutoff` | 'Today' year: features use only data up to this year |
| `horizon` | Years ahead the outcome is checked (5; shorter for recent cutoffs) |
| `is_primary` | True if this cutoff is the preregistered main year of the group (2015 for yearly data, 2005 for census data) |
| `method` | Method code (R_random, A_density, B1_logit, B2_forest, B_ml, C_<model>) |
| `place_id` | Place code: ISO3 for countries, IN-xx for Indian states |
| `n` | Number of candidate activities scored for this place |
| `positives` | How many of those candidates really became strong |
| `auc` | AUC for this place (0.5 = guessing, 1 = perfect) |
| `ap` | Average precision for this place |
| `p_at_10` | Share of this place's top 10 that came true (0 to 1) |

## `checks/known_answer_checks.csv`

| column | meaning |
|---|---|
| `gate` | Which known-answer check (G1 to G6; see checks/known_answer_checks.md) |
| `group` | Data group: outcome and level, for example exports_country or employment_state ('all' or 'probe' = general known-answer checks) |
| `method` | Method code (R_random, A_density, B1_logit, B2_forest, B_ml, C_<model>) |
| `what` | What was tested, in plain words |
| `measured` | The number the check measured |
| `expected` | The value or range a working method must give |
| `passed` | True if the check passed |
| `meaning` | What passing this check shows |

## `data/prepared_employment_country.csv`

| column | meaning |
|---|---|
| `outcome` | exports or employment |
| `place_level` | country or state |
| `place_id` | Place code: ISO3 for countries, IN-xx for Indian states |
| `place_name` | Readable place name |
| `parent_id` | Country of a state, or continent of a country |
| `continent` | Continent name |
| `activity_id` | Product code (HSxxxx) or industry code (for example NIC13); demo data use P### and I### |
| `activity_name` | Readable product or industry name |
| `year` | Calendar year |
| `value` | Export value in USD, or number of employees |

## `data/prepared_employment_district.csv`

| column | meaning |
|---|---|
| `outcome` | exports or employment |
| `place_level` | country or state |
| `place_id` | Place code: ISO3 for countries, IN-xx for Indian states |
| `place_name` | Readable place name |
| `parent_id` | Country of a state, or continent of a country |
| `continent` | Continent name |
| `activity_id` | Product code (HSxxxx) or industry code (for example NIC13); demo data use P### and I### |
| `activity_name` | Readable product or industry name |
| `year` | Calendar year |
| `value` | Export value in USD, or number of employees |

## `data/prepared_employment_state.csv`

| column | meaning |
|---|---|
| `outcome` | exports or employment |
| `place_level` | country or state |
| `place_id` | Place code: ISO3 for countries, IN-xx for Indian states |
| `place_name` | Readable place name |
| `parent_id` | Country of a state, or continent of a country |
| `continent` | Continent name |
| `activity_id` | Product code (HSxxxx) or industry code (for example NIC13); demo data use P### and I### |
| `activity_name` | Readable product or industry name |
| `year` | Calendar year |
| `value` | Export value in USD, or number of employees |

## `data/prepared_employment_taluka.csv`

| column | meaning |
|---|---|
| `outcome` | exports or employment |
| `place_level` | country or state |
| `place_id` | Place code: ISO3 for countries, IN-xx for Indian states |
| `place_name` | Readable place name |
| `parent_id` | Country of a state, or continent of a country |
| `continent` | Continent name |
| `activity_id` | Product code (HSxxxx) or industry code (for example NIC13); demo data use P### and I### |
| `activity_name` | Readable product or industry name |
| `year` | Calendar year |
| `value` | Export value in USD, or number of employees |

## `data/prepared_exports_country.csv`

| column | meaning |
|---|---|
| `outcome` | exports or employment |
| `place_level` | country or state |
| `place_id` | Place code: ISO3 for countries, IN-xx for Indian states |
| `place_name` | Readable place name |
| `parent_id` | Country of a state, or continent of a country |
| `continent` | Continent name |
| `activity_id` | Product code (HSxxxx) or industry code (for example NIC13); demo data use P### and I### |
| `activity_name` | Readable product or industry name |
| `year` | Calendar year |
| `value` | Export value in USD, or number of employees |

## `data/prepared_exports_state.csv`

| column | meaning |
|---|---|
| `outcome` | exports or employment |
| `place_level` | country or state |
| `place_id` | Place code: ISO3 for countries, IN-xx for Indian states |
| `place_name` | Readable place name |
| `parent_id` | Country of a state, or continent of a country |
| `continent` | Continent name |
| `activity_id` | Product code (HSxxxx) or industry code (for example NIC13); demo data use P### and I### |
| `activity_name` | Readable product or industry name |
| `year` | Calendar year |
| `value` | Export value in USD, or number of employees |

## `forecast/opportunities.csv`

| column | meaning |
|---|---|
| `place_id` | Place code: ISO3 for countries, IN-xx for Indian states |
| `activity_id` | Product code (HSxxxx) or industry code (for example NIC13); demo data use P### and I### |
| `cutoff` | 'Today' year: features use only data up to this year |
| `horizon` | Years ahead the outcome is checked (5; shorter for recent cutoffs) |
| `density` | Relatedness density, 0 to 1 |
| `rca_now` | Current strength score (RCA, 3-year average); below 0.5 for every candidate |
| `rca_trend` | Change in RCA over the 3-year window |
| `pci` | Product (activity) complexity, standardised |
| `eci` | Economic complexity of the place, standardised |
| `log_place_size` | log(1 + total exports or jobs of the place) |
| `log_activity_size` | log(1 + world total of the activity) |
| `activity_growth` | Yearly log growth of the activity's world total |
| `diversity` | Number of activities the place is strong in |
| `ubiquity` | Number of places strong in the activity |
| `value_now` | Current exports (USD) or jobs of the place in the activity |
| `label` | Outcome: 1 = became strong within the horizon, 0 = did not, empty = not yet known |
| `ml_prob` | Model chance of becoming strong (0 to 1); multiply by 100 for % |
| `final_score` | Score used for ranking (from the method in method_used) |
| `method_used` | Method that produced final_score |
| `rank_all` | True rank among all candidates, before the safety policy |
| `safety_level` | 2 = shown with a warning, 3 = normal (level 1 items are never in this table) |
| `safety_rule` | Id of the safety rule that matched (empty if none) |
| `safety_label` | Short name of the safety rule |
| `safety_warning` | Warning text shown to users |
| `safety_source` | Source of the safety rule |
| `rank` | Rank shown to users (1 = best), after holding back safety level 1 items |
| `related_strengths` | Up to 3 current strengths this activity is most linked to, with link strength |
| `activity_name` | Readable product or industry name |
| `place_name` | Readable place name |
| `parent_id` | Country of a state, or continent of a country |
| `continent` | Continent name |
| `world_size` | World total of the activity in the latest year (USD or jobs) |
| `growth_pct_per_year` | World growth of the activity, % per year |
| `data_year` | Latest data year used |
| `group` | Data group: outcome and level, for example exports_country or employment_state ('all' or 'probe' = general known-answer checks) |
| `fact_sha256` | SHA-256 fingerprint of this row's facts |

## `forecast/safety_exclusions_log.csv`

| column | meaning |
|---|---|
| `group` | Data group: outcome and level, for example exports_country or employment_state ('all' or 'probe' = general known-answer checks) |
| `place_id` | Place code: ISO3 for countries, IN-xx for Indian states |
| `activity_id` | Product code (HSxxxx) or industry code (for example NIC13); demo data use P### and I### |
| `activity_name` | Readable product or industry name |
| `data_year` | Latest data year used |
| `final_score` | Score used for ranking (from the method in method_used) |
| `rank_if_shown` | Rank the held-back item would have had |
| `would_be_in_top_n` | True if the held-back item would have been in the shown top list |
| `safety_rule` | Id of the safety rule that matched (empty if none) |
| `safety_label` | Short name of the safety rule |
| `safety_source` | Source of the safety rule |
| `policy_version` | Version of the safety policy file |

## `forecast/safety_warnings_log.csv`

| column | meaning |
|---|---|
| `group` | Data group: outcome and level, for example exports_country or employment_state ('all' or 'probe' = general known-answer checks) |
| `place_id` | Place code: ISO3 for countries, IN-xx for Indian states |
| `rank` | Rank shown to users (1 = best), after holding back safety level 1 items |
| `rank_all` | True rank among all candidates, before the safety policy |
| `activity_id` | Product code (HSxxxx) or industry code (for example NIC13); demo data use P### and I### |
| `activity_name` | Readable product or industry name |
| `safety_level` | 2 = shown with a warning, 3 = normal (level 1 items are never in this table) |
| `safety_rule` | Id of the safety rule that matched (empty if none) |
| `safety_label` | Short name of the safety rule |
| `safety_warning` | Warning text shown to users |
| `safety_source` | Source of the safety rule |
| `fact_sha256` | SHA-256 fingerprint of this row's facts |

## `forecast/strengths.csv`

| column | meaning |
|---|---|
| `group` | Data group: outcome and level, for example exports_country or employment_state ('all' or 'probe' = general known-answer checks) |
| `place_id` | Place code: ISO3 for countries, IN-xx for Indian states |
| `rank` | Rank shown to users (1 = best), after holding back safety level 1 items |
| `activity_id` | Product code (HSxxxx) or industry code (for example NIC13); demo data use P### and I### |
| `activity_name` | Readable product or industry name |
| `value_now` | Current exports (USD) or jobs of the place in the activity |
| `rca` | Current strength score (RCA, 3-year average) |
| `eci` | Economic complexity of the place, standardised |
| `diversity` | Number of activities the place is strong in |
| `total_value` | Total exports (USD) or jobs of the place |
| `data_year` | Latest data year used |

## `reports/plan_audit.csv`

| column | meaning |
|---|---|
| `group` | Data group: outcome and level, for example exports_country or employment_state ('all' or 'probe' = general known-answer checks) |
| `place_id` | Place code: ISO3 for countries, IN-xx for Indian states |
| `activity_id` | Product code (HSxxxx) or industry code (for example NIC13); demo data use P### and I### |
| `status` | How the plan text was produced: llm_checked (AI, all numbers verified) or template |
| `attempt` | Which AI attempt passed the number checker (1 or 2) |
| `numbers` | Numbers in the AI text that matched the facts |
| `unmatched` | Numbers the checker rejected |
