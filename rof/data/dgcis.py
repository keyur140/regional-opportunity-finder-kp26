# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""Loader for Indian exports by state of origin and HS 4-digit product (DGCI&S, Kolkata; free guest access).

    python -m rof.data.dgcis download      # data/raw/dgcis/FY<year>.json, one file per financial year
    python -m rof.data.dgcis               # data/raw/dgcis_state_exports.csv (long format)

Source: Directorate General of Commercial Intelligence and Statistics (DGCI&S), Ministry of Commerce and Industry,
Government of India: Foreign Trade Data Dissemination Portal, guest page "Export By State of Origin", report
"State Of Origin By Commodity", HS 4-digit, values in US$ (https://ftddp.dgciskol.gov.in/dgcis/guestindex.html).
These are the same DGCI&S figures shown on the NIRYAT portal. The year is the financial year (April to March),
labelled by its first calendar year (2023 = April 2023 to March 2024). Only complete financial years are used.

Use in the study (decided by the author, 14 December 2026): forward-looking opportunity lists for Indian states
only. The series starts in 2017-18 for this use, which is too short for the history test, so this group is never
part of any history test or hypothesis (config: data.forecast_only_groups).
Caveat from DGCI&S: the state of origin is the code the exporter writes on the shipping bill; DGCI&S does not check
it, and some exporters give the state where they bought the goods or where their office is. Rows with an
unspecified state are dropped.
"""
from __future__ import annotations

import datetime as dt
import json
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

import pandas as pd

BASE = "https://ftddp.dgciskol.gov.in/dgcis/"
UA = {"User-Agent": "regional-opportunity-finder data fetch"}
FIRST_FY = 2017

# DGCI&S state names (several spellings over the years) -> short code and readable name
STATES = {
    "ANDAMAN AND NICOBAR ISLANDS": ("IN-AN", "Andaman and Nicobar Islands"), "ANDAMAN & NICOBAR": ("IN-AN", "Andaman and Nicobar Islands"),
    "ANDHRA PRADESH": ("IN-AP", "Andhra Pradesh"), "ARUNACHAL PRADESH": ("IN-AR", "Arunachal Pradesh"), "ASSAM": ("IN-AS", "Assam"),
    "BIHAR": ("IN-BR", "Bihar"), "CHANDIGARH": ("IN-CH", "Chandigarh"), "CHHATTISGARH": ("IN-CT", "Chhattisgarh"),
    "CHATTISGARH": ("IN-CT", "Chhattisgarh"), "DADRA AND NAGAR HAVELI": ("IN-DH", "Dadra and Nagar Haveli and Daman and Diu"),
    "DADRA & NAGAR HAVELI": ("IN-DH", "Dadra and Nagar Haveli and Daman and Diu"),
    "DAMAN AND DIU": ("IN-DH", "Dadra and Nagar Haveli and Daman and Diu"), "DAMAN & DIU": ("IN-DH", "Dadra and Nagar Haveli and Daman and Diu"),
    "DADRA AND NAGAR HAVELI AND DAMAN AND DIU": ("IN-DH", "Dadra and Nagar Haveli and Daman and Diu"),
    "DADRA,NH,DAMAN,DIU": ("IN-DH", "Dadra and Nagar Haveli and Daman and Diu"),
    "DELHI": ("IN-DL", "Delhi"), "GOA": ("IN-GA", "Goa"), "GUJARAT": ("IN-GJ", "Gujarat"), "HARYANA": ("IN-HR", "Haryana"),
    "HIMACHAL PRADESH": ("IN-HP", "Himachal Pradesh"), "JAMMU AND KASHMIR": ("IN-JK", "Jammu and Kashmir"),
    "JAMMU & KASHMIR": ("IN-JK", "Jammu and Kashmir"), "LADAKH": ("IN-LA", "Ladakh"), "JHARKHAND": ("IN-JH", "Jharkhand"),
    "KARNATAKA": ("IN-KA", "Karnataka"), "KERALA": ("IN-KL", "Kerala"), "LAKSHADWEEP": ("IN-LD", "Lakshadweep"),
    "MADHYA PRADESH": ("IN-MP", "Madhya Pradesh"), "MAHARASHTRA": ("IN-MH", "Maharashtra"), "MANIPUR": ("IN-MN", "Manipur"),
    "MEGHALAYA": ("IN-ML", "Meghalaya"), "MIZORAM": ("IN-MZ", "Mizoram"), "NAGALAND": ("IN-NL", "Nagaland"),
    "ODISHA": ("IN-OR", "Odisha"), "ORISSA": ("IN-OR", "Odisha"), "PUDUCHERRY": ("IN-PY", "Puducherry"),
    "PONDICHERRY": ("IN-PY", "Puducherry"), "PUNJAB": ("IN-PB", "Punjab"), "RAJASTHAN": ("IN-RJ", "Rajasthan"),
    "SIKKIM": ("IN-SK", "Sikkim"), "TAMIL NADU": ("IN-TN", "Tamil Nadu"), "TELANGANA": ("IN-TG", "Telangana"),
    "TRIPURA": ("IN-TR", "Tripura"), "UTTAR PRADESH": ("IN-UP", "Uttar Pradesh"), "UTTARAKHAND": ("IN-UT", "Uttarakhand"),
    "UTTARANCHAL": ("IN-UT", "Uttarakhand"), "WEST BENGAL": ("IN-WB", "West Bengal"),
}
DROP = {"UNSPECIFIED", "ALL VALUE", ""}


def _post(path: str, params: dict, opener) -> dict:
    url = BASE + path + "?" + "&".join(f"{k}={urllib.parse.quote(str(v), safe='-')}" for k, v in params.items())
    for attempt in range(4):
        try:
            with opener.open(urllib.request.Request(url, data=b"", headers=UA, method="POST"), timeout=900) as r:
                return json.loads(r.read() or b"{}")
        except Exception as e:  # noqa: BLE001
            print(f"DGCI&S request failed ({e}); try {attempt + 1} of 4")
            time.sleep(5 * (attempt + 1))
    raise SystemExit(f"DGCI&S request failed: {path}")


def last_complete_fy(today: dt.date | None = None) -> int:
    t = today or dt.date.today()
    # a financial year ends in March; DGCI&S final monthly data appear a few months later, so allow until July
    return t.year - 2 if t.month <= 7 else t.year - 1


def download(folder: str | Path, first_fy: int = FIRST_FY, last_fy: int | None = None) -> list[Path]:
    import http.cookiejar

    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
    opener.open(urllib.request.Request(BASE + "guestindex.html", headers=UA), timeout=120).read()
    out = []
    for fy in range(first_fy, (last_fy or last_complete_fy()) + 1):
        p = {"datepicker": f"Apr-{fy}", "datepicker1": f"Mar-{fy + 1}", "commodities": "A", "countries": "A", "state": "A",
             "district": "undefined", "stated": "undefined", "ports": "undefined", "type": "2", "offset": "1",
             "noOfRecords": "100000", "digites": "4", "scrollDate": "undefined", "username": "undefined"}
        j = _post("gueststateoforiginsearch", p, opener)
        rows = j.get("searchlists") or []
        if j.get("result") != "success" or not rows:
            print(f"FY {fy}-{fy + 1}: no data, stopped")
            break
        if str(len(rows)) != str(j.get("TOTALRECORDS")):
            raise SystemExit(f"FY {fy}: got {len(rows)} rows of {j.get('TOTALRECORDS')}")
        dest = folder / f"FY{fy}.json"
        dest.write_text(json.dumps({"fy": fy, "columns": j.get("columns"), "rows": rows}), encoding="utf-8")
        print(f"FY {fy}-{fy + 1}: {len(rows)} rows")
        out.append(dest)
    return out


def build(folder: str | Path) -> pd.DataFrame:
    folder = Path(folder)
    frames = []
    for f in sorted(folder.glob("FY*.json")):
        j = json.loads(f.read_text(encoding="utf-8"))
        d = pd.DataFrame(j["rows"])
        d["fy"] = int(j["fy"])
        frames.append(d)
    if not frames:
        raise SystemExit(f"no DGCI&S files in {folder}; run: python -m rof.data.dgcis download")
    d = pd.concat(frames, ignore_index=True)
    d["STATE"] = d["STATE"].astype(str).str.strip().str.upper().map(lambda s: re.sub(r"\s+", " ", s))
    d = d[~d["STATE"].isin(DROP)]
    unknown = sorted(set(d["STATE"]) - set(STATES))
    if unknown:
        raise ValueError(f"DGCI&S: unknown state names {unknown}; add them to STATES")
    hs = d["HS_CODE"].astype(str).str.strip().str.zfill(4)
    names = d.assign(h=hs).groupby("h")["COMMODITY"].first().map(lambda t: re.sub(r"\s+", " ", str(t)).strip().capitalize()[:90])
    out = pd.DataFrame({
        "outcome": "exports", "place_level": "state", "place_id": d["STATE"].map(lambda s: STATES[s][0]),
        "place_name": d["STATE"].map(lambda s: STATES[s][1]), "parent_id": "IND", "continent": "Asia",
        "activity_id": "HS" + hs, "activity_name": hs.map(names), "year": d["fy"],
        "value": pd.to_numeric(d["DVALUE"], errors="coerce").fillna(0).clip(lower=0),
    })
    out = out.groupby([c for c in out.columns if c not in ("value", "activity_name")], as_index=False).agg(
        activity_name=("activity_name", "first"), value=("value", "sum"))
    return out.sort_values(["place_id", "year", "activity_id"]).reset_index(drop=True)


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[2]
    src = root / "data" / "raw" / "dgcis"
    if len(sys.argv) > 1 and sys.argv[1] == "download":
        download(src)
    else:
        df = build(src)
        out = root / "data" / "raw" / "dgcis_state_exports.csv"
        df.to_csv(out, index=False)
        print(out, df.shape, "states", df["place_id"].nunique(), "products", df["activity_id"].nunique(),
              "years", int(df["year"].min()), int(df["year"].max()))
