@echo off
REM Regional Opportunity Finder (KP26 Research Lab) - Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent) (ORCID https://orcid.org/0009-0008-5261-043X)
cd /d "%~dp0"
python -m venv .venv
call .venv\Scripts\activate
pip install -r requirements.txt
set PYTHONHASHSEED=0
python -m pytest -q tests
python -m rof run
python -m rof verify
echo Done. Now run run_app.bat
pause
