# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""Names as readers see them on the live page, in the world report and in the app. The sealed files stay as they are.

Export products have short names: the first words of their customs description. Several products share one short name;
"Copper" stands for copper scrap (HS 7404) and for other copper products. The official code (HS, 4 digits) tells
them apart, so it is shown next to the name, and every count goes by the code, never by the name.
"""
from __future__ import annotations

import pandas as pd

PLACES = {"Sudan (...2011)": "Sudan"}                       # the trade data keep the label of the years before 2012
CONTINENTS = {"PCN": "Oceania", "ATF": "Antarctica"}        # two places the study's list of continents does not know


def text(t) -> str:
    """Repairs a name that the source file stored with a broken encoding."""
    try:
        return str(t).encode("latin-1").decode("utf-8")
    except (UnicodeEncodeError, UnicodeDecodeError):
        return str(t)


def place(name) -> str:
    return PLACES.get(text(name), text(name))


def continent(place_id: str, name) -> str:
    return CONTINENTS.get(place_id, name) if name == "Unknown" else name


def code(activity_id) -> str:
    """The customs code of an export product, such as "HS 7404". Industries have names of their own and get no code."""
    a = str(activity_id)
    return f"HS {a[2:]}" if a[:2] == "HS" and a[2:].isdigit() else ""


def product(name, activity_id, longest: int = 200) -> str:
    """Name and code, such as "Copper (HS 7404)". Only the name is cut when it is longer than "longest"."""
    n, c = text(name), code(activity_id)
    n = n if len(n) <= longest else n[: longest - 1].rstrip(" ,") + "…"
    return f"{n} ({c})" if c else n


def most_common(rows: pd.DataFrame, n: int) -> list[tuple[str, str, int]]:
    """The products listed in the most places: name, product id, number of different places."""
    g = rows.groupby("activity_id").agg(name=("activity_name", "first"), places=("place_id", "nunique"))
    g = g.sort_values("places", ascending=False, kind="stable").head(n)
    return [(text(a), i, int(p)) for i, a, p in zip(g.index, g["name"], g["places"])]
