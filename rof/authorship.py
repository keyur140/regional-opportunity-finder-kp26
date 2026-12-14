# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""Single source of truth for author details used in every generated file."""

AUTHOR_NAME = "KEYUR SHAILESHKUMAR PATEL"
AUTHOR_GIVEN = "KEYUR SHAILESHKUMAR"
AUTHOR_FAMILY = "PATEL"
AUTHOR_ORCID = "https://orcid.org/0009-0008-5261-043X"
AUTHOR_AFFILIATIONS = [
    "MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK",
    "KP26 Research Lab, London, UK",
]
AUTHOR_NOTE = "Conducted independently; not an official Brunel University London project."
PROJECT_TITLE = "Regional Opportunity Finder: checked-number AI for finding new industries in countries and Indian states"
AI_ASSISTANCE = (
    "An AI assistant (Claude, by Anthropic) was used to help draft text, write and test code, and prepare "
    "documents. The research idea, the study design and every key decision were made by the author, who "
    "reviewed all outputs and takes full responsibility for the work."
)
LAB_NAME = "KP26 Research Lab"
LAB_NOTE = "KP26 Research Lab is the author's personal research name. It is not a registered company."
LAB_EMAIL = "kp26.research.lab@gmail.com"
PUBLISHER = "KP26 Research Lab (independent; not a registered company)"
AUTHOR_WITH_LAB = f"{AUTHOR_NAME}, {LAB_NAME} (independent)"
LICENSE_CODE = "AGPL-3.0-only OR commercial licence (COMMERCIAL.md)"
LICENSE_DOCS = "CC BY 4.0"
LICENSE_LINE = ("Licence: text and tables CC BY 4.0; code AGPL-3.0-only or commercial licence (COMMERCIAL.md). "
                f"{LAB_NAME}.")
EARLIER_VERSIONS_NOTE = "Versions 0.1.0 to 0.3.0 remain under the MIT License."


def author_dict() -> dict:
    return {
        "author_name": AUTHOR_NAME,
        "author_orcid": AUTHOR_ORCID,
        "author_affiliations": AUTHOR_AFFILIATIONS,
        "author_note": AUTHOR_NOTE,
        "publisher": PUBLISHER,
        "lab_contact": LAB_EMAIL,
        "ai_assistance": AI_ASSISTANCE,
        "license_code": LICENSE_CODE,
        "license_docs_and_data": LICENSE_DOCS,
    }


def author_block_md() -> str:
    aff = "; ".join(f"{i + 1}) {a}" for i, a in enumerate(AUTHOR_AFFILIATIONS))
    return (
        f"**{LAB_NAME}** · Regional Opportunity Finder  \n"
        f"**Author:** {AUTHOR_WITH_LAB}  \n"
        f"**ORCID:** {AUTHOR_ORCID}  \n"
        f"**Affiliations:** {aff}  \n"
        f"*{AUTHOR_NOTE}*  \n"
        f"*{LAB_NOTE}*  \n"
        f"*Use of AI assistance: {AI_ASSISTANCE}*"
    )


def how_to_cite(version: str, year: int = 2026) -> str:
    return (
        f"{AUTHOR_FAMILY}, {AUTHOR_GIVEN} ({year}). *{PROJECT_TITLE}* (Version {version}) "
        f"[Software]. {LAB_NAME}. ORCID: {AUTHOR_ORCID}"
    )
