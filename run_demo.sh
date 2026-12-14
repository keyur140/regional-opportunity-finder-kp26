#!/usr/bin/env bash
# Regional Opportunity Finder (KP26 Research Lab) - Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent) (ORCID https://orcid.org/0009-0008-5261-043X)
set -e
cd "$(dirname "$0")"
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export PYTHONHASHSEED=0
python -m pytest -q tests
python -m rof run
python -m rof verify
echo "Done. Open the reports in outputs/runs/ (world.html) or run: bash run_app.sh"
