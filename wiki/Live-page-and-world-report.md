# Live page and world report

**Link:** <https://keyur140.github.io/regional-opportunity-finder-kp26/>

Every 3 months a GitHub workflow checks the public data. Only when the data changed, it downloads the data, runs the code, seals a new issue, writes the world report, registers the issue on OSF, makes a GitHub release of it and rebuilds the live page.

- Status: the study was registered on 14 December 2026. Issue 2026-Q4 is a **practice** issue made before that day; it is never scored. Every later issue uses the registered configuration and is counted. The ledger on the live page lists them all.
- Schedule: 5 January, April, July and October. The trade data come out about once a year, in January or February, so the first counted issue is expected at the check of 5 April 2027.
- If a data server does not answer, it is asked four times over about 8 minutes, and again on the 15th. A version is never guessed. When the server of the Indian census gives no files, the routine takes the census table of the registered run and uses it only if its SHA-256 is the registered one.
- A country issue made from data year Y is scored once, when the data contain year Y + 5. The sealed files hold the chance of every candidate, so the score counts them all, not only the 10 best.
- Every counted issue is kept in three public places: its folder in the repository, its own GitHub release (Zenodo gives it a DOI) and its own registration on OSF with all its files, written as the plan for checking that forecast. Its seal also gets an independent time stamp ([OpenTimestamps](https://opentimestamps.org)). The practice issue is in the [registration of the study plan](https://osf.io/csdq5/) and in [release v0.5.0](https://github.com/keyur140/regional-opportunity-finder-kp26/releases/tag/v0.5.0).
- When the method failed a known-answer check in one data group, the lists of that group carry a label. When the scoring code itself fails a check, no issue is made.
- Practice issue 2026-Q4: 226 countries, 35 Indian states, 628 districts, 5,881 talukas.
- Data year: countries 2024; India 2005 census. The source has no village-level table.
- India files carry a non-commercial licence (CC BY-NC-SA 4.0).
- Full rules: `docs/LIVE_PROTOCOL.md` in the repository.

![Live page, home](https://raw.githubusercontent.com/keyur140/regional-opportunity-finder-kp26/main/docs/img/live_home.png)

![Live page, one country](https://raw.githubusercontent.com/keyur140/regional-opportunity-finder-kp26/main/docs/img/live_country.png)

## Easy view, Expert view, track record and ledger

| Part of the live page | What it shows |
|---|---|
| Easy view (default) | Top 10 per place as cards. Fixed words: *more likely than not* (50 in 100 or more), *possible* (20 to 49), *less likely* (5 to 19), *unlikely* (under 5). |
| Expert view | Every number: chance, relatedness, world growth, what it builds on, row fingerprints. |
| Product names | The official names and the customs code, for example "Copper: waste and scrap HS 7404". A code can stand for several products: the button "What is in this group" shows all of them, and [this table](https://github.com/keyur140/regional-opportunity-finder-kp26/blob/main/docs/PRODUCT_NAMES.md) lists every group. The sealed files hold a short name and the code; every count goes by the code. |
| Track record | Registration (DOI), the answers of the registered test (done on 19 December 2026), history test scores by year, and how many counted issues have been scored. Misses are shown like hits. |
| Ledger | One row per sealed issue: practice or counted, status, links to its OSF registration and its GitHub release, data year, number of places, SHA-256 seal. |

The words in Easy view are a fixed scale applied to the same numbers; they do not change any score or rank. The page is built by `tools/build_site.py`, which writes `data/ledger.json` and `data/track.json` from `live/`, `live/REGISTERED.json` and `results/`. Scores of counted issues are read from `live/scores/<issue>.json` when they exist (the first one is due about five years after the first counted issue).
