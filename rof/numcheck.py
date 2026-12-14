# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""Number checker: every number in AI-written text must match a computed fact, or the text is rejected."""
from __future__ import annotations

import re

NUM_RE = re.compile(r"(?<![A-Za-z0-9_])[-+]?\d[\d,]*(?:\.\d+)?\s*%?")


def extract_numbers(text: str) -> list[tuple[str, float, bool]]:
    out = []
    for m in NUM_RE.finditer(text):
        raw = m.group(0).strip()
        is_pct = raw.endswith("%")
        s = raw.rstrip("%").strip().replace(",", "")
        try:
            out.append((raw, float(s), is_pct))
        except ValueError:
            pass
    return out


def _variants(v: float) -> list[float]:
    vs = [v, v * 100.0]
    for scale in (1e3, 1e6, 1e9, 1e12):
        vs.append(v / scale)
    return vs


def check_numbers(text: str, facts: list[dict], allowed_extra: set[float] | None = None, rel_tol: float = 0.011) -> dict:
    """Each number must equal (after rounding) a fact value, a scaled version of it (thousand, million,
    billion, percent), a year, a rank, or an allowed extra. Returns the verdict and the unmatched numbers."""
    fact_vals = []
    for f in facts:
        v = f.get("value")
        if isinstance(v, (int, float)) and v == v:
            fact_vals.extend(_variants(float(v)))
    allowed = set(allowed_extra or set())
    unmatched, matched = [], []
    for raw, val, is_pct in extract_numbers(text):
        if val in allowed or (1990 <= val <= 2100 and float(val).is_integer()) or (0 <= val <= 20 and float(val).is_integer() and not is_pct):
            matched.append(raw)
            continue
        ok = False
        for fv in fact_vals:
            tol = max(abs(fv) * rel_tol, 0.051 if abs(fv) < 10 else 0.5)
            if abs(val - fv) <= tol:
                ok = True
                break
        (matched if ok else unmatched).append(raw)
    return {"passed": len(unmatched) == 0, "unmatched": unmatched, "matched": matched}
