# Regional Opportunity Finder (Study 1)
# Author: KEYUR SHAILESHKUMAR PATEL
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) Independent researcher
# Note: Conducted independently; not an official Brunel University London project.
# License: MIT (code), CC BY 4.0 (documents and data outputs). See LICENSE.
"""Loader for any long-format CSV (Indian state exports, employment by industry, ILOSTAT, ASI, etc.).

The CSV must have the columns listed in rof/schema.py. Templates are in data/templates/.
"""
from __future__ import annotations

from pathlib import Path

import pandas as pd

from ..schema import validate


def load_long_csv(path: str | Path, manifest=None, label: str | None = None) -> pd.DataFrame:
    path = Path(path)
    if manifest is not None:
        manifest.add_input(label or path.stem, path)
    df = pd.read_csv(path, dtype={"place_id": str, "activity_id": str, "parent_id": str})
    return validate(df)
