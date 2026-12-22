// Regional Opportunity Finder (Study 1) — KP26 Research Lab
// Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
// ORCID: https://orcid.org/0009-0008-5261-043X
// Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
//               Brunel University London, UK; (2) KP26 Research Lab, London, UK
// Note: Conducted independently; not an official Brunel University London project.
// License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
//
// Takes the screenshots used in the documents: the web app and the live page. Needs Node.js and Playwright
// (npm install playwright && npx playwright install chromium). Run it from the main folder.
//
// Web app (uses the newest run in outputs/runs: the demo run of this package, so every picture shows the DEMO banner):
//     streamlit run app/streamlit_app.py --server.headless true --server.port 8765
//     node tools/make_screenshots.js app docs/img
//
// Live page (build it first, then it is opened from a small local web server):
//     python tools/build_site.py --issue-dir live/practice/2026-Q4 --out site
//     node tools/make_screenshots.js live docs/img site
const fs = require("fs"), http = require("http"), path = require("path");
const { chromium } = require("playwright");

const TABS = [["Overview", "app_overview"], ["Opportunities", "app_opportunities"], ["Written report", "app_report"],
  ["Benchmark (history test)", "app_benchmark"], ["Trust & fingerprints", "app_trust"]];
const TYPES = { ".html": "text/html; charset=utf-8", ".json": "application/json", ".png": "image/png", ".pdf": "application/pdf" };

async function app(browser, out) {
  const pg = await browser.newPage({ viewport: { width: 1400, height: 900 } });
  await pg.goto("http://localhost:8765", { waitUntil: "networkidle" });
  await pg.waitForSelector("text=Overview", { timeout: 60000 });
  await pg.waitForTimeout(4000);
  for (const [name, file] of TABS) {
    await pg.getByRole("tab", { name }).click();
    await pg.waitForTimeout(3500);
    await pg.screenshot({ path: `${out}/${file}.png` });
    console.log(file);
  }
}

async function live(browser, out, site) {
  const root = path.resolve(site);
  const server = http.createServer((req, res) => {
    const file = path.join(root, decodeURIComponent(new URL(req.url, "http://x").pathname));
    fs.readFile(file, (err, body) => {
      res.writeHead(err ? 404 : 200, { "Content-Type": TYPES[path.extname(file)] || "application/octet-stream" });
      res.end(err ? "" : body);
    });
  });
  await new Promise((ok) => server.listen(0, "127.0.0.1", ok));
  const url = `http://127.0.0.1:${server.address().port}/index.html`;

  const page = async (options = {}, expert = false) => {
    const pg = await browser.newPage({ viewport: { width: 1100, height: 900 }, deviceScaleFactor: 2, ...options });
    pg.on("pageerror", (e) => { console.error("error on the page:", e.message); process.exitCode = 1; });
    await pg.goto(url, { waitUntil: "networkidle" });
    if (expert) await pg.click("#bExp");
    return pg;
  };
  const place = async (pg, tab, name) => {
    await pg.click(`#tabs button[data-k=${tab}]`);
    await pg.fill("#q", name);
    await pg.locator("#hits button").first().click();
    await pg.waitForSelector("#place:not([hidden])");
    await pg.addStyleTag({ content: "nav.top{position:static!important}" });     // the menu bar must not cover the picture
    await pg.waitForTimeout(300);
  };
  const shot = (pg, what, file) => (what ? pg.locator(what) : pg).screenshot({ path: `${out}/${file}.png` });

  await shot(await page({ viewport: { width: 1280, height: 900 } }), null, "live_home");
  let pg = await page();
  await place(pg, "c", "India");
  await shot(pg, "#place", "live_easy");
  // the track record is long: the picture shows it down to the end of the first question
  const clip = await pg.evaluate(() => {
    const t = document.querySelector("#track").getBoundingClientRect(), next = document.querySelectorAll("#track h4")[1].getBoundingClientRect();
    return { x: t.x + scrollX, y: t.y + scrollY, width: t.width, height: next.y - t.y - 6 };
  });
  await pg.screenshot({ path: `${out}/live_track_record.png`, clip, fullPage: true });
  await shot(pg, "#ledger", "live_ledger");
  pg = await page({}, true);
  await place(pg, "c", "India");
  await shot(pg, "#place", "live_country");
  pg = await page({}, true);
  await place(pg, "d", "Pune");
  await shot(pg, "#place", "live_district");
  await shot(await page({ viewport: { width: 390, height: 844 }, colorScheme: "dark" }), null, "live_phone_dark");
  console.log("live page: 7 pictures");
  server.close();
}

(async () => {
  const [what, out, site = "site"] = process.argv.slice(2);
  if (!["app", "live"].includes(what) || !out) { console.error("usage: node tools/make_screenshots.js app|live OUT_FOLDER [SITE_FOLDER]"); process.exit(2); }
  const browser = await chromium.launch({ args: ["--no-sandbox"] });
  try { await (what === "app" ? app(browser, out) : live(browser, out, site)); } finally { await browser.close(); }
})();
