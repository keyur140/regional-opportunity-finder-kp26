# OSF registration

**Author:** KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent) · ORCID https://orcid.org/0009-0008-5261-043X
**Affiliations:** 1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; 2) KP26 Research Lab, London, UK
*Conducted independently; not an official Brunel University London project.*

> **In easy words:** the study plan is **not registered yet**. Until it is, every real-data result here is exploratory. The sealed test years have not been looked at.

| What | Value |
|---|---|
| Status | **NOT REGISTERED** (draft) |
| Plan | `prereg/OSF_preregistration.md`, DRAFT v0.4.1 |
| Template | OSF "Preregistration for secondary data analysis" |
| Registration link and DOI | to be added on the day of registration |
| Code fingerprint, config fingerprint, release zip SHA-256 | to be added from the real files on the day of registration (`python tools/make_release.py`) |
| Git commit registered | to be added |
| Files deposited on OSF | none yet (needs the author's OSF project id and the `OSF_TOKEN` secret) |

## What is sealed until registration

- Countries (yearly trade data): the test windows for 'today' years **2012 and 2015**.
- India (Economic Census): the **2005 to 2013** test.

Only early years were used so far (countries 2002 to 2009; India 1990 and 1998). This is disclosed in the plan, section 2.2.

## Steps to register (author)

1. Confirm the items marked **[CONFIRM]** in the plan.
2. Run `python tools/make_release.py`, commit, and tag the commit.
3. On OSF: create the project (OSF does not let a program create projects). Add the repository secret `OSF_TOKEN` on GitHub. Then run the workflow `osf-deposit` with the project id: it uploads the package zip, the plan, the guide and PDFs, the fingerprint lists and the newest live issue, and checks the SHA-256 of every uploaded file. Then, on osf.io, choose "Register" with the template above. Registration is done by the author by hand; it cannot be undone.
4. After registration, add the file `live/REGISTERED.json` (`{"config": "<registered config file>", "osf": "<registration link>"}`). From then on the 3-month routine makes counted issues with the registered configuration.
5. Copy the registration link, DOI, commit and fingerprints into the table above and into `README.md`, `CITATION.cff` and `.zenodo.json`.
6. Only then run the sealed test years, once.

Any change after registration is recorded in a deviations log.
