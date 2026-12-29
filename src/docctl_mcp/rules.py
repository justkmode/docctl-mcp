"""Issue purposes and which CDE state they belong in.

Default vocabulary = issue purposes as used on industrial (EPC-style) projects,
e.g. the German project: IFR, IFA, IFC ...  (Decision Justyna, 29 Dec 2026.)
ISO 19650 status codes (S1-S4, A1 ...) can be added later as another vocabulary.

Milestone M1.2 will move these tables into a per-project profile file, so a
Danish, German or French project can each have their own lists. Until then
the defaults live here, in ONE place.

Careful: "IFC" here means ISSUED FOR CONSTRUCTION, not the .ifc model format.
"""

# code -> plain meaning
ISSUE_PURPOSES = {
    "FYI": "For information",
    "IFR": "Issued for review",
    "IFA": "Issued for approval",
    "IFT": "Issued for tender",
    "IFC": "Issued for construction",
    "AFC": "Approved for construction",
    "ASB": "As-built",
}

# Which issue purposes are expected in which CDE state.
# WIP has no issue purpose yet: work in progress is not issued to anyone.
# German project (Justyna, 29 Dec 2026): IFC files can also sit in SHARED.
PURPOSES_BY_STATE = {
    "SHARED": {"FYI", "IFR", "IFA", "IFT", "IFC"},   # information / review / approval / tender / construction
    "PUBLISHED": {"IFC", "AFC", "ASB"},              # authorised for use on site, or the as-built record
}

# Severity of a finding (inspired by Clash iQ's C1-C3 classes):
#   warning = needs action (rename, fix revision, fix purpose)
#   info    = good to know, nobody needs to be bothered (e.g. WIP)
WARNING, INFO = "warning", "info"


def check_issue_purpose(state: str, purpose: str) -> list[tuple[str, str]]:
    """Findings for one file's issue purpose, as (severity, text) pairs."""
    purpose = purpose.strip().upper()
    if state not in PURPOSES_BY_STATE:
        return []                                  # WIP or another folder: nothing to check
    if not purpose:
        return [(INFO, "No issue purpose yet (e.g. IFR, IFA, IFC)")]
    if purpose not in ISSUE_PURPOSES:
        allowed = ", ".join(ISSUE_PURPOSES)
        return [(WARNING, f"Unknown issue purpose '{purpose}' - use one of: {allowed}")]
    if purpose not in PURPOSES_BY_STATE[state]:
        right = next(s for s, codes in PURPOSES_BY_STATE.items() if purpose in codes)
        meaning = ISSUE_PURPOSES[purpose].lower()
        return [(WARNING, f"{purpose} ({meaning}) belongs in {right}, not {state}")]
    return []
