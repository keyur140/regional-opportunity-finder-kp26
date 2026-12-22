# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""Names as readers see them on the live page, in the world report and in the app. The sealed files stay as they are.

In the study's files an export product has a short name: the first words of the first product in its customs group
(HS, 4 digits). "Copper" stands for copper scrap (HS 7404) and for other groups; "Rangefinders" (HS 9015) stands for
all surveying equipment. Readers see the official names of the group instead (live/names, from CEPII BACI), with the
code next to them. Every count goes by the code, never by the name.

    python tools/display_names.py        writes docs/PRODUCT_NAMES.md, the table of all groups
"""
from __future__ import annotations

import csv
import os
import re
from functools import lru_cache
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OFFICIAL = ROOT / "live" / "names" / "product_codes_HS92_V202601.csv"

ALONE = re.compile(r"(in|not|of|for|with(?! or without)|without|put up|packaged|used|having|weighing|width|less than|85%|300l|mixed|fresh|frozen|dried|salted|"
                   r"shelled|unworked|uncooked|prepared|provisionally|resulting|unfermented|knitted|carded|dispersed|sensitised|exposed|uncoated|"
                   r"flat-rolled|hot-rolled|wire|rods|plates|split|rubber or plastic|compression-ignition|working by|the sound of)\b")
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


@lru_cache(maxsize=1)
def official() -> dict[str, list[str]]:
    """The official names of the products (HS 1992, 6 digits) in each group (4 digits), in the order of their codes."""
    groups: dict[str, list[str]] = {}
    with open(OFFICIAL, encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            groups.setdefault(r["code"][:4], []).append(r["description"].strip())
    return groups


def short_name(group: list[str]) -> str:
    """The name the study's files use (rof/data/baci.py): the first words of the first product."""
    return group[0].split(":")[0].strip()[:90]


def by_first_words(group: list[str]) -> dict[str, list[str]]:
    """The names of a group, sorted by their first words: "Copper: waste and scrap" gives {"Copper": ["waste and scrap"]}."""
    first: dict[str, list[str]] = {}
    for t in group:
        a, _, b = t.partition(":")
        first.setdefault(a.strip(), []).extend([b.strip()] if b.strip() else [])
    return first


def every_name(group: list[str]) -> str:
    """All official names of a group in one line."""
    return "; ".join(a + (": " + "; ".join(b) if b else "") for a, b in by_first_words(group).items())


def parts(t: str) -> list[str]:
    """What follows the first words of a name, split at the commas outside brackets."""
    return [p.strip() for p in re.split(r",(?![^()]*\))", t.partition(":")[2]) if p.strip()]


def shared(group: list[str]) -> str:
    """The words that follow the first words in every name of a group: "of bovine animals" for meat (HS 0201)."""
    rest = [t.partition(":")[2].strip() for t in group]
    same = os.path.commonprefix([t.replace(":", ",") + "," for t in rest])
    while same and (same[-1] != "," or same.count("(") > same.count(")")):          # end at a comma, never inside brackets
        same = same[:-1]
    return rest[0][: max(len(same) - 1, 0)]


def also(group: list[str]) -> list[str]:
    """Other parts that stand in every name, such as "fresh or chilled" (HS 0201). Only parts that begin with a word of
    ALONE: any other part can belong to a list before it, as in "other than battery, accumulator or mains powered"."""
    first = parts(group[0])
    in_all = lambda run: all(any(q[i:i + len(run)] == run for i in range(len(q))) for q in map(parts, group))        # noqa: E731
    found, i = [], len(parts(":" + shared(group)))
    while i < len(first):
        n = 0
        while i + n < len(first) and in_all(first[i:i + n + 1]):
            n += 1
        if n and ALONE.match(first[i]):
            found.append(", ".join(first[i:i + n]))
        i += max(n, 1)
    return found


def products(name, activity_id) -> list[str]:
    """The official names of what a group holds. Empty when the name is not the study's short name of that group: the
    Indian state exports have names of their own and codes from a later customs list."""
    group = official().get(code(activity_id)[3:], [])
    return group if group and short_name(group) == text(name) else []


def cut(t: str, longest: int) -> str:
    return t if len(t) <= longest else t[: longest - 1].rsplit(" ", 1)[0].rstrip(" ,;:(") + "…"


@lru_cache(maxsize=None)
def title(name, activity_id, longest: int = 10_000) -> str:
    """What readers see as the name. A group with one product: its official name. A group with several products: all
    their names when they fit in 100 characters, else their first words, each once, and the words that stand in every
    name, such as "Meat: of bovine animals, frozen" (HS 0202). "…" stands where something is left out to fit in "longest".
    One product never stands for the others: "Vehicles" (HS 8703) is not cut to "Vehicles: specially designed for snow"."""
    group = products(name, activity_id)
    if not group:
        return cut(text(name), longest)
    first, same = by_first_words(group), [t for t in [shared(group), *also(group)] if t]
    if len(group) == 1 or len(every_name(group)) <= min(longest, 100 if same or len(first) > 1 else longest):
        return cut(every_name(group), longest)
    names = [a for a in first if a + "s" not in first]
    for k in range(len(same), 0, -1):                        # the words that hold for all names matter more than one more name
        for n in range(len(names), 0, -1):
            t = "; ".join(names[:n] + ["…"] * (n < len(names))) + ": " + ", ".join(same[:k])
            if len(t) <= longest:
                return t
    return cut(": ".join(["; ".join(names), *same[:1]]), longest)


def product(name, activity_id, longest: int = 200, official_names: bool = True) -> str:
    """Name and code, such as "Copper: waste and scrap (HS 7404)". Only the name is cut when it is longer than "longest".
    official_names=False keeps the given name: Indian state exports come from another source with a later customs list."""
    n, c = title(name, activity_id, longest) if official_names else cut(text(name), longest), code(activity_id)
    return f"{n} ({c})" if c else n


def most_common(rows: pd.DataFrame, n: int) -> list[tuple[str, str, int]]:
    """The products listed in the most places: name in the study's files, product id, number of different places."""
    g = rows.groupby("activity_id").agg(name=("activity_name", "first"), places=("place_id", "nunique"))
    g = g.sort_values("places", ascending=False, kind="stable").head(n)
    return [(text(a), i, int(p)) for i, a, p in zip(g.index, g["name"], g["places"])]


def main() -> None:
    groups = {h: g for h, g in sorted(official().items()) if h != "9999"}        # 9999: "not specified", not in the study
    part = sum(len(by_first_words(g)) > 1 for g in groups.values())
    lines = ["# What each customs code stands for", "",
             "**Author:** KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent) · ORCID https://orcid.org/0009-0008-5261-043X", "",
             f"The export products of this study are the {len(groups):,} groups (4 digits) of the customs list HS 1992. This table shows "
             "the official names of everything in each group. Search the page for a code (Ctrl+F or ⌘F), for example 7404.", "",
             "The study's own files, such as `opportunities.csv`, show only a short name: the first words of the first product. In "
             f"{part} groups other products start with different words, so the short name covers only a part of the group.", "",
             "Source: CEPII BACI, version 202601 (Gaulier and Zignago 2010), Etalab Open Licence 2.0. The file is in "
             "[`live/names/`](../live/names/README.md). Made by `tools/display_names.py`.", "",
             "| HS code | Short name | Official names of the products in the group |", "|---|---|---|"]
    for h, g in groups.items():
        names = [f"**{a}**" + (": " + "; ".join(b) if b else "") for a, b in by_first_words(g).items()]
        lines.append(f"| {h} | {short_name(g)} | {'<br>'.join(names)} |")
    out = ROOT / "docs" / "PRODUCT_NAMES.md"
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"written {out.relative_to(ROOT)}: {len(groups)} groups, {part} with a short name for a part only, {out.stat().st_size / 1024:.0f} KB")


if __name__ == "__main__":
    main()
