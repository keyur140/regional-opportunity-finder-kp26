# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""Shows, checks and adds the "resources" of the registered plan on OSF: links from the plan's page to outputs with a DOI.

OSF never changes the text or the files of a public registration. What its author can add later is a list of links on the
page of the registration ("Resources"): data, analytic code, materials, papers and supplements, each with a DOI.
OSF_RESOURCES.json holds the links that belong on the page of the registered plan.

    python tools/osf_resource.py show           # what the page links now, as every reader sees it (no token needed)
    python tools/osf_resource.py check          # error when a link of OSF_RESOURCES.json is not on the page (no token needed)
    python tools/osf_resource.py add            # shows what would be sent for the missing links; nothing is sent
    python tools/osf_resource.py add --write    # sends it; needs OSF_TOKEN, a token of the author of the registration

Nothing is linked twice: a link that is on the page is left alone, and a link that an earlier try left unfinished is
finished instead of made again. The token is read from the OSF_TOKEN environment variable and is never printed.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LIST = ROOT / "OSF_RESOURCES.json"
API = "https://api.osf.io/v2"
KINDS = ("data", "analytic_code", "materials", "papers", "supplements")      # OSF's own names of the five kinds
UA = "regional-opportunity-finder osf resources"
WAIT = 20                                                                    # seconds between two looks at the page


def call(method: str, path: str, body: dict | None = None, token: str = "") -> dict:
    url = path if path.startswith("http") else API + path
    headers = {"User-Agent": UA, "Accept": "application/vnd.api+json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    if body is not None:
        headers["Content-Type"] = "application/vnd.api+json"
    for attempt in range(3):                                                 # only reading is tried again: a repeated POST could make a second link
        rq = urllib.request.Request(url, data=json.dumps(body).encode() if body is not None else None, method=method, headers=headers)
        try:
            with urllib.request.urlopen(rq, timeout=120) as r:
                raw = r.read()
                return json.loads(raw) if raw else {}
        except urllib.error.HTTPError as e:
            if method == "GET" and e.code >= 500 and attempt < 2:
                time.sleep(5 * (attempt + 1))
                continue
            raise SystemExit(f"OSF {method} {url.split('?')[0]} failed ({e.code}): {e.read().decode('utf-8', 'ignore')[:400]}") from None
        except OSError as e:
            if method == "GET" and attempt < 2:
                time.sleep(5 * (attempt + 1))
                continue
            raise SystemExit(f"OSF {method} {url.split('?')[0]} failed: {getattr(e, 'reason', e)}") from None
    return {}


def bare(doi: str) -> str:
    """A DOI without the address of the resolver, in small letters (a DOI does not tell capital letters from small ones)."""
    return re.sub(r"^(https?://(dx\.)?doi\.org/|doi:)", "", (doi or "").strip(), flags=re.I).lower()


def words(text: str) -> str:
    return " ".join((text or "").split())


def wanted() -> tuple[str, list[dict]]:
    """The registration and the links of OSF_RESOURCES.json, each complete and listed once."""
    j = json.loads(LIST.read_text(encoding="utf-8"))
    node, rows = j["registration"], []
    for r in j["resources"]:
        w = {"doi": bare(r["doi"]), "type": r["type"], "description": words(r["description"])}
        if not re.fullmatch(r"10\.\d{4,9}/\S+", w["doi"]) or w["type"] not in KINDS or not w["description"]:
            raise SystemExit(f"{LIST.name}: this link is not complete: {r}")
        rows.append(w)
    if len({(w["doi"], w["type"]) for w in rows}) != len(rows):
        raise SystemExit(f"{LIST.name}: a link is listed twice")
    return node, rows


def on_page(node: str, token: str = "") -> list[dict]:
    """The resources of the registration. Without a token these are the finished ones, as every reader sees them.
    With the author's token OSF also lists the unfinished ones."""
    rows, url = [], f"/registrations/{node}/resources/?page%5Bsize%5D=100"
    while url:
        d = call("GET", url, token=token)
        rows, url = rows + d["data"], (d.get("links") or {}).get("next")
    return [{"id": r["id"], "doi": bare(a.get("pid") or ""), "type": a.get("resource_type") or "undefined", "finalized": bool(a.get("finalized")),
             "description": words(a.get("description") or ""), "day": (a.get("date_created") or "")[:10]} for r in rows for a in [r["attributes"]]]


def name(r: dict) -> str:
    return f"{r['type']}: https://doi.org/{r['doi']}" if r["doi"] else f"{r['type']}: no DOI yet"


def show(node: str, rows: list[dict]) -> None:
    print(f"OSF registration {node} (https://osf.io/{node}/, \"Resources\") links {len(rows)} resource(s).")
    for r in rows:
        print(f"  {name(r)}" + (f", linked on {r['day']}" if r["day"] else "") + ("" if r["finalized"] else " (NOT FINISHED: readers do not see it)"))
        print(f"    {r['description']}")


def check(want: list[dict], have: list[dict]) -> tuple[list[dict], list[str]]:
    """The wanted links that are not on the page, and one line about the state of every wanted link."""
    missing, lines = [], []
    for w in want:
        hit = next((h for h in have if h["finalized"] and (h["doi"], h["type"]) == (w["doi"], w["type"])), None)
        if hit is None:
            missing.append(w)
            lines.append(f"  NOT on the page: {name(w)}")
        else:
            text = "text as listed" if hit["description"] == w["description"] else "its text on OSF is not the text of the list"
            lines.append(f"  on the page{' since ' + hit['day'] if hit['day'] else ''}: {name(w)} ({text})")
    return missing, lines


def add(node: str, want: list[dict], write: bool) -> list[dict]:
    """Adds the wanted links that are not on the page (only with write) and returns the ones that are still missing."""
    token = os.environ.get("OSF_TOKEN", "")
    if write and not token:
        raise SystemExit("OSF_TOKEN is not set (repository Settings, Secrets and variables, Actions).")
    have = on_page(node, token)
    for w in want:
        if any(h["finalized"] and (h["doi"], h["type"]) == (w["doi"], w["type"]) for h in have):
            print(f"is on the page already, left alone: {name(w)}")
            continue
        attributes = {"pid": w["doi"], "resource_type": w["type"], "description": w["description"]}
        if not write:
            print(f"would be sent (nothing is sent without --write): {json.dumps(attributes, ensure_ascii=False)}")
            continue
        # a resource that an earlier try left unfinished is finished instead of making a second one
        old = next((h for h in have if not h["finalized"] and h["doi"] in ("", w["doi"]) and h["type"] in ("undefined", w["type"])), None)
        if old is not None:
            have.remove(old)
            rid = old["id"]
        else:
            rid = call("POST", "/resources/", {"data": {"type": "resources", "relationships": {
                "registration": {"data": {"type": "registrations", "id": node}}}}}, token)["data"]["id"]
        got = call("PATCH", f"/resources/{rid}/", {"data": {"id": rid, "type": "resources", "attributes": attributes}}, token)["data"]["attributes"]
        if (bare(got.get("pid") or ""), got.get("resource_type"), words(got.get("description") or "")) != (w["doi"], w["type"], w["description"]):
            raise SystemExit(f"OSF saved something else than was sent (resource {rid}): {json.dumps(got, ensure_ascii=False)[:400]}. "
                             "It stays unfinished, so readers do not see it.")
        call("PATCH", f"/resources/{rid}/", {"data": {"id": rid, "type": "resources", "attributes": {"finalized": True}}}, token)
        print(f"linked: {name(w)} (OSF resource {rid})")
    if not write:
        return []
    missing, lines = check(want, on_page(node, token))
    print("\n".join(lines))
    return missing


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("command", choices=["show", "check", "add"])
    ap.add_argument("--write", action="store_true", help="for 'add': send the missing links to OSF")
    ap.add_argument("--tries", type=int, default=1, help=f"for 'check': look up to this many times, {WAIT} seconds apart (a new link can take a moment to show)")
    a = ap.parse_args(argv)
    node, want = wanted()
    if a.command == "show":
        show(node, on_page(node))
        return 0
    if a.command == "add":
        return 1 if add(node, want, a.write) else 0
    for attempt in range(max(1, a.tries)):
        if attempt:
            time.sleep(WAIT)
        missing, lines = check(want, on_page(node))
        if not missing:
            break
    print(f"Links of {LIST.name} on the page of OSF registration {node} (https://osf.io/{node}/), as every reader sees it:")
    print("\n".join(lines))
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
