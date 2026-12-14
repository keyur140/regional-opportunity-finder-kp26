#!/usr/bin/env bash
# Regional Opportunity Finder (KP26 Research Lab) - Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent) (ORCID https://orcid.org/0009-0008-5261-043X)
cd "$(dirname "$0")"
source .venv/bin/activate 2>/dev/null || true
streamlit run app/streamlit_app.py
