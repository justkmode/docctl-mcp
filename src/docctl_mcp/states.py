"""CDE states: one document list across WIP, SHARED and PUBLISHED.

The document number (the name WITHOUT the revision) is the document's identity.
So ..._P03 in WIP, ..._P02 in SHARED and ..._C01 in PUBLISHED are the SAME
document at different steps of its journey -> one row in the list.
"""
from pathlib import Path

from docctl_mcp.config import document_files
from docctl_mcp.naming import parse_filename

STATES = ["WIP", "SHARED", "PUBLISHED"]


def scan_states(documents: Path) -> dict[str, list[str]]:
    """Filenames in each state folder (documents/WIP, documents/SHARED, documents/PUBLISHED).
    A missing state folder just gives an empty list."""
    result = {}
    for state in STATES:
        folder = documents / state
        result[state] = [f.name for f in document_files(folder)] if folder.is_dir() else []
    return result


def document_list(states: dict[str, list[str]], register: dict) -> list[dict]:
    """One row per document: its revision in each state, the register revision and findings."""
    rows = {}         # doc_number -> row
    unnamed = []      # files whose name doesn't follow the convention (still listed!)

    def new_row(doc_number, title):
        return {"doc_number": doc_number, "title": title,
                "WIP": "", "SHARED": "", "PUBLISHED": "", "register": "", "findings": []}

    # 1. Put every file into its document's row
    for state in STATES:
        for filename in states.get(state, []):
            try:
                doc = parse_filename(filename)
            except ValueError:
                # Overview first: list it anyway, with the filename as its title
                row = new_row(None, filename)
                row[state] = filename
                row["findings"].append("Name does not follow the naming convention")
                unnamed.append(row)
                continue
            row = rows.setdefault(doc.doc_number, new_row(doc.doc_number, ""))
            # More than one revision in the same state -> show them all, e.g. "P01, P02"
            row[state] = ", ".join(filter(None, [row[state], doc.revision]))

    # 2. Add register entries (also the ones with no file anywhere)
    for doc_number, entry in register.items():
        row = rows.setdefault(doc_number, new_row(doc_number, ""))
        row["title"] = entry.get("title", "")
        row["register"] = entry.get("revision", "")

    # 3. Findings per document
    for row in rows.values():
        f = row["findings"]
        if row["PUBLISHED"] and "P" in _prefixes(row["PUBLISHED"]):
            f.append(f"P revision in PUBLISHED ({row['PUBLISHED']}) - published documents should have C revisions")
        if row["SHARED"] and "C" in _prefixes(row["SHARED"]):
            f.append(f"C revision in SHARED ({row['SHARED']}) - shared documents should have P revisions")
        if "," in row["SHARED"] or "," in row["PUBLISHED"]:
            f.append("More than one revision in the same state")

        # The official version = PUBLISHED if there is one, otherwise SHARED
        latest = row["PUBLISHED"] or row["SHARED"]
        if row["register"] and latest and row["register"] not in latest.split(", "):
            f.append(f"Register says {row['register']}, latest shared/published is {latest}")
        if latest and not row["register"]:
            f.append("Shared/published, but not in the register")
        if row["WIP"] and not latest:
            f.append("Only in WIP - not shared yet")
        if row["register"] and not (row["WIP"] or latest):
            f.append("In the register, but no file in WIP, SHARED or PUBLISHED")

    return [rows[k] for k in sorted(rows)] + unnamed


def _prefixes(revisions: str) -> set[str]:
    """'P01, C01' -> {'P', 'C'}"""
    return {r.strip()[:1] for r in revisions.split(",") if r.strip()}
