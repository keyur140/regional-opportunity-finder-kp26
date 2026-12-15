# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""Speed test of method C on the machine it runs on. Synthetic numbers only (no study data, no result).

    python tools/llm_cpu_bench.py qwen2.5:7b-instruct 6 [http://127.0.0.1:11434]

Times a few re-rank tasks of the real size (25 candidates, the real prompt) and, for one of them, shows the
token counts Ollama reports, so we can see that the prompt fits the model's context window (no cut-off).
"""
from __future__ import annotations

import json
import statistics
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
import requests

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from rof.llm_client import LLMClient  # noqa: E402
from rof.methods.llm_rank import rerank_place  # noqa: E402

model = sys.argv[1]
n = int(sys.argv[2]) if len(sys.argv) > 2 else 6
url = sys.argv[3] if len(sys.argv) > 3 else "http://127.0.0.1:11434"
c = LLMClient({"provider": "ollama", "model": model, "base_url": url, "temperature": 0, "seed": 20261028, "timeout_s": 3600})
seen = []
orig = c._ask
c._ask = lambda s, u, j: (seen.append((s, u, j)), orig(s, u, j))[1]
rng = np.random.default_rng(1)
times, ranked = [], []
for j in range(n):
    rows = pd.DataFrame({k: rng.random(60) for k in ["density", "rca_now", "rca_trend", "pci", "activity_growth", "ubiquity"]})
    t = time.time()
    _, a = rerank_place(c, rows, rng.random(60), 25, j, {"diversity": 50, "eci": 0.3})
    times.append(time.time() - t)
    ranked.append(a.get("n_ranked_by_model", 0))
    print(f"task {j}: {times[-1]:.1f} s, status {a['status']}, codes ranked by model {a.get('n_ranked_by_model')}", flush=True)
s, u, jm = seen[-1]
body = {"model": model, "stream": False, "format": "json", "options": {"temperature": 0, "seed": 20261028},
        "messages": [{"role": "system", "content": s}, {"role": "user", "content": u}]}
r = requests.post(f"{url}/api/chat", json=body, timeout=3600).json()
info = {k: r.get(k) for k in ["prompt_eval_count", "eval_count", "prompt_eval_duration", "eval_duration", "total_duration"]}
show = requests.post(f"{url}/api/show", json={"model": model}, timeout=60).json()
ctx = {k: v for k, v in (show.get("model_info") or {}).items() if k.endswith("context_length")}
out = {"model": model, "tasks": n, "seconds": [round(x, 1) for x in times],
       "median_s_after_first": round(statistics.median(times[1:] or times), 1), "codes_ranked": ranked,
       "prompt_chars": len(s) + len(u), "token_counts_last_task": info, "model_context_length": ctx,
       "parameters": show.get("parameters")}
print(json.dumps(out, indent=1))
Path("bench.json").write_text(json.dumps(out, indent=1))
