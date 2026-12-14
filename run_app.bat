@echo off
REM Regional Opportunity Finder (KP26 Research Lab) - Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent) (ORCID https://orcid.org/0009-0008-5261-043X)
cd /d "%~dp0"
call .venv\Scripts\activate
streamlit run app\streamlit_app.py
