# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""Refresh the release metadata before every new version.

Writes SHA256SUMS.txt (one SHA-256 per file in the package) and fills the
"Release facts" block of REPRODUCE.md (version, seeds, models, code fingerprint)
from the real files. Run:  python tools/make_release.py      Check only:  --check
"""
from __future__ import annotations

import hashlib
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
SKIP_DIRS = {".venv", "__pycache__", ".pytest_cache", ".git"}
SUMS = "SHA256SUMS.txt"
# the exact weights of the registered run (20261219T060431Z_real_7d8cc83b, manifest.json -> llm_models_used -> digest)
DIGESTS = {"qwen2.5:7b-instruct": "845dbda0ea48ed749caafd9e6037047aa19acfcfd82e704d7ca97d631a0b697e",
           "llama3.1:8b": "46e0c10c039e019119339687c3c1757cc81b9da49709a3b3924863ba87ca666e"}


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def package_files() -> list[Path]:
    out = []
    for p in ROOT.rglob("*"):
        rel = p.relative_to(ROOT).as_posix()
        # run folders carry their own SHA256SUMS.txt (checked by `python -m rof verify`); data/raw is the user's downloads
        if rel.startswith(("outputs/", "data/raw/")):
            continue
        if p.is_file() and not (set(p.relative_to(ROOT).parts) & SKIP_DIRS) and p.name != SUMS:
            out.append(p)
    return sorted(out, key=lambda q: q.relative_to(ROOT).as_posix())


def release_facts() -> str:
    sys.path.insert(0, str(ROOT))
    from rof import __version__
    from rof.hashing import hash_tree

    cfg = yaml.safe_load((ROOT / "config.yaml").read_text(encoding="utf-8"))
    code = hash_tree(ROOT, patterns=("*.py", "*.yaml", "*.txt", "*.toml"))["combined"]
    models = "\n".join(f"| `{m}` | `{DIGESTS[m]}` |" for m in cfg["llm"]["models"])
    return (
        "<!-- release-facts:start (written by tools/make_release.py; do not edit by hand) -->\n"
        f"| Fact | Value |\n|---|---|\n"
        f"| Software version | {__version__} |\n"
        f"| Master seed (`config.yaml` → `seed`) | {cfg['seed']} |\n"
        f"| LLM seed (`config.yaml` → `llm.seed`) | {cfg['llm']['seed']} |\n"
        f"| LLM temperature | {cfg['llm']['temperature']} |\n"
        f"| Python hash seed | `PYTHONHASHSEED=0` |\n"
        f"| Code fingerprint (SHA-256, same method as `manifest.json` → `code_sha256.combined`) | `{code}` |\n"
        f"| `config_confirmatory.yaml` SHA-256 (the registered settings) | `{sha256_file(ROOT / 'config_confirmatory.yaml')}` |\n"
        f"| `config.yaml` SHA-256 (the demo settings) | `{sha256_file(ROOT / 'config.yaml')}` |\n"
        f"| `requirements.txt` SHA-256 | `{sha256_file(ROOT / 'requirements.txt')}` |\n\n"
        f"| Open-weight model (Ollama tag) | Exact weights: Ollama digest in the registered run |\n|---|---|\n{models}\n"
        "<!-- release-facts:end -->"
    )


def main(check: bool) -> int:
    rep = ROOT / "REPRODUCE.md"
    text = rep.read_text(encoding="utf-8")
    new_text = re.sub(r"<!-- release-facts:start.*?<!-- release-facts:end -->", lambda _: release_facts(), text, flags=re.S)
    if check and new_text != text:
        print("REPRODUCE.md release facts are out of date. Run: python tools/make_release.py")
        return 1
    if not check:
        rep.write_text(new_text, encoding="utf-8")
    sums = "".join(f"{sha256_file(p)}  {p.relative_to(ROOT).as_posix()}\n" for p in package_files())
    old = (ROOT / SUMS).read_text(encoding="utf-8") if (ROOT / SUMS).exists() else ""
    if check:
        if sums != old:
            print(f"{SUMS} is out of date. Run: python tools/make_release.py")
            return 1
        print("Release metadata is up to date.")
        return 0
    (ROOT / SUMS).write_text(sums, encoding="utf-8")
    print(f"Wrote {SUMS} ({sums.count(chr(10))} files) and refreshed REPRODUCE.md.")
    return 0


if __name__ == "__main__":
    sys.exit(main("--check" in sys.argv))
