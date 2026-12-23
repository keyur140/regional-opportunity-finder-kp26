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
| Code fingerprint (SHA-256, same method as `manifest.json` → `code_sha256.combined`) | `e40f924bb1fac856a9e59e66703271b7b173de2d264a310ade943e6008e06ff2` |
| `config_confirmatory.yaml` SHA-256 (the registered settings) | `001b69259768fde478e027acd31610b9616ebb5699283f30023863d29dcec960` |
| `config.yaml` SHA-256 (the demo settings) | `4559e782c5e3e4f579699a798597858658868f48ed8de9a63acea37c71037727` |
| `requirements.txt` SHA-256 | `7f2c1857a07f8a055c2b140954fb3a17f5cdf373b815a33cdb9ed9026c3a3de7` |

| Open-weight model (Ollama tag) | Exact weights: Ollama digest in the registered run |
|---|---|
| `qwen2.5:7b-instruct` | `845dbda0ea48ed749caafd9e6037047aa19acfcfd82e704d7ca97d631a0b697e` |
| `llama3.1:8b` | `46e0c10c039e019119339687c3c1757cc81b9da49709a3b3924863ba87ca666e` |
<!-- release-facts:end -->

## Step 1. Check the package is exactly what was released

Mac or Linux, in this folder:

```bash
sha256sum -c SHA256SUMS.txt          # every line must say OK
```

`SHA256SUMS.txt` covers every file except the run folders in `outputs/runs/`. Each run folder has its own `SHA256SUMS.txt`; check it with `python -m rof verify --run-dir outputs/runs/<run id>`.

Windows (PowerShell): `Get-FileHash <file> -Algorithm SHA256` and compare with the line in `SHA256SUMS.txt`.

The SHA-256 of the whole zip of a release is in the file `DEPOSIT_SHA256SUMS.txt` on its [release page](https://github.com/keyur140/regional-opportunity-finder-kp26/releases).

## Step 2. Same software

You need Python 3.11, 3.12 or 3.13. Every package version is pinned in `requirements.txt`.

```bash
python -m venv .venv && source .venv/bin/activate     # Windows: .venv\Scripts\activate
pip install -r requirements.txt
export PYTHONHASHSEED=0                               # Windows: set PYTHONHASHSEED=0
python -m pytest -q tests                             # all tests must pass
```

Or with Docker: `docker build -t rof . && docker run -p 8501:8501 rof`.

## Step 3. Re-run the demo (8 to 12 minutes on a computer with 4 cores, no downloads)

```bash
python -m rof run                                     # synthetic demo data, fixed seeds
python -m rof verify                                  # re-checks every SHA-256 in the new run
```

The lists and scores must match the saved run in `outputs/runs/` byte for byte (same seeds, same data): compare `forecast/opportunities.csv`, `forecast/strengths.csv`, `backtest/leaderboard_by_year.csv` and `backtest/comparisons.csv` with `cmp` or `fc /b`. In `backtest/predictions_primary_*.csv` the raw scores of the random forest (B2) can differ after the 15th decimal, because its trees are added up in parallel; no rank or score changes. The new run also writes `COMPARISON_WITH_PREVIOUS_RUN.md`, which lists any score that moved.

## Step 4. Check or re-run the registered study

There are three ways, from quick to long.

**4a. Compute the registered answers again from the saved scores (minutes).** Branch `sealed-run-result` holds the files of the registered run.

```bash
git clone --depth 1 --branch sealed-run-result https://github.com/keyur140/regional-opportunity-finder-kp26.git sealed
(cd sealed && sha256sum -c --quiet --ignore-missing SHA256SUMS.txt)                   # silent when every file is unchanged
python tools/recheck_results.py --run sealed/20261219T060431Z_real_7d8cc83b           # a second calculation of all 25 comparisons
python tools/recheck_from_data.py --run sealed/20261219T060431Z_real_7d8cc83b --learn # the whole history test, from the data tables up
```

To read the registered run in the web app, copy its folder and start the app:

```bash
mkdir -p outputs/runs && cp -r sealed/20261219T060431Z_real_7d8cc83b outputs/runs/ && streamlit run app/streamlit_app.py
```

**4b. Run the whole study again with the saved AI answers (1 hour 28 minutes in the registered run, plus the downloads).** The file `llm_cache.jsonl` holds all saved answers of the two models (24,533 made before the final run, and 13 written plans that it asked again), so the long AI step is not repeated.

```bash
python tools/sealed_inputs.py fetch --dir inputs          # downloads the data and checks each file against live/SEALED_INPUTS_SHA256.txt
python tools/sealed_inputs.py install --dir inputs        # unpacks it into data/raw
ollama pull qwen2.5:7b-instruct && ollama pull llama3.1:8b
ROF_LLM_CACHE=sealed/llm_cache.jsonl python -m rof run --config config_confirmatory.yaml
python -m rof verify
```

The first command stops when a source has changed a file since the registered run. ILOSTAT adds rows to its table often (it did between 14 and 22 December 2026), so the file of the registered run is kept on branch `sealed-run-result` (`inputs/ilostat/`), and the command takes that one when the new download differs. The census table has a second way too: when Harvard Dataverse does not give the six census files, the command puts the table of the registered run together from that run's own files on branch `sealed-run-result`, and uses it only if its SHA-256 is the registered one. DGCI&S may revise its numbers (on 22 December 2026 they were unchanged). They only feed the lists for Indian state exports, which no test uses: add `--new-dgcis` to both `sealed_inputs.py` commands to go on with the new ones.

The trade data are version 202601 of BACI. CEPII keeps older versions under "Archives" on [its data page](https://www.cepii.fr/DATA_DOWNLOAD/baci/doc/baci_webpage.html). When a newer version has come out and the first command no longer finds `BACI_HS92_V202601.zip`, download the file there, put it into the folder `inputs` and start the command again.

Ollama must be running. A few written plans for the forward-looking lists may be asked again (13 in the registered run), because rounding can differ between machines. They are not part of any test.

**4c. Run everything again, with new AI answers (long).** Leave out `ROF_LLM_CACHE`. The registered run needed about 830 machine hours on 4-CPU machines without a GPU. Compare `ollama list` with the digests in the table above: a different digest means different weights, so say so when you report results.

The language model runs at temperature 0 with a fixed seed, so it is as repeatable as the model allows. Small differences can still come from different hardware. Every prompt and answer is saved, so the original answers can always be checked.

**The robustness checks (plan, section 4.5)** use the prepared data of the registered run. Branch `robustness-state` holds their work files and AI answers.

```bash
git clone --depth 1 --branch robustness-state https://github.com/keyur140/regional-opportunity-finder-kp26.git robust
python tools/robustness.py report --work robust/work --answers robust/answers --out check/tables --docs check/docs
```

**The look for jumps in the source data** (`docs/DATA_BREAKS.md`, not part of the plan) uses the saved scores and the ILOSTAT table of the registered run (branch `sealed-run-result`, step 4a).

```bash
python tools/data_breaks.py --run-files sealed --out check/breaks --docs check/docs
```

**The same short lists?** (`results/top5_overlap/`, not part of the plan) counts what the five best opportunities of two methods have in common. It takes about 90 seconds.

```bash
python tools/top5_overlap.py --run sealed/20261219T060431Z_real_7d8cc83b --out check/top5
```

**The practice run of 2 November 2026 (plan, section 2.2).** Branch `exploratory-run` holds its files and the program of that day, version 0.3.0.

```bash
git clone --depth 1 --branch exploratory-run https://github.com/keyur140/regional-opportunity-finder-kp26.git practice
python tools/recheck_exploratory.py --practice practice/20261102T171906Z_real_7bd75ae9 --registered sealed/20261219T060431Z_real_7d8cc83b
```

It takes a few seconds and compares every file with the list whose SHA-256 stands in the registered plan, and every score with the same score of the registered run (`sealed` is the clone of step 4a).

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
