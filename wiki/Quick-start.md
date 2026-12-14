# Quick start

You need Python 3.11 or newer.

```bash
python -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m pytest -q tests
python -m rof run            # full study on made-up DEMO data
python -m rof verify         # re-check every SHA-256
streamlit run app/streamlit_app.py
```

The demo uses synthetic data and shows a yellow DEMO banner. For real data see `README.md`, "Running the real study".
