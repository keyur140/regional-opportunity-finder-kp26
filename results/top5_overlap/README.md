# Do two methods give the same short list?

**Author:** KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent) · ORCID https://orcid.org/0009-0008-5261-043X  
Affiliations: 1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; 2) KP26 Research Lab, London, UK  
*Conducted independently; not an official Brunel University London project.*

Licence: CC BY 4.0. Source data: CEPII BACI (Etalab 2.0) and ILOSTAT (CC BY 4.0).

Not part of the registered plan; counted on 22 December 2026, after the results were known. It describes the lists and tests nothing. Made by `tools/top5_overlap.py`.

For each place, the 5 best opportunities of two methods are compared. "On both lists": how many of the 5 are the same. "Came true": how many of the 5 were strong in the place at the end of the test. All numbers are means over the places.

| Data group | 'Today' year | Two methods | Pairs of lists | On both lists, of 5 | None on both | 4 or 5 on both | Came true: first method | Came true: second method | Came true: random order |
|---|---|---|---|---|---|---|---|---|---|
| Countries: new export products | 2015 (registered test) | A classic and B machine learning | 226 | 0.33 | 75% | 0% | 0.49 | 0.83 | 0.06 |
| Countries: new export products | 2015 (registered test) | B machine learning and C Qwen2.5 7B | 226 | 2.51 | 3% | 17% | 0.83 | 0.73 | 0.06 |
| Countries: new export products | 2015 (registered test) | B machine learning and C Llama 3.1 8B | 226 | 2.34 | 5% | 14% | 0.83 | 0.76 | 0.06 |
| Countries: new export products | 2007 to 2009 (practice years) | A classic and B machine learning | 669 | 0.23 | 80% | 0% | 0.51 | 0.79 | 0.14 |
| Countries: new industries by jobs (ILOSTAT) * | 2015 (registered test) | A classic and B machine learning | 35 | 1.34 | 17% | 0% | 0.03 | 0.00 | 0.00 |
| Countries: new industries by jobs (ILOSTAT) * | 2015 (registered test) | B machine learning and C Qwen2.5 7B | 35 | 1.83 | 9% | 0% | 0.00 | 0.00 | 0.00 |
| Countries: new industries by jobs (ILOSTAT) * | 2015 (registered test) | B machine learning and C Llama 3.1 8B | 35 | 1.91 | 9% | 11% | 0.00 | 0.00 | 0.00 |

\* Machine learning failed one known-answer check in this data group (plan, section 4.8), so read this line with care.

In "countries: new industries by jobs", new industries came up in only 2 of the 35 countries, so its "came true" numbers say nothing.

| File | What it holds | SHA-256 |
|---|---|---|
| `overlap.csv` | the table above with all its numbers: `same_0` to `same_5` count the places with that many on both lists | `fed2698986e9caf5fd491f1e8c886dd470e06167bb55ecb2b1ccc3947b33e665` |
| `places.csv` | one line for each place and test year: the 5 best of the classic formula and of machine learning, best first | `d4907f834bf3df51073192a70f6ec123dbb47ded04feb85ddb8384d6fec38201` |
