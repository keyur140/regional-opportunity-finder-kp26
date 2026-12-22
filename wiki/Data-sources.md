# Data sources

**Author:** KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab · ORCID https://orcid.org/0009-0008-5261-043X  
*Conducted independently; not an official Brunel University London project.*

All data are free and public. No personal data. No human participants.

| Source | What | Places | Years | Licence | Role |
|---|---|---|---|---|---|
| CEPII BACI (HS92, version 202601) | Exports by product, HS 4-digit | 226 countries | 2000 to 2024 | Etalab Open Licence 2.0 | Tested |
| ILOSTAT (International Labour Organization) | Jobs by industry, ISIC Rev.4 2-digit, 89 industries | 35 countries | 2008 to 2020 | CC BY 4.0 | Tested |
| Economic Census of India, via SHRUG v2 | Jobs in 90 industries | 35 states, 628 districts, 5,881 talukas | 1990, 1998, 2005, 2013 | CC BY-NC-SA 4.0 | Tested |
| DGCI&S, Government of India | Exports by state of origin, HS 4-digit | 36 states and union territories | financial years 2017-18 to 2025-26 | © DGCI&S: only small parts, with credit, non-commercial | Forward lists only |

## Rules fixed before registration

- **ILOSTAT:** only countries with data in every year 2008 to 2020 are used (35 countries; 28 are in Europe). A missing year would look like "no jobs". 2,339 missing industry-year values inside these countries are filled by a straight line between reported years.
- **DGCI&S:** the series is too short for the history test, so it is never tested. The state is the one the exporter wrote on the shipping bill; DGCI&S does not check it. Rows with an unspecified state are dropped. Its [data policy](https://ftddp.dgciskol.gov.in/dgcis/resources/pdfs/Data_dissemination_policy.pdf) does not allow others to publish the table, so everyone downloads it from DGCI&S.
- **SHRUG:** every table made from it carries the non-commercial licence CC BY-NC-SA 4.0.
- The SHA-256 of every input file is written in each run manifest.

How to download: `python tools/fetch_data.py`. Details: [`docs/DATA_SOURCES.md`](https://github.com/keyur140/regional-opportunity-finder-kp26/blob/main/docs/DATA_SOURCES.md).
