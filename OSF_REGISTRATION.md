# OSF registration

**Author:** KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent) · ORCID https://orcid.org/0009-0008-5261-043X
**Affiliations:** 1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; 2) KP26 Research Lab, London, UK
*Conducted independently; not an official Brunel University London project.*

> **In easy words:** the study plan is **not registered yet**. Until it is, every real-data result here is exploratory. The sealed test years have not been looked at.

| What | Value |
|---|---|
| Status | **NOT REGISTERED** yet: private OSF registration draft with all files, waiting for the author's final go |
| Plan | `prereg/OSF_preregistration.md`, FINAL v0.5 for submission (all [CONFIRM] items fixed on 14 December 2026) |
| Registered configuration | `config_confirmatory.yaml` |
| Template | OSF "Preregistration for secondary data analysis" (OSF registry name: "Secondary Data Preregistration") |
| Registration link and DOI | to be added on the day of registration |
| Code fingerprint, config fingerprint, release zip SHA-256 | to be added from the real files on the day of registration (`python tools/make_release.py`) |
| Git commit registered | to be added |
| Files deposited on OSF | none yet (needs the author's OSF project id and the `OSF_TOKEN` secret) |

## What is sealed until registration

- Countries (yearly trade data): the test windows for 'today' years **2012 and 2015**.
- India (Economic Census): the **2005 to 2013** test.
- Country employment (ILOSTAT, added 14 December 2026): no method has been run on it; only which country-years exist was looked at.

Only early years were used so far (countries 2002 to 2009; India 1990 and 1998). This is disclosed in the plan, section 2.2.

## Steps to register (author)

1. Done 14 December 2026: every [CONFIRM] item fixed by the author (plan v0.5).
2. Done: `python tools/make_release.py`, commit.
3. Done: OSF no longer lets anyone create new projects, so a registration draft was made without a project (template "Secondary Data Preregistration"), and the deposit folder (`tools/make_osf_deposit.py`) was uploaded into it with `tools/osf_upload.py draft:<draft node id>`; OSF's SHA-256 matched for every file (table above). The form answers are filled from the plan.
4. The author gives the final go; then the draft is submitted. Registration cannot be undone.
5. After registration, add the file `live/REGISTERED.json` (`{"config": "<registered config file>", "osf": "<registration link>"}`). From then on the 3-month routine makes counted issues with the registered configuration.
6. Copy the registration link, DOI, commit and fingerprints into the table above and into `README.md`, `CITATION.cff` and `.zenodo.json`.
7. Only then run the sealed test years, once.

Any change after registration is recorded in a deviations log.
