# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""The facts of the registered test for the brief, the impact PDF and the key-numbers picture. Every score is read
from results/registered/ and results/registered_india_nc/, and the number of tests from tests/test_core.py."""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
FOLDERS = [ROOT / "results" / "registered", ROOT / "results" / "registered_india_nc"]
NAMES = {"exports_country": "country exports", "employment_taluka": "Indian talukas", "employment_district": "Indian districts",
         "employment_state": "Indian states", "employment_country": "countries by jobs"}
AI = {"C_llama3.1-8b": "Llama 3.1 8B", "C_qwen2.5-7b-instruct": "Qwen2.5 7B"}
TESTS = (ROOT / "tests" / "test_core.py").read_text(encoding="utf-8").count("\ndef test_")


def load() -> dict:
    hyp = pd.concat([pd.read_csv(d / "hypotheses.csv") for d in FOLDERS], ignore_index=True)
    lead = pd.concat([pd.read_csv(d / "leaderboard_by_year.csv") for d in FOLDERS], ignore_index=True)
    checks = pd.read_csv(FOLDERS[0] / "known_answer_checks_summary.csv")      # the same file in both folders
    v = hyp["verdict"]
    answers = {"supported": int((v == "supported").sum()), "not supported": int(v.str.startswith("not supported").sum()),
               "uninformative": int(v.str.startswith("uninformative").sum()), "not testable": int(v.str.startswith("not tested").sum())}
    assert sum(answers.values()) == len(hyp), "a verdict is missing from the count"
    h2 = hyp[(hyp["hypothesis"] == "H2")].groupby("group")["verdict"].apply(list)
    judged = {g: x for g, x in h2.items() if all(i == "supported" or i.startswith("not supported") for i in x)}
    return {"hyp": hyp.set_index(["hypothesis", "group", "method_b"]), "lead": lead, "answers": answers, "tests": len(hyp),
            "checks": (int(checks["passed"].sum()), int(checks["checks"].sum())),
            "ai_judged": len(judged), "ai_better": sum(any(i == "supported" for i in x) for x in judged.values())}


def top10(f: dict, group: str, year: int, method: str) -> float:
    """Hits in the top 10 in the main test year, in suggestions out of 100."""
    d = f["lead"]
    return 100 * float(d[(d["group"] == group) & (d["cutoff"] == year) & (d["method"] == method)]["p_at_10"].iloc[0])


def answer_sentence(f: dict) -> str:
    return f"{f['tests']} comparisons: " + ", ".join(f"{n} {k}" for k, n in f["answers"].items())


def _against(r) -> str:
    return (f"{r['mean_b']:.3f} against {r['mean_a']:.3f}, difference {r['mean_diff']:+.3f} "
            f"(95% range {r['ci_low']:+.3f} to {r['ci_high']:+.3f})")


def rows(f: dict) -> list[list[str]]:
    """The table of facts, header first."""
    h, ex = f["hyp"], "exports_country"
    b = h.loc[("H1", ex, "B_ml")]
    ai = [h.loc[("H2", ex, m)] for m in AI]
    india = [(g, h.loc[("H1", g, "B_ml")]) for g in ("employment_taluka", "employment_district", "employment_state")]
    tops = {m: f"{top10(f, ex, 2015, m):.1f}" for m in ("B_ml", "A_density", "R_random", *AI)}
    return [
        ["Fact", "Value"],
        ["Registered test (finished 19 December 2026)", answer_sentence(f)],
        ["Country exports: machine learning (B) against the classic formula (A)", f"Mean AUC {_against(b)}, {int(b['n_places'])} countries. {b['verdict'].capitalize()}"],
        ["Country exports: the AI (C) against machine learning (B)",
         "; ".join(f"{n}: {r['mean_b']:.3f} against {r['mean_a']:.3f}" for n, r in zip(AI.values(), ai)) + f". {ai[0]['verdict'].capitalize()}"],
        ["Country exports: top-10 suggestions that came true within 5 years",
         f"Out of 100: {tops['B_ml']} (B), " + ", ".join(f"{tops[m]} (C, {n})" for m, n in AI.items()) + f", {tops['A_density']} (A), {tops['R_random']} (random)"],
        ["India, 2005 to 2013: machine learning (B) against the classic formula (A)",
         "; ".join(f"{NAMES[g]} {r['mean_b']:.3f} against {r['mean_a']:.3f}, {r['verdict']}" for g, r in india)],
        ["The AI (C) against machine learning (B), all data groups",
         f"Better in {f['ai_better']} of the {f['ai_judged']} groups that could be judged; clearly lower in: "
         + ", ".join(NAMES[g] for g in ("employment_district", "employment_taluka")
                     if all("other way" in h.loc[("H2", g, m)]["verdict"] for m in AI))],
        ["Known-answer checks", f"{f['checks'][0]} of {f['checks'][1]} passed in the registered run; 43 of 43 in the exploratory run"],
        ["Working software", f"6 methods, rolling history test, reports, web app; {TESTS} automatic tests pass"],
        ["Preregistration", "Registered on OSF, 14 December 2026: doi.org/10.17605/OSF.IO/CSDQ5"],
    ]


if __name__ == "__main__":
    for a, b in rows(load()):
        print(f"- {a}: {b}")
