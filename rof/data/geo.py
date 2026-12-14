# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""Country to continent mapping and Indian state list."""
from __future__ import annotations

_CONT = {"AF": "Africa", "AS": "Asia", "EU": "Europe", "NA": "North America", "SA": "South America", "OC": "Oceania"}

# Small fallback table for codes the pycountry_convert package does not know.
_FALLBACK = {"XKX": "Europe", "TLS": "Asia", "ESH": "Africa", "SXM": "North America", "ANT": "North America",
             "SCG": "Europe", "SUN": "Europe", "YUG": "Europe", "CSK": "Europe", "TWN": "Asia", "S19": "Asia"}

INDIAN_STATES = {
    "IN-AP": "Andhra Pradesh", "IN-AR": "Arunachal Pradesh", "IN-AS": "Assam", "IN-BR": "Bihar",
    "IN-CT": "Chhattisgarh", "IN-GA": "Goa", "IN-GJ": "Gujarat", "IN-HR": "Haryana", "IN-HP": "Himachal Pradesh",
    "IN-JH": "Jharkhand", "IN-KA": "Karnataka", "IN-KL": "Kerala", "IN-MP": "Madhya Pradesh", "IN-MH": "Maharashtra",
    "IN-MN": "Manipur", "IN-ML": "Meghalaya", "IN-MZ": "Mizoram", "IN-NL": "Nagaland", "IN-OR": "Odisha",
    "IN-PB": "Punjab", "IN-RJ": "Rajasthan", "IN-SK": "Sikkim", "IN-TN": "Tamil Nadu", "IN-TG": "Telangana",
    "IN-TR": "Tripura", "IN-UP": "Uttar Pradesh", "IN-UT": "Uttarakhand", "IN-WB": "West Bengal",
    "IN-DL": "Delhi", "IN-JK": "Jammu and Kashmir",
}


def continent_of(iso3: str) -> str:
    iso3 = str(iso3).upper()
    if iso3 in _FALLBACK:
        return _FALLBACK[iso3]
    try:
        import pycountry_convert as pc

        a2 = pc.country_alpha3_to_country_alpha2(iso3)
        return _CONT[pc.country_alpha2_to_continent_code(a2)]
    except Exception:
        return "Unknown"
