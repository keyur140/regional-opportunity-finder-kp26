# Known-answer checks

Every scorer in this study must pass a test where the right answer is already known, before its results are read. A clean run with no errors does not prove a scorer works.

**Result: all 43 checks passed.**

| gate | group | method | what was tested | measured | expected | result |
|---|---|---|---|---|---|---|
| G1 metric code | all | all | AUC for perfect scores | 1.0 | 1.0 | pass |
| G1 metric code | all | all | AUC for reversed scores | 0.0 | 0.0 | pass |
| G1 metric code | all | all | AUC for constant scores | 0.5 | 0.5 | pass |
| G1 metric code | all | all | precision at 3 for perfect scores | 1.0 | 1.0 | pass |
| G2 number checker | all | plans | correct number | 1.0 | passes | pass |
| G2 number checker | all | plans | wrong number | 0.0 | is caught | pass |
| G2 number checker | all | plans | one wrong among right ones | 0.0 | is caught | pass |
| G3 planted signal | employment_country | A_density | mean AUC on invented outcomes made from density (year 2015; best possible 0.836) | 0.8359 | >= 0.769 | pass |
| G3 planted signal | employment_country | B_ml | mean AUC after training on invented past outcomes (year 2015; best possible 0.835) | 0.8013 | >= 0.768 | pass |
| G4 shuffled answers | employment_country | A_density | mean AUC with the real outcomes shuffled within each place (42 places) | 0.536 | 0.5 ± 0.086 | pass |
| G4 shuffled answers | employment_country | B_ml | mean AUC with the real outcomes shuffled within each place (42 places) | 0.4984 | 0.5 ± 0.089 | pass |
| G5 flat scores | employment_country | R_random | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G5 flat scores | employment_country | A_density | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G5 flat scores | employment_country | B_ml | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G5 flat scores | employment_country | B1_logit | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G5 flat scores | employment_country | B2_forest | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G3 planted signal | employment_state | A_density | mean AUC on invented outcomes made from density (year 2015; best possible 0.868) | 0.8678 | >= 0.794 | pass |
| G3 planted signal | employment_state | B_ml | mean AUC after training on invented past outcomes (year 2015; best possible 0.881) | 0.8397 | >= 0.805 | pass |
| G4 shuffled answers | employment_state | A_density | mean AUC with the real outcomes shuffled within each place (25 places) | 0.5585 | 0.5 ± 0.121 | pass |
| G4 shuffled answers | employment_state | B_ml | mean AUC with the real outcomes shuffled within each place (25 places) | 0.4845 | 0.5 ± 0.124 | pass |
| G5 flat scores | employment_state | R_random | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G5 flat scores | employment_state | A_density | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G5 flat scores | employment_state | B_ml | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G5 flat scores | employment_state | B1_logit | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G5 flat scores | employment_state | B2_forest | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G3 planted signal | exports_country | A_density | mean AUC on invented outcomes made from density (year 2015; best possible 0.844) | 0.844 | >= 0.775 | pass |
| G3 planted signal | exports_country | B_ml | mean AUC after training on invented past outcomes (year 2015; best possible 0.828) | 0.7924 | >= 0.763 | pass |
| G4 shuffled answers | exports_country | A_density | mean AUC with the real outcomes shuffled within each place (45 places) | 0.5401 | 0.5 ± 0.061 | pass |
| G4 shuffled answers | exports_country | B_ml | mean AUC with the real outcomes shuffled within each place (45 places) | 0.521 | 0.5 ± 0.059 | pass |
| G5 flat scores | exports_country | R_random | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G5 flat scores | exports_country | A_density | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G5 flat scores | exports_country | B_ml | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G5 flat scores | exports_country | B1_logit | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G5 flat scores | exports_country | B2_forest | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G3 planted signal | exports_state | A_density | mean AUC on invented outcomes made from density (year 2015; best possible 0.858) | 0.8582 | >= 0.787 | pass |
| G3 planted signal | exports_state | B_ml | mean AUC after training on invented past outcomes (year 2015; best possible 0.844) | 0.8134 | >= 0.775 | pass |
| G4 shuffled answers | exports_state | A_density | mean AUC with the real outcomes shuffled within each place (30 places) | 0.5166 | 0.5 ± 0.076 | pass |
| G4 shuffled answers | exports_state | B_ml | mean AUC with the real outcomes shuffled within each place (30 places) | 0.4816 | 0.5 ± 0.096 | pass |
| G5 flat scores | exports_state | R_random | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G5 flat scores | exports_state | A_density | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G5 flat scores | exports_state | B_ml | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G5 flat scores | exports_state | B1_logit | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G5 flat scores | exports_state | B2_forest | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |

## What each gate means

- **G1 metric code:** the scoring code gives the right answer on cases worked out by hand.
- **G2 number checker:** true numbers pass, invented numbers are caught.
- **G3 planted signal:** the real outcomes are replaced by invented ones made from a known rule, set so that the best possible AUC is about 0.85; each method must get at least 80% of the way from chance (0.5) to that best possible score. These invented outcomes say nothing about real places.
- **G4 shuffled answers:** the real outcomes are shuffled within each place, so no method can do better than chance (0.5). Anything else would mean scores and outcomes are linked inside the evaluation code.
- **G5 flat scores:** a method that gives every candidate the same score is not measuring anything.
- **G6 AI known answer:** the language model gets small made-up tasks with one obviously best answer, and must find it far above chance without just repeating the order it was shown.

None of these checks shows how well a method predicts real outcomes, so they can be run before the study is registered. Why these checks exist: Patel (2026), doi:10.17605/OSF.IO/AMBGF, section 4.7.
