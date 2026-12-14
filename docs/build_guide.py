# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""Builds docs/GUIDE.pdf from docs/GUIDE.md (same text, same pictures).

    python docs/build_guide.py
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from make_world_report import _pdf  # noqa: E402

if __name__ == "__main__":
    lines = (ROOT / "docs" / "GUIDE.md").read_text(encoding="utf-8").split("\n")
    _pdf(ROOT / "docs", lines, {"issue": ""}, False, name="GUIDE.pdf", title="Regional Opportunity Finder: the guide for everyone")
    print("written docs/GUIDE.pdf")
