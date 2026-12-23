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
- Product names: the loader keeps a short name for each HS 4-digit group (the first words of its first product). The official names of everything in a group are in `docs/PRODUCT_NAMES.md`, made from the file in `live/names/` (Etalab Open Licence 2.0).

## 2. India: states, districts and talukas: Economic Census via SHRUG (automatic loader)

- What: India's Economic Census (Ministry of Statistics and Programme Implementation), rounds 1990, 1998, 2005 and 2013, as cleaned and matched to 2011 census borders by SHRUG v2 (Development Data Lab). Employment in 90 industry groups (SHRIC) that are the same in every round.
- Where: Harvard Dataverse, doi:10.7910/DVN/DPESAK (https://www.devdatalab.org/shrug_download/). Free, no login.
- Licence: **CC BY-NC-SA 4.0** (non-commercial, share-alike). Every table and report made from it carries that licence, not CC BY.
- How: `python -m rof.data.shrug download` (about 2.2 GB into `data/raw/shrug/`), then `python -m rof.data.shrug` writes `data/raw/india_shrug_employment.csv` (states, districts and talukas, long format). Add it to `data.extra_csv`.
- If Harvard Dataverse does not answer: `python tools/fetch_data.py` asks four times over about 8 minutes. Then it takes the census table of the registered run, which it puts together from that run's public files on branch `sealed-run-result`, and uses it only if its SHA-256 is the one in `live/SEALED_INPUTS_SHA256.txt` (`b0da83edb62589a2cd427c09e33fb5631d435d5657991f9ded59852693af2595`). The loader reads six fixed files of SHRUG, so this table is the same in every run.
- Why this source: it is the only free official source that reaches district and taluka level and goes back to 1990. Official state-of-origin export data start only in 2017-18 (section 3).
- Census rounds are 7 to 8 years apart, so the tool treats them as census data: each round is a 'today' year and the outcome is the next round (see `rof/features.py`).

## 3. Indian state exports (DGCI&S; forward-looking lists only)

- Source: DGCI&S (Directorate General of Commercial Intelligence and Statistics, Kolkata), Foreign Trade Data Dissemination Portal, guest page "Export By State of Origin", report "State Of Origin By Commodity", HS 4-digit, US$ (https://ftddp.dgciskol.gov.in/dgcis/guestindex.html). These are the same figures the NIRYAT portal shows; on 14 December 2026 the NIRYAT website presented a security certificate for another name, so it is not used.
- How: `python -m rof.data.dgcis download` (one file per financial year from 2017-18 into `data/raw/dgcis/`), then `python -m rof.data.dgcis` writes `data/raw/dgcis_state_exports.csv`. The year is the financial year labelled by its first calendar year (2023 = April 2023 to March 2024).
- Use: this series is too short for the history test, so `config_confirmatory.yaml` lists the group `exports_state` under `data.forecast_only_groups`: it gets today's opportunity lists, and never enters a test.
- Terms: DGCI&S keeps the copyright. Its [data policy](https://ftddp.dgciskol.gov.in/dgcis/resources/pdfs/Data_dissemination_policy.pdf) (read on 22 December 2026) allows others to show only small parts, with credit and for non-commercial purposes; more needs written permission of its Director General. This repository therefore does not publish the table. Everyone downloads it from DGCI&S with the two commands above.
- Caveat (DGCI&S): the state of origin is written by the exporter on the shipping bill and is not checked; some exporters give the state of purchase or of their office. Rows with an unspecified state are dropped.

## 4. Indian state employment by industry, yearly (optional, not used in the registered study)

- Annual Survey of Industries (ASI), Ministry of Statistics and Programme Implementation (MoSPI): state × NIC 2-digit industry, number of persons engaged, per year.
- Convert with `outcome=employment`, `activity_id` like `NIC13`. Save as `data/raw/india_state_employment.csv`.

## 5. Country employment by industry (ILOSTAT; tested group)

- Source: ILOSTAT, International Labour Organization, indicator EMP_TEMP_SEX_EC2_NB_A (employment by economic activity, ISIC Rev.4 2-digit divisions, annual, thousands), licence CC BY 4.0.
- How: `python -m rof.data.ilostat download`, then `python -m rof.data.ilostat` writes `data/raw/ilostat_country_employment.csv`.
- Rules (fixed before registration): total of both sexes; regional aggregates and ISIC Rev.3 rows dropped; **balanced panel**: only countries with data in every year 2008 to 2020 (35 countries, 89 industries; 28 in Europe, counting Cyprus), because a missing year would look like 'no jobs'; an industry missing in some years of a kept country is filled by a straight line between reported years (nearest year at the ends).
- Known problems (found on 22 December 2026, after the registered test): Iran's jobs for 2008 to 2012 carry the codes of ISIC Rev.3, and for Slovakia the filling rule adds jobs that do not exist. No registered answer changes. Facts and tables: [`docs/DATA_BREAKS.md`](DATA_BREAKS.md). The registered rule stays as it is; a new study should leave out Iran before 2013 and should not fill the line "not elsewhere classified".

## Checking your file

```bash
python -c "import pandas as pd; from rof.schema import validate; validate(pd.read_csv('data/raw/india_state_exports.csv')); print('OK')"
```
