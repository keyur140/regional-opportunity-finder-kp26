# Do two methods give the same short list? (Indian groups)

**Author:** KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent) · ORCID https://orcid.org/0009-0008-5261-043X  
Affiliations: 1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; 2) KP26 Research Lab, London, UK  
*Conducted independently; not an official Brunel University London project.*

Licence: CC BY-NC-SA 4.0 (non-commercial). Source data: Economic Census of India via SHRUG v2.

Not part of the registered plan; counted on 22 December 2026, after the results were known. It describes the lists and tests nothing. Made by `tools/top5_overlap.py`.

For each place, the 5 best opportunities of two methods are compared. "On both lists": how many of the 5 are the same. "Came true": how many of the 5 were strong in the place at the end of the test. All numbers are means over the places.

| Data group | 'Today' year | Two methods | Pairs of lists | On both lists, of 5 | None on both | 4 or 5 on both | Came true: first method | Came true: second method | Came true: random order |
|---|---|---|---|---|---|---|---|---|---|
| Indian talukas: new industries by jobs (census) | 2005 (registered test) | A classic and B machine learning | 5,881 | 2.33 | 5% | 14% | 1.38 | 1.45 | 0.60 |
| Indian talukas: new industries by jobs (census) | 2005 (registered test) | B machine learning and C Qwen2.5 7B | 5,881 | 2.43 | 2% | 14% | 1.45 | 1.17 | 0.60 |
| Indian talukas: new industries by jobs (census) | 2005 (registered test) | B machine learning and C Llama 3.1 8B | 5,881 | 2.38 | 6% | 17% | 1.45 | 1.23 | 0.60 |
| Indian districts: new industries by jobs (census) | 2005 (registered test) | A classic and B machine learning | 628 | 2.26 | 5% | 12% | 1.28 | 1.29 | 0.66 |
| Indian districts: new industries by jobs (census) | 2005 (registered test) | B machine learning and C Qwen2.5 7B | 628 | 2.37 | 2% | 13% | 1.29 | 1.00 | 0.66 |
| Indian districts: new industries by jobs (census) | 2005 (registered test) | B machine learning and C Llama 3.1 8B | 628 | 2.23 | 7% | 11% | 1.29 | 1.04 | 0.66 |
| Indian states: new industries by jobs (census) * | 2005 (registered test) | A classic and B machine learning | 35 | 1.83 | 6% | 6% | 0.77 | 0.94 | 0.69 |
| Indian states: new industries by jobs (census) * | 2005 (registered test) | B machine learning and C Qwen2.5 7B | 35 | 2.66 | 0% | 14% | 0.94 | 0.89 | 0.69 |
| Indian states: new industries by jobs (census) * | 2005 (registered test) | B machine learning and C Llama 3.1 8B | 35 | 2.31 | 0% | 6% | 0.94 | 1.09 | 0.69 |

\* Machine learning failed one known-answer check in this data group (plan, section 4.8), so read this line with care.

| File | What it holds | SHA-256 |
|---|---|---|
| `overlap.csv` | the table above with all its numbers: `same_0` to `same_5` count the places with that many on both lists | `53f9f68a80f011e3e6a7723391495ef8b7ad115adc1736973eedbe7f3e8fb12a` |
| `places.csv` | one line for each place and test year: the 5 best of the classic formula and of machine learning, best first | `83b0ac9e4bc0ff36028b176f8f634e7e301c7588909516765d357d3be987c4e8` |
