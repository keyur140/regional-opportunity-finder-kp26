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

**22 of the 23 answers that could be judged both times are the same as in the registered test.** Changed:

- Candidates below 0.25, Indian talukas: new industries by jobs (census), H1 (B machine learning against A classic): no clear difference, +0.004 (+0.001 to +0.007), Holm p = 0.63. Registered test: yes, +0.008.

The 4 answers that were "yes" in the registered test, in the checks (difference in score):

- **H1, Countries: new export products**, B machine learning against A classic: yes in 3 of 3 checks (main year 2012: +0.064, candidates below 0.25: +0.053, after 3 years: +0.092; registered: +0.065).
- **H3, Countries: new export products**, C Llama 3.1 8B against A classic: yes in 3 of 3 checks (main year 2012: +0.064, candidates below 0.25: +0.053, after 3 years: +0.092; registered: +0.065).
- **H3, Countries: new export products**, C Qwen2.5 7B against A classic: yes in 3 of 3 checks (main year 2012: +0.064, candidates below 0.25: +0.053, after 3 years: +0.092; registered: +0.065).
- **H1, Indian talukas: new industries by jobs (census)**, B machine learning against A classic: yes in 0 of 1 check (candidates below 0.25: +0.004; registered: +0.008).

The other comparisons cannot be put side by side, mostly because a known-answer check failed or too few places have a score: 13 have no answer in the registered test nor in the check; 3 have an answer in the check only (3 times no clear difference); 2 have an answer in the check that cannot be used, because of an error in the source data (explained below). All of them are in the tables below.

> The two AI models are still answering their tasks for 4 of the comparisons of method C. Those cells say "AI answers still running"; this page is updated when they are done. The answers given here are final: the waiting ones cannot change them.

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
| Countries: new export products | Llama 3.1 8B | no clear difference, -0.0001 (-0.0003 to 0.0000) | no clear difference, -0.0002 (-0.0003 to 0.0000) | no clear difference, -0.0001 (-0.0004 to +0.0001) | no clear difference, -0.0002 (-0.0005 to +0.0001) |
| Countries: new export products | Qwen2.5 7B | no clear difference, -0.0002 (-0.0003 to 0.0000) | no clear difference, -0.0002 (-0.0004 to -0.0001) | no clear difference, -0.0001 (-0.0003 to +0.0001) | no clear difference, -0.0001 (-0.0004 to +0.0001) |
| Indian talukas: new industries by jobs (census) | Llama 3.1 8B | no, clearly lower, -0.016 (-0.017 to -0.014) | no such check (census) | AI answers still running | no such check (census) |
| Indian talukas: new industries by jobs (census) | Qwen2.5 7B | no, clearly lower, -0.018 (-0.020 to -0.017) | no such check (census) | AI answers still running | no such check (census) |
| Indian districts: new industries by jobs (census) | Llama 3.1 8B | no, clearly lower, -0.022 (-0.029 to -0.015) | no such check (census) | no, clearly lower, -0.041 (-0.052 to -0.029) | no such check (census) |
| Indian districts: new industries by jobs (census) | Qwen2.5 7B | no, clearly lower, -0.025 (-0.032 to -0.018) | no such check (census) | no, clearly lower, -0.049 (-0.061 to -0.036) | no such check (census) |
| Indian states: new industries by jobs (census) | Llama 3.1 8B | uninformative, -0.022 (-0.079 to +0.032) | no such check (census) | no clear difference, -0.028 (-0.153 to +0.094) | no such check (census) |
| Indian states: new industries by jobs (census) | Qwen2.5 7B | uninformative, -0.003 (-0.046 to +0.040) | no such check (census) | no clear difference, -0.005 (-0.087 to +0.082) | no such check (census) |
| Countries: new industries by jobs (ILOSTAT) | Llama 3.1 8B | uninformative | not testable | uninformative | uninformative |
| Countries: new industries by jobs (ILOSTAT) | Qwen2.5 7B | uninformative | not testable | uninformative | uninformative |

### H3: The AI with checked numbers beats the classic formula?

| Data group | AI model | Registered test | Main year 2012 | Candidates below 0.25 | After 3 years |
|---|---|---|---|---|---|
| Countries: new export products | Llama 3.1 8B | **yes**, +0.065 (+0.053 to +0.077) | **yes**, +0.064 (+0.052 to +0.076) | **yes**, +0.053 (+0.037 to +0.069) | **yes**, +0.092 (+0.077 to +0.107) |
| Countries: new export products | Qwen2.5 7B | **yes**, +0.065 (+0.053 to +0.077) | **yes**, +0.064 (+0.052 to +0.076) | **yes**, +0.053 (+0.037 to +0.069) | **yes**, +0.092 (+0.077 to +0.107) |
| Indian talukas: new industries by jobs (census) | Llama 3.1 8B | no, clearly lower, -0.008 (-0.010 to -0.005) | no such check (census) | AI answers still running | no such check (census) |
| Indian talukas: new industries by jobs (census) | Qwen2.5 7B | no, clearly lower, -0.010 (-0.013 to -0.007) | no such check (census) | AI answers still running | no such check (census) |
| Indian districts: new industries by jobs (census) | Llama 3.1 8B | no, clearly lower, -0.028 (-0.039 to -0.016) | no such check (census) | no, clearly lower, -0.045 (-0.061 to -0.029) | no such check (census) |
| Indian districts: new industries by jobs (census) | Qwen2.5 7B | no, clearly lower, -0.030 (-0.042 to -0.018) | no such check (census) | no, clearly lower, -0.053 (-0.071 to -0.035) | no such check (census) |
| Indian states: new industries by jobs (census) | Llama 3.1 8B | no clear difference, +0.069 (-0.025 to +0.163) | no such check (census) | no clear difference, +0.030 (-0.064 to +0.132) | no such check (census) |
| Indian states: new industries by jobs (census) | Qwen2.5 7B | no clear difference, +0.087 (-0.006 to +0.180) | no such check (census) | no clear difference, +0.052 (-0.080 to +0.188) | no such check (census) |
| Countries: new industries by jobs (ILOSTAT) | Llama 3.1 8B | not testable | not usable (source error), +0.082 (+0.011 to +0.154) | uninformative | uninformative |
| Countries: new industries by jobs (ILOSTAT) | Qwen2.5 7B | not testable | not usable (source error), +0.108 (+0.057 to +0.161) | uninformative | uninformative |

## Not usable: countries by jobs, main year 2012

An error in the source data spoils this check. In the ILOSTAT table, the numbers of Iran for 2008 to 2012 carry the codes of an older industry list. Every country is compared with the total of all 35 countries, so this error makes other countries look strong in industries where little changed. This check has 40 new industries in 23 countries. Without the two countries with a problem (Iran and Slovakia) 5 are left, in 4 countries; a comparison needs at least 5. **No registered answer is touched.** Details, and the same look at all other data: [DATA_BREAKS.md](DATA_BREAKS.md).

By the registered rule the answers would have been: H3, C Qwen2.5 7B against A classic: "yes", +0.108 (+0.057 to +0.161), but both rank worse than guessing (0.259 and 0.152; guessing is 0.5); H3, C Llama 3.1 8B against A classic: "no clear difference", +0.082 (+0.011 to +0.154), but both rank worse than guessing (0.234 and 0.152; guessing is 0.5).

## Places and candidates in each check

| Check | Data group | 'Today' year | Years ahead | Places with a score | Candidates | Came true | Machine learning learned from |
|---|---|---|---|---|---|---|---|
| Registered test | Countries: new export products | 2015 | 5 | 225 of 226 | 230,338 | 5,135 | 2002 to 2010 |
| Registered test | Countries: new industries by jobs (ILOSTAT) | 2015 | 5 | 2 of 35 | 891 | 2 | 2010 |
| Registered test | Indian states: new industries by jobs (census) | 2005 | 8 | 34 of 35 | 1,236 | 117 | 1990 and 1998 |
| Registered test | Indian districts: new industries by jobs (census) | 2005 | 8 | 626 of 628 | 31,191 | 3,893 | 1990 and 1998 |
| Registered test | Indian talukas: new industries by jobs (census) | 2005 | 8 | 5,801 of 5,881 | 362,668 | 42,011 | 1990 and 1998 |
| Main year 2012 | Countries: new export products | 2012 | 5 | 225 of 226 | 229,304 | 5,527 | 2002 to 2007 |
| Main year 2012 | Countries: new industries by jobs (ILOSTAT) | 2012 | 5 | 23 of 35 | 985 | 40 | no past years, so not trained |
| Candidates below 0.25 | Countries: new export products | 2015 | 5 | 223 of 226 | 211,286 | 3,775 | 2002 to 2010 |
| Candidates below 0.25 | Countries: new industries by jobs (ILOSTAT) | 2015 | 5 | 1 of 35 | 503 | 1 | 2010 |
| Candidates below 0.25 | Indian states: new industries by jobs (census) | 2005 | 8 | 24 of 35 | 770 | 61 | 1990 and 1998 |
| Candidates below 0.25 | Indian districts: new industries by jobs (census) | 2005 | 8 | 604 of 628 | 23,225 | 2,556 | 1990 and 1998 |
| Candidates below 0.25 | Indian talukas: new industries by jobs (census) | 2005 | 8 | 5,743 of 5,881 | 312,026 | 32,832 | 1990 and 1998 |
| After 3 years | Countries: new export products | 2015 | 3 | 226 of 226 | 230,338 | 4,615 | 2002 to 2012 |
| After 3 years | Countries: new industries by jobs (ILOSTAT) | 2015 | 3 | 0 of 35 | 891 | 0 | 2010 to 2012 |

"Learned from": the past 'today' years whose answers were already known. Without any, H1 and H2 have no answer, and the AI models start from the order of the classic formula.

## Known-answer checks

The checks of plan section 4.8 ran again for every robustness check: 87 of 92 passed. Failed:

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
- **AI answers:** 2,892 used, 2,892 valid; the two registered models, same versions, settings and prompt text.

## Files and fingerprints

| File | SHA-256 |
|---|---|
| `results/robustness/comparisons.csv` | `e834fbb5b3de3598b62be40028ec6606cf9f7f664bc85fd9d2f9c101639ed93a` |
| `results/robustness/scores.csv` | `48fb33936101d590c847e97ed7674d2b4e65c58b13d0f4e53172965fd5f23be7` |
| `results/robustness/places.csv` | `633abaa952658daddaf58c8af57a9ac4be5b53f76a14643c01b0842152e5f48f` |
| `results/robustness/known_answer_checks.csv` | `a6bd0978038af9d0a7fe7684bb3ba481e56fa3ee62836b5944a9aa84298c4442` |
| `results/robustness_india_nc/comparisons.csv` | `d251bd1c5854b13ae859495ad20483c48aceab86c5a7d3d2f3bf6c2393dbe663` |
| `results/robustness_india_nc/scores.csv` | `eac9123c16509580f2d67583094440c9f19604c74d6e96163e99b650c973a730` |
| `results/robustness_india_nc/places.csv` | `7161eb7269117e066f8f31615d9b8c91b05f27f8bf7c7d32801da144edee1ba4` |
| `results/robustness_india_nc/known_answer_checks.csv` | `7c2336199bc889cfd1bc613417a5c189161502c9d6fbecffc674cf2a8fe2bdde` |

Licence of this report: CC BY 4.0; numbers and pictures of the Indian groups: CC BY-NC-SA 4.0 (source: SHRUG v2).
