# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""Takes the web app screenshots used in the documents.

Start the app first:  streamlit run app/streamlit_app.py --server.headless true --server.port 8765
Then:                 pip install playwright && python tools/make_screenshots.py docs/img
Uses the newest run in outputs/runs (the demo run in this package, so every screenshot shows the DEMO banner).
"""
import sys
from playwright.sync_api import sync_playwright
out = sys.argv[1]
tabs = [("Overview", "app_overview"), ("Opportunities", "app_opportunities"), ("Written report", "app_report"),
        ("Benchmark (history test)", "app_benchmark"), ("Trust & fingerprints", "app_trust")]
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", args=["--no-sandbox"])
    pg = b.new_page(viewport={"width": 1400, "height": 900}, device_scale_factor=1)
    pg.goto("http://localhost:8765", wait_until="networkidle")
    pg.wait_for_selector("text=Overview", timeout=60000)
    pg.wait_for_timeout(4000)
    # pick a country for a richer view
    for name, fn in tabs:
        pg.get_by_role("tab", name=name).click()
        pg.wait_for_timeout(3500)
        pg.screenshot(path=f"{out}/{fn}.png")
        print(fn)
    b.close()
