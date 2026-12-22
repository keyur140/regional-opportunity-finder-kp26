# Safety policy: what the tool recommends, warns about, and holds back

**KP26 Research Lab** · **Author:** KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent) · ORCID https://orcid.org/0009-0008-5261-043X  
Affiliations: 1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; 2) KP26 Research Lab, London, UK. *Conducted independently; not an official Brunel University London project.* *KP26 Research Lab is the author's personal research name. It is not a registered company.* Use of AI assistance: An AI assistant (Claude, by Anthropic) was used to help draft text, write and test code, and prepare documents. The research idea, the study design and every key decision were made by the author, who reviewed all outputs and takes full responsibility for the work. Licence of this document: CC BY 4.0.

## The rule

**Hold back only what a public growth tool must never promote. Show everything else at its true rank, with a warning when it carries risk. Never hide anything from the science.**

| Level | What it covers | What the user sees |
|---|---|---|
| 1. Not recommended | Arms and ammunition (HS 93), tanks and armoured fighting vehicles (HS 8710), explosives, propellants, detonators and fuses (HS 3601 to 3603) | Never shown as an opportunity. Every held-back candidate is written to `forecast/safety_exclusions_log.csv` with its score and the rank it would have had |
| 2. Shown with a warning | Radioactive materials (HS 2844, 2845); hazardous chemicals and pesticides (HS 3808, 2852, 2805, 2524); tobacco (HS 24); pollution-heavy activities (coal, coke, crude and refined oil, cement; industry divisions 19, 23, 24 in NIC and ISIC; the author's own list, not a published classification) | Shown at its true rank with a warning, its source and the rule id. Also listed in `forecast/safety_warnings_log.csv` |
| 3. Shown normally | Everything else | Shown at its true rank |

## Why it is built this way

- **The science is never altered.** The history test and every preregistered statistic use all products and industries, including levels 1 and 2. The policy is applied after scoring, only to the recommendation lists. A test (`test_safety_never_changes_scores_only_what_is_shown`) checks that scores and true ranks are identical with and without the policy.
- **Warnings, not quiet re-ranking.** If risky industries were pushed down the list, the study would no longer measure what really happens and readers could not see why a pick moved. A warning keeps the true picture and still puts the risk in front of the decision maker.
- **Level 1 is kept small on purpose.** Every extra item held back bends what people see. Only weapons and explosives are held back.
- **Nothing is secretly hidden.** Held-back items are logged with their scores; the policy file is copied into every run folder and its SHA-256 is in the manifest.
- **The AI cannot remove a warning.** The warning is added to each plan by code after the AI text passes the number checker. The chat assistant is told to repeat warnings and to refuse help with weapons or harm.

## What the project does not contain

- No personal data, no names of people, no health or identity data. The data describe places and industries only, so outputs cannot be used to identify, profile or target any person or group.
- No technical information about making any weapon, pathogen, toxin or explosive. The data are trade and jobs totals by product and industry.

## Limits of the policy

- Matching works on product and industry codes. Industry data at NIC 2-digit level are too coarse to separate weapons from other metal products, so level 1 applies mainly to HS product data.
- Level 2 lists were **confirmed by the author on 14 December 2026** for the OSF registration: nuclear, chemicals and tobacco keep their treaty and HS sources; the pollution list is named as the author's own list; the planned row for goods with child or forced labour risk was removed because it had no codes and no published source. Any later change is a deviation.
- A warning is a prompt to check, not a full impact assessment.

## How to change the policy

Edit `safety/safety_policy.yaml` (codes match the start of `activity_id`; a rule can be limited to some places with `places: [...]`). Do this before the real-data run. After the OSF registration, any change must be listed in the deviations table. Set `safety.enabled: false` in `config.yaml` only for research checks; the manifest then records a warning.

**The tool must not be used to plan harm to people.**
