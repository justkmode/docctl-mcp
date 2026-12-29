"""Master document list: one CSV that lives IN the project folder.

The idea in one sentence:
    DocCtl lists EVERY file it finds, the document controller marks each file
    once (purpose, needs naming?, deliverable...), and DocCtl keeps those marks
    every time it runs again - it only updates its own columns.

Two kinds of columns:
    - ENGINE columns: DocCtl fills and refreshes them on every run
      (state, revision, proposed name, findings, dates ...)
    - HUMAN columns: the document controller fills them in; DocCtl never
      overwrites a value a person has typed (purpose, needs_naming, discipline,
      deliverable_id, notes)

Files written next to the documents:
    docctl_master.csv   one row per file (the master document list)
    docctl_history.csv  one row per run (counts) -> the start of a history /
                        dashboard over time
"""
import csv
import re
from datetime import datetime
from pathlib import Path

from docctl_mcp.config import SYSTEM_FILES
from docctl_mcp.naming import check_naming, parse_filename
from docctl_mcp.states import STATES

MASTER_FILE = "docctl_master.csv"
HISTORY_FILE = "docctl_history.csv"

# Role code in the file name -> discipline (a SUGGESTION; a person can change it)
DISCIPLINES = {
    "A": "Architecture",
    "S": "Structural",
    "M": "Mechanical (MEP)",
    "E": "Electrical (MEP)",
    "C": "Civil",
    "W": "Contractor (e.g. logistics)",
    "Z": "General",
}

HUMAN_COLUMNS = ["purpose", "needs_naming", "discipline", "deliverable_id", "notes"]
COLUMNS = [
    "path", "uploaded_name", "proposed_name", "name_ok", "doc_number", "revision", "state",
    *HUMAN_COLUMNS,
    "findings", "first_seen", "last_seen", "in_folder",
]
HISTORY_COLUMNS = ["date", "files", "needs_naming", "names_ok", "with_findings", "missing"]


# ---------------------------------------------------------------- 1. find files
def scan_folder(root: Path) -> list[str]:
    """Every real document under root (all sub-folders), as paths relative to root.

    Skips: system files (Thumbs.db ...), Office lock files (~$...), hidden files
    and folders (.git, .something) and DocCtl's own CSV files.
    Paths use "/" so the list looks the same on Windows and Mac.
    """
    found = []
    for f in sorted(root.rglob("*")):
        rel = f.relative_to(root)
        if not f.is_file():
            continue
        if any(part.startswith(".") for part in rel.parts):
            continue  # hidden file, or inside a hidden folder
        name = f.name.lower()
        if name in SYSTEM_FILES or name.startswith("~$"):
            continue  # made by the computer, not by a person
        if rel.as_posix() in (MASTER_FILE, HISTORY_FILE):
            continue  # our own output
        found.append(rel.as_posix())
    return found


def state_from_path(path: str) -> str:
    """'SHARED/drawing.pdf' -> 'SHARED'. Also works for '02_SHARED/...'.
    A file outside the WIP/SHARED/PUBLISHED folders gets ''."""
    for part in path.split("/")[:-1]:  # only folder names, not the file name
        for state in STATES:
            if state in part.upper():
                return state
    return ""


# ---------------------------------------------------- 2. suggest a correct name
def propose_name(filename: str) -> str:
    """A corrected name, but ONLY when the fix is safe and certain.

    Safe fixes: remove a Windows copy marker ' (1)', upper-case the name,
    lower-case the extension. If the name is still wrong after that, return ''
    -> a person must rename it (we never guess a document number).
    """
    if not check_naming(filename):
        return filename  # already correct
    if "." not in filename:
        return ""
    stem, ext = filename.rsplit(".", 1)
    stem = re.sub(r" \(\d+\)$", "", stem).strip().upper()
    fixed = f"{stem}.{ext.lower()}"
    return fixed if not check_naming(fixed) else ""


# ------------------------------------------------------- 3. build the list
def build_master(root: Path, previous: list[dict], today: str) -> list[dict]:
    """New master rows: refresh engine columns, KEEP human columns."""
    old = {row["path"]: row for row in previous}
    rows = []

    for path in scan_folder(root):
        row = {c: "" for c in COLUMNS}
        before = old.pop(path, {})
        for col in HUMAN_COLUMNS:                 # 1. keep what a person typed
            row[col] = before.get(col, "")

        filename = path.split("/")[-1]
        row.update(path=path, uploaded_name=filename, state=state_from_path(path),
                   first_seen=before.get("first_seen") or today, last_seen=today, in_folder="yes")
        if not row["needs_naming"]:
            row["needs_naming"] = "yes"           # default: every file needs a correct name

        errors = check_naming(filename)
        proposed = propose_name(filename) if errors else filename
        try:                                      # 2. what the (corrected) name tells us
            doc = parse_filename(proposed or filename)
            row["doc_number"], row["revision"] = doc.doc_number, doc.revision
            if not row["discipline"]:
                row["discipline"] = DISCIPLINES.get(doc.role, "")
        except ValueError:
            pass

        findings = []                             # 3. checks
        if row["needs_naming"].lower() != "no":
            row["name_ok"] = "no" if errors else "yes"
            row["proposed_name"] = proposed
            # The first problem is enough for a list; drop the long example sentence
            findings += [e.split(". Example of a correct name")[0] for e in errors[:1]]
        rev = row["revision"][:1]
        if row["state"] == "PUBLISHED" and rev == "P":
            findings.append("P revision in PUBLISHED - published documents should have C revisions")
        if row["state"] == "SHARED" and rev == "C":
            findings.append("C revision in SHARED - shared documents should have P revisions")
        row["findings"] = "; ".join(findings)
        rows.append(row)

    for path, before in old.items():              # 4. files that disappeared: keep the row
        row = {c: before.get(c, "") for c in COLUMNS}
        row.update(in_folder="no", findings="File no longer in folder (moved, renamed or deleted?)")
        rows.append(row)
    return rows


# ------------------------------------------------------- 4. read / write CSV
def read_csv(path: Path) -> list[dict]:
    if not path.is_file():
        return []
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def write_csv(path: Path, rows: list[dict], columns: list[str]) -> None:
    # utf-8-sig: Excel and Google Sheets show Danish letters (æ ø å) correctly
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=columns, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def summarize(rows: list[dict], today: str) -> dict:
    """The numbers for one run -> one row in docctl_history.csv."""
    present = [r for r in rows if r["in_folder"] == "yes"]
    checked = [r for r in present if r["needs_naming"].lower() != "no"]
    return {
        "date": today,
        "files": len(present),
        "needs_naming": len(checked),
        "names_ok": sum(r["name_ok"] == "yes" for r in checked),
        "with_findings": sum(bool(r["findings"]) for r in rows),
        "missing": len(rows) - len(present),
    }


def update_master(root: Path, today: str | None = None) -> dict:
    """Run DocCtl on a folder: (re)write docctl_master.csv, add a line to the history."""
    today = today or datetime.now().astimezone().date().isoformat()
    master_path = root / MASTER_FILE
    rows = build_master(root, read_csv(master_path), today)
    write_csv(master_path, rows, COLUMNS)

    summary = summarize(rows, today)
    history_path = root / HISTORY_FILE
    # One line per day: running twice on the same day replaces that day's line
    history = [h for h in read_csv(history_path) if h["date"] != today]
    write_csv(history_path, [*history, summary], HISTORY_COLUMNS)
    return summary
