# Regional Opportunity Finder (Study 1)
# Author: KEYUR SHAILESHKUMAR PATEL
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) Independent researcher
# Note: Conducted independently; not an official Brunel University London project.
# License: MIT (code), CC BY 4.0 (documents and data outputs). See LICENSE.
"""Single source of truth for author details used in every generated file."""

AUTHOR_NAME = "KEYUR SHAILESHKUMAR PATEL"
AUTHOR_GIVEN = "KEYUR SHAILESHKUMAR"
AUTHOR_FAMILY = "PATEL"
AUTHOR_ORCID = "https://orcid.org/0009-0008-5261-043X"
AUTHOR_AFFILIATIONS = [
    "MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK",
    "Independent researcher",
]
AUTHOR_NOTE = "Conducted independently; not an official Brunel University London project."
PROJECT_TITLE = "Regional Opportunity Finder: checked-number AI for finding new industries in countries and Indian states"
AI_ASSISTANCE = (
    "An AI assistant (Claude, by Anthropic) was used to help draft text, write and test code, and prepare "
    "documents. The research idea, the study design and every key decision were made by the author, who "
    "reviewed all outputs and takes full responsibility for the work."
)
LICENSE_CODE = "MIT"
LICENSE_DOCS = "CC BY 4.0"


def author_dict() -> dict:
    return {
        "author_name": AUTHOR_NAME,
        "author_orcid": AUTHOR_ORCID,
        "author_affiliations": AUTHOR_AFFILIATIONS,
        "author_note": AUTHOR_NOTE,
        "ai_assistance": AI_ASSISTANCE,
        "license_code": LICENSE_CODE,
        "license_docs_and_data": LICENSE_DOCS,
    }


def author_block_md() -> str:
    aff = "; ".join(f"{i + 1}) {a}" for i, a in enumerate(AUTHOR_AFFILIATIONS))
    return (
        f"**Author:** {AUTHOR_NAME}  \n"
        f"**ORCID:** {AUTHOR_ORCID}  \n"
        f"**Affiliations:** {aff}  \n"
        f"*{AUTHOR_NOTE}*  \n"
        f"*Use of AI assistance: {AI_ASSISTANCE}*"
    )


def how_to_cite(version: str, year: int = 2026) -> str:
    return (
        f"{AUTHOR_FAMILY}, {AUTHOR_GIVEN} ({year}). *{PROJECT_TITLE}* (Version {version}) "
        f"[Software]. ORCID: {AUTHOR_ORCID}"
    )
