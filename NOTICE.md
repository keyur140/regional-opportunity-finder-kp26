# NOTICE

**Regional Opportunity Finder** — a KP26 Research Lab project  
Copyright (C) 2026 KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)  
ORCID: https://orcid.org/0009-0008-5261-043X  
Affiliations: 1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; 2) KP26 Research Lab, London, UK  
*Conducted independently; not an official Brunel University London project.*  
*KP26 Research Lab is the author's personal research name. It is not a registered company.*

## Licences in this package

| Part | Licence |
|---|---|
| Code (version 0.4.0 and later) | AGPL-3.0-only, or a commercial licence from the author (`COMMERCIAL.md`) |
| Code, versions 0.1.0 to 0.3.0 | MIT, forever |
| Documents, reports, figures, data outputs | CC BY 4.0 |
| Tables and reports built from SHRUG (India) data | CC BY-NC-SA 4.0 |
| Product names of CEPII BACI, version 202601 (`live/names/`, unchanged file; shown in `docs/PRODUCT_NAMES.md`, on the live page and in the app) | Etalab Open Licence 2.0, credit to CEPII |
| Forward-looking lists, place reports, and saved AI questions and answers about exports of Indian states (group `exports_state`, only on branch `sealed-run-result`) | made from DGCI&S data: non-commercial use with credit to DGCI&S only |

## Third-party data and software (not included; downloaded by the user)

- **CEPII BACI** world trade data (Gaulier & Zignago 2010). Etalab Open Licence 2.0, credit to CEPII.
- **SHRUG v2** (Development Data Lab; Asher, Lunt, Matsuura & Novosad 2021), Economic Census of India. CC BY-NC-SA 4.0.
- **ILOSTAT** (International Labour Organization), employment by economic activity, indicator EMP_TEMP_SEX_EC2_NB_A. CC BY 4.0.
- **DGCI&S** (Directorate General of Commercial Intelligence and Statistics, Kolkata), exports by state of origin. DGCI&S keeps the copyright. Its [data policy](https://ftddp.dgciskol.gov.in/dgcis/resources/pdfs/Data_dissemination_policy.pdf) allows others to show only small parts, with credit and for non-commercial purposes; more needs its written permission. So the data table is not published here: download it from DGCI&S yourself (`python -m rof.data.dgcis download`). Used for forward lists only, never in a test.
- **Open-weight language models**, run locally through Ollama: Qwen2.5 7B Instruct (Alibaba Cloud, Apache License 2.0) and Llama 3.1 8B (Meta, Llama 3.1 Community Licence). Each keeps its own licence.
- **Python packages** listed in `requirements.txt`, each under its own open-source licence.

## Use of AI assistance

An AI assistant (Claude, by Anthropic) was used to help draft text, write and test code, and prepare documents. The research idea, the study design and every key decision were made by the author, who reviewed all outputs and takes full responsibility for the work.

## How to cite

See `CITATION.cff` and the "How to cite" section of `README.md`.
