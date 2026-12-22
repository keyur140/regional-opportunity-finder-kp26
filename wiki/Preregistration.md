# Preregistration

**Author:** KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab · ORCID https://orcid.org/0009-0008-5261-043X  
*Conducted independently; not an official Brunel University London project.*

**In easy words:** the plan for the test was written down and made public before the test years were opened. OSF keeps this version with its date, so anyone can compare the study with its plan.

| What | Value |
|---|---|
| Registration | https://doi.org/10.17605/OSF.IO/CSDQ5 (https://osf.io/csdq5/) |
| Date registered | 14 December 2026, 16:05 UTC |
| Template | OSF "Secondary Data Preregistration" |
| Plan file | [`prereg/OSF_preregistration.md`](https://github.com/keyur140/regional-opportunity-finder-kp26/blob/main/prereg/OSF_preregistration.md), v0.5 |
| Registered configuration | `config_confirmatory.yaml` |
| Registered code | commit `fbd0605890ba22bd8b3dcd5d6305345b41cc609b`, software 0.5.0 |
| Package zip SHA-256 | `3bdea70633e4ba1df8de8c3ed47e956b4fd70443ee7f20914f262807facf0528` |
| Files in the registration | 40, each checked by SHA-256 after upload |

## Hypotheses

- **H1:** machine learning (B) scores higher than relatedness (A).
- **H2:** the AI method (C) scores higher than B, for each of the two models.
- **H3:** the AI method (C) scores higher than A, for each of the two models.

Score: mean ROC AUC per place. Tests are two-sided. A hypothesis is supported only if the Holm-adjusted p is below 0.05 and the mean difference is positive.

## What is tested

![Registered test](https://raw.githubusercontent.com/keyur140/regional-opportunity-finder-kp26/main/docs/img/registered_test.png)

| Group | Main 'today' year | Answer years |
|---|---|---|
| Country exports (BACI) | 2015 | 2019 and 2020 |
| Country jobs by industry (ILOSTAT) | 2015 | 2019 and 2020 |
| Indian states, districts, talukas (Economic Census) | 2005 | 2013 |
| Indian state exports (DGCI&S) | not tested | forward lists only |

## What was seen before registration

One exploratory run on early years only: countries 2002 to 2009, India 1990 and 1998. The registered answer years were not looked at. This is written in the plan, section 2.2. All files of that run are on branch [`exploratory-run`](https://github.com/keyur140/regional-opportunity-finder-kp26/tree/exploratory-run).

## Changes after registration

Every change is listed in the deviations log in [`OSF_REGISTRATION.md`](https://github.com/keyur140/regional-opportunity-finder-kp26/blob/main/OSF_REGISTRATION.md). So far 8: a code fix, made before any sealed result was computed, so that each group is tested at its registered main year; the run on GitHub's free machines in parallel jobs; the final step, which ran twice because the files of its first run were lost; the robustness checks of plan section 4.5, which are computed after the registered results were known because the study code did not contain them; the 3-month routine, which now labels a data group whose method failed a known-answer check instead of stopping; one robustness check (countries by jobs, main year 2012), which is not used because of an error in the source data; the sealed live forecasts, which now also hold the scores of every candidate and get their own registration on OSF; and the files of the practice run, which became public on 22 December 2026 and not with the registration.
