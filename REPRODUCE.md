# REPRODUCE: how to check or rebuild every result, with no need to contact the author

**KP26 Research Lab** · Regional Opportunity Finder
**Author:** KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent) · ORCID https://orcid.org/0009-0008-5261-043X
Affiliations: 1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; 2) KP26 Research Lab, London, UK. *Conducted independently; not an official Brunel University London project.*
Licence of this document: CC BY 4.0.

Everything you need is inside this package. Nothing is hidden, nothing is random without a fixed seed, and every file has a SHA-256 fingerprint.

## Release facts

<!-- release-facts:start (written by tools/make_release.py; do not edit by hand) -->
| Fact | Value |
|---|---|
| Software version | 0.5.0 |
| Master seed (`config.yaml` → `seed`) | 20261028 |
| LLM seed (`config.yaml` → `llm.seed`) | 20261028 |
| LLM temperature | 0 |
| Python hash seed | `PYTHONHASHSEED=0` |
| Code fingerprint (SHA-256, same method as `manifest.json` → `code_sha256.combined`) | `c0f58dfb36c84e194586e0b17deeb38dd4bce015caecf6d61f36d4c1b9e77877` |
| `config.yaml` SHA-256 | `4559e782c5e3e4f579699a798597858658868f48ed8de9a63acea37c71037727` |
| `requirements.txt` SHA-256 | `7f2c1857a07f8a055c2b140954fb3a17f5cdf373b815a33cdb9ed9026c3a3de7` |

| Open-weight model (Ollama tag) | Exact weights |
|---|---|
| `qwen2.5:7b-instruct` | recorded per run in `manifest.json` → `llm_models_used` → `digest` |
| `llama3.1:8b` | recorded per run in `manifest.json` → `llm_models_used` → `digest` |
<!-- release-facts:end -->

## Step 1. Check the package is exactly what was released

Mac or Linux, in this folder:

```bash
sha256sum -c SHA256SUMS.txt          # every line must say OK
```

`SHA256SUMS.txt` covers every file except the run folders in `outputs/runs/`. Each run folder has its own `SHA256SUMS.txt`; check it with `python -m rof verify --run-dir outputs/runs/<run id>`.

Windows (PowerShell): `Get-FileHash <file> -Algorithm SHA256` and compare with the line in `SHA256SUMS.txt`.

The SHA-256 of the whole zip is listed in the release's fingerprints file and on OSF.

## Step 2. Same software

You need Python 3.11, 3.12 or 3.13. Every package version is pinned in `requirements.txt`.

```bash
python -m venv .venv && source .venv/bin/activate     # Windows: .venv\Scripts\activate
pip install -r requirements.txt
export PYTHONHASHSEED=0                               # Windows: set PYTHONHASHSEED=0
python -m pytest -q tests                             # all tests must pass
```

Or with Docker: `docker build -t rof . && docker run -p 8501:8501 rof`.

## Step 3. Re-run the demo (about 5 minutes, no downloads)

```bash
python -m rof run                                     # synthetic demo data, fixed seeds
python -m rof verify                                  # re-checks every SHA-256 in the new run
```

The demo results must match the saved run in `outputs/runs/` byte for byte (same seeds, same data, same code). Compare `forecast/opportunities.csv` and `backtest/leaderboard_by_year.csv` with `cmp` or `fc /b`. The new run also writes `COMPARISON_WITH_PREVIOUS_RUN.md`, which lists any score that moved.

## Step 4. Re-run the real study

1. Download the data exactly as in `docs/DATA_SOURCES.md` into `data/raw/`. Check each file's SHA-256 against the frozen inputs listed in the fingerprints file / OSF registration.
2. In `config.yaml` set `data.source: real`.
3. Install [Ollama](https://ollama.com) and pull the two preregistered open-weight models:

   ```bash
   ollama pull qwen2.5:7b-instruct
   ollama pull llama3.1:8b
   ollama list                       # the ID column is the start of each model's digest
   ```

   Set `llm.provider: ollama`. Each run saves the full digest of the exact model weights in `manifest.json` (`llm_models_used` → `digest`). Compare it with the digest recorded in the registered run. A different digest means different weights, so say so when you report results.
4. `python -m rof run`, then `python -m rof verify`.

The language model runs at temperature 0 with a fixed seed, so it is as repeatable as the model allows. Small differences can still come from different hardware. Every prompt and answer is saved in the run folder, so the original answers can always be checked.

## Step 5. Check a saved run without re-running anything

```bash
python -m rof verify --run-dir outputs/runs/<run id>  # every file against its SHA-256
```

Each run folder holds `manifest.json` (config, code fingerprint, input and output hashes, package versions, model digests, seeds, timings), `SHA256SUMS.txt`, `config_used.yaml`, `logs/run.log` and `READ_ME_FIRST.html`.

## For the author: before each new version

```bash
python tools/make_release.py          # refreshes SHA256SUMS.txt and the Release facts above
python tools/make_release.py --check  # the test suite also runs this; it fails if anything is stale
```

Then update `version` and `date-released` in `CITATION.cff` (a test checks they match the software version).
