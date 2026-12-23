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
The census table has a second way. The study reads six fixed files of SHRUG, so the table is the same in every run. When
Harvard Dataverse does not give them, the table of the registered run is put together from that run's public files (branch
sealed-run-result) and is used only if its SHA-256 is the one in live/SEALED_INPUTS_SHA256.txt.
"""
from __future__ import annotations

import argparse
import datetime as dt
import gzip
import hashlib
import json
import re
import shutil
import subprocess
import sys
import urllib.error
import urllib.request
import zipfile
from pathlib import Path

from check_sources import patiently, refusal

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
BACI_PAGE = "https://www.cepii.fr/CEPII/en/bdd_modele/bdd_modele_item.asp?id=37"
UA = {"User-Agent": "open-data download"}
PINS = ROOT / "live" / "SEALED_INPUTS_SHA256.txt"
SAVED_RUN = "https://raw.githubusercontent.com/keyur140/regional-opportunity-finder-kp26/sealed-run-result/"
SAVED_CENSUS = ("20261219T060431Z_real_7d8cc83b/data/prepared_employment_district.csv",      # the rows of the census table, in its order:
                "20261219T060431Z_real_7d8cc83b/data/prepared_employment_state.csv",         # districts, states, talukas
                "big_files/prepared_employment_taluka.csv.gz")                               # (data: SHRUG, CC BY-NC-SA 4.0)


def _sha(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def _save(url: str, dest: Path) -> None:
    part = dest.with_name(dest.name + ".part")          # a download that breaks off leaves no file under the final name
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r, open(part, "wb") as f:
            while True:
                b = r.read(1 << 20)
                if not b:
                    break
                f.write(b)
        if part.stat().st_size == 0:
            raise OSError("empty file")
        part.replace(dest)
    except urllib.error.HTTPError as e:
        raise refusal(e) from None
    finally:
        part.unlink(missing_ok=True)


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


def registered_census_sha() -> str:
    return next(line.split()[0] for line in PINS.read_text(encoding="utf-8").splitlines() if line.endswith("  india_shrug_employment.csv"))


def saved_census_table() -> Path:
    """The census table of the registered run, put together again from that run's own public files.

    The run wrote the table's rows into three files: districts, states, talukas. In this order, under one header line, they
    are the table, byte for byte. It is used only if its SHA-256 is the registered one."""
    table, parts = RAW / "india_shrug_employment.csv", RAW / "saved_census"
    parts.mkdir(parents=True, exist_ok=True)
    with open(table, "wb") as out:
        for i, name in enumerate(SAVED_CENSUS):
            part = parts / name.rsplit("/", 1)[1]
            print("downloading", SAVED_RUN + name, flush=True)
            _download(SAVED_RUN + name, part)
            with (gzip.open if part.suffix == ".gz" else open)(part, "rb") as f:
                header = f.readline()
                if i == 0:
                    out.write(header)
                shutil.copyfileobj(f, out, 1 << 22)
    shutil.rmtree(parts)
    got, want = _sha(table), registered_census_sha()
    if got != want:
        table.unlink()
        raise SystemExit(f"STOP: the saved census table has SHA-256 {got}; the registered run used {want}")
    return table


def fetch_shrug() -> dict:
    sys.path.insert(0, str(ROOT))
    from rof.data.shrug import FILE_IDS

    (RAW / "shrug").mkdir(parents=True, exist_ok=True)
    rec = {"source": "Harvard Dataverse doi:10.7910/DVN/DPESAK"}
    try:
        for name, fid in FILE_IDS.items():  # the Dataverse server refuses the default Python client name, so one is set here
            if not (RAW / "shrug" / name).exists():
                print("downloading", name, flush=True)
                patiently(_save, f"https://dataverse.harvard.edu/api/access/datafile/{fid}?format=original", RAW / "shrug" / name)
    except Exception as e:
        print(f"Harvard Dataverse did not give the census files: {e}\nTaking the census table of the registered run.", flush=True)
        saved_census_table()
        rec["taken_from"] = f"the files of the registered run ({SAVED_RUN}), because Harvard Dataverse did not give the census files: {e}"
    else:
        subprocess.run([sys.executable, "-m", "rof.data.shrug"], cwd=ROOT, check=True)
    files = sorted(p for p in (RAW / "shrug").rglob("*") if p.is_file())
    got = _sha(RAW / "india_shrug_employment.csv")
    same = got == registered_census_sha()
    print(f"india_shrug_employment.csv: SHA-256 {got}, " + ("the same table as in the registered run" if same else "NOT the table of the registered run"), flush=True)
    return {**rec, "files": {p.name: _sha(p) for p in files}, "india_shrug_employment.csv": got, "same_table_as_registered_run": same}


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
