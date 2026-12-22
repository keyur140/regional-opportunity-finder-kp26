# Robustness checks of the registered test

**Author:** KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent) · ORCID https://orcid.org/0009-0008-5261-043X  
Affiliations: 1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; 2) KP26 Research Lab, London, UK  
*Conducted independently; not an official Brunel University London project.*

**Use of AI assistance:** An AI assistant (Claude, by Anthropic) helped write code and text. The research idea, the study design and every key decision were made by the author.

**Plan:** section 4.5 of the OSF registration, https://doi.org/10.17605/OSF.IO/CSDQ5  
**Registered results:** [RESULTS.md](RESULTS.md)

## In one minute

A robustness check asks: would the answer be the same if one choice of the study had been different? The plan named three such choices before any result was known. Each check changes one of them and keeps the rest. **These checks do not change the registered answers.**

| Check | What changes | For which data |
|---|---|---|
| Main year 2012 | the pretended 'today' is 2012, not 2015, so the answer year is 2017, before the COVID years | yearly data (there is no 2012 census) |
| Candidates below 0.25 | only activities with a strength (RCA) below 0.25 count as candidates, not below 0.5 | all |
| After 3 years | what grew is checked after 3 years, not 5 | yearly data (a census is followed by the next census) |

**4 of the 5 answers that could be judged both times are the same as in the registered test.** Changed:

- Candidates below 0.25, Indian talukas: new industries by jobs (census), H1 (B machine learning against A classic): no clear difference, +0.004 (+0.001 to +0.007), Holm p = 0.83. Registered test: yes, +0.008.

The 4 answers that were "yes" in the registered test, in the checks (difference in score):

- **H1, Countries: new export products**, B machine learning against A classic: yes in 3 of 3 checks (main year 2012: +0.064, candidates below 0.25: +0.053, after 3 years: +0.092; registered: +0.065).
- **H3, Countries: new export products**, C Llama 3.1 8B against A classic: 3 checks wait for AI answers.
- **H3, Countries: new export products**, C Qwen2.5 7B against A classic: 3 checks wait for AI answers.
- **H1, Indian talukas: new industries by jobs (census)**, B machine learning against A classic: yes in 0 of 1 check (candidates below 0.25: +0.004; registered: +0.008).

In the other comparisons a known-answer check failed or too few places have a score, so they cannot be put side by side: 3 have no answer in the registered test nor in the check; 1 has an answer in the check only. All of them are in the tables below.

> The two AI models are still answering their tasks for 18 of the comparisons of method C. Those cells say "AI answers still running"; this page is updated when they are done. The answers given here are final: the waiting ones cannot change them.

![Difference in score with its 95% range: registered test and robustness checks.](img/robustness.png)

*Difference in score with its 95% range: registered test and robustness checks.*

## Answers side by side

Each cell: the answer by the registered rule, the difference in score (AUC) and its 95% range. A "yes" needs a p-value below 0.05 after Holm's correction for all comparisons of that check, so a 95% range above zero is not always enough. "Uninformative": a known-answer check of a method failed in that data group and check. "Not testable": fewer than 5 places have a score. "No such check (census)": a census has no 2012 edition and no answer after 3 years.

### H1: Machine learning beats the classic formula?

| Data group | Registered test | Main year 2012 | Candidates below 0.25 | After 3 years |
|---|---|---|---|---|
| Countries: new export products | **yes**, +0.065 (+0.053 to +0.077) | **yes**, +0.064 (+0.052 to +0.076) | **yes**, +0.053 (+0.037 to +0.069) | **yes**, +0.092 (+0.077 to +0.107) |
| Indian talukas: new industries by jobs (census) | **yes**, +0.008 (+0.006 to +0.011) | no such check (census) | no clear difference, +0.004 (+0.001 to +0.007) | no such check (census) |
| Indian districts: new industries by jobs (census) | no clear difference, -0.005 (-0.017 to +0.006) | no such check (census) | no clear difference, -0.004 (-0.019 to +0.010) | no such check (census) |
| Indian states: new industries by jobs (census) | uninformative, +0.090 (+0.010 to +0.171) | no such check (census) | no clear difference, +0.057 (-0.082 to +0.191) | no such check (census) |
| Countries: new industries by jobs (ILOSTAT) | uninformative | not testable | uninformative | uninformative |

### H2: The AI with checked numbers beats machine learning?

| Data group | AI model | Registered test | Main year 2012 | Candidates below 0.25 | After 3 years |
|---|---|---|---|---|---|
| Countries: new export products | Llama 3.1 8B | no clear difference, -0.0001 (-0.0003 to 0.0000) | AI answers still running | AI answers still running | AI answers still running |
| Countries: new export products | Qwen2.5 7B | no clear difference, -0.0002 (-0.0003 to 0.0000) | AI answers still running | AI answers still running | AI answers still running |
| Indian talukas: new industries by jobs (census) | Llama 3.1 8B | no, clearly lower, -0.016 (-0.017 to -0.014) | no such check (census) | AI answers still running | no such check (census) |
| Indian talukas: new industries by jobs (census) | Qwen2.5 7B | no, clearly lower, -0.018 (-0.020 to -0.017) | no such check (census) | AI answers still running | no such check (census) |
| Indian districts: new industries by jobs (census) | Llama 3.1 8B | no, clearly lower, -0.022 (-0.029 to -0.015) | no such check (census) | AI answers still running | no such check (census) |
| Indian districts: new industries by jobs (census) | Qwen2.5 7B | no, clearly lower, -0.025 (-0.032 to -0.018) | no such check (census) | AI answers still running | no such check (census) |
| Indian states: new industries by jobs (census) | Llama 3.1 8B | uninformative, -0.022 (-0.079 to +0.032) | no such check (census) | AI answers still running | no such check (census) |
| Indian states: new industries by jobs (census) | Qwen2.5 7B | uninformative, -0.003 (-0.046 to +0.040) | no such check (census) | AI answers still running | no such check (census) |
| Countries: new industries by jobs (ILOSTAT) | Llama 3.1 8B | uninformative | AI answers still running | AI answers still running | AI answers still running |
| Countries: new industries by jobs (ILOSTAT) | Qwen2.5 7B | uninformative | AI answers still running | AI answers still running | AI answers still running |

### H3: The AI with checked numbers beats the classic formula?

| Data group | AI model | Registered test | Main year 2012 | Candidates below 0.25 | After 3 years |
|---|---|---|---|---|---|
| Countries: new export products | Llama 3.1 8B | **yes**, +0.065 (+0.053 to +0.077) | AI answers still running | AI answers still running | AI answers still running |
| Countries: new export products | Qwen2.5 7B | **yes**, +0.065 (+0.053 to +0.077) | AI answers still running | AI answers still running | AI answers still running |
| Indian talukas: new industries by jobs (census) | Llama 3.1 8B | no, clearly lower, -0.008 (-0.010 to -0.005) | no such check (census) | AI answers still running | no such check (census) |
| Indian talukas: new industries by jobs (census) | Qwen2.5 7B | no, clearly lower, -0.010 (-0.013 to -0.007) | no such check (census) | AI answers still running | no such check (census) |
| Indian districts: new industries by jobs (census) | Llama 3.1 8B | no, clearly lower, -0.028 (-0.039 to -0.016) | no such check (census) | AI answers still running | no such check (census) |
| Indian districts: new industries by jobs (census) | Qwen2.5 7B | no, clearly lower, -0.030 (-0.042 to -0.018) | no such check (census) | AI answers still running | no such check (census) |
| Indian states: new industries by jobs (census) | Llama 3.1 8B | no clear difference, +0.069 (-0.025 to +0.163) | no such check (census) | AI answers still running | no such check (census) |
| Indian states: new industries by jobs (census) | Qwen2.5 7B | no clear difference, +0.087 (-0.006 to +0.180) | no such check (census) | AI answers still running | no such check (census) |
| Countries: new industries by jobs (ILOSTAT) | Llama 3.1 8B | not testable | AI answers still running | AI answers still running | AI answers still running |
| Countries: new industries by jobs (ILOSTAT) | Qwen2.5 7B | not testable | AI answers still running | AI answers still running | AI answers still running |

## Places and candidates in each check

| Check | Data group | 'Today' year | Years ahead | Places with a score | Candidates | Came true |
|---|---|---|---|---|---|---|
| Registered test | Countries: new export products | 2015 | 5 | 225 of 226 | 230,338 | 5,135 |
| Registered test | Countries: new industries by jobs (ILOSTAT) | 2015 | 5 | 2 of 35 | 891 | 2 |
| Registered test | Indian states: new industries by jobs (census) | 2005 | 8 | 34 of 35 | 1,236 | 117 |
| Registered test | Indian districts: new industries by jobs (census) | 2005 | 8 | 626 of 628 | 31,191 | 3,893 |
| Registered test | Indian talukas: new industries by jobs (census) | 2005 | 8 | 5,801 of 5,881 | 362,668 | 42,011 |
| Main year 2012 | Countries: new export products | 2012 | 5 | 225 of 226 | 229,304 | 5,527 |
| Main year 2012 | Countries: new industries by jobs (ILOSTAT) | 2012 | 5 | 23 of 35 | 985 | 40 |
| Candidates below 0.25 | Countries: new export products | 2015 | 5 | 223 of 226 | 211,286 | 3,775 |
| Candidates below 0.25 | Countries: new industries by jobs (ILOSTAT) | 2015 | 5 | 1 of 35 | 503 | 1 |
| Candidates below 0.25 | Indian states: new industries by jobs (census) | 2005 | 8 | 24 of 35 | 770 | 61 |
| Candidates below 0.25 | Indian districts: new industries by jobs (census) | 2005 | 8 | 604 of 628 | 23,225 | 2,556 |
| Candidates below 0.25 | Indian talukas: new industries by jobs (census) | 2005 | 8 | 5,743 of 5,881 | 312,026 | 32,832 |
| After 3 years | Countries: new export products | 2015 | 3 | 226 of 226 | 230,338 | 4,615 |
| After 3 years | Countries: new industries by jobs (ILOSTAT) | 2015 | 3 | 0 of 35 | 891 | 0 |

## Known-answer checks

The checks of plan section 4.8 ran again for every robustness check: 55 of 60 passed. Failed:

- Candidates below 0.25, Countries: new industries by jobs (ILOSTAT), G3 planted signal, B machine learning: mean AUC after training on invented past outcomes (year 2015; best possible 0.856): measured 0.697, needed >= 0.785.
- Candidates below 0.25, Countries: new industries by jobs (ILOSTAT), G4 shuffled answers, A classic: mean AUC with the real outcomes shuffled within each place (1 places): measured 0.000, needed 0.5 ± 0.030.
- Candidates below 0.25, Countries: new industries by jobs (ILOSTAT), G4 shuffled answers, B machine learning: mean AUC with the real outcomes shuffled within each place (1 places): measured 0.812, needed 0.5 ± 0.030.
- After 3 years, Countries: new industries by jobs (ILOSTAT), G4 shuffled answers, A classic: mean AUC with the real outcomes shuffled within each place (0 places): could not be measured, because no place has a score.
- After 3 years, Countries: new industries by jobs (ILOSTAT), G4 shuffled answers, B machine learning: mean AUC with the real outcomes shuffled within each place (0 places): could not be measured, because no place has a score.

## How this was done

- **When:** computed after the registered results were known, because the study code did not contain these checks (listed as a deviation in `OSF_REGISTRATION.md`). What changes in each check was fixed in the registered plan.
- **Same code:** `tools/robustness.py` calls the study's own functions (features, training, scoring, statistics) and the registered settings file. The training years are rebuilt with the changed setting too. Holm's correction is made within each check over all its comparisons.
- **Same data:** the prepared data of the registered run, each file checked against the run's own SHA-256 list.
- **Test of the tool:** with nothing changed it gives the registered scores: 5 data groups, methods A and B, three scores each; no difference in any of them.

## Files and fingerprints

| File | SHA-256 |
|---|---|
| `results/robustness/comparisons.csv` | `238ea0e47637dfd6cd1c5c7386e9c8a49e6557e278d57c54ec8d42194bd60ba1` |
| `results/robustness/scores.csv` | `17b913a32a49bb2e6701e9a08e2a104a42c0dc11f17bcee7e64745d5347efb3e` |
| `results/robustness/places.csv` | `165e13f4440def2309517e13fecfa0ba9d6a546e4d4857eab374279f3bf024d7` |
| `results/robustness/known_answer_checks.csv` | `f1275a92601fe9b5cfacdbc105203b13087362293e54e0305d9fd27da9d507ae` |
| `results/robustness_india_nc/comparisons.csv` | `b252348c025133a5c6c8aeb6a79b387311f215ad83bbec0ce47f76076be0a8ff` |
| `results/robustness_india_nc/scores.csv` | `963ee3af0fe564d1440f5a07d97691477566ea1013b5cfe3d504e74d4e7eb6b8` |
| `results/robustness_india_nc/places.csv` | `d0a691eedf7a6a85223e32466fbe8b136fd0158fefe8ddbf071d2b8848c50268` |
| `results/robustness_india_nc/known_answer_checks.csv` | `893b41bd8ab71fe0f86acdc18814e927b163bf8a7fb6f898198237415db459c3` |

Licence of this report: CC BY 4.0; numbers and pictures of the Indian groups: CC BY-NC-SA 4.0 (source: SHRUG v2).
