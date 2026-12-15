# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""Downloads the files of one folder of a PUBLIC OSF registration and checks every SHA-256 twice:
against the hash OSF stores for the file, and against the folder's own *SHA256SUMS*.txt list when there is one.
Stops with an error on any difference. Used by the 'release-from-osf' workflow to attach OSF files to a GitHub release.

    python tools/osf_release_files.py --node csdq5 --folder 'Archive of OSF Storage/regional-opportunity-finder-v0.5.0-fbd0605' --out dist
    python tools/osf_release_files.py --node csdq5 --list          # show folders

No token is needed: the registration is public.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
import urllib.request
from pathlib import Path

API = "https://api.osf.io/v2"
UA = {"User-Agent": "regional-opportunity-finder release check"}


def get(url: str) -> dict:
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r:
        return json.loads(r.read())


def listing(url: str) -> list[dict]:
    out = []
    while url:
        j = get(url)
        out += j["data"]
        url = (j.get("links") or {}).get("next")
    return out


def root(node: str) -> list[dict]:
    for kind in ("registrations", "nodes"):
        try:
            return listing(f"{API}/{kind}/{node}/files/osfstorage/")
        except Exception:
            continue
    raise SystemExit(f"cannot list files of OSF node {node} (is it public?)")


def sha(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--node", required=True)
    ap.add_argument("--folder")
    ap.add_argument("--out", default="dist")
    ap.add_argument("--list", action="store_true")
    a = ap.parse_args(argv)
    top = root(a.node)
    if a.list or not a.folder:
        def show(items, pre=""):
            for x in items:
                print(x["attributes"]["kind"], pre + x["attributes"]["name"])
                if x["attributes"]["kind"] == "folder" and pre.count("/") < 1:
                    show(listing(x["relationships"]["files"]["links"]["related"]["href"]), pre + x["attributes"]["name"] + "/")
        show(top)
        return 0
    here, fol = top, None
    for part in a.folder.strip("/").split("/"):          # registrations keep files under "Archive of OSF Storage/"
        hit = [x for x in here if x["attributes"]["kind"] == "folder" and x["attributes"]["name"] == part]
        if not hit:
            raise SystemExit(f"folder {a.folder!r} not found on OSF node {a.node} (missing part {part!r})")
        fol = hit
        here = listing(hit[0]["relationships"]["files"]["links"]["related"]["href"])
    files = [x for x in here if x["attributes"]["kind"] == "file"]
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    rows, bad = [], 0
    for f in files:
        name = f["attributes"]["name"]
        p = out / name
        with urllib.request.urlopen(urllib.request.Request(f["links"]["download"], headers=UA), timeout=600) as r, open(p, "wb") as w:
            while b := r.read(1 << 20):
                w.write(b)
        got, osf = sha(p), ((f["attributes"].get("extra") or {}).get("hashes") or {}).get("sha256")
        ok = got == osf
        bad += not ok
        rows.append((name, got, "ok" if ok else f"DIFFERENT (OSF says {osf})"))
    lists = [p for p in out.glob("*SHA256SUMS*.txt")]
    for lp in lists:
        for line in lp.read_text().splitlines():
            if not line.strip() or line.startswith("#"):
                continue
            h, n = line.split(None, 1)
            n = n.strip().lstrip("*").split("/")[-1]
            if (out / n).exists() and sha(out / n) != h:
                bad += 1
                rows.append((n, sha(out / n), f"DIFFERENT from {lp.name}"))
    for r in rows:
        print(f"{r[2]:>4}  {r[1]}  {r[0]}")
    print(f"{len(files)} files from osf.io/{a.node}/ folder {a.folder}; checked against OSF hashes"
          + (f" and {', '.join(p.name for p in lists)}" if lists else "") + f"; problems: {bad}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
