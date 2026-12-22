# Known-answer checks

Every scorer in this study must pass a test where the right answer is already known, before its results are read. A clean run with no errors does not prove a scorer works.

**Result: 2 of 78 checks FAILED.** Methods that failed are still reported, labelled "uninformative", and are not replaced.

| gate | group | method | what was tested | measured | expected | result |
|---|---|---|---|---|---|---|
| G1 metric code | all | all | AUC for perfect scores | 1.0 | 1.0 | pass |
| G1 metric code | all | all | AUC for reversed scores | 0.0 | 0.0 | pass |
| G1 metric code | all | all | AUC for constant scores | 0.5 | 0.5 | pass |
| G1 metric code | all | all | precision at 3 for perfect scores | 1.0 | 1.0 | pass |
| G2 number checker | all | plans | correct number | 1.0 | passes | pass |
| G2 number checker | all | plans | wrong number | 0.0 | is caught | pass |
| G2 number checker | all | plans | one wrong among right ones | 0.0 | is caught | pass |
| G6 AI known answer | probe | C_qwen2.5-7b-instruct | share of 20 made-up tasks where the AI picked the obviously best code (chance 0.10) | 1.0 | >= 0.8 | pass |
| G6 AI known answer | probe | C_qwen2.5-7b-instruct | share of made-up tasks where the AI just repeated the order it was shown | 0.0 | <= 0.5 | pass |
| G6 AI known answer | probe | C_qwen2.5-7b-instruct | share of made-up tasks with no valid AI answer | 0.0 | <= 0.2 | pass |
| G6 AI known answer | probe | C_llama3.1-8b | share of 20 made-up tasks where the AI picked the obviously best code (chance 0.10) | 1.0 | >= 0.8 | pass |
| G6 AI known answer | probe | C_llama3.1-8b | share of made-up tasks where the AI just repeated the order it was shown | 0.0 | <= 0.5 | pass |
| G6 AI known answer | probe | C_llama3.1-8b | share of made-up tasks with no valid AI answer | 0.0 | <= 0.2 | pass |
| G3 planted signal | employment_country | A_density | mean AUC on invented outcomes made from density (year 2015; best possible 0.829) | 0.829 | >= 0.763 | pass |
| G3 planted signal | employment_country | B_ml | mean AUC after training on invented past outcomes (year 2015; best possible 0.867) | 0.769 | >= 0.794 | **FAIL** |
| G4 shuffled answers | employment_country | A_density | mean AUC with the real outcomes shuffled within each place (2 places) | 0.399 | 0.5 ± 0.483 | pass |
| G4 shuffled answers | employment_country | B_ml | mean AUC with the real outcomes shuffled within each place (2 places) | 0.4771 | 0.5 ± 0.711 | pass |
| G5 flat scores | employment_country | R_random | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G5 flat scores | employment_country | A_density | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G5 flat scores | employment_country | B_ml | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G5 flat scores | employment_country | B1_logit | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G5 flat scores | employment_country | B2_forest | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G5 flat scores | employment_country | C_qwen2.5-7b-instruct | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G6 AI known answer | employment_country | C_qwen2.5-7b-instruct | share of places where the AI kept method B's top 25 unchanged | 0.0 | <= 0.95 | pass |
| G5 flat scores | employment_country | C_llama3.1-8b | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G6 AI known answer | employment_country | C_llama3.1-8b | share of places where the AI kept method B's top 25 unchanged | 0.0 | <= 0.95 | pass |
| G3 planted signal | employment_district | A_density | mean AUC on invented outcomes made from density (year 2005; best possible 0.836) | 0.8363 | >= 0.769 | pass |
| G3 planted signal | employment_district | B_ml | mean AUC after training on invented past outcomes (year 2005; best possible 0.857) | 0.8299 | >= 0.785 | pass |
| G4 shuffled answers | employment_district | A_density | mean AUC with the real outcomes shuffled within each place (626 places) | 0.5009 | 0.5 ± 0.030 | pass |
| G4 shuffled answers | employment_district | B_ml | mean AUC with the real outcomes shuffled within each place (626 places) | 0.5018 | 0.5 ± 0.030 | pass |
| G5 flat scores | employment_district | R_random | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G5 flat scores | employment_district | A_density | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G5 flat scores | employment_district | B_ml | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G5 flat scores | employment_district | B1_logit | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G5 flat scores | employment_district | B2_forest | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G5 flat scores | employment_district | C_qwen2.5-7b-instruct | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G6 AI known answer | employment_district | C_qwen2.5-7b-instruct | share of places where the AI kept method B's top 25 unchanged | 0.0 | <= 0.95 | pass |
| G5 flat scores | employment_district | C_llama3.1-8b | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G6 AI known answer | employment_district | C_llama3.1-8b | share of places where the AI kept method B's top 25 unchanged | 0.0 | <= 0.95 | pass |
| G3 planted signal | employment_state | A_density | mean AUC on invented outcomes made from density (year 2005; best possible 0.871) | 0.8705 | >= 0.796 | pass |
| G3 planted signal | employment_state | B_ml | mean AUC after training on invented past outcomes (year 2005; best possible 0.871) | 0.7554 | >= 0.797 | **FAIL** |
| G4 shuffled answers | employment_state | A_density | mean AUC with the real outcomes shuffled within each place (34 places) | 0.478 | 0.5 ± 0.093 | pass |
| G4 shuffled answers | employment_state | B_ml | mean AUC with the real outcomes shuffled within each place (34 places) | 0.5557 | 0.5 ± 0.086 | pass |
| G5 flat scores | employment_state | R_random | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G5 flat scores | employment_state | A_density | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G5 flat scores | employment_state | B_ml | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G5 flat scores | employment_state | B1_logit | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G5 flat scores | employment_state | B2_forest | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G5 flat scores | employment_state | C_qwen2.5-7b-instruct | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G6 AI known answer | employment_state | C_qwen2.5-7b-instruct | share of places where the AI kept method B's top 25 unchanged | 0.0 | <= 0.95 | pass |
| G5 flat scores | employment_state | C_llama3.1-8b | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G6 AI known answer | employment_state | C_llama3.1-8b | share of places where the AI kept method B's top 25 unchanged | 0.0 | <= 0.95 | pass |
| G3 planted signal | employment_taluka | A_density | mean AUC on invented outcomes made from density (year 2005; best possible 0.835) | 0.835 | >= 0.768 | pass |
| G3 planted signal | employment_taluka | B_ml | mean AUC after training on invented past outcomes (year 2005; best possible 0.851) | 0.8324 | >= 0.781 | pass |
| G4 shuffled answers | employment_taluka | A_density | mean AUC with the real outcomes shuffled within each place (5801 places) | 0.4995 | 0.5 ± 0.030 | pass |
| G4 shuffled answers | employment_taluka | B_ml | mean AUC with the real outcomes shuffled within each place (5801 places) | 0.5001 | 0.5 ± 0.030 | pass |
| G5 flat scores | employment_taluka | R_random | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G5 flat scores | employment_taluka | A_density | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G5 flat scores | employment_taluka | B_ml | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G5 flat scores | employment_taluka | B1_logit | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G5 flat scores | employment_taluka | B2_forest | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G5 flat scores | employment_taluka | C_qwen2.5-7b-instruct | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G6 AI known answer | employment_taluka | C_qwen2.5-7b-instruct | share of places where the AI kept method B's top 25 unchanged | 0.0 | <= 0.95 | pass |
| G5 flat scores | employment_taluka | C_llama3.1-8b | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G6 AI known answer | employment_taluka | C_llama3.1-8b | share of places where the AI kept method B's top 25 unchanged | 0.0 | <= 0.95 | pass |
| G3 planted signal | exports_country | A_density | mean AUC on invented outcomes made from density (year 2015; best possible 0.834) | 0.8343 | >= 0.767 | pass |
| G3 planted signal | exports_country | B_ml | mean AUC after training on invented past outcomes (year 2015; best possible 0.841) | 0.8128 | >= 0.773 | pass |
| G4 shuffled answers | exports_country | A_density | mean AUC with the real outcomes shuffled within each place (225 places) | 0.5041 | 0.5 ± 0.030 | pass |
| G4 shuffled answers | exports_country | B_ml | mean AUC with the real outcomes shuffled within each place (225 places) | 0.4989 | 0.5 ± 0.030 | pass |
| G5 flat scores | exports_country | R_random | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G5 flat scores | exports_country | A_density | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G5 flat scores | exports_country | B_ml | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G5 flat scores | exports_country | B1_logit | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G5 flat scores | exports_country | B2_forest | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G5 flat scores | exports_country | C_qwen2.5-7b-instruct | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G6 AI known answer | exports_country | C_qwen2.5-7b-instruct | share of places where the AI kept method B's top 25 unchanged | 0.0044 | <= 0.95 | pass |
| G5 flat scores | exports_country | C_llama3.1-8b | share of places where every candidate gets the same score | 0.0 | <= 0.5 | pass |
| G6 AI known answer | exports_country | C_llama3.1-8b | share of places where the AI kept method B's top 25 unchanged | 0.0 | <= 0.95 | pass |

## What each gate means

- **G1 metric code:** the scoring code gives the right answer on cases worked out by hand.
- **G2 number checker:** true numbers pass, invented numbers are caught.
- **G3 planted signal:** the real outcomes are replaced by invented ones made from a known rule, set so that the best possible AUC is about 0.85; each method must get at least 80% of the way from chance (0.5) to that best possible score. These invented outcomes say nothing about real places.
- **G4 shuffled answers:** the real outcomes are shuffled within each place, so no method can do better than chance (0.5). Anything else would mean scores and outcomes are linked inside the evaluation code.
- **G5 flat scores:** a method that gives every candidate the same score is not measuring anything.
- **G6 AI known answer:** the language model gets small made-up tasks with one obviously best answer, and must find it far above chance without just repeating the order it was shown.

None of these checks shows how well a method predicts real outcomes, so they can be run before the study is registered. Why these checks exist: Patel (2026), doi:10.17605/OSF.IO/AMBGF, section 4.7.
