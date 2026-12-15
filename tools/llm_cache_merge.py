# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""Merges AI-answer cache files (ROF_LLM_CACHE) from many shard jobs into one file.

    python tools/llm_cache_merge.py --out llm_cache.jsonl base.jsonl new1.jsonl new2.jsonl ...

Every task (key = SHA-256 of model, settings and prompt) must have exactly one answer. If two files hold different
answers for the same key, it stops with an error and changes nothing. The output is sorted by key, so the same
answers always give the same file (and the same SHA-256).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path


def read(p: Path):
    if not p.exists():
        return
    for line in p.read_text(encoding="utf-8").splitlines():
        try:
            r = json.loads(line)
            yield r["key"], r
        except Exception:
            continue          # a line cut off when a job was stopped by its time limit


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--out", required=True)
    ap.add_argument("files", nargs="+")
    a = ap.parse_args(argv)
    merged, conflicts = {}, []
    for f in a.files:
        for k, r in read(Path(f)):
            if k in merged and merged[k]["text"] != r["text"]:
                conflicts.append(k)
            merged.setdefault(k, {"key": k, "model": r.get("model"), "text": r["text"]})
    if conflicts:
        print(f"STOP: {len(conflicts)} task(s) have two different answers, for example {conflicts[0]}")
        return 1
    out = Path(a.out)
    out.write_text("".join(json.dumps(merged[k], ensure_ascii=False) + "\n" for k in sorted(merged)), encoding="utf-8")
    by = Counter(r["model"] for r in merged.values())
    print(f"{len(merged)} answers ({', '.join(f'{m}: {n}' for m, n in sorted(by.items()))}); "
          f"SHA-256 {hashlib.sha256(out.read_bytes()).hexdigest()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
