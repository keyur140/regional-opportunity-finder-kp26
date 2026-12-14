# Issues log

**Author:** KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent) · ORCID https://orcid.org/0009-0008-5261-043X
**Affiliations:** 1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; 2) KP26 Research Lab, London, UK
*Conducted independently; not an official Brunel University London project.*

Every problem found while building or running this project, in easy words, with what was done.

| # | Date | Problem | How it was found | What was done | Status |
|---|---|---|---|---|---|
| 1 | 2026-11-02 | Known-answer check G3 used a fixed pass mark (AUC 0.70) that even a perfect method could not reach on the real data (best possible 0.67 to 0.76). | First exploratory real-data run. | G3 now asks each method to get 80% of the way from guessing to the best possible score. Disclosed in the plan, section 2.2. | fixed before registration |
| 2 | 2026-11-02 | Known-answer check G4 trained method B on shuffled outcomes, which need not give exactly 0.5. | Same run. | G4 now shuffles the real outcomes inside each place and keeps the scores as they are. | fixed before registration |
| 3 | 2026-11-02 | The pooled comparison compared methods over different sets of years. | Same run. | Both methods are now compared on the same years and places. | fixed before registration |
| 4 | 2026-11-02 | The first exploratory attempt was replaced after issues 1 to 3. | - | The first attempt is kept, marked "superseded", with the reason. | disclosed |
| 5 | 2026-12-03 | `CITATION.cff` used a `notes` field that the official validator rejects (versions 0.1.0 to 0.3.0). | Running the official validator for the first time. | Text moved to a valid field; the validator now passes. | fixed in 0.4.0 |
| 6 | 2026-12-10 | The code fingerprint would have included installed packages if a `.venv` folder sat inside the project. | Review while writing `REPRODUCE.md`. | The fingerprint now skips `.venv` and `SHA256SUMS.txt`. | fixed in 0.4.0 |
| 7 | 2026-12-11 | The code fingerprint changes between 0.3.0, 0.4.0 and 0.4.1 although no study logic changed (file headers and licence text changed). | Expected. | Demo results are byte-for-byte the same as 0.3.0; both fingerprints are recorded. The registered study will use one tagged version. | disclosed |
| 8 | 2026-12-14 | Method C (the language model) has never been run on real data, so check G6 has not run on real data either. | Status review. | Runs in the registered test (after 14 December 2026), with Ollama on a GPU. | open |
| 9 | 2026-12-14 | Plan items marked [CONFIRM] are not final (India primary test, safety level 2 lists, two optional data sources). | Status review. | All confirmed by the author on 14 December 2026 (plan v0.5); registered on OSF, doi:10.17605/OSF.IO/CSDQ5. | fixed |
| 10 | 2026-12-14 | One country name in the trade data labels file is stored with a broken encoding ("TÃ¼rkiye"). | Looking at the first world report chart. | The sealed files are left unchanged. The live page and the world report repair the name when they show it. The loader will be fixed before the registered run. | open |
| 11 | 2026-12-14 | The publish step of the 3-month routine (commit of a new issue) and its scheduled start have not run yet. | Status review. | The routine was tested in full in test mode on GitHub (run 49266166431): download, real-data run, 43 of 43 known-answer checks, sealing and world report passed. The first test failed because the India data server refused the default Python client name; fixed in `tools/fetch_data.py`. | open |
| 12 | 2026-12-14 | The India practice lists use the 2005 census because the 2013 census is held back for the registered test. | By design. | Stated on the live page banner and in `docs/LIVE_PROTOCOL.md`. | disclosed |
| 13 | 2026-12-14 | Nothing is deposited on OSF yet. | Status review. | `tools/make_osf_deposit.py`, `tools/osf_upload.py` and the `osf-deposit` workflow are written; the upload has not been run. Registration stays a manual step by the author. | open |
| 14 | 2026-12-14 | The code tested every group at 2015, but the registered plan sets the main year of Indian census data to 2005 (answer: 2013 census). The census test was therefore not in the main test family and method C did not run on it. | Review while preparing the sealed run, after registration and before any sealed result was computed. | Each group now uses its registered main year; method C runs there. Deviation 1 in `OSF_REGISTRATION.md`. New test. | fixed |
