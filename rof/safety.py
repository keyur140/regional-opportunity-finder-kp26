# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""Safety policy: three levels for what the tool shows as a recommendation.

Level 1 = never recommended (logged in the exclusions log). Level 2 = shown at its true rank with a
warning. Level 3 = shown normally. Scores and the history test are never changed by this module:
it only decides what is shown to people, and records every decision.
"""
from __future__ import annotations

from pathlib import Path

import pandas as pd
import yaml

COLS = ["safety_level", "safety_rule", "safety_label", "safety_warning", "safety_source"]


class SafetyPolicy:
    def __init__(self, policy: dict, synthetic: bool = False):
        self.version = str(policy.get("version", "unknown"))
        self.status = str(policy.get("status", ""))
        self.rules: list[dict] = []
        for level, key in [(1, "level1"), (2, "level2")]:
            for r in policy.get(key) or []:
                self.rules.append({**r, "level": level})
        if synthetic:
            demo = policy.get("demo_rules") or {}
            for level, key in [(1, "level1"), (2, "level2")]:
                for r in demo.get(key) or []:
                    self.rules.append({**r, "level": level})
        # level 1 rules are checked first, so an activity matching both levels is held back
        self.rules.sort(key=lambda r: r["level"])

    @classmethod
    def load(cls, path: str | Path, synthetic: bool = False) -> "SafetyPolicy":
        return cls(yaml.safe_load(Path(path).read_text()) or {}, synthetic)

    @classmethod
    def empty(cls) -> "SafetyPolicy":
        return cls({})

    def match(self, activity_id: str, place_id: str | None = None) -> dict:
        a = str(activity_id).strip().upper()
        for r in self.rules:
            places = r.get("places")
            if places and place_id not in places:
                continue
            if any(a.startswith(str(c).strip().upper()) for c in (r.get("codes") or [])):
                return {"safety_level": int(r["level"]), "safety_rule": r["id"], "safety_label": r.get("label", ""),
                        "safety_warning": r.get("warning") or r.get("reason", ""), "safety_source": r.get("source", "")}
        return {"safety_level": 3, "safety_rule": "", "safety_label": "", "safety_warning": "", "safety_source": ""}

    def classify(self, tab: pd.DataFrame) -> pd.DataFrame:
        """Returns the safety columns for each row of a table with activity_id and place_id."""
        cache: dict = {}
        out = []
        for a, p in zip(tab["activity_id"], tab["place_id"]):
            key = (a, p)
            if key not in cache:
                cache[key] = self.match(a, p)
            out.append(cache[key])
        return pd.DataFrame(out, index=tab.index, columns=COLS)

    def summary(self) -> dict:
        return {"version": self.version, "status": self.status,
                "rules": [{"id": r["id"], "level": r["level"], "label": r.get("label", ""),
                           "codes": list(r.get("codes") or []), "source": r.get("source", "")} for r in self.rules]}


def policy_for(cfg: dict, root: Path) -> tuple[SafetyPolicy, Path | None]:
    s = cfg.get("safety") or {}
    if not s.get("enabled", True):
        return SafetyPolicy.empty(), None
    p = root / s.get("policy_file", "safety/safety_policy.yaml")
    if not p.exists():
        raise SystemExit(f"Safety policy file not found: {p}. It is required (or set safety.enabled: false).")
    return SafetyPolicy.load(p, synthetic=cfg["data"]["source"] == "synthetic"), p
