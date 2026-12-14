# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""The one table format every data source is turned into (long format)."""
from __future__ import annotations

import pandas as pd

COLUMNS = {
    "outcome": "exports or employment",
    "place_level": "country, state, district or taluka (sub-district)",
    "place_id": "ISO3 code for countries, short code for Indian states (for example IN-GJ)",
    "place_name": "readable name",
    "parent_id": "country ISO3 for a state; continent name for a country",
    "continent": "continent name",
    "activity_id": "product code (HS4) or industry code (for example NIC 2-digit)",
    "activity_name": "readable name",
    "year": "calendar year (int)",
    "value": "export value (USD) or number of employees; must be >= 0",
}


LEVELS = {"country", "state", "district", "taluka"}


def validate(df: pd.DataFrame) -> pd.DataFrame:
    missing = [c for c in COLUMNS if c not in df.columns]
    if missing:
        raise ValueError(f"Missing columns: {missing}. Expected: {list(COLUMNS)}")
    df = df[list(COLUMNS)].copy()
    df["year"] = df["year"].astype(int)
    df["value"] = pd.to_numeric(df["value"], errors="coerce")
    bad = df["value"].isna() | (df["value"] < 0)
    if bad.any():
        raise ValueError(f"{int(bad.sum())} rows have missing or negative values")
    for c in ["outcome", "place_level", "place_id", "place_name", "parent_id", "continent", "activity_id", "activity_name"]:
        df[c] = df[c].astype(str)
    if not set(df["outcome"]).issubset({"exports", "employment"}):
        raise ValueError("outcome must be 'exports' or 'employment'")
    if not set(df["place_level"]).issubset(LEVELS):
        raise ValueError(f"place_level must be one of {sorted(LEVELS)}")
    dup = df.duplicated(["outcome", "place_level", "place_id", "activity_id", "year"])
    if dup.any():
        df = df.groupby([c for c in COLUMNS if c != "value"], as_index=False)["value"].sum()
    return df.reset_index(drop=True)
