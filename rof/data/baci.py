# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""Loader for CEPII BACI world trade data (free download, no cost).

Download page: https://www.cepii.fr/CEPII/en/bdd_modele/bdd_modele_item.asp?id=37
Use the HS92 version (covers 1995 onwards). Unzip it into data/raw/baci/.
Files look like BACI_HS92_Y2015_V202501.csv with columns t,i,j,k,v,q (v = value in thousand USD),
plus country_codes_V*.csv and product_codes_HS92_V*.csv.
"""
from __future__ import annotations

import glob
import re
from pathlib import Path

import pandas as pd

from .geo import continent_of


def load_baci(folder: str | Path, years: tuple[int, int], hs_digits: int = 4, manifest=None) -> pd.DataFrame:
    folder = Path(folder)
    files = sorted(glob.glob(str(folder / "BACI_HS92_Y*_V*.csv")))
    if not files:
        raise FileNotFoundError(f"No BACI files in {folder}. See docs/DATA_SOURCES.md")
    cc = sorted(glob.glob(str(folder / "country_codes_V*.csv")))
    pc = sorted(glob.glob(str(folder / "product_codes_HS92_V*.csv")))
    countries = pd.read_csv(cc[-1], dtype=str, keep_default_na=False)
    countries.columns = [c.strip().lower() for c in countries.columns]
    code_col = "country_code"
    iso_col = "country_iso3" if "country_iso3" in countries else "iso_3digit_alpha"
    name_col = "country_name" if "country_name" in countries else "country_name_full"
    cmap = countries.set_index(code_col)[[iso_col, name_col]]
    prod_names = {}
    if pc:
        pdf = pd.read_csv(pc[-1], dtype=str, keep_default_na=False)
        pdf.columns = [c.strip().lower() for c in pdf.columns]
        pdf["code"] = pdf["code"].str.zfill(6)
        pdf["h"] = pdf["code"].str[:hs_digits]
        # HS4 heading name: the text before the first ':' of its first HS6 line (e.g. "Horses: live, ..." -> "Horses")
        prod_names = pdf.groupby("h")["description"].first().map(lambda t: str(t).split(":")[0].strip()[:90]).to_dict()
    frames = []
    for f in files:
        yr = int(re.search(r"_Y(\d{4})_", f).group(1))
        if not (years[0] <= yr <= years[1]):
            continue
        if manifest is not None:
            manifest.add_input(f"baci_{yr}", f)
        d = pd.read_csv(f, usecols=["t", "i", "k", "v"], dtype={"t": int, "i": str, "k": str, "v": float})
        d["k"] = d["k"].str.zfill(6).str[:hs_digits]
        agg = d.groupby(["t", "i", "k"], as_index=False)["v"].sum()
        frames.append(agg)
    d = pd.concat(frames, ignore_index=True)
    d["place_id"] = d["i"].map(cmap[iso_col])
    d["place_name"] = d["i"].map(cmap[name_col])
    d = d.dropna(subset=["place_id"])
    d["continent"] = d["place_id"].map(lambda x: continent_of(x))
    out = pd.DataFrame({
        "outcome": "exports", "place_level": "country", "place_id": d["place_id"], "place_name": d["place_name"],
        "parent_id": d["continent"], "continent": d["continent"], "activity_id": "HS" + d["k"],
        "activity_name": d["k"].map(lambda k: prod_names.get(k, f"HS {k}")), "year": d["t"],
        "value": d["v"] * 1000.0,
    })
    return out
