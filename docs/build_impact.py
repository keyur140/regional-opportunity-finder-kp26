# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""Builds the easy-language impact PDF:  python docs/build_impact.py"""
import sys
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from rof.authorship import AI_ASSISTANCE, AUTHOR_AFFILIATIONS, AUTHOR_NAME, AUTHOR_NOTE, AUTHOR_ORCID, AUTHOR_WITH_LAB, LAB_NAME, LAB_NOTE  # noqa: E402

out = ROOT / "docs" / "impact-easy-language.pdf"
ss = getSampleStyleSheet()
NAVY = colors.HexColor("#1f3a5f")
T = ParagraphStyle("t", parent=ss["Title"], fontSize=19, leading=24, textColor=NAVY)
SUB = ParagraphStyle("sub", parent=ss["Heading2"], fontSize=12, leading=15, textColor=NAVY, alignment=1)
H1 = ParagraphStyle("h1", parent=ss["Heading1"], fontSize=13.5, leading=17, textColor=NAVY, spaceBefore=8, spaceAfter=4)
B = ParagraphStyle("b", parent=ss["BodyText"], fontSize=10, leading=14, spaceAfter=5)
S = ParagraphStyle("s", parent=B, fontSize=8.8, leading=11.5)
BL = ParagraphStyle("bl", parent=B, leftIndent=12, bulletIndent=2)


def p(t, st=B):
    return Paragraph(t, st)


def bl(items):
    return [Paragraph(i, BL, bulletText="•") for i in items]


def tbl(rows, widths):
    t = Table([[p(str(c), S) for c in r] for r in rows], colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#b0b8c4")), ("VALIGN", (0, 0), (-1, -1), "TOP"),
                           ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#e8eef6"))]))
    return t


s = [p("Finding Business Opportunities for Countries and States", T),
     p("What this research can change, in easy language", SUB), Spacer(1, 4 * mm),
     p(f"<b>{LAB_NAME}</b>", S), p(f"<b>Author:</b> {AUTHOR_WITH_LAB} | <b>ORCID:</b> {AUTHOR_ORCID}", S),
     p("<b>Affiliations:</b> " + "; ".join(f"{i + 1}) {a}" for i, a in enumerate(AUTHOR_AFFILIATIONS)), S),
     p(f"<i>{AUTHOR_NOTE}</i>", S), p(f"<i>{LAB_NOTE}</i>", S), p(f"<b>Use of AI assistance:</b> {AI_ASSISTANCE}", S),
     p("Version: draft 3, 2 November 2026 (adds section 7: known-answer checks and a first look at real data)", S),

     p("1. The idea in one paragraph", H1),
     p("Every country, state and village asks the same question: what new business or industry can we grow here? Today "
       "this is answered by expensive consultants or by economists using one classic formula called \"relatedness\" (if you "
       "already make shirts, making trousers is easier than making aeroplanes). Our tool reads free public data, ranks the "
       "best new opportunities for each place, and writes a short plan for each one. The key rule: the AI never invents "
       "numbers. Every number is calculated by exact code and carries a fingerprint (SHA-256) that links it to the data it came from."),

     p("2. How we prove it works, without any people", H1),
     p("We do a history test. We give the tool data only up to a chosen year, for example 2015, and ask: which new products "
       "or industries will each place grow in the next 5 years? Then we check against what really happened by 2020. We repeat "
       "this for every year of data from 2000 up to the latest year available (public trade data usually runs about one to two "
       "years behind, so roughly 2024). Recent years get shorter check windows (1 to 3 years). Finally the tool uses all data up "
       "to now to suggest opportunities for 2026 onwards; those cannot be checked yet, so they are shown as forecasts. This way "
       "the result is not one lucky guess. We compare three methods on the same data: the classic formula, a machine learning "
       "model, and our AI assistant. The main year (2015) and all tests are written down on OSF before we run anything, so "
       "nobody can say we picked the best result afterwards."),

     p("3. Who it helps, and how much (honest levels)", H1),
     tbl([["Who", "What they get", "Realistic impact"],
          ["Researchers", "A new open benchmark: does an AI with checked numbers beat the classic method at predicting new industries?",
           "High, if results are strong. Anyone can rerun it for free, so it can become a reference test."],
          ["Indian states and districts", "A ranked list of growth options with plans and traceable numbers",
           "Medium. Useful as a first screen for planning offices; not a final decision."],
          ["Countries and policy teams", "Same, at country level, comparable with Harvard Growth Lab style tools",
           "Medium. Adds plain-language plans and number checks that current tools lack."],
          ["Small towns and villages", "A free starting point where no consultant is affordable",
           "Potentially large later, but local data is thin, so Study 1 can only show early promise."],
          ["Other AI builders", "A design where AI must show where every number came from",
           "Medium to high. The idea applies to any AI that gives advice with numbers."]],
         [34 * mm, 68 * mm, 68 * mm]),
     Spacer(1, 3),
     p("<b>What it will not do:</b> it cannot promise a business will succeed, it does not replace local knowledge or politics, "
       "and if our AI does not beat the classic formula, we will report that honestly. A clear \"no\" is still a useful result."),

     p("4. Your recognition: an honest answer", H1),
     p("You asked if this makes you proud, respected, or a genius. Here is the straight answer."),
     *bl(["You will be the first and only author. The idea, the choices (countries plus Indian states, both kinds of opportunity, "
          "all years 2000 to 2026, ranked plans) and the approvals are yours, and every file will name you with your ORCID.",
          "What earns respect in research is not the size of the claim, it is the proof. A preregistered, fully reproducible study, "
          "where anyone can download the zip and get the same numbers, is something many published papers do not have. That is a "
          "solid reason to be proud.",
          "\"Genius\" is not a fair word to promise. The field (economic complexity) has strong experts, and our work builds on "
          "theirs. If our tool beats their method on history tests, that is a real, citable contribution, especially for an MSc "
          "student working independently.",
          "Realistic path: OSF preregistration, then a preprint on arXiv or SSRN, then submission to a journal or workshop in "
          "regional economics, economic complexity or AI for social good. Acceptance is never guaranteed and depends on the "
          "results and the reviewers.",
          "For your career: it shows research design, open science, data engineering and AI evaluation together. That is strong "
          "for PhD applications and jobs."]),

     p("5. What makes this study different", H1),
     *bl(["Checked numbers: the AI may only state numbers that exact code computed, each with a SHA-256 fingerprint.",
          "Tested on real history over many years, not on opinions or demos.",
          "Fully open and free: open data, open-source code and open-weight AI models; no paid services needed.",
          "Preregistered on OSF before any results exist.",
          "Covers Indian states as well as countries, where free tools like this are rare."]),

     p("6. Safety: honest and harmless", H1),
     p("<b>One rule:</b> hide only what a public growth tool must never promote, show everything else with a warning when it "
       "carries risk, and never change the science."),
     *bl(["<b>Never recommended:</b> weapons, ammunition and explosives. They are still written in a log with their score, so "
          "nothing is secretly hidden.",
          "<b>Shown with a warning:</b> risky but legal things, like radioactive materials, dangerous chemicals, tobacco, polluting "
          "industries and goods with a risk of child labour. They keep their true place in the list, with a warning and its source.",
          "<b>The science is never changed:</b> the history test uses every product, so the results are exactly what the data say.",
          "<b>People are protected:</b> no personal data is used, so the tool cannot be used to find or target anyone, including "
          "vulnerable people. It contains no information about making weapons. It must not be used to plan harm."]),

     p("7. Checks with known answers, and a first look at real data", H1),
     p("A scoring program can run without any error and still measure nothing. The author found exactly this in his "
       "earlier preregistered study of AI music (Patel 2026, doi:10.17605/OSF.IO/AMBGF): a popular scoring model gave almost "
       "the same score to everything. So every run of this tool now first tests each method on cases where the right answer "
       "is already known: invented outcomes with a hidden pattern (the method must find it), shuffled outcomes (the method "
       "must fall to pure guessing), and, for the AI, small made-up tasks with one obvious best answer."),
     p("Before registering the study, we ran it once on real data, looking only at early years so that the years of the "
       "real test stay unseen. India's data come from the government's Economic Census (1990 to 2013) for every state, "
       "district and taluka. The checks caught two weak checks of our own and one bug, all fixed before registration. "
       "After the fixes, all 43 checks passed. First signs (exploratory, not the final result): for countries, machine "
       "learning beat the classic formula; for Indian states, districts and talukas the two were about equal; both were "
       "far better than guessing."),
     Spacer(1, 4),
     p("<b>How to cite (draft):</b> PATEL, KEYUR SHAILESHKUMAR (2026). Finding Business Opportunities for Countries and States "
       "with Checked-Number AI: a preregistered history test. Independent research, " + LAB_NAME + ". ORCID: " + AUTHOR_ORCID, S)]

SimpleDocTemplate(str(out), pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm, topMargin=16 * mm, bottomMargin=16 * mm,
                  title="Impact in easy language", author=AUTHOR_NAME).build(s)
print(out)
