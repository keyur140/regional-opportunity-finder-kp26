# Jumps in the source data: what was found and what it changes

**Author:** KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent) · ORCID https://orcid.org/0009-0008-5261-043X  
Affiliations: 1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; 2) KP26 Research Lab, London, UK  
*Conducted independently; not an official Brunel University London project.*

**Use of AI assistance:** An AI assistant (Claude, by Anthropic) helped write code and text. The research idea, the study design and every key decision were made by the author.

**Registered results:** [RESULTS.md](RESULTS.md)  
**Robustness checks:** [ROBUSTNESS.md](ROBUSTNESS.md)

## In one minute

- On 22 December 2026, while the robustness checks were read, an error was found in one data source. In the ILOSTAT job data, the numbers of Iran for 2008 to 2012 carry the codes of an older industry list.
- **No registered answer changes.** Countries by jobs had no usable answer in the registered test: only 2 countries have a score, and a comparison needs 5. Without the two countries with a problem (Iran and Slovakia) it is still 2.
- **One robustness check cannot be used:** countries by jobs with main year 2012. Its 40 "new industries" fall to 5 without the two countries.
- The same kind of jump was then looked for in all other data. **All 4 registered "yes" answers stay "yes"** when the products and industries that jump are left out.
- This look is not part of the registered plan. It was made after the results were known.

## The job data (ILOSTAT)

### Iran: an older industry list, 2008 to 2012

The table should use the industry list ISIC Rev.4 in every year. For Iran, the numbers of 2008 to 2012 fit the older list, ISIC Rev.3, where the same code means another industry:

| Code | Name in the table (ISIC Rev.4) | Jobs in 2012 | Jobs in 2013 | Meaning in the older list (ISIC Rev.3) | That industry in 2013 |
|---|---|---|---|---|---|
| 60 | Programming and broadcasting activities | 1,855,584 | 24,024 | Land transport, pipelines | 1,828,376 (code 49) |
| 75 | Veterinary activities | 1,286,005 | 8,299 | Public administration and defence | 1,338,228 (code 84) |
| 52 | Warehousing and support activities for transportation | 2,084,760 | 110,484 | Retail trade | 2,065,942 (code 47) |
| 80 | Security and investigation activities | 1,221,953 | 26,444 | Education | 1,276,787 (code 85) |
| 45 | Wholesale and retail trade and repair of motor vehicles and motorcycles | 3,155,271 | 639,490 | Construction | 3,275,402 (codes 41, 42, 43) |
| 50 | Water transport | 583,742 | 22,364 | Sale and repair of motor vehicles | 639,490 (code 45) |

![Iran in the ILOSTAT table: the jobs of six industries move from one code to another code in 2013.](img/data_breaks.png)

*Iran in the ILOSTAT table (CC BY 4.0). In 2013 the jobs of these six industries did not disappear: they moved to another code.*

- From 2012 to 2013, 43 of Iran's 88 industries change by a factor of 2 or more.
- The registered rule fills an industry's missing years with its nearest reported year. For Iran, both lists were therefore counted: 28.8 million jobs in 2012 instead of 20.3 million.
- The study compares each country with the total of all 35 countries. In 2013 the total of code 60 falls from 2.6 million to 0.8 million jobs, and code 75 from 1.9 million to 0.6 million. Other countries then look strong in these two industries: 24 of the 40 "new industries" with main year 2012 are codes 60 and 75. In these 24 cases the share of the industry in the country's own jobs changed by +8% (median), and it doubled in none of them.

### Slovakia: jobs without an industry

- In 2010, 2011, 2013, 2015 and 2016 the source puts 25% to 75% of Slovakia's jobs under "not elsewhere classified". In the other years this line is empty or close to zero.
- The registered rule filled the empty years of that line too (2008, 2009, 2012 and 2017 to 2020). This added 24% to 74% jobs that do not exist.

In the other 33 countries, filling added 11% or less in every year, and at most 15% of a country's jobs moved to another industry within one year (Iran in 2013: 44%, Slovakia: up to 50%).

### What it changes

| Setting | Countries | Candidates | New industries that came true | Countries with a score |
|---|---|---|---|---|
| Registered test (main year 2015) | all 35 | 891 | 2 | 2 |
| Registered test (main year 2015) | 33, without Iran and Slovakia | 828 | 2 | 2 |
| Check: main year 2012 | all 35 | 985 | 40 | 23 |
| Check: main year 2012 | 33, without Iran and Slovakia | 821 | 5 | 4 |
| Check: candidates below 0.25 | all 35 | 503 | 1 | 1 |
| Check: candidates below 0.25 | 33, without Iran and Slovakia | 471 | 0 | 0 |
| Check: after 3 years | all 35 | 891 | 0 | 0 |
| Check: after 3 years | 33, without Iran and Slovakia | 828 | 1 | 1 |

A comparison needs at least 5 countries with a score. Without Iran alone, main year 2012 has 4 new industries and 3 countries with a score.

The live page does not use the job data of countries. The data rule of the registered plan is not changed; the forward-looking lists for countries by jobs in the files of the registered run were made with these numbers and should not be used.

## The same look at the other data

A jump: the share of a product or industry in the total changes by a factor of 2 or more from one year (or census) to the next. Real events can do this too (for example face masks in 2020), and so can a new version of the product codes. The comparisons were made again without all of them, from the saved scores of the registered run. The AI models were not asked again.

| Data group | Years | Products or industries with a jump | Candidates in them | New strengths in them |
|---|---|---|---|---|
| Countries: new export products | 2013 to 2020 | 68 of 1,241 | 13,533 of 230,338 | 286 of 5,135 |
| Indian talukas: new industries by jobs (census) | 2005 to 2013 | 8 of 90 | 34,641 of 362,668 | 4,420 of 42,011 |
| Indian districts: new industries by jobs (census) | 2005 to 2013 | 8 of 90 | 3,033 of 31,191 | 435 of 3,893 |
| Indian states: new industries by jobs (census) | 2005 to 2013 | 8 of 90 | 122 of 1,236 | 20 of 117 |
| Countries: new industries by jobs (ILOSTAT) | 2013 to 2020 | 0 of 89 | 0 of 891 | 0 of 2 |

| Question | Data group | Registered test | Without the jumps |
|---|---|---|---|
| H1: B machine learning against A classic | Countries: new export products | **yes**, +0.065 (+0.053 to +0.077) | **yes**, +0.065 (+0.053 to +0.078) |
| H1: B machine learning against A classic | Indian talukas: new industries by jobs (census) | **yes**, +0.008 (+0.006 to +0.011) | **yes**, +0.008 (+0.005 to +0.010) |
| H1: B machine learning against A classic | Indian districts: new industries by jobs (census) | no clear difference, -0.005 (-0.017 to +0.006) | no clear difference, +0.007 (-0.005 to +0.020) |
| H1: B machine learning against A classic | Indian states: new industries by jobs (census) | uninformative, +0.090 (+0.010 to +0.171) | uninformative, +0.097 (+0.016 to +0.177) |
| H1: B machine learning against A classic | Countries: new industries by jobs (ILOSTAT) | uninformative | uninformative |
| H2: C Llama 3.1 8B against B machine learning | Countries: new export products | no clear difference, -0.0001 (-0.0003 to 0.0000) | no clear difference, -0.0001 (-0.0002 to +0.0001) |
| H2: C Qwen2.5 7B against B machine learning | Countries: new export products | no clear difference, -0.0002 (-0.0003 to 0.0000) | no clear difference, -0.0001 (-0.0002 to +0.0001) |
| H2: C Llama 3.1 8B against B machine learning | Indian talukas: new industries by jobs (census) | no, clearly lower, -0.016 (-0.017 to -0.014) | no, clearly lower, -0.015 (-0.017 to -0.014) |
| H2: C Qwen2.5 7B against B machine learning | Indian talukas: new industries by jobs (census) | no, clearly lower, -0.018 (-0.020 to -0.017) | no, clearly lower, -0.018 (-0.020 to -0.017) |
| H2: C Llama 3.1 8B against B machine learning | Indian districts: new industries by jobs (census) | no, clearly lower, -0.022 (-0.029 to -0.015) | no, clearly lower, -0.021 (-0.028 to -0.014) |
| H2: C Qwen2.5 7B against B machine learning | Indian districts: new industries by jobs (census) | no, clearly lower, -0.025 (-0.032 to -0.018) | no, clearly lower, -0.023 (-0.030 to -0.016) |
| H2: C Llama 3.1 8B against B machine learning | Indian states: new industries by jobs (census) | uninformative, -0.022 (-0.079 to +0.032) | uninformative, -0.022 (-0.088 to +0.042) |
| H2: C Qwen2.5 7B against B machine learning | Indian states: new industries by jobs (census) | uninformative, -0.003 (-0.046 to +0.040) | uninformative, +0.005 (-0.051 to +0.060) |
| H2: C Llama 3.1 8B against B machine learning | Countries: new industries by jobs (ILOSTAT) | uninformative | uninformative |
| H2: C Qwen2.5 7B against B machine learning | Countries: new industries by jobs (ILOSTAT) | uninformative | uninformative |
| H3: C Llama 3.1 8B against A classic | Countries: new export products | **yes**, +0.065 (+0.053 to +0.077) | **yes**, +0.065 (+0.052 to +0.078) |
| H3: C Qwen2.5 7B against A classic | Countries: new export products | **yes**, +0.065 (+0.053 to +0.077) | **yes**, +0.065 (+0.052 to +0.078) |
| H3: C Llama 3.1 8B against A classic | Indian talukas: new industries by jobs (census) | no, clearly lower, -0.008 (-0.010 to -0.005) | no, clearly lower, -0.008 (-0.010 to -0.005) |
| H3: C Qwen2.5 7B against A classic | Indian talukas: new industries by jobs (census) | no, clearly lower, -0.010 (-0.013 to -0.007) | no, clearly lower, -0.011 (-0.013 to -0.008) |
| H3: C Llama 3.1 8B against A classic | Indian districts: new industries by jobs (census) | no, clearly lower, -0.028 (-0.039 to -0.016) | no clear difference, -0.014 (-0.026 to -0.001) |
| H3: C Qwen2.5 7B against A classic | Indian districts: new industries by jobs (census) | no, clearly lower, -0.030 (-0.042 to -0.018) | no clear difference, -0.016 (-0.029 to -0.003) |
| H3: C Llama 3.1 8B against A classic | Indian states: new industries by jobs (census) | no clear difference, +0.069 (-0.025 to +0.163) | no clear difference, +0.075 (-0.016 to +0.167) |
| H3: C Qwen2.5 7B against A classic | Indian states: new industries by jobs (census) | no clear difference, +0.087 (-0.006 to +0.180) | no clear difference, +0.102 (+0.009 to +0.193) |
| H3: C Llama 3.1 8B against A classic | Countries: new industries by jobs (ILOSTAT) | not testable | not testable |
| H3: C Qwen2.5 7B against A classic | Countries: new industries by jobs (ILOSTAT) | not testable | not testable |

**15 of the 17 answers that could be judged both times are the same.** Changed:

- Indian districts: new industries by jobs (census), H3 (C Llama 3.1 8B against A classic): no clear difference, -0.014 (Holm p = 0.24). Registered test: no, clearly lower, -0.028.
- Indian districts: new industries by jobs (census), H3 (C Qwen2.5 7B against A classic): no clear difference, -0.016 (Holm p = 0.055). Registered test: no, clearly lower, -0.030.

The rule is the registered one: "yes" needs a p-value below 0.05 after Holm's correction for all comparisons and a positive difference. In brackets: the 95% range.

## Files and fingerprints

| File | SHA-256 |
|---|---|
| `results/data_breaks/jumps.csv` | `5753bbea028aa551c676b5950fcfe497e15f3ab7d396d88168fdd491c02c0913` |
| `results/data_breaks/without_jumps.csv` | `5797c8ee16cec567d553cf7c0ee8a3fdd75bc593742512f0976c9e677dc7ffa5` |
| `results/data_breaks/data_groups.csv` | `0a363f93df31d7d797f4bb7a93306169af6c0508a8e841f047c23ef7f9a3f78a` |
| `results/data_breaks/jobs_by_country_and_year.csv` | `0ced17b5c82ae4326d4216ec79256047214e5f623b477f8f9fdaca69d8e3cc21` |
| `results/data_breaks/jobs_without_two_countries.csv` | `452823f74f5a51ad40a4118fc67915678328784c81f3b1f1c2e14070cbab7835` |
| `results/data_breaks_india_nc/jumps.csv` | `89bc3b61734249a8e81added87ed70727612f9cd63aff7068f60968d072021a4` |
| `results/data_breaks_india_nc/without_jumps.csv` | `d79e490b42f1500c6647a159856213d09e3d939147dec288c2ffa86643410712` |
| `results/data_breaks_india_nc/data_groups.csv` | `94af364a38c98dac3a41883a338f6243011848981577d28da13ea701cc90546a` |

Licence of this report: CC BY 4.0; numbers of the Indian groups: CC BY-NC-SA 4.0 (source: SHRUG v2).
