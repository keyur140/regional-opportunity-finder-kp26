# Live rules: the 3-month world report and the live page

**Author:** KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent) · ORCID https://orcid.org/0009-0008-5261-043X
**Affiliations:** 1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; 2) KP26 Research Lab, London, UK
*Conducted independently; not an official Brunel University London project.*

> **In easy words:** every 3 months the project checks if the public data has changed. Only when it has, a new set of
> forward-looking lists (an "issue") is made, sealed with SHA-256, written up as a world report and shown on the live page.
> Until the study is registered on OSF, every issue is a **practice** issue and is never counted or scored.

## Status today (facts)

| Item | Value |
|---|---|
| Counted issues | 0 (the study is not registered; see `OSF_REGISTRATION.md`) |
| Practice issues | 1: `live/practice/2026-Q4/` |
| Practice issue made from | exploratory run `20261102T171906Z_real_7bd75ae9`, software 0.3.0, method B (gradient boosting) |
| Places in the practice issue | 226 countries, 35 Indian states, 628 districts, 5,881 talukas |
| Data year, countries | 2024 (CEPII BACI, version V202601) |
| Data year, India | 2005 (Economic Census through SHRUG; the 2013 census was removed in that run to keep the registered test sealed) |
| Smallest Indian unit | taluka (sub-district). The source has no village-level industry table. |
| Live page online | no. GitHub Pages needs a public repository. |
| 3-month check workflow | written; the check script was run by hand on 2026-12-14 and read both sources. The workflow itself has not run on GitHub yet. |
| Page build workflow (`live-site`) | ran once on GitHub on 2026-12-14 (commit ca028a5) and built the page into the gh-pages branch |
| Automatic real-data run on GitHub | not built. The real run is started by hand (about 27 minutes on the exploratory data). |

## The calendar

| When | What | Who |
|---|---|---|
| 5 January, April, July, October, 06:00 UTC | `live-quarterly` workflow runs `tools/check_sources.py` | automatic |
| A source has a newer version than `live/sources.json` | the workflow opens a GitHub issue "New data: make world report" | automatic |
| Nothing changed | nothing is published | - |
| After new data | the steps under "Making an issue" | author |
| An issue is pushed | `live-site` workflow rebuilds the live page (gh-pages branch) | automatic |

How often the sources change: BACI is updated about once a year. The Economic Census has no round after 2013 in SHRUG.
So about one new country issue per year is expected, and India lists stay the same until a new census table is published.

## Making an issue

```
python -m rof run --config config.yaml                                   # the real run (registered configuration)
python tools/make_issue.py --run-dir outputs/runs/<run id> --issue 2027-Q1   # add --practice before registration
python tools/make_world_report.py --issue-dir live/issues/2027-Q1
python tools/check_sources.py --update                                   # records the source versions used
python tools/build_site.py --issue-dir live/issues/2027-Q1 --out site    # optional local preview
```

## Rules

1. **Sealed once.** `make_issue.py` copies the forecast rows of a finished run without changing them, writes `SHA256SUMS.txt` and one
   issue fingerprint (`ISSUE_ROOT.txt`), and refuses to overwrite an existing issue.
2. **Practice and counted are separate folders.** `live/practice/` is never scored. `live/issues/` is for counted issues;
   the tool refuses to make a counted issue from a demo run or an exploratory run.
3. **No counted issue before OSF registration.**
4. **Scoring.** A counted country issue made from data year Y is scored once, when BACI contains year Y + 5, with the same
   metrics as the history test (AUC, average precision, top-10 hit rate), against random order and method A. Results are
   descriptive. They are not part of the confirmatory tests.
5. **The world report is outside the seal.** `report/` has its own `REPORT_SHA256SUMS.txt`. Every number in it is counted
   from the sealed files.
6. **Safety.** Level 1 activities are not listed. Level 2 activities keep their true rank and show a warning. Scores are never altered.
7. **Licences.** Country files: CC BY 4.0. Files in `india-CC-BY-NC-SA/`: CC BY-NC-SA 4.0 (SHRUG source). The paid commercial licence does not cover the India files.
8. **Mistakes.** A wrong issue is not edited. It is marked withdrawn in `ISSUES.md`, with the reason, and a new issue is made.

## Turning the live page on (author, once)

1. Make the repository public.
2. Settings, Pages, Source: "Deploy from a branch", branch `gh-pages`, folder `/`.
3. Actions, `live-site`, "Run workflow".
