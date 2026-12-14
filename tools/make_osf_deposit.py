# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""Collects the files to deposit on OSF into one folder, with a SHA-256 list.

    python tools/make_osf_deposit.py --out _deposit

The folder holds: the full package as one zip (the files tracked by git at the current commit), the plan draft,
the guide, impact and brief PDFs, the citation, licence and reproduce files, the fingerprint list of the package,
and the newest live issue with its world report. DEPOSIT_SHA256SUMS.txt lists the SHA-256 of every file in the folder.
Nothing is sent anywhere by this tool; tools/osf_upload.py does the upload.
"""
from __future__ import annotations

import argparse
import hashlib
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from rof import __version__  # noqa: E402

FILES = ["prereg/OSF_preregistration.md", "docs/GUIDE.pdf", "docs/impact-easy-language.pdf", "docs/Project_Brief.pdf",
         "CITATION.cff", "LICENSE", "LICENSE-DOCS.md", "NOTICE.md", "REPRODUCE.md", "SHA256SUMS.txt", "README.md",
         "config_confirmatory.yaml", "safety/safety_policy.yaml", "docs/DATA_SOURCES.md", "OSF_REGISTRATION.md"]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="_deposit")
    a = ap.parse_args()
    out = Path(a.out)
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    commit = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, check=True, capture_output=True, text=True).stdout.strip()
    name = f"regional-opportunity-finder-v{__version__}-{commit[:7]}"
    subprocess.run(["git", "archive", "--format=zip", f"--prefix={name}/", "-o", str(out.resolve() / f"{name}.zip"), "HEAD"], cwd=ROOT, check=True)
    for f in FILES:
        shutil.copy2(ROOT / f, out / Path(f).name)
    issues = sorted((ROOT / "live" / "issues").glob("*/")) or sorted((ROOT / "live" / "practice").glob("*/"))
    if issues:
        kind = issues[-1].parent.name
        shutil.copytree(issues[-1], out / f"live-{kind}-{issues[-1].name}")
    files = sorted(p for p in out.rglob("*") if p.is_file())
    (out / "DEPOSIT_SHA256SUMS.txt").write_text(
        "".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(out).as_posix()}\n" for p in files), encoding="utf-8")
    (out / "DEPOSIT_INFO.txt").write_text(f"version {__version__}\ngit commit {commit}\nfolder name {name}\n", encoding="utf-8")
    print(name)
    return 0


if __name__ == "__main__":
    sys.exit(main())
