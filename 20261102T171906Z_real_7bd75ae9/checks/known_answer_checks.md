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
| G3 planted signal | employment_district | A_density | mean AUC on invented outcomes made from density (year 1998; best possible 0.836) | 0.8357 | >= 0.769 | pass |
| G3 planted signal | employment_district | B_ml | mean AUC after training on invented past outcomes (year 1998; best possible 0.860) | 0.8463 | >= 0.788 | pass |
| G4 shuffled answers | employment_district | A_density | mean AUC with the real outcomes shuffled within each place (625 places) | 0.5084 | 0.5 ± 0.030 | pass |
| G4 shuffled answers | employment_district | B_ml | mean AUC with the real outcomes shuffled within each place (625 places) | 0.5086 | 0.5 ± 0.030 | pass |
| G5 flat scores | employment_district | R_random | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G5 flat scores | employment_district | A_density | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G5 flat scores | employment_district | B_ml | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G5 flat scores | employment_district | B1_logit | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G5 flat scores | employment_district | B2_forest | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G3 planted signal | employment_state | A_density | mean AUC on invented outcomes made from density (year 1998; best possible 0.837) | 0.8367 | >= 0.769 | pass |
| G3 planted signal | employment_state | B_ml | mean AUC after training on invented past outcomes (year 1998; best possible 0.862) | 0.814 | >= 0.789 | pass |
| G4 shuffled answers | employment_state | A_density | mean AUC with the real outcomes shuffled within each place (32 places) | 0.466 | 0.5 ± 0.098 | pass |
| G4 shuffled answers | employment_state | B_ml | mean AUC with the real outcomes shuffled within each place (32 places) | 0.4856 | 0.5 ± 0.082 | pass |
| G5 flat scores | employment_state | R_random | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G5 flat scores | employment_state | A_density | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G5 flat scores | employment_state | B_ml | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G5 flat scores | employment_state | B1_logit | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G5 flat scores | employment_state | B2_forest | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G3 planted signal | employment_taluka | A_density | mean AUC on invented outcomes made from density (year 1998; best possible 0.836) | 0.8362 | >= 0.769 | pass |
| G3 planted signal | employment_taluka | B_ml | mean AUC after training on invented past outcomes (year 1998; best possible 0.850) | 0.8427 | >= 0.780 | pass |
| G4 shuffled answers | employment_taluka | A_density | mean AUC with the real outcomes shuffled within each place (5721 places) | 0.5007 | 0.5 ± 0.030 | pass |
| G4 shuffled answers | employment_taluka | B_ml | mean AUC with the real outcomes shuffled within each place (5721 places) | 0.5005 | 0.5 ± 0.030 | pass |
| G5 flat scores | employment_taluka | R_random | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G5 flat scores | employment_taluka | A_density | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G5 flat scores | employment_taluka | B_ml | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G5 flat scores | employment_taluka | B1_logit | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G5 flat scores | employment_taluka | B2_forest | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G3 planted signal | exports_country | A_density | mean AUC on invented outcomes made from density (year 2009; best possible 0.836) | 0.8359 | >= 0.769 | pass |
| G3 planted signal | exports_country | B_ml | mean AUC after training on invented past outcomes (year 2009; best possible 0.843) | 0.8238 | >= 0.774 | pass |
| G4 shuffled answers | exports_country | A_density | mean AUC with the real outcomes shuffled within each place (222 places) | 0.4955 | 0.5 ± 0.030 | pass |
| G4 shuffled answers | exports_country | B_ml | mean AUC with the real outcomes shuffled within each place (222 places) | 0.5003 | 0.5 ± 0.030 | pass |
| G5 flat scores | exports_country | R_random | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G5 flat scores | exports_country | A_density | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G5 flat scores | exports_country | B_ml | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G5 flat scores | exports_country | B1_logit | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G5 flat scores | exports_country | B2_forest | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |

## What each gate means

- **G1 metric code:** the scoring code gives the right answer on cases worked out by hand.
- **G2 number checker:** true numbers pass, invented numbers are caught.
- **G3 planted signal:** the real outcomes are replaced by invented ones made from a known rule, set so that the best possible AUC is about 0.85; each method must get at least 80% of the way from chance (0.5) to that best possible score. These invented outcomes say nothing about real places.
- **G4 shuffled answers:** the real outcomes are shuffled within each place, so no method can do better than chance (0.5). Anything else would mean scores and outcomes are linked inside the evaluation code.
- **G5 flat scores:** a method that gives every candidate the same score is not measuring anything.
- **G6 AI known answer:** the language model gets small made-up tasks with one obviously best answer, and must find it far above chance without just repeating the order it was shown.

None of these checks shows how well a method predicts real outcomes, so they can be run before the study is registered. Why these checks exist: Patel (2026), doi:10.17605/OSF.IO/AMBGF, section 4.7.
