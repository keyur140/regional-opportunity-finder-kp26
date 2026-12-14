# Data sources (all free)

**KP26 Research Lab** · **Author:** KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent) · ORCID https://orcid.org/0009-0008-5261-043X
Affiliations: 1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; 2) KP26 Research Lab, London, UK. *Conducted independently; not an official Brunel University London project.* *KP26 Research Lab is the author's personal research name. It is not a registered company.* Use of AI assistance: An AI assistant (Claude, by Anthropic) was used to help draft text, write and test code, and prepare documents. The research idea, the study design and every key decision were made by the author, who reviewed all outputs and takes full responsibility for the work. Licence of this document: CC BY 4.0.

Check each source's own licence and terms before use, and record the download date. The run manifest records the SHA-256 of every file you add.

## 1. Country exports: CEPII BACI (automatic loader)

- Page: https://www.cepii.fr/CEPII/en/bdd_modele/bdd_modele_item.asp?id=37
- Choose the **HS92** version (it starts in 1995, so it covers 2000 onwards). It is a large zip (a few GB).
- Unzip into `data/raw/baci/`. You should see `BACI_HS92_Y2000_V*.csv` ... and `country_codes_V*.csv`, `product_codes_HS92_V*.csv`.
- The loader adds up exports to each country × HS 4-digit product × year. Values are converted from thousand USD to USD.
- Releases run about 1 to 2 years behind, so the latest year is usually 2023 or 2024.

## 2. India: states, districts and talukas: Economic Census via SHRUG (automatic loader)

- What: India's Economic Census (Ministry of Statistics and Programme Implementation), rounds 1990, 1998, 2005 and 2013, as cleaned and matched to 2011 census borders by SHRUG v2 (Development Data Lab). Employment in 90 industry groups (SHRIC) that are the same in every round.
- Where: Harvard Dataverse, doi:10.7910/DVN/DPESAK (https://www.devdatalab.org/shrug_download/). Free, no login.
- Licence: **CC BY-NC-SA 4.0** (non-commercial, share-alike). Every table and report made from it carries that licence, not CC BY.
- How: `python -m rof.data.shrug download` (about 2.2 GB into `data/raw/shrug/`), then `python -m rof.data.shrug` writes `data/raw/india_shrug_employment.csv` (states, districts and talukas, long format). Add it to `data.extra_csv`.
- Why this source: it is the only free official source that reaches district and taluka level and goes back to 1990. Official state-of-origin export data start only in 2018-19 (section 3).
- Census rounds are 7 to 8 years apart, so the tool treats them as census data: each round is a 'today' year and the outcome is the next round (see `rof/features.py`).

## 3. Indian state exports (convert to the template; recent years only)

- Look for state-wise, commodity-wise export data from DGCI&S, for example through the NIRYAT portal (https://niryat.gov.in) or the state export data published by the Department of Commerce.
- Export the tables to CSV and convert them to `data/templates/long_format_template.csv` format: `outcome=exports`, `place_level=state`, `place_id` like `IN-GJ` (codes are in `rof/data/geo.py`), `parent_id=IND`, `continent=Asia`, `activity_id` the HS code (use the same level, ideally HS4 written as `HS0101`).
- Save as `data/raw/india_state_exports.csv`.
- Note: official state and district export data exist only from 2018-19, which is too short for the history test; use them for today's opportunities only.

## 4. Indian state employment by industry, yearly (optional, convert to the template)

- Annual Survey of Industries (ASI), Ministry of Statistics and Programme Implementation (MoSPI): state × NIC 2-digit industry, number of persons engaged, per year.
- Convert with `outcome=employment`, `activity_id` like `NIC13`. Save as `data/raw/india_state_employment.csv`.

## 5. Country employment by industry (optional)

- ILOSTAT bulk download (https://ilostat.ilo.org/data/bulk/): employment by sex and economic activity (ISIC). Use total of both sexes.
- Convert with `outcome=employment`, `place_level=country`, `parent_id` = continent. Save as `data/raw/country_employment.csv`.
- With only about 20 ISIC sections, relatedness has little to work with; treat this group as exploratory.

## Checking your file

```bash
python -c "import pandas as pd; from rof.schema import validate; validate(pd.read_csv('data/raw/india_state_exports.csv')); print('OK')"
```
