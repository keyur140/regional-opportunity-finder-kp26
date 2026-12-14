# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""Re-check every SHA-256 checksum of a finished run (proves nothing was changed after the run)."""
from __future__ import annotations

from pathlib import Path

from .hashing import sha256_file


def verify_run(run_dir: Path) -> bool:
    sums = (run_dir / "SHA256SUMS.txt").read_text().strip().splitlines()
    bad = 0
    for line in sums:
        h, rel = line.split("  ", 1)
        p = run_dir / rel
        if not p.exists() or sha256_file(p) != h:
            print(f"CHANGED OR MISSING: {rel}")
            bad += 1
    print(f"Checked {len(sums)} files: {'ALL OK' if bad == 0 else f'{bad} problems'}")
    return bad == 0
