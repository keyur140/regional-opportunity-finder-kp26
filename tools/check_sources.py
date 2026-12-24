# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""Checks whether the public data sources have a newer version than the last sealed issue used.

    python tools/check_sources.py            # prints the result, exit code 0
    python tools/check_sources.py --update   # also writes the versions seen now into live/sources.json
    python tools/check_sources.py --save F   # the same, into the file F (the 3-month workflow keeps it until the issue is sealed)
    python tools/check_sources.py --log      # also adds one row to the public log live/source_checks.csv

Reads two public pages, sends no personal data:
    CEPII BACI page       -> newest "BACI_HS92_V<number>" file name
    Harvard Dataverse API -> newest version number of the SHRUG data set (doi:10.7910/DVN/DPESAK)
Prints "changed=true" when a source is newer than live/sources.json. It does not download data and makes no forecast.
A page that does not answer is asked up to four times, over about 8 minutes. A page that stays closed is named, with the
first words of the server's answer; its version is never guessed: the saved file keeps the last version that was read
and lists the source under "could_not_be_read".
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import html
import json
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STATE = ROOT / "live" / "sources.json"
LOG = ROOT / "live" / "source_checks.csv"
BACI_URL = "https://www.cepii.fr/CEPII/en/bdd_modele/bdd_modele_item.asp?id=37"
SHRUG_URL = "https://dataverse.harvard.edu/api/datasets/:persistentId/?persistentId=doi:10.7910/DVN/DPESAK"


PAUSES = (30, 120, 300)          # seconds between two tries: a data server can be busy for some minutes


def patiently(fn, *args):
    """What fn returns. After an error it is tried again, three times, with longer and longer pauses."""
    for pause in (*PAUSES, None):
        try:
            return fn(*args)
        except Exception as e:
            if pause is None:
                raise
            print(f"no answer ({e}); next try in {pause} seconds", flush=True)
            time.sleep(pause)


def refusal(e: urllib.error.HTTPError) -> OSError:
    """The error, with the first words of the page that the server sent with it: they tell who refused, and often why."""
    try:
        page = e.read(4000).decode("utf-8", "replace")
    except Exception:
        page = ""
    text = html.unescape(re.sub(r"(?s)<(script|style).*?</\1>|<[^>]+>", " ", page))      # some pages write a character as its code, like &#46;
    words = " ".join(re.sub(r"[^\w .,:;()/'-]", " ", text).split())
    return OSError(f"{e}" + (f" (the server says: {words[:160]})" if words else ""))


def _get(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "open-data version check"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        raise refusal(e) from None


def baci_version() -> str:
    found = sorted(set(re.findall(r"BACI_HS92_V(\d{6}[a-z]?)", _get(BACI_URL))))
    if not found:
        raise RuntimeError("no BACI_HS92_V<number> name found on the CEPII page")
    return "V" + found[-1]


def shrug_version() -> str:
    v = json.loads(_get(SHRUG_URL))["data"]["latestVersion"]
    return f"{v['versionNumber']}.{v['versionMinorNumber']}"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--update", action="store_true")
    ap.add_argument("--save", metavar="FILE")
    ap.add_argument("--log", action="store_true")
    a = ap.parse_args(argv)
    old = json.loads(STATE.read_text(encoding="utf-8")) if STATE.exists() else {}
    now, errors = {}, []
    for key, fn in (("baci_hs92", baci_version), ("shrug_dataverse", shrug_version)):
        try:
            now[key] = patiently(fn)
        except Exception as e:  # a source page can be down; report it, do not guess
            errors.append(f"{key}: {e}")
    changed = [k for k, v in now.items() if old.get("versions", {}).get(k) != v]
    for k, v in now.items():
        print(f"{k}: last used {old.get('versions', {}).get(k, 'none')}, now {v}")
    for e in errors:
        print("could not check " + e)
    print("changed=" + ("true" if changed else "false"))
    print("check_failed=" + ("true" if errors else "false"))
    state = {"versions": {**old.get("versions", {}), **now}, "checked_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d"),
             "note": "Data source versions used by the newest sealed issue."}
    if errors:      # the version of such a source stays the last one that was read
        state["could_not_be_read"] = [e.split(":")[0] for e in errors]
    for target in ([STATE] if a.update else []) + ([Path(a.save)] if a.save else []):
        target.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")
    if a.log:
        first = not LOG.exists()
        with open(LOG, "a", encoding="utf-8", newline="") as fh:
            w = csv.writer(fh, lineterminator="\n")
            if first:
                w.writerow(["checked_utc", "baci_hs92", "shrug_dataverse", "newer_than_the_last_issue_used", "could_not_be_read"])
            w.writerow([dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M"), now.get("baci_hs92", ""), now.get("shrug_dataverse", ""),
                        " ".join(changed) or "none", " ".join(e.split(":")[0] for e in errors) or "none"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
