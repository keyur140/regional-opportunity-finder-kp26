# Known-answer checks

**Author:** KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab · ORCID https://orcid.org/0009-0008-5261-043X  
*Conducted independently; not an official Brunel University London project.*

**In easy words:** a scorer can run without any error and still measure nothing. So before any result is read, every scorer is tested on cases where the right answer is already known.

| Check | What it tests | Pass rule |
|---|---|---|
| G1 metric code | Hand-made cases | Perfect scores give AUC 1, reversed 0, constant 0.5 |
| G2 number checker | Correct and wrong numbers | Correct passes; wrong is rejected. It compares the digits, not the unit |
| G3 planted signal | Invented outcomes from a known rule | Method reaches at least 80% of the way from chance to the best possible score |
| G4 shuffled answers | Real outcomes shuffled within each place | Mean AUC within 0.5 ± max(0.03, 3 standard errors) |
| G5 flat scores | Same score for every candidate | In at most 50% of places |
| G6 AI known answer | 20 made-up tasks with one clear best option | AI picks it in at least 80% (chance is 10%) |

![Known-answer checks](https://raw.githubusercontent.com/keyur140/regional-opportunity-finder-kp26/main/docs/img/known_answer_checks.png)

- Exploratory run on real data: 43 of 43 checks passed (G6 was not run because the AI method was not run).
- Registered run: 76 of 78 checks passed. G3 failed for machine learning (B) in two data groups: countries by jobs (measured 0.769, needed 0.794) and Indian states (measured 0.755, needed 0.797). The tests of B in those two groups are labelled "uninformative". The AI check G6 passed 16 of 16.
- If a check fails in the registered run, the method is still run and reported in full, labelled "uninformative". It is not swapped for another model.
- Code: `rof/checks.py`. Results of each run: `checks/known_answer_checks.md`.
