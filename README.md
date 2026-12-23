# Robustness checks: work files

Plan section 4.5 of https://doi.org/10.17605/OSF.IO/CSDQ5. Tool: `tools/robustness.py` and workflow `robustness` on branch `main`.

- `work/`: for each check and data group the scores of methods A and B, the known-answer checks and the AI tasks (made once by `prepare`; SHA-256 of every file in `work/SHA256SUMS.txt`).
- `answers/`: the answers of the two AI models, one file per job.
- A file named `STOP` stops the rounds.

**AI answers so far: 12,384 of 14,654.**

| Check / data group / model | Answered |
|---|---|
| year_2012/exports_country/qwen | 226 of 226 |
| year_2012/exports_country/llama | 226 of 226 |
| horizon_3/exports_country/qwen | 226 of 226 |
| horizon_3/exports_country/llama | 226 of 226 |
| candidate_0.25/exports_country/qwen | 226 of 226 |
| candidate_0.25/exports_country/llama | 226 of 226 |
| year_2012/employment_country/qwen | 35 of 35 |
| year_2012/employment_country/llama | 35 of 35 |
| horizon_3/employment_country/qwen | 35 of 35 |
| horizon_3/employment_country/llama | 35 of 35 |
| candidate_0.25/employment_country/qwen | 35 of 35 |
| candidate_0.25/employment_country/llama | 35 of 35 |
| candidate_0.25/employment_state/qwen | 35 of 35 |
| candidate_0.25/employment_state/llama | 35 of 35 |
| candidate_0.25/employment_district/qwen | 628 of 628 |
| candidate_0.25/employment_district/llama | 628 of 628 |
| candidate_0.25/employment_taluka/qwen | 4646 of 5881 |
| candidate_0.25/employment_taluka/llama | 4846 of 5881 |

Licence: files of the Indian groups (`employment_state`, `employment_district`, `employment_taluka`) are CC BY-NC-SA 4.0, non-commercial (source: Economic Census of India via SHRUG v2). Other files: CC BY 4.0 (sources: CEPII BACI, ILOSTAT).

Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent). ORCID https://orcid.org/0009-0008-5261-043X.
