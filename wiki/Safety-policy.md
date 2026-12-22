# Safety policy

**Author:** KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab · ORCID https://orcid.org/0009-0008-5261-043X  
*Conducted independently; not an official Brunel University London project.*

**In easy words:** the tool never recommends weapons. Risky but legal things are shown at their true rank with a warning. Nothing is hidden from the science.

| Level | What | What happens |
|---|---|---|
| 1. Not recommended | Arms and ammunition (HS 93), armoured fighting vehicles (HS 8710), explosives and detonators (HS 3601 to 3603) | Never shown as an opportunity. Written to `forecast/safety_exclusions_log.csv` with the rank it would have had |
| 2. Shown with a warning | Radioactive materials (HS 2844, 2845); hazardous chemicals and pesticides (HS 3808, 2852, 2805, 2524); tobacco (HS 24); pollution-heavy activities (the author's own list) | Shown at its true rank with a warning and its source |
| 3. Normal | Everything else | Shown normally |

- The history test and every registered statistic use **all** products and industries. The policy only changes what is shown to people.
- The lists were confirmed by the author on 14 December 2026 and are part of the registration.
- Policy file: `safety/safety_policy.yaml` (version 0.3.0); its SHA-256 is in every run manifest. Details: [`docs/SAFETY.md`](https://github.com/keyur140/regional-opportunity-finder-kp26/blob/main/docs/SAFETY.md).
