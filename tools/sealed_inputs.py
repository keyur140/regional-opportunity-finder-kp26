# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""Gets the exact input files of the sealed run and checks each against live/SEALED_INPUTS_SHA256.txt.

    python tools/sealed_inputs.py fetch   --dir inputs    # download from the sources into one folder, then check
    python tools/sealed_inputs.py install --dir inputs    # check again, then unpack into data/raw for the run

Stops with an error if any file differs from the registered fingerprint: the run must use the same data.
"""
from __future__ import annotations

import argparse
import hashlib
import shutil
import sys
import urllib.request
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
LIST = ROOT / "live" / "SEALED_INPUTS_SHA256.txt"
BACI_URL = "https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS92_V202601.zip"
UA = {"User-Agent": "regional-opportunity-finder data fetch"}


def sha(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def expected() -> dict[str, str]:
    out = {}
    for line in LIST.read_text().splitlines():
        if line.strip() and not line.startswith("#"):
            h, name = line.split()
            out[name] = h
    return out


def check(folder: Path) -> None:
    bad = []
    for name, h in expected().items():
        p = folder / name
        got = sha(p) if p.exists() else "missing"
        print(("ok   " if got == h else "DIFF ") + f"{got}  {name}", flush=True)
        if got != h:
            bad.append(name)
    if bad:
        raise SystemExit(f"STOP: {len(bad)} input file(s) differ from the registered fingerprints: {bad}")
    print(f"all {len(expected())} input files match live/SEALED_INPUTS_SHA256.txt", flush=True)


def fetch(folder: Path) -> None:
    sys.path.insert(0, str(ROOT / "tools"))
    from fetch_data import fetch_dgcis, fetch_ilostat, fetch_shrug

    folder.mkdir(parents=True, exist_ok=True)
    z = folder / "BACI_HS92_V202601.zip"
    if not z.exists():
        print("downloading", BACI_URL, flush=True)
        with urllib.request.urlopen(urllib.request.Request(BACI_URL, headers=UA), timeout=600) as r, open(z, "wb") as f:
            while b := r.read(1 << 22):
                f.write(b)
    fetch_shrug()
    fetch_ilostat()
    fetch_dgcis()
    for name in expected():
        if name != z.name:
            (folder / name).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(RAW / name, folder / name)
    check(folder)


def install(folder: Path) -> None:
    check(folder)
    (RAW / "baci").mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(folder / "BACI_HS92_V202601.zip") as zf:
        for n in zf.namelist():
            b = n.rsplit("/", 1)[-1]
            if b.startswith(("BACI_HS92_Y", "country_codes_V", "product_codes_HS92_V")):
                with zf.open(n) as src, open(RAW / "baci" / b, "wb") as dst:
                    shutil.copyfileobj(src, dst, 1 << 22)
    for name in expected():
        if name.endswith(".zip"):
            continue
        (RAW / name).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(folder / name, RAW / name)
    print("installed into", RAW, flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("action", choices=["fetch", "install", "check"])
    ap.add_argument("--dir", required=True)
    a = ap.parse_args()
    {"fetch": fetch, "install": install, "check": check}[a.action](Path(a.dir).resolve())
