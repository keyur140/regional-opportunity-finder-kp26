# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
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
