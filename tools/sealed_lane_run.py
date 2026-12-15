# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""Runs the registered pipeline exactly like `python -m rof run ...` for one lane job of the sealed run, and writes
one line to the file named by ROF_LANE_ERRORS for every AI call of this lane that failed (for example a time-out).
The workflow uses the count to know whether a full pass answered every task the lane owns. With
ROF_LANE_STOP_AFTER_FAILS=n the job ends (exit code 75) when n calls failed in a row, because then the AI server of
that machine has stopped answering. Nothing else changes: same code, prompts, settings and answers.

    python tools/sealed_lane_run.py run --config config_confirmatory.yaml --out shard_runs
"""
from __future__ import annotations

import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from rof import llm_client  # noqa: E402

_ask = llm_client.LLMClient._ask
_failed_in_a_row = 0
STOP_AFTER = int(os.environ.get("ROF_LANE_STOP_AFTER_FAILS", "0"))   # 0 = never stop early
EXIT_AI_SERVER_DOWN = 75


def _ask_and_count_failures(self, system, user, json_mode):
    global _failed_in_a_row
    try:
        text = _ask(self, system, user, json_mode)
        _failed_in_a_row = 0
        return text
    except Exception as e:
        _failed_in_a_row += 1
        path = os.environ.get("ROF_LANE_ERRORS")
        if path:
            # what the server answered (for example why Ollama could not load the model), when there was an answer
            body = getattr(getattr(e.__context__, "response", None), "text", "") or ""
            with open(path, "a") as f:
                f.write(json.dumps({"utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                                    "model": self.model, "json_mode": bool(json_mode),
                                    "error": f"{type(e).__name__}: {e}"[:400], "body": body[:300]}) + "\n")
        if STOP_AFTER and _failed_in_a_row >= STOP_AFTER:
            # the AI server of this machine stopped answering: end the job now (the answers so far are kept and the
            # lane goes on with a new job on another machine) instead of failing task after task
            print(f"sealed lane: {_failed_in_a_row} AI calls failed in a row, stopping this job", flush=True)
            raise SystemExit(EXIT_AI_SERVER_DOWN)
        raise


llm_client.LLMClient._ask = _ask_and_count_failures

if __name__ == "__main__":
    from rof.pipeline import main

    sys.argv = ["rof", *sys.argv[1:]]
    main()
