# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""Downloads the public data for a real run. Used by the 3-month workflow; can be run by hand.

    python tools/fetch_data.py            # CEPII BACI (newest HS92 version), SHRUG (Economic Census of India),
                                          # ILOSTAT (country employment by industry) and DGCI&S (Indian state exports)

Writes data/raw/baci/ (yearly CSV files from --from-year on, plus the two code files), data/raw/shrug/ and
data/raw/india_shrug_employment.csv, and data/raw/FETCHED.json with the SHA-256 of every downloaded archive.
The BACI zip (about 2.4 GB) is deleted after unpacking. No personal data is sent.
A server that does not answer is asked up to four times, over about 8 minutes.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import re
import subprocess
import sys
import urllib.request
import zipfile
from pathlib import Path

from check_sources import patiently

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
BACI_PAGE = "https://www.cepii.fr/CEPII/en/bdd_modele/bdd_modele_item.asp?id=37"
UA = {"User-Agent": "open-data download"}


def _sha(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def _save(url: str, dest: Path) -> None:
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r, open(dest, "wb") as f:
        while True:
            b = r.read(1 << 20)
            if not b:
                break
            f.write(b)
    if dest.stat().st_size == 0:
        raise OSError("empty file")


def _download(url: str, dest: Path) -> None:
    try:
        patiently(_save, url, dest)
    except Exception as e:
        raise SystemExit(f"could not download {url}: {e}")


def fetch_baci(from_year: int) -> dict:
    _download(BACI_PAGE, RAW / "baci_page.html")
    page = (RAW / "baci_page.html").read_text(encoding="utf-8", errors="replace")
    (RAW / "baci_page.html").unlink()
    urls = sorted(set(re.findall(r'https://[^"\s]*BACI_HS92_V\d{6}[a-z]?\.zip', page)))
    if not urls:
        raise SystemExit("no BACI_HS92 zip link found on the CEPII page")
    url = urls[-1]
    out = RAW / "baci"
    out.mkdir(parents=True, exist_ok=True)
    z = RAW / url.rsplit("/", 1)[1]
    print("downloading", url)
    _download(url, z)
    info = {"url": url, "sha256": _sha(z), "bytes": z.stat().st_size}
    kept = []
    with zipfile.ZipFile(z) as zf:
        for n in zf.namelist():
            base = n.rsplit("/", 1)[-1]
            m = re.match(r"BACI_HS92_Y(\d{4})_V", base)
            if (m and int(m.group(1)) >= from_year) or base.startswith(("country_codes_V", "product_codes_HS92_V")):
                (out / base).write_bytes(zf.read(n))
                kept.append(base)
    z.unlink()
    info["files_kept"] = len(kept)
    print(f"BACI: kept {len(kept)} files")
    return info


def fetch_shrug() -> dict:
    sys.path.insert(0, str(ROOT))
    from rof.data.shrug import FILE_IDS

    (RAW / "shrug").mkdir(parents=True, exist_ok=True)
    for name, fid in FILE_IDS.items():  # the Dataverse server refuses the default Python client name, so one is set here
        if not (RAW / "shrug" / name).exists():
            print("downloading", name)
            _download(f"https://dataverse.harvard.edu/api/access/datafile/{fid}?format=original", RAW / "shrug" / name)
    subprocess.run([sys.executable, "-m", "rof.data.shrug"], cwd=ROOT, check=True)
    files = sorted(p for p in (RAW / "shrug").rglob("*") if p.is_file())
    return {"source": "Harvard Dataverse doi:10.7910/DVN/DPESAK", "files": {p.name: _sha(p) for p in files},
            "india_shrug_employment.csv": _sha(RAW / "india_shrug_employment.csv")}


def fetch_ilostat() -> dict:
    sys.path.insert(0, str(ROOT))
    from rof.data import ilostat

    files = ilostat.download(RAW / "ilostat")
    subprocess.run([sys.executable, "-m", "rof.data.ilostat"], cwd=ROOT, check=True)
    return {"source": ilostat.DATA_URL, "files": {p.name: _sha(p) for p in files},
            "ilostat_country_employment.csv": _sha(RAW / "ilostat_country_employment.csv")}


def fetch_dgcis() -> dict:
    sys.path.insert(0, str(ROOT))
    from rof.data import dgcis

    files = dgcis.download(RAW / "dgcis")
    subprocess.run([sys.executable, "-m", "rof.data.dgcis"], cwd=ROOT, check=True)
    return {"source": dgcis.BASE + "guestindex.html", "files": {p.name: _sha(p) for p in files},
            "dgcis_state_exports.csv": _sha(RAW / "dgcis_state_exports.csv")}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--from-year", type=int, default=2000)
    ap.add_argument("--no-india", action="store_true")
    ap.add_argument("--no-extra", action="store_true", help="skip ILOSTAT and DGCI&S")
    a = ap.parse_args()
    RAW.mkdir(parents=True, exist_ok=True)
    rec = {"fetched_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}
    if not a.no_india:
        rec["shrug"] = fetch_shrug()
    if not a.no_extra:
        rec["ilostat"] = fetch_ilostat()
        if not a.no_india:
            rec["dgcis"] = fetch_dgcis()
    rec["baci"] = fetch_baci(a.from_year)
    (RAW / "FETCHED.json").write_text(json.dumps(rec, indent=2) + "\n", encoding="utf-8")
    print("data ready:", RAW)
    return 0


if __name__ == "__main__":
    sys.exit(main())
