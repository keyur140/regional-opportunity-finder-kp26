# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""India's Economic Census (1990, 1998, 2005, 2013) by state, district and taluka, from SHRUG.

Source: SHRUG, Development Data Lab (Asher, Lunt, Matsuura and Novosad 2021), Harvard Dataverse
doi:10.7910/DVN/DPESAK. Licence of SHRUG data: CC BY-NC-SA 4.0, so every table made from it carries that licence.
Files needed in data/raw/shrug/: ec90_shrid.dta, ec98_shrid.dta, ec05_shrid.dta, ec13_shrid.dta,
shric_descriptions.tab, shrid_loc_names.tab (download with: python -m rof.data.shrug download).

Each village or town (shrid) carries 2011 census codes in its id: 11-SS-DDD-TTTTT-VVVVVV
(state, district, sub-district = taluka/tehsil). We add up employment in 90 harmonised industries (SHRIC, the
same categories in every census round) to 2011 states, districts and talukas, so places are comparable over time.
"""
from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd

ROUNDS = {"ec90": 1990, "ec98": 1998, "ec05": 2005, "ec13": 2013}
FILE_IDS = {"ec90_shrid.dta": 10742672, "ec98_shrid.dta": 10742730, "ec05_shrid.dta": 10742797,
            "ec13_shrid.dta": 10742666, "shric_descriptions.tab": 10742685, "shrid_loc_names.tab": 10742739}
LICENCE = "CC BY-NC-SA 4.0 (SHRUG, Development Data Lab)"


def _mode(s: pd.Series) -> str:
    s = s.dropna().astype(str)
    s = s[s.str.len() > 0]
    return s.mode().iloc[0].title() if len(s) else ""


def build(folder: str | Path, years: tuple[int, int] = (1990, 2013)) -> pd.DataFrame:
    folder = Path(folder)
    desc = pd.read_stata(folder / "shric_descriptions.tab")
    names = {int(r.shric): str(r.shric_desc) for r in desc.itertuples()}
    loc = pd.read_stata(folder / "shrid_loc_names.tab", columns=["shrid2", "state_name", "district_name", "subdistrict_name"])
    parts = loc["shrid2"].str.split("-", expand=True)
    loc["s"], loc["d"], loc["t"] = parts[1], parts[1] + "-" + parts[2], parts[1] + "-" + parts[2] + "-" + parts[3]
    nm = {"state": loc.groupby("s")["state_name"].agg(_mode), "district": loc.groupby("d")["district_name"].agg(_mode),
          "taluka": loc.groupby("t")["subdistrict_name"].agg(_mode)}
    out = []
    for rnd, yr in ROUNDS.items():
        if not (years[0] <= yr <= years[1]):
            continue
        cols = ["shrid2"] + [f"{rnd}_emp_shric_{i}" for i in range(1, 91)]
        d = pd.read_stata(folder / f"{rnd}_shrid.dta", columns=cols)
        p = d["shrid2"].str.split("-", expand=True)
        d = d[p[0] == "11"].copy()  # 2011-census based ids only
        p = p.loc[d.index]
        keys = {"state": p[1], "district": p[1] + "-" + p[2], "taluka": p[1] + "-" + p[2] + "-" + p[3]}
        for level, key in keys.items():
            g = d.drop(columns="shrid2").groupby(key.values).sum(min_count=1)
            g.columns = [int(c.rsplit("_", 1)[1]) for c in g.columns]
            long = g.stack().rename("value").reset_index()
            long.columns = ["code", "shric", "value"]
            long["year"], long["level"] = yr, level
            out.append(long)
    df = pd.concat(out, ignore_index=True)
    # an industry with no recorded establishments in a place is 0 jobs; place-years with no jobs at all are dropped
    df["value"] = df["value"].fillna(0).clip(lower=0).round(3)
    tot = df.groupby(["level", "code", "year"])["value"].transform("sum")
    df = df[tot > 0]
    pid = {"state": lambda c: f"IN-S{c}", "district": lambda c: f"IN-D{c}", "taluka": lambda c: f"IN-T{c}"}
    parent = {"state": lambda c: "IND", "district": lambda c: f"IN-S{c.split('-')[0]}",
              "taluka": lambda c: f"IN-D{'-'.join(c.split('-')[:2])}"}
    rows = []
    for level, sub in df.groupby("level"):
        codes = sub["code"].unique()
        idm = {c: pid[level](c) for c in codes}
        par = {c: parent[level](c) for c in codes}
        nmap = nm[level].to_dict()
        pname = {c: (nmap.get(c) or idm[c]) for c in codes}
        if level != "state":  # add the state (and district) so names are unique
            sn = nm["state"].to_dict()
            dn = nm["district"].to_dict()
            pname = {c: f"{pname[c]}, " + (f"{dn.get('-'.join(c.split('-')[:2]), '')}, " if level == "taluka" else "")
                        + sn.get(c.split("-")[0], "") for c in codes}
        rows.append(pd.DataFrame({
            "outcome": "employment", "place_level": level, "place_id": sub["code"].map(idm), "place_name": sub["code"].map(pname),
            "parent_id": sub["code"].map(par), "continent": "Asia", "activity_id": "SHRIC" + sub["shric"].astype(int).astype(str).str.zfill(2),
            "activity_name": sub["shric"].astype(int).map(names), "year": sub["year"], "value": sub["value"]}))
    res = pd.concat(rows, ignore_index=True)
    return res.sort_values(["place_level", "place_id", "year", "activity_id"]).reset_index(drop=True)


def download(folder: str | Path):
    import urllib.request
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    for f, i in FILE_IDS.items():
        if not (folder / f).exists():
            print("downloading", f)
            urllib.request.urlretrieve(f"https://dataverse.harvard.edu/api/access/datafile/{i}?format=original", folder / f)


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[2]
    src = root / "data" / "raw" / "shrug"
    if len(sys.argv) > 1 and sys.argv[1] == "download":
        download(src)
    else:
        df = build(src)
        out = root / "data" / "raw" / "india_shrug_employment.csv"
        df.to_csv(out, index=False)
        print(out, df.shape, df.groupby(["place_level", "year"])["place_id"].nunique().to_dict())
