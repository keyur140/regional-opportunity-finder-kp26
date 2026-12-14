# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""SHA-256 fingerprints and run manifests, so every number can be traced and every run repeated."""
from __future__ import annotations

import datetime as _dt
import hashlib
import json
import platform
import subprocess
import sys
from pathlib import Path

import pandas as pd

from .authorship import author_dict

CHUNK = 1 << 20


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def sha256_text(s: str) -> str:
    return sha256_bytes(s.encode("utf-8"))


def sha256_file(path: str | Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while True:
            chunk = f.read(CHUNK)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()


def sha256_df(df: pd.DataFrame) -> str:
    """Order-independent fingerprint of a table: sort columns and rows, write canonical CSV, hash it."""
    cols = sorted(df.columns)
    d = df[cols].copy()
    d = d.sort_values(cols, kind="mergesort").reset_index(drop=True)
    return sha256_text(d.to_csv(index=False, float_format="%.10g", lineterminator="\n"))


def sha256_record(record: dict) -> str:
    """Fingerprint of one fact (a dict of values)."""
    return sha256_text(json.dumps(record, sort_keys=True, default=str))


def _git_commit() -> str | None:
    try:
        return subprocess.check_output(["git", "rev-parse", "HEAD"], stderr=subprocess.DEVNULL, text=True).strip()
    except Exception:
        return None


def _pkg_versions() -> dict:
    out = {}
    for name in ["numpy", "pandas", "scipy", "sklearn", "matplotlib", "yaml", "requests", "streamlit", "plotly"]:
        try:
            mod = __import__(name)
            out[name] = getattr(mod, "__version__", "unknown")
        except Exception:
            out[name] = None
    return out


class Manifest:
    """Collects everything about a run: config, inputs, outputs, environment, timings, warnings."""

    def __init__(self, run_id: str, config: dict, code_dir: str | Path):
        self.started = _dt.datetime.now(_dt.timezone.utc)
        self.data = {
            "run_id": run_id,
            **author_dict(),
            "started_utc": self.started.isoformat(),
            "config": config,
            "config_sha256": sha256_text(json.dumps(config, sort_keys=True, default=str)),
            "code_sha256": hash_tree(code_dir, patterns=("*.py", "*.yaml", "*.txt", "*.toml")),
            "environment": {
                "python": sys.version,
                "platform": platform.platform(),
                "packages": _pkg_versions(),
                "git_commit": _git_commit(),
            },
            "inputs": {},
            "outputs": {},
            "stages": [],
            "warnings": [],
        }

    def add_input(self, label: str, path: str | Path):
        p = Path(path)
        self.data["inputs"][label] = {"path": str(p), "sha256": sha256_file(p), "bytes": p.stat().st_size}

    def add_table(self, label: str, df: pd.DataFrame, kind: str = "outputs"):
        self.data[kind][label] = {"rows": int(len(df)), "sha256": sha256_df(df)}

    def add_output(self, label: str, path: str | Path):
        p = Path(path)
        self.data["outputs"][label] = {"path": str(p), "sha256": sha256_file(p), "bytes": p.stat().st_size}

    def stage(self, name: str, **info):
        self.data["stages"].append({"stage": name, "time_utc": _dt.datetime.now(_dt.timezone.utc).isoformat(), **info})

    def warn(self, msg: str):
        self.data["warnings"].append(msg)

    def write(self, path: str | Path):
        self.data["finished_utc"] = _dt.datetime.now(_dt.timezone.utc).isoformat()
        Path(path).write_text(json.dumps(self.data, indent=2, default=str))


def hash_tree(root: str | Path, patterns=("*",)) -> dict:
    root = Path(root)
    files = sorted({p for pat in patterns for p in root.rglob(pat) if p.is_file() and "outputs" not in p.parts
                    and "__pycache__" not in p.parts and ".venv" not in p.parts
                    and "data" not in p.relative_to(root).parts[:1]
                    and p.relative_to(root).as_posix() != "SHA256SUMS.txt"})
    per_file = {str(p.relative_to(root)): sha256_file(p) for p in files}
    combined = sha256_text(json.dumps(per_file, sort_keys=True))
    return {"combined": combined, "files": per_file}


def write_checksums(folder: str | Path, out_name: str = "SHA256SUMS.txt"):
    folder = Path(folder)
    lines = []
    for p in sorted(folder.rglob("*")):
        if p.is_file() and p.name != out_name:
            lines.append(f"{sha256_file(p)}  {p.relative_to(folder)}")
    (folder / out_name).write_text("\n".join(lines) + "\n")
    return folder / out_name
