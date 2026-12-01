import csv

from docctl_mcp.naming import parse_filename


def load_register(path):
    register = {}
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            register[row["doc_number"]] = row
    return register

def compare_folder_to_register(filenames, register):
    # 1. Go through each file in the folder
    folder = {}  # doc_number -> LIST of revisions found (a drawing can be there twice!)
    not_in_register = []

    for filename in filenames:
        try:
            doc = parse_filename(filename)  # your own function from yesterday!
        except ValueError:
            continue  # badly named -> check_naming's job, skip it

        # setdefault: "give me this drawing's list, or start an empty one" -> then add the revision
        folder.setdefault(doc.doc_number, []).append(doc.revision)
        if doc.doc_number not in register:
            not_in_register.append(filename)

    # 2. Register entries with no file
    missing_files = []
    for doc_number in register: # finger down the register column
        if doc_number not in folder: # did I see it in the folder?
            missing_files.append(doc_number) # no -> missing

    # 3. Revision mismatch: the register's revision is not among the files in the folder
    revision_mismatch = []
    for doc_number, folder_revs in sorted(folder.items()):
        if doc_number in register:
            register_rev = register[doc_number]["revision"]
            if register_rev not in folder_revs:
                revision_mismatch.append(
                    {"doc_number": doc_number, "register": register_rev, "folder": ", ".join(sorted(folder_revs))}
                )

    # 4. Duplicate revisions: the same drawing is in the folder more than once (e.g. P01 AND P02)
    #    -> someone could build from the old one. The human decides which file to archive.
    duplicate_revisions = []
    for doc_number, folder_revs in sorted(folder.items()):
        if len(folder_revs) > 1:
            duplicate_revisions.append({"doc_number": doc_number, "revisions": sorted(folder_revs)})

    return {
        "not_in_register": sorted(not_in_register),
        "missing_files": sorted(missing_files),
        "revision_mismatch": revision_mismatch,
        "duplicate_revisions": duplicate_revisions,
    }
