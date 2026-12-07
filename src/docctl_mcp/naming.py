import re
from dataclasses import dataclass

DOC_TYPES = {"DR", "M3", "SP", "RP", "SH", "CA", "MI"}
ROLES = {"A", "C", "E", "M", "S", "W", "Z"}
EXTENSIONS = {"pdf", "dwg", "rvt", "ifc", "docx", "xlsx"}

@dataclass
class DocName:
    project: str
    originator: str
    volume: str
    level: str
    doc_type: str
    role: str
    number: str
    revision: str
    extension: str

    @property
    def doc_number(self) -> str:
         return f"{self.project}-{self.originator}-{self.volume}-{self.level}-{self.doc_type}-{self.role}-{self.number}"

def parse_filename(filename: str) -> DocName:
    # Step 1: split off the extension -> "NVN-JKR-ZZ-00-DR-A-0001_P01" and "pdf"
    #   No "." at all? Say it in plain words instead of crashing on the split.
    if "." not in filename:
        raise ValueError("No file extension found (e.g. .pdf)")
    stem, extension = filename.rsplit(".", 1)
    extension = extension.lower()  # ".PDF" from a scanner is still a PDF

    # A Windows copy looks like "..._P01 (1).pdf" -> say what it is
    if re.search(r" \(\d+\)$", stem):
        raise ValueError("Looks like a copy made by Windows ('(1)' at the end) - remove the copy or rename it")

    # Step 2: split off the revision -> "NVN-JKR-ZZ-00-DR-A-0001" and "P01"
    #   There must be exactly ONE "_", right before the revision.
    underscores = stem.count("_")
    if underscores == 0:
        raise ValueError("No revision found: add _ and a revision before the extension, e.g. _P01")
    if underscores > 1:
        raise ValueError(f"Found {underscores} '_' - expected exactly one, just before the revision (e.g. _P01)")
    doc_part, revision = stem.split("_")

    # Step 3: split into the 7 fields -> ["NVN", "JKR", "ZZ", "00", "DR", "A", "0001"]
    fields = doc_part.split("-")

    # Step 4: exactly 7 fields, and tell the user how many we actually found
    if len(fields) != 7:
        raise ValueError(f"Expected 7 fields separated by '-', found {len(fields)}")

    # Step 5: return DocName(...) with all 9 values
    return DocName(
        project=fields[0],
        originator=fields[1],
        volume=fields[2],
        level=fields[3],
        doc_type=fields[4],
        role=fields[5],
        number=fields[6],
        revision=revision,
        extension=extension
    )

# The naming standard as configuration: field -> rule
PATTERNS = {
    "project": r"[A-Z0-9]{3,6}",
    "originator": r"[A-Z0-9]{3,6}",
    "volume": r"[A-Z0-9]{2}",
    "level": r"[A-Z0-9]{2}",
    "number": r"\d{4}",
    "revision": r"[PC]\d{2}",
}
ALLOWED = {"doc_type": DOC_TYPES, "role": ROLES, "extension": EXTENSIONS}


def check_naming(filename: str) -> list[str]:
    # 1. Try to take the name apart. Garbage -> one friendly error + an example, no crash.
    try:
        doc = parse_filename(filename)
    except ValueError as exc:
        return [f"{exc}. Example of a correct name: NVN-JKR-ZZ-00-DR-A-0001_P01.pdf"]

    # 2. Check every field against its rule, collect ALL problems.
    errors = []
    for field, pattern in PATTERNS.items():
        value = getattr(doc, field)
        if not re.fullmatch(pattern, value):
            errors.append(f"{field} '{value}' does not match rule {pattern}")
    for field, allowed in ALLOWED.items():
        value = getattr(doc, field)
        if value not in allowed:
            errors.append(f"{field} '{value}' is not allowed (allowed: {sorted(allowed)})")
    return errors

