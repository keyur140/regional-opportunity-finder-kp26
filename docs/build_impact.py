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
from reportlab.platypus import Image, KeepTogether, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from rof.authorship import AI_ASSISTANCE, AUTHOR_AFFILIATIONS, AUTHOR_NAME, AUTHOR_NOTE, AUTHOR_ORCID, AUTHOR_WITH_LAB, LAB_NAME, LAB_NOTE  # noqa: E402
from registered_facts import load, rows as fact_rows  # noqa: E402

out = ROOT / "docs" / "impact-easy-language.pdf"
ss = getSampleStyleSheet()
NAVY = colors.HexColor("#1f3a5f")
T = ParagraphStyle("t", parent=ss["Title"], fontSize=19, leading=24, textColor=NAVY)
SUB = ParagraphStyle("sub", parent=ss["Heading2"], fontSize=12, leading=15, textColor=NAVY, alignment=1)
H1 = ParagraphStyle("h1", parent=ss["Heading1"], fontSize=13.5, leading=17, textColor=NAVY, spaceBefore=8, spaceAfter=4, keepWithNext=1)
B = ParagraphStyle("b", parent=ss["BodyText"], fontSize=10, leading=14, spaceAfter=5)
S = ParagraphStyle("s", parent=B, fontSize=8.8, leading=11.5)
BL = ParagraphStyle("bl", parent=B, leftIndent=12, bulletIndent=2)


def p(t, st=B):
    return Paragraph(t, st)


def bl(items):
    return [Paragraph(i, BL, bulletText="•") for i in items]


def img(name, width_mm=170):
    """A picture from docs/img, scaled to the page width (pictures are drawn by docs/build_figures.py)."""
    from reportlab.lib.utils import ImageReader
    path = ROOT / "docs" / "img" / name
    w, h = ImageReader(str(path)).getSize()
    return Image(str(path), width=width_mm * mm, height=width_mm * mm * h / w)


def tbl(rows, widths):
    t = Table([[p(str(c), S) for c in r] for r in rows], colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#b0b8c4")), ("VALIGN", (0, 0), (-1, -1), "TOP"),
                           ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#e8eef6"))]))
    return t


s = [p("Finding Business Opportunities for Countries and States", T),
     p("Impact in easy language: facts only", SUB), Spacer(1, 4 * mm),
     p(f"<b>{LAB_NAME}</b>", S), p(f"<b>Author:</b> {AUTHOR_WITH_LAB} | <b>ORCID:</b> {AUTHOR_ORCID}", S),
     p("<b>Affiliations:</b> " + "; ".join(f"{i + 1}) {a}" for i, a in enumerate(AUTHOR_AFFILIATIONS)), S),
     p(f"<i>{AUTHOR_NOTE}</i>", S), p(f"<i>{LAB_NOTE}</i>", S), p(f"<b>Use of AI assistance:</b> {AI_ASSISTANCE}", S),
     p("Version 7, 24 December 2026 (with the results of the registered test)", S),

     p("1. The idea in one paragraph", H1),
     p("Every country, state and district asks the same question: what new business or industry can we grow here? Today "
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
       "model, and our AI assistant. The main year (2015; for India the census of 2005) and all tests were "
       "written down in public on OSF on 14 December 2026, before the outcomes of those years were opened, so nobody can say we picked "
       "the best result afterwards. The test finished on 19 December 2026."),

     img("history_test.png"),

     p("3. Where the project stands: checked facts", H1),
     img("key_numbers.png"),
     tbl(fact_rows(load()), [66 * mm, 108 * mm]),
     Spacer(1, 3),
     *bl(["<b>AUC</b> is a ranking score. An AUC of 0.76 means: take one product a country later became strong in and one it did not; the "
          "method ranks the right one higher about 76 times in 100. Guessing gives 50. It is not a success rate.",
          "<b>Supported</b> means: the difference is positive and passes the rule that was fixed in public before the test.",
          "<b>Uninformative</b> means: a check with a known answer failed for one of the two methods, so the numbers give no answer."]),
     p("<b>What it will not do:</b> promise that a business will succeed, replace local knowledge or politics, or hide weak "
       "results. The AI models did not beat machine learning in any data group that could be judged, and this is reported in full."),

     KeepTogether([img("results_hypotheses.png", 140),
                   p("Every registered comparison that has a number, with its 95% range. India numbers: CC BY-NC-SA 4.0 (source: SHRUG v2).", S)]),
     KeepTogether([img("results_years_exports_country.png", 140),
                   p("Country exports: the score of every method for each 'today' year.", S)]),

     p("4. Authorship", H1),
     *bl(["Sole author: " + AUTHOR_NAME + ". Every file carries the author's name and ORCID.",
          "The author designed the study and made every key decision: places, outcomes, years, methods, models, licence and safety policy.",
          "An AI assistant helped write code and drafts; the author reviewed everything and takes full responsibility.",
          "Public record: plan registered on OSF (14 December 2026), registered run (19 December 2026), report of every result, good or bad (21 December 2026), all result files kept for good (24 December 2026, doi.org/10.5281/zenodo.25602810)."]),

     p("5. How the study is built", H1),
     *bl(["Checked numbers: the AI may only state numbers that exact code computed, each with a SHA-256 fingerprint.",
          "Tested on real history over many years, with the test years sealed until the plan was registered (14 December 2026).",
          "Open: public data, open-source code and open-weight AI models; no paid services needed.",
          "The plan was registered on OSF before the sealed years were opened. Every change after that is listed in OSF_REGISTRATION.md.",
          "Covers Indian states, districts and talukas as well as countries."]),

     p("6. Safety: honest and harmless", H1),
     p("<b>One rule:</b> hide only what a public growth tool must never promote, show everything else with a warning when it "
       "carries risk, and never change the science."),
     *bl(["<b>Never recommended:</b> weapons, ammunition and explosives. They are still written in a log with their score, so "
          "nothing is secretly hidden.",
          "<b>Shown with a warning:</b> risky but legal things, like radioactive materials, dangerous chemicals, tobacco, polluting "
          "industries. They keep their true place in the list, with a warning and its source.",
          "<b>The science is never changed:</b> the history test uses every product, so the results are exactly what the data say.",
          "<b>People are protected:</b> no personal data is used, so the tool cannot be used to find or target anyone, including "
          "vulnerable people. It contains no information about making weapons. It must not be used to plan harm."]),

     p("7. Checks with known answers, and the practice run", H1),
     p("A scoring program can run without any error and still measure nothing. The author found exactly this in his "
       "earlier preregistered study of AI music (Patel 2026, doi:10.17605/OSF.IO/AMBGF): a popular scoring model gave almost "
       "the same score to everything. So every run of this tool now first tests each method on cases where the right answer "
       "is already known: invented outcomes with a hidden pattern (the method must find it), shuffled outcomes (the method "
       "must fall to pure guessing), and, for the AI, small made-up tasks with one obvious best answer."),
     p("Before registering the study, we ran it once on real data, looking only at early years so that the years of the "
       "real test stay unseen. India's data come from the government's Economic Census (1990 to 2013) for every state, "
       "district and taluka. The checks caught two weak checks of our own and one bug, all fixed before registration. "
       "After the fixes, all 43 checks passed."),
     KeepTogether([img("known_answer_checks.png", 140), p("The practice run, 2 November 2026.", S)]),
     p("In the registered test, 76 of 78 checks passed. The two that failed belong to the machine learning method in two small data "
       "groups (Indian states, and countries by jobs). The answers there are labelled uninformative, as the plan says."),
     p("8. The web app (demo data)", H1),
     p("Screenshots of the demo run. The data is made up; the yellow banner says so.", S),
     img("app_overview.png"), Spacer(1, 4), img("app_opportunities.png"),
     Spacer(1, 4),
     p("<b>How to cite:</b> PATEL, KEYUR SHAILESHKUMAR (2026). Finding Business Opportunities for Countries and States "
       "with Checked-Number AI: a preregistered history test. Independent research, " + LAB_NAME + ". ORCID: " + AUTHOR_ORCID, S)]

SimpleDocTemplate(str(out), pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm, topMargin=16 * mm, bottomMargin=16 * mm,
                  title="Impact in easy language", author=AUTHOR_NAME).build(s)
print(out)
