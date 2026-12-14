# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""Loader for ILOSTAT country employment by industry (International Labour Organization, free, no key).

    python -m rof.data.ilostat download    # data/raw/ilostat/EMP_TEMP_SEX_EC2_NB_A.csv.gz + classif1 names
    python -m rof.data.ilostat             # data/raw/ilostat_country_employment.csv (long format)

Indicator EMP_TEMP_SEX_EC2_NB_A: employment by sex and economic activity, ISIC Rev.4 2-digit divisions
(about 88 industries), annual, in thousands. Only the total of both sexes is used. Regional aggregates
(codes starting with X) and ISIC Rev.3 rows are dropped.

Balanced panel (decided by the author, 14 December 2026): countries have gaps in this series, and a missing year
would look like "no jobs" and create invented 'new industries'. So only countries with data in EVERY year of
the panel (default 2008 to 2020) are kept, and only those years. With this rule about 35 countries remain.
Licence of ILOSTAT data: CC BY 4.0 (ILO).
"""
from __future__ import annotations

import sys
import urllib.request
from pathlib import Path

import pandas as pd

from .geo import continent_of

INDICATOR = "EMP_TEMP_SEX_EC2_NB_A"
DATA_URL = f"https://rplumber.ilo.org/data/indicator/?id={INDICATOR}&format=.csv.gz"
DIC_URL = "https://rplumber.ilo.org/metadata/dic/?var=classif1&format=.csv"
UA = {"User-Agent": "regional-opportunity-finder data fetch"}
LICENCE = "CC BY 4.0 (ILOSTAT, International Labour Organization)"
PANEL = (2008, 2020)


def download(folder: str | Path) -> list[Path]:
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    out = []
    for url, name in ((DATA_URL, f"{INDICATOR}.csv.gz"), (DIC_URL, "classif1_names.csv")):
        dest = folder / name
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=600) as r:
            dest.write_bytes(r.read())
        if dest.stat().st_size == 0:
            raise SystemExit(f"empty download: {url}")
        out.append(dest)
    return out


def _names(folder: Path) -> dict:
    p = folder / "classif1_names.csv"
    if not p.exists():
        return {}
    d = pd.read_csv(p, dtype=str)
    d.columns = [c.strip().lower() for c in d.columns]
    code_col = d.columns[0]
    lab_col = d.columns[1]
    lab = d[lab_col].str.split(": ", n=1).str[-1].str.replace(r"^\d+ - ", "", regex=True)
    return dict(zip(d[code_col], lab))


def build(folder: str | Path, panel: tuple[int, int] = PANEL) -> pd.DataFrame:
    folder = Path(folder)
    d = pd.read_csv(folder / f"{INDICATOR}.csv.gz", dtype={"ref_area": str, "classif1": str, "sex": str}, low_memory=False)
    d = d[(d["sex"] == "SEX_T") & d["classif1"].str.startswith("EC2_ISIC4_") & ~d["classif1"].str.endswith("TOTAL")]
    d = d[~d["ref_area"].str.startswith("X")].dropna(subset=["obs_value"])
    d["time"] = d["time"].astype(int)
    if d.duplicated(["ref_area", "classif1", "time"]).any():
        raise ValueError("ILOSTAT: more than one value for a country, industry and year")
    need = set(range(panel[0], panel[1] + 1))
    have = d.groupby("ref_area")["time"].apply(set)
    keep = sorted(c for c, yrs in have.items() if need <= yrs)
    d = d[d["ref_area"].isin(keep) & d["time"].between(panel[0], panel[1])]
    # Some industries of a country are missing in some panel years (about 15% of country-industry series, about 3%
    # of all jobs). A missing year is not 'no jobs', so it is filled: gaps between two reported years by a straight
    # line, missing years at the start or end with the nearest reported value. Industries never reported for a
    # country stay out (0). The number of filled values is printed and kept in the column 'filled' of the log.
    wide = d.pivot_table(index=["ref_area", "classif1"], columns="time", values="obs_value", aggfunc="first")
    wide = wide.reindex(columns=sorted(need))
    filled = int(wide.isna().sum().sum())
    wide = wide.astype(float).interpolate(axis=1, limit_area="inside").ffill(axis=1).bfill(axis=1)
    d = wide.stack().rename("obs_value").reset_index()
    print(f"ILOSTAT: {len(keep)} countries, {filled} missing country-industry-year values filled")
    names = _names(folder)
    try:
        import pycountry

        cname = {c: (pycountry.countries.get(alpha_3=c).name if pycountry.countries.get(alpha_3=c) else c) for c in keep}
    except Exception:
        cname = {c: c for c in keep}
    cont = {c: continent_of(c) for c in keep}
    code = d["classif1"].str.replace("EC2_ISIC4_", "", regex=False)
    out = pd.DataFrame({
        "outcome": "employment", "place_level": "country", "place_id": d["ref_area"], "place_name": d["ref_area"].map(cname),
        "parent_id": d["ref_area"].map(cont), "continent": d["ref_area"].map(cont), "activity_id": "ISIC" + code,
        "activity_name": d["classif1"].map(lambda c: names.get(c, f"ISIC Rev.4 division {c[-2:]}")),
        "year": d["time"], "value": (d["obs_value"].astype(float).clip(lower=0) * 1000.0).round(1),
    })
    return out.sort_values(["place_id", "year", "activity_id"]).reset_index(drop=True)


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[2]
    src = root / "data" / "raw" / "ilostat"
    if len(sys.argv) > 1 and sys.argv[1] == "download":
        for p in download(src):
            print("downloaded", p)
    else:
        df = build(src)
        out = root / "data" / "raw" / "ilostat_country_employment.csv"
        df.to_csv(out, index=False)
        print(out, df.shape, "countries", df["place_id"].nunique(), "industries", df["activity_id"].nunique(),
              "years", int(df["year"].min()), int(df["year"].max()))
