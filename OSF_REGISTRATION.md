# OSF registration

**Author:** KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent) · ORCID https://orcid.org/0009-0008-5261-043X
**Affiliations:** 1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; 2) KP26 Research Lab, London, UK
*Conducted independently; not an official Brunel University London project.*

> **In easy words:** the study plan was **submitted to OSF on 14 December 2026 at 16:05 UTC** (https://osf.io/csdq5/). OSF waits up to 48 hours for the author's approval, then makes it public with a DOI. The sealed test years have not been looked at; they are run once, after approval.

| What | Value |
|---|---|
| Status | **SUBMITTED** 14 December 2026, 16:05:27 UTC (date registered on OSF), approval pending (public with DOI after approval, at most 48 hours) |
| Plan | `prereg/OSF_preregistration.md`, FINAL v0.5 for submission (all [CONFIRM] items fixed on 14 December 2026) |
| Registered configuration | `config_confirmatory.yaml` |
| Template | OSF "Preregistration for secondary data analysis" (OSF registry name: "Secondary Data Preregistration") |
| Registration link and DOI | https://osf.io/csdq5/ (DOI to be added when OSF issues it) |
| Code fingerprint, config fingerprint, release zip SHA-256 | to be added from the real files on the day of registration (`python tools/make_release.py`) |
| Git commit registered | `fbd0605890ba22bd8b3dcd5d6305345b41cc609b` (software 0.5.0; package zip SHA-256 `3bdea70633e4ba1df8de8c3ed47e956b4fd70443ee7f20914f262807facf0528`) |
| Files deposited on OSF | 14 December 2026: 40 files in the private OSF registration draft (draft id `6b200bab6186ea90afe52b78`, draft node `mdsh6`), folder `regional-opportunity-finder-v0.5.0-fbd0605` (commit `fbd0605890ba22bd8b3dcd5d6305345b41cc609b`); OSF's SHA-256 matched the local file for every one. Package zip `regional-opportunity-finder-v0.5.0-fbd0605.zip` SHA-256 `3bdea70633e4ba1df8de8c3ed47e956b4fd70443ee7f20914f262807facf0528`; deposit list `DEPOSIT_SHA256SUMS.txt` SHA-256 `b972299532ab4af763a459ca42310982abba80c42ef490fa67399f39f132804a`; plan `OSF_preregistration.md` (v0.5) SHA-256 `a3cead0ef2e3f2190c753d35d4428f31a1d629f582213197ffe38a7fa5ac6aa9`; `config_confirmatory.yaml` SHA-256 `001b69259768fde478e027acd31610b9616ebb5699283f30023863d29dcec960`; `safety_policy.yaml` SHA-256 `6d16b891020441bbd6808223efc2825c162c968661a1f6e487a5315865f8a92d`; ILOSTAT and DGCI&S download list `DATA_DOWNLOADS_SHA256.txt` SHA-256 `37a335929bde8ea95a43638dda1b608439926b9a54594a07bde585de66aef908`. The draft is private until registration. |

## What is sealed until registration

- Countries (yearly trade data): the test windows for 'today' years **2012 and 2015**.
- India (Economic Census): the **2005 to 2013** test.
- Country employment (ILOSTAT, added 14 December 2026): no method has been run on it; only which country-years exist was looked at.

Only early years were used so far (countries 2002 to 2009; India 1990 and 1998). This is disclosed in the plan, section 2.2.

## Steps to register (author)

1. Done 14 December 2026: every [CONFIRM] item fixed by the author (plan v0.5).
2. Done: `python tools/make_release.py`, commit.
3. Done: OSF no longer lets anyone create new projects, so a registration draft was made without a project (template "Secondary Data Preregistration"), and the deposit folder (`tools/make_osf_deposit.py`) was uploaded into it with `tools/osf_upload.py draft:<draft node id>`; OSF's SHA-256 matched for every file (table above). The form answers are filled from the plan.
4. Done 14 December 2026: the author gave the final go and the draft was submitted (https://osf.io/csdq5/). Registration cannot be undone.
5. After registration, add the file `live/REGISTERED.json` (`{"config": "<registered config file>", "osf": "<registration link>"}`). From then on the 3-month routine makes counted issues with the registered configuration.
6. Copy the registration link, DOI, commit and fingerprints into the table above and into `README.md`, `CITATION.cff` and `.zenodo.json`.
7. Only then run the sealed test years, once.

Any change after registration is recorded in a deviations log.
