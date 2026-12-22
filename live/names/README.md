# Official names of the export products

**Author of this page:** KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent) · ORCID https://orcid.org/0009-0008-5261-043X

`product_codes_HS92_V202601.csv` holds 5,022 names: the products of the customs list HS 1992 (6 digits). The study works with the groups of this list (4 digits), for example HS 7404: 1,241 of its 1,242 groups (9999, "not specified", is left out).

| | |
|---|---|
| Source | CEPII, BACI trade database, version 202601 (Gaulier and Zignago 2010), file inside `BACI_HS92_V202601.zip`: https://www.cepii.fr/CEPII/en/bdd_modele/bdd_modele_item.asp?id=37 |
| Read on | 22 December 2026; the file is unchanged |
| Licence | Etalab Open Licence 2.0: free use with credit to CEPII |
| SHA-256 | `51bcc9e8946b5efb0a7c7e9756c42e72c35861f32a7a7059e2d768a0f2f61166` |

**Why it is here.** The study's own files give each group a short name: the first words of the first product in the group. "Copper" stands for copper scrap (HS 7404), and "Rangefinders" for rangefinders and other surveying equipment (HS 9015). The live page, the world report and the web app use this file to show what a group really holds (`tools/display_names.py`). All groups in one table: [docs/PRODUCT_NAMES.md](../../docs/PRODUCT_NAMES.md).

No test uses names. In the history test the AI models saw codes only.
