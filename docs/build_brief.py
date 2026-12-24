# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""Builds the main project brief PDF from a finished run:  python docs/build_brief.py [run_dir]"""
import glob
import json
import re
import sys
from pathlib import Path

import pandas as pd
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (Image, KeepTogether, PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table,
                                TableStyle)

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from rof import __version__  # noqa: E402
from rof.authorship import AI_ASSISTANCE, AUTHOR_AFFILIATIONS, AUTHOR_NAME, AUTHOR_NOTE, AUTHOR_ORCID, AUTHOR_WITH_LAB, LAB_NAME, LAB_NOTE, how_to_cite  # noqa: E402
from rof.reports import label  # noqa: E402
from registered_facts import TESTS, answer_sentence, load, rows as fact_rows  # noqa: E402

RUN = "20261219T060431Z_real_7d8cc83b"      # the registered run
facts = load()

run_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(sorted(glob.glob(str(ROOT / "outputs/runs/2*")))[-1])
out = ROOT / "docs" / "Project_Brief.pdf"
man = json.loads((run_dir / "manifest.json").read_text())
res = pd.read_csv(run_dir / "backtest/results_per_place.csv")
cmp_ = pd.read_csv(run_dir / "backtest/comparisons.csv")
synthetic = man["config"]["data"]["source"] == "synthetic"
primary = int(man["config"]["backtest"]["primary_cutoff"])

ss = getSampleStyleSheet()
NAVY = colors.HexColor("#1f3a5f")
T = ParagraphStyle("t", parent=ss["Title"], fontSize=22, leading=27, textColor=NAVY)
H1 = ParagraphStyle("h1", parent=ss["Heading1"], fontSize=15, leading=19, textColor=NAVY, spaceBefore=8, spaceAfter=5, keepWithNext=1)
H2 = ParagraphStyle("h2", parent=ss["Heading2"], fontSize=12, leading=15, textColor=NAVY, spaceBefore=6, spaceAfter=3, keepWithNext=1)
B = ParagraphStyle("b", parent=ss["BodyText"], fontSize=10, leading=14, spaceAfter=5)
S = ParagraphStyle("s", parent=B, fontSize=8.5, leading=11)
BL = ParagraphStyle("bl", parent=B, leftIndent=12, bulletIndent=2)
BOX = ParagraphStyle("box", parent=B, backColor=colors.HexColor("#fff3cd"), borderColor=colors.HexColor("#e0b100"),
                     borderWidth=0.6, borderPadding=5, spaceBefore=4, spaceAfter=8)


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


def tbl(rows, widths, head=True):
    t = Table([[p(str(c), S) for c in r] for r in rows], colWidths=widths, repeatRows=1 if head else 0)
    st = [("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#b0b8c4")), ("VALIGN", (0, 0), (-1, -1), "TOP"),
          ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3)]
    if head:
        st.append(("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#e8eef6")))
    t.setStyle(TableStyle(st))
    return t


def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 7.5)
    canvas.setFillColor(colors.grey)
    canvas.drawString(20 * mm, 10 * mm, f"{LAB_NAME} · {AUTHOR_NAME} · {AUTHOR_ORCID} · CC BY 4.0")
    canvas.drawRightString(190 * mm, 10 * mm, f"Project brief v{__version__} · page {doc.page}")
    canvas.restoreState()


s = []
# ---------------- cover ----------------
s += [Spacer(1, 30 * mm), p("Regional Opportunity Finder", T),
      p("Checked-number AI for finding the new products and industries that countries and Indian states can grow next", H2),
      Spacer(1, 6 * mm), p("<b>Main project brief</b>: everything about the idea, the method, the software, the "
                           "first results, the impact and the next steps, in plain language.", B), Spacer(1, 10 * mm),
      p(f"<b>{LAB_NAME}</b>"), p(f"<b>Author:</b> {AUTHOR_WITH_LAB}"), p(f"<b>ORCID:</b> {AUTHOR_ORCID}"),
      p("<b>Affiliations:</b> " + "; ".join(f"{i + 1}) {a}" for i, a in enumerate(AUTHOR_AFFILIATIONS))),
      p(f"<i>{AUTHOR_NOTE}</i>"), p(f"<i>{LAB_NOTE}</i>"), p(f"<b>Use of AI assistance:</b> {AI_ASSISTANCE}", S), Spacer(1, 6 * mm),
      p(f"Software version {__version__} · First written 29 October 2026, updated 24 December 2026 · Registered run <font name='Courier'>{RUN}</font>", S),
      p("Study plan: registered on OSF on 14 December 2026, https://doi.org/10.17605/OSF.IO/CSDQ5", S),
      p("Results: kept for good since 24 December 2026, https://doi.org/10.5281/zenodo.25602810 (GitHub release results-2026-12)", S),
      p(f"Demo run (made-up data) shown in section 7.3: <font name='Courier'>{man['run_id']}</font>", S),
      p("Licence: text CC BY 4.0; code AGPL-3.0-only or a commercial licence (COMMERCIAL.md). Versions 0.1.0 to 0.3.0 remain MIT.", S), PageBreak()]

# ---------------- 1 summary ----------------
s += [p("1. The project on one page", H1),
      p("<b>The question.</b> Every country, state and district asks: <i>what new business or industry can we grow here?</i> "
        "Today the answer comes from expensive consultants or from one classic economics formula called relatedness."),
      p("<b>The tool.</b> It reads free public data on what every place exports and employs, finds what each place is "
        "already good at, ranks the new products and industries it is most likely to become strong in next, and writes a plan "
        "for each: why it fits, the market size and growth, first steps, and how reliable the suggestion has been in the past. "
        "A web app lets anyone pick a place, see maps and charts, read the report, and ask questions in their own words."),
      p("<b>The rule that makes it trustworthy.</b> The AI may not invent numbers. Exact code computes every number; a "
        "number checker rejects any AI text with a number that is not in the data (it compares the digits, not the unit); every fact carries a SHA-256 "
        "fingerprint; every AI prompt and answer is logged."),
      p("<b>The proof.</b> A history test: for every year from 2002 to the latest data, pretend it is 'today', predict, and "
        "check against what really happened. Six methods compete on the same data. The main test year (2015; India: "
        "census 2005 to 2013) and all statistics were registered on OSF before the outcomes of those years were opened."),
      p(f"<b>Status today.</b> The registered test finished on 19 December 2026: {answer_sentence(facts)}. Machine learning beat the "
        "classic formula for country exports and for Indian talukas. The two AI models did not beat machine learning in any data group "
        f"that could be judged. Section 7 has the numbers. {TESTS} automatic tests pass."),
      p("<b>Safety.</b> Weapons and explosives are never recommended (but logged, so nothing is secretly hidden); risky "
        "or controlled goods are shown at their true rank with a warning; the science itself is never changed."),
      p("<b>What is new.</b> To our knowledge no published study combines: an AI limited to checked numbers; a rolling "
        "2002 to latest-year history test against relatedness and strong machine learning; countries and Indian states "
        "together; hidden names so the AI cannot 'remember' history; and full fingerprinting with preregistration. "
        "A deeper prior-art search is planned before submission."), PageBreak()]

# ---------------- 2 background ----------------
s += [p("2. What already exists and the gap", H1),
      tbl([["Area", "What exists", "What is missing"],
           ["Economic complexity", "Product space and relatedness (Hidalgo et al. 2007), ECI/PCI (Hidalgo & Hausmann 2009), Harvard Growth Lab Atlas",
            "Indices and maps, not checked written plans; rarely tested year by year"],
           ["Machine learning for diversification", "Tacchella et al. 2021 and later work show ML beats the relatedness formula",
            "Not combined with language models; mostly country level only"],
           ["AI for finance and numbers", "Benchmarks show language models make number mistakes on tables and financial tasks (FAITH, XFinBench, TableBench)",
            "Shows the problem; no fix tested for regional planning"],
           ["Commercial AI business tools", "Many closed products", "No public proof that numbers are right"]],
          [38 * mm, 70 * mm, 62 * mm]),
      Spacer(1, 4),
      p("<b>The gap we fill:</b> an open, checked, preregistered test of whether a language model that may only use computed "
        "facts adds anything over the best existing methods, plus a usable tool for countries and Indian states."),
      p("2.1 Research questions and hypotheses", H2),
      *bl(["<b>H1</b>: gradient boosting (B) beats the classic relatedness formula (A) in AUC at 2015.",
           "<b>H2</b>: the AI with checked numbers (C) beats gradient boosting (B), tested separately for each of the two models.",
           "<b>H3</b>: C beats A.",
           "Two-sided tests, Holm correction, alpha 0.05; a hypothesis is supported only if the corrected p is below 0.05 and the difference is positive.",
           "Secondary: average precision and top-10 hit rate; all cutoff years pooled; leaderboard per year."]), PageBreak()]

# ---------------- 3 data & method ----------------
s += [p("3. Data", H1),
      tbl([["Group", "Source (free)", "Places", "Activities", "Years"],
           ["exports_country", "CEPII BACI HS92 world trade", "226 countries", "1,241 HS4 products", "2000 to 2024"],
           ["employment_state / _district / _taluka", "India's Economic Census (MoSPI) via SHRUG v2 (Development Data Lab); licence CC BY-NC-SA 4.0", "35 states, 628 districts, 5,881 talukas (2011 borders)", "90 industry groups (SHRIC), jobs", "census 1990, 1998, 2005, 2013"],
           ["employment_country", "ILOSTAT (ILO), jobs by industry; licence CC BY 4.0", "35 countries with every year", "89 ISIC Rev.4 2-digit industries", "2008 to 2020"],
           ["exports_state (lists only, not tested)", "DGCI&S exports by state of origin", "36 states and union territories", "1,236 HS4 products", "financial years 2017-18 to 2025-26"]],
          [36 * mm, 50 * mm, 29 * mm, 30 * mm, 25 * mm]),
      p("All sources are public and free; no personal data and no human participants. Every input file is fingerprinted.", S),
      p("Found after the registered test: in the ILOSTAT table, Iran's jobs for 2008 to 2012 carry the codes of an older industry list. No registered answer changes (docs/DATA_BREAKS.md).", S),
      p("4. Method in plain words", H1),
      tbl([["Term", "Plain meaning", "Exact definition"],
           ["RCA (strength)", "Is this place unusually good at this activity?", "(place share of the activity) / (world share of the activity); 1 or more = strong; averaged over 3 years (Indian census: the census year alone)"],
           ["Candidate", "Something the place does not do well yet", "average RCA below 0.5 at the cutoff year"],
           ["Success", "It became strong", "average RCA of 1 or more in the last two years of the 5-year window (Indian census: in the next census)"],
           ["Proximity", "How often two activities go together", "places strong in both / max(places strong in each)"],
           ["Relatedness density", "How close the activity is to what the place already does well", "weighted share of related activities the place is strong in (0 to 1)"],
           ["ECI / PCI", "How complex a place / an activity is", "second eigenvector method, standardised"]],
          [30 * mm, 60 * mm, 80 * mm]),
      p("4.1 The six methods in the benchmark", H2),
      tbl([["Code", "Method", "Role"],
           ["R", "Random order", "Floor: everything must beat it"],
           ["A", "Relatedness density (classic formula)", "Confirmatory"],
           ["B1", "Logistic regression", "Reference"],
           ["B2", "Random forest", "Reference"],
           ["B", "Gradient boosting on 10 features; at each 'today' year it picks the best of four settings using past years only (safe self-tuning)", "Confirmatory"],
           ["C", "Language model re-ranks the top 25 of B using only computed facts, names hidden, random order. Run separately with two free models from different makers: Qwen2.5 7B and Llama 3.1 8B", "Confirmatory (each model)"]],
          [14 * mm, 110 * mm, 46 * mm]),
      p("4.2 Guards against cheating and mistakes", H2),
      *bl(["<b>No look-ahead:</b> models are trained only on past years whose outcome was already known; enforced by code and by a test.",
           "<b>Hidden names:</b> in the history test the language model sees codes, not names, so it cannot use what it remembers about real history.",
           "<b>Number checker:</b> any AI text with a number not in the facts is rejected, retried once, then replaced by a template built from the facts.",
           "<b>Fallbacks are logged:</b> if the model fails, method B's order is used and the failure is written to the audit file.",
           "<b>Deterministic:</b> fixed seeds, temperature 0, pinned package versions, Dockerfile.",
           "<b>Known-answer checks (lesson from the author's earlier study, Patel 2026):</b> before any result is read, each method "
           "must find a planted pattern, fall to chance on shuffled outcomes, not give flat scores, and (for the AI) pick an "
           "obvious best answer in made-up tasks. A method that fails is reported as uninformative, never quietly replaced."])]

# ---------------- 5 stats & trust ----------------
s += [p("5. History test and statistics", H1),
      p("For each cutoff year t from 2002 to the latest year with a known outcome: features use only years up to t; the "
        "outcome uses years t+4 to t+5 (shorter for the most recent years). For every place we compute AUC (0.5 = guessing, "
        "1 = perfect), average precision, and the share of its top 10 that came true. Methods are compared place by place: "
        "mean difference, 95% bootstrap interval (10,000 resamples), Wilcoxon signed-rank p-value, Holm correction."),
      p("6. Trust and reproducibility (everything saved)", H1),
      tbl([["What", "Where", "Why it matters"],
           ["Run manifest", "manifest.json", "Author, config + SHA-256, code SHA-256, inputs/outputs with SHA-256, package versions, stages, warnings"],
           ["Checksums", "SHA256SUMS.txt", "Proves no file changed after the run; 'python -m rof verify' re-checks"],
           ["Fact fingerprints", "forecast/opportunities.csv (fact_sha256)", "Each suggestion's numbers can be traced and verified"],
           ["AI log", "logs/llm_calls.jsonl", "Every prompt and answer with fingerprints"],
           ["AI audit", "backtest/llm_rerank_audit_*.jsonl, reports/plan_audit.csv", "Shows when the AI was used, when it failed, what the checker rejected"],
           ["Automatic tests", "tests/", "RCA, proximity, density, ECI sign, hashing, number checker, no leakage, determinism, AI paths"],
           ["Reader guides", "READ_ME_FIRST.html, DATA_DICTIONARY.md", "Results at a glance with test verdicts; every column of every table explained"],
           ["Run history", "outputs/run_history.jsonl, COMPARISON_WITH_PREVIOUS_RUN.md", "Every run logged and compared with the last: what changed, how scores moved, what to look at"],
           ["Safety logs", "forecast/safety_exclusions_log.csv, forecast/safety_warnings_log.csv, safety_policy_used.yaml", "Shows every item held back or warned about, and the exact policy used"],
           ["Known-answer checks", "checks/known_answer_checks.md", "Proves each method can find a known answer and falls to chance when there is none"],
           ["Preregistration", "prereg/OSF_preregistration.md", "Methods fixed before seeing real results"]],
          [32 * mm, 58 * mm, 80 * mm]), PageBreak()]

# ---------------- 7 demo results ----------------
s += [p("7. Results", H1),
      p("7.1 The registered test (19 December 2026)", H2),
      p("The rule was fixed in public before the test: a comparison is <b>supported</b> when the difference is positive and the p-value "
        "after Holm's correction is below 0.05. <b>Uninformative</b> means that a known-answer check of one of the two methods failed in "
        "that data group, so the numbers give no answer."),
      tbl(fact_rows(facts), [62 * mm, 108 * mm]), Spacer(1, 4),
      p("A second program, written from the text of the plan without the study's code, calculated the whole test again from the data tables up: "
        "626,324 candidates of the main years, the scores of all methods and all 25 comparisons. Everything agrees (REPRODUCE.md, step 4a)."),
      KeepTogether([img("results_hypotheses.png", 150),
                    p("Every comparison that has a number, with its 95% range. India numbers: CC BY-NC-SA 4.0 (source: SHRUG v2). The "
                      "full report is docs/RESULTS.pdf.", S)]),
      KeepTogether([img("results_years_exports_country.png", 150),
                    p("Country exports: the score of every method for each 'today' year. The AI models were tested in the registered "
                      "main year only.", S)]),
      p("7.2 The practice run before registration (2 November 2026)", H2),
      p("Only early 'today' years were tested (countries 2002 to 2009; India census 1990 and 1998), so the years of the registered test "
        "stayed unseen. All 43 known-answer checks passed (the first version of the run showed two weak checks and a comparison bug, fixed "
        "and disclosed). Countries (230): machine learning beat the classic formula by +0.057 AUC (0.73 against 0.67). India (35 states, "
        "631 districts, 5,907 talukas): no clear difference between the two (talukas 0.66 and 0.66, districts 0.62 and 0.61, states 0.53 "
        "and 0.56; 0.5 is chance). These numbers are exploratory. Run 20261102T171906Z_real_7bd75ae9, 2,712 files verified; all of them "
        "are on GitHub, branch exploratory-run.", BOX),
      p("7.3 Demo run (synthetic data, software test)", H2)]
if synthetic:
    s.append(p("<b>DEMO DATA.</b> These numbers come from synthetic data made by the software to test itself. They show "
               "that the whole pipeline works and that the methods behave sensibly. They say <b>nothing</b> about real "
               "places, and method C was not run because no language model is connected in the build environment.", BOX))
prim = res[res["cutoff"] == primary].groupby(["group", "method"])[["auc", "ap", "p_at_10"]].mean().reset_index()
rows = [["Group", "Method", "AUC", "Avg precision", "Top-10 hit rate"]]
for _, r in prim.iterrows():
    rows.append([r["group"], label(r["method"]), f"{r['auc']:.3f}", f"{r['ap']:.3f}", f"{r['p_at_10']:.3f}"])
s += [p(f"Average over places, main year {primary}:"), tbl(rows, [36 * mm, 50 * mm, 24 * mm, 30 * mm, 30 * mm])]
c = cmp_[(cmp_["analysis"] == "primary") & (cmp_["metric"] == "auc")]
if len(c):
    rows = [["Group", "Comparison", "Places", "AUC difference (95% CI)", "p (Holm)"]]
    for _, r in c.iterrows():
        rows.append([r["group"], f"{r['method_b']} minus {r['method_a']}", int(r["n_places"]),
                     f"{r['mean_diff']:+.3f} ({r['ci_low']:+.3f} to {r['ci_high']:+.3f})", f"{r['p_holm']:.4f}"])
    s += [Spacer(1, 4), p("Preregistered paired tests (AUC):"), tbl(rows, [36 * mm, 44 * mm, 18 * mm, 46 * mm, 26 * mm])]
s.append(p("<b>AI path check (build test of v0.1.0, 28 Oct 2026).</b> Method C and the AI-written plans were run end to end with a "
           "stand-in server that imitates a model (tests/mock_ollama.py; it is not a language model, so its scores are not "
           "results). 809 AI calls were logged with fingerprints; 485 of 486 AI-written plans passed the number checker and "
           "the one that failed was replaced by the checked template; all 366 file fingerprints verified. The registered test used "
           "the two real models (section 7.1)."))
fig = run_dir / "reports/figures/history_exports_country.png"
if fig.exists():
    s += [Spacer(1, 4), KeepTogether([p("Score by 'today' year, exports of countries (demo):", S), Image(str(fig), width=170 * mm, height=61 * mm)])]
s.append(PageBreak())

# ---------------- 8 software ----------------
s += [p("8. The software", H1),
      tbl([["Step", "What happens", "Code"],
           ["1 Data", "Load BACI and state/employment CSVs into one checked table; fingerprint inputs", "rof/data/, rof/schema.py"],
           ["2 Maths", "RCA, proximity, density, ECI/PCI for every year", "rof/complexity.py, rof/features.py"],
           ["3 Methods", "Six methods score every candidate", "rof/methods/"],
           ["4 History test", "Every cutoff year, every method, every place", "rof/backtest.py"],
           ["5 Statistics", "Bootstrap, Wilcoxon, Holm", "rof/stats.py"],
           ["6 Forecast", "Top 10 opportunities per place from the latest data, with fingerprints; safety policy applied (level 1 held back and logged, level 2 warned)", "rof/opportunities.py, rof/safety.py"],
           ["7 Reports", "World, continent, country and Indian state reports with plans and charts", "rof/reports.py"],
           ["8 Web app", "Overview map, opportunities, report, Ask anything chat, benchmark, fingerprints", "app/streamlit_app.py"],
           ["9 Manifest", "Manifest, checksums, logs", "rof/hashing.py, rof/verify.py"]],
          [26 * mm, 92 * mm, 52 * mm]),
      p("8.1 How to run it", H2),
      *bl(["Install Python 3.11 or newer. Unzip the project.",
           "Mac/Linux: <font name='Courier'>bash run_demo.sh</font> then <font name='Courier'>bash run_app.sh</font>. Windows: double-click run_demo.bat then run_app.bat.",
           "Free local AI: install Ollama, run <font name='Courier'>ollama pull qwen2.5:7b-instruct</font> and <font name='Courier'>ollama pull llama3.1:8b</font>, set <font name='Courier'>llm.provider: ollama</font> in config.yaml.",
           "Or any API: set provider openai_compatible, base_url, model, and your key in the environment variable ROF_API_KEY.",
           "Registered study: the steps are in REPRODUCE.md, step 4 (settings file config_confirmatory.yaml)."]),
      PageBreak()]

# ---------------- 9 impact ----------------
s += [p("9. Impact: facts only", H1), img("key_numbers.png"),
      p("The table with every fact is in section 7.1. An AUC of 0.76 means: take one product a country later became strong in and one it "
        "did not; the method ranks the right one higher about 76 times in 100. Guessing gives 50. It is a ranking score, not a success rate."),
      p("<b>What it will not do:</b> promise success, replace local knowledge or politics, or hide weak results. The AI method did not beat "
        "machine learning, and this is reported in full."),
      p("The web app, Opportunities tab (demo data):", S), img("app_opportunities.png"),
      p("9.1 Authorship", H2),
      *bl(["Sole author; every file carries the author's name and ORCID.",
           "The author designed the study and made every key decision. An AI assistant helped write code and drafts.",
           "Public record: plan registered on OSF (14 December 2026), registered run (19 December 2026), report of every result, good or bad (21 December 2026)."]),
      p("10. Limits and ethics", H1),
      *bl(["RCA measures relative strength, not size or wages. Trade data record where goods leave from, not always where they are made.",
           "State data cover fewer years and definitions can change.",
           "Past patterns can break (pandemics, wars, policy shocks).",
           "The number checker does not test units: in the registered run most AI-written plans about jobs put a money sign on a number of jobs. "
           "No test and no ranking depends on these texts.",
           "The tool is a first screen for people, not an automatic decision maker. It must not be used to plan harm to people."])]

# ---------------- 10.1 safety ----------------
xl = run_dir / "forecast/safety_exclusions_log.csv"
xn = pd.read_csv(xl) if xl.exists() else pd.DataFrame(columns=["would_be_in_top_n"])
opp = pd.read_csv(run_dir / "forecast/opportunities.csv")
n_warn = int((opp.get("safety_level", pd.Series(dtype=int)) == 2).sum())
s += [p("10.1 Safety and harm policy", H2),
      p("<b>One rule:</b> hold back only what a public growth tool must never promote, show everything else at its true rank "
        "with a warning when it carries risk, and never hide anything from the science."),
      tbl([["Level", "What it covers", "What the user sees"],
           ["1. Not recommended", "Arms and ammunition (HS 93), armoured fighting vehicles (HS 8710), explosives and detonators (HS 3601 to 3603)",
            "Never shown as an opportunity; logged with its score and the rank it would have had"],
           ["2. Shown with a warning", "Radioactive materials, hazardous chemicals, tobacco, pollution-heavy activities (author's own list)",
            "Shown at its true rank with a warning label and its source"],
           ["3. Shown normally", "Everything else", "Shown at its true rank"]],
          [34 * mm, 80 * mm, 56 * mm]),
      *bl(["The history test and every preregistered statistic use all products and industries; the policy only changes what is shown.",
           "The warning is added by code after the AI text is checked, so the AI cannot drop it.",
           "No personal data; no technical information about making any weapon, pathogen or toxin.",
           f"In this {'demo ' if synthetic else ''}run: {len(xn)} level 1 candidates held back across all places "
           f"({int(xn['would_be_in_top_n'].astype(bool).sum()) if len(xn) else 0} would have been in a top 10); "
           f"{n_warn} shown opportunities carry a warning." + (" Demo runs use made-up demo codes to test these paths." if synthetic else "")]),
      PageBreak()]

# ---------------- 11 decisions & roadmap ----------------
s += [p("11. Decisions made by the author", H1),
      tbl([["Decision", "Choice"],
           ["Scope of Study 1", "Regions and governments (small business assistant = Study 2)"],
           ["Places", "Countries plus Indian states"],
           ["What counts as an opportunity", "Both: new strong export products and new local industries by jobs"],
           ["Years", "All years, 2000 to 2026 (rolling test to the latest available data; 2015 preregistered as main year)"],
           ["Output", "Ranked list plus a short checked plan for each place"],
           ["Licence", "Code AGPL-3.0-only or commercial licence (v0.1.0 to v0.3.0 remain MIT); CC BY 4.0 for documents and data"],
           ["Web app", "Visual, with an Ask anything chat box"],
           ["AI models for method C", "Two free models from different makers: Qwen2.5 7B and Llama 3.1 8B"],
           ["Getting more accurate", "Safe self-tuning on past years only, plus a run history; never tuned on the test results"],
           ["Safety policy", "Weapons and explosives never recommended but logged; risky goods shown at true rank with a warning; scores never changed"],
           ["Known-answer checks", "Adopted from the author's earlier preregistered study: every method must pass a known-answer test; failures reported, never replaced"],
           ["Before registration", "One exploratory run on real data, early years only, disclosed in the preregistration"],
           ["Where the registered run was made", "GitHub's free machines without a GPU, with the registered models unchanged"],
           ["India data", "Economic Census via SHRUG: states, districts and talukas"]],
          [55 * mm, 115 * mm]),
      p("12. Next steps", H1),
      tbl([["Step", "What", "Who"],
           ["1", "Done 14 December 2026: every open item in the plan fixed by the author", "Author"],
           ["2", "Done 14 December 2026: registered on OSF, doi.org/10.17605/OSF.IO/CSDQ5", "Author"],
           ["3", "Done 19 December 2026: the registered study, with the two models in Ollama (docs/RESULTS.md)", "Author, with the software"],
           ["4", "Robustness checks of the plan, section 4.5 (docs/ROBUSTNESS.md): done 24 December 2026. All results kept for good the same day: doi.org/10.5281/zenodo.25602810", "Author, with the software"],
           ["5", "Deeper prior-art search; write the paper with the table of deviations", "Author"],
           ["6", "Preprint, then journal submission", "Author"],
           ["7", "Study 2: checked-number assistant for small businesses", "Author"]],
          [12 * mm, 120 * mm, 38 * mm]),
      p("13. How to cite", H1), p(re.sub(r"\*(.+?)\*", r"<i>\1</i>", how_to_cite(__version__))), p(f"<b>Use of AI assistance:</b> {AI_ASSISTANCE}", S),
      p("References", H2),
      *bl(["Balassa, B. (1965). Trade liberalisation and revealed comparative advantage. The Manchester School.",
           "Hidalgo, C. A., Klinger, B., Barabási, A.-L., & Hausmann, R. (2007). The product space conditions the development of nations. Science.",
           "Hidalgo, C. A., & Hausmann, R. (2009). The building blocks of economic complexity. PNAS.",
           "Tacchella, A., Zaccaria, A., Miccheli, M., & Pietronero, L. (2021). Relatedness in the era of machine learning. arXiv:2103.06017.",
           "Gaulier, G., & Zignago, S. (2010). BACI: International trade database at the product-level. CEPII Working Paper 2010-23.",
           "Asher, S., Lunt, T., Matsuura, R., & Novosad, P. (2021). Development research at high geographic resolution: an analysis of night-lights, firms, and poverty in India using the SHRUG open data platform. The World Bank Economic Review, 35(4), 845-871.",
           "Patel, K. S. (2026). Structured, score-like input conditioning for full-ensemble AI music generation: a preregistered computational study. Preprint v1; preregistration doi:10.17605/OSF.IO/AMBGF.",
           "Chen, W., Ma, X., Wang, X., & Cohen, W. W. (2023). Program of thoughts prompting: Disentangling computation from reasoning for numerical reasoning tasks. Transactions on Machine Learning Research. arXiv:2211.12588.",
           "Zhang, M., Fu, J., Warrier, T., Wang, Y., Tan, T., & Huang, K.-W. (2025). FAITH: A framework for assessing intrinsic tabular hallucinations in finance. arXiv:2508.05201.",
           "Zhang, Z., Cao, Y., & Liao, L. (2025). XFinBench: Benchmarking LLMs in complex financial problem solving and reasoning. Findings of the ACL 2025. arXiv:2508.15861.",
           "Wu, X., et al. (2025). TableBench: A comprehensive and complex benchmark for table question answering. AAAI 2025. arXiv:2408.09174."])]

SimpleDocTemplate(str(out), pagesize=A4, leftMargin=20 * mm, rightMargin=20 * mm, topMargin=18 * mm, bottomMargin=18 * mm,
                  title="Regional Opportunity Finder: main project brief", author=AUTHOR_NAME).build(s, onFirstPage=footer, onLaterPages=footer)
print(out)
