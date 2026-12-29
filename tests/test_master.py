"""Tests for the master document list (src/docctl_mcp/master.py)."""
from pathlib import Path

from docctl_mcp.master import (
    HISTORY_FILE,
    MASTER_FILE,
    build_master,
    propose_name,
    read_csv,
    scan_folder,
    state_from_path,
    summarize,
    update_master,
)

REPO = Path(__file__).resolve().parents[1]
GOOD = "NVN-JKR-ZZ-00-DR-A-0001_P01.pdf"


def make(root: Path, *paths: str) -> Path:
    """Create empty files (and their folders) under root."""
    for p in paths:
        f = root / p
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text("")
    return root


def by_path(rows):
    return {r["path"]: r for r in rows}


# ---------------------------------------------------------------- finding files
def test_scan_finds_nested_files_and_skips_noise(tmp_path):
    make(tmp_path, f"WIP/{GOOD}", "Reference/minutes.pdf", "SHARED/Thumbs.db",
         "SHARED/~$lock.docx", ".git/config", MASTER_FILE, HISTORY_FILE)
    assert scan_folder(tmp_path) == ["Reference/minutes.pdf", f"WIP/{GOOD}"]


def test_state_comes_from_the_folder_name():
    assert state_from_path(f"SHARED/{GOOD}") == "SHARED"
    assert state_from_path(f"03_published/{GOOD}") == "PUBLISHED"
    assert state_from_path("Reference/minutes.pdf") == ""
    assert state_from_path("WIP.pdf") == ""  # the FILE name doesn't count


# ---------------------------------------------------------- proposing names
def test_correct_name_is_kept():
    assert propose_name(GOOD) == GOOD


def test_safe_fixes_are_proposed():
    assert propose_name("nvn-jkr-zz-00-dr-a-0001_p01.PDF") == GOOD   # wrong case
    assert propose_name("NVN-JKR-ZZ-00-DR-A-0001_P01 (1).pdf") == GOOD  # Windows copy


def test_no_guessing_when_a_person_must_rename():
    assert propose_name("Section sketch v2.pdf") == ""


# --------------------------------------------------------- building the list
def test_new_file_gets_defaults(tmp_path):
    make(tmp_path, f"WIP/{GOOD}")
    row = build_master(tmp_path, [], "2026-12-29")[0]
    assert row["state"] == "WIP"
    assert row["doc_number"] == "NVN-JKR-ZZ-00-DR-A-0001" and row["revision"] == "P01"
    assert row["discipline"] == "Architecture"     # suggested from role code A
    assert row["needs_naming"] == "yes"            # default
    assert row["name_ok"] == "yes"
    assert row["wip_only"] == "yes" and row["severity"] == "info"   # on the WIP watchlist
    assert row["first_seen"] == row["last_seen"] == "2026-12-29"


def test_human_columns_survive_a_rerun(tmp_path):
    make(tmp_path, f"WIP/{GOOD}")
    first = build_master(tmp_path, [], "2026-12-01")
    first[0].update(purpose="deliverable", deliverable_id="D-001",
                    discipline="Facade team", notes="checked by JK")
    second = build_master(tmp_path, first, "2026-12-29")[0]
    assert second["purpose"] == "deliverable"
    assert second["deliverable_id"] == "D-001"
    assert second["discipline"] == "Facade team"   # a person's choice beats the suggestion
    assert second["notes"] == "checked by JK"
    assert second["first_seen"] == "2026-12-01" and second["last_seen"] == "2026-12-29"


def test_files_marked_no_naming_are_not_flagged(tmp_path):
    make(tmp_path, "Reference/Meeting minutes.pdf")
    first = build_master(tmp_path, [], "2026-12-01")
    assert first[0]["findings"] != ""             # flagged at first (no document number)
    first[0]["needs_naming"] = "no"
    second = build_master(tmp_path, first, "2026-12-02")[0]
    assert second["findings"] == "" and second["name_ok"] == ""


def test_wrong_name_gets_finding_and_proposal(tmp_path):
    make(tmp_path, "SHARED/nvn-jkr-zz-00-dr-a-0001_P01.pdf")
    row = build_master(tmp_path, [], "2026-12-29")[0]
    assert row["name_ok"] == "no"
    assert row["proposed_name"] == GOOD
    assert row["findings"]


def test_revision_rules_per_state(tmp_path):
    make(tmp_path, "PUBLISHED/NVN-JKR-ZZ-00-DR-A-0001_P02.pdf",
         "SHARED/NVN-JKR-ZZ-00-DR-A-0002_C01.pdf")
    rows = by_path(build_master(tmp_path, [], "2026-12-29"))
    assert "P revision in PUBLISHED" in rows["PUBLISHED/NVN-JKR-ZZ-00-DR-A-0001_P02.pdf"]["findings"]
    assert "C revision in SHARED" in rows["SHARED/NVN-JKR-ZZ-00-DR-A-0002_C01.pdf"]["findings"]


def test_disappeared_file_is_kept_and_flagged(tmp_path):
    make(tmp_path, f"WIP/{GOOD}")
    first = build_master(tmp_path, [], "2026-12-01")
    first[0]["notes"] = "important"
    (tmp_path / "WIP" / GOOD).unlink()
    row = build_master(tmp_path, first, "2026-12-29")[0]
    assert row["in_folder"] == "no"
    assert "no longer in folder" in row["findings"]
    assert row["notes"] == "important" and row["last_seen"] == "2026-12-01"


# ------------------------------------------------------ writing the files
def test_update_master_writes_list_and_history(tmp_path):
    make(tmp_path, f"WIP/{GOOD}", "WIP/sketch.pdf")
    update_master(tmp_path, today="2026-12-28")
    update_master(tmp_path, today="2026-12-29")
    update_master(tmp_path, today="2026-12-29")    # same day again -> replaces the line
    rows = read_csv(tmp_path / MASTER_FILE)
    history = read_csv(tmp_path / HISTORY_FILE)
    assert len(rows) == 2
    assert [h["date"] for h in history] == ["2026-12-28", "2026-12-29"]
    assert history[-1]["files"] == "2" and history[-1]["names_ok"] == "1"


def test_sample_delivery_project(tmp_path):
    """The shipped sample folder works end to end (run on a copy, not the original)."""
    import shutil
    copy = tmp_path / "project"
    shutil.copytree(REPO / "sample_project_delivery", copy)
    summary = update_master(copy, today="2026-12-29")
    assert summary["files"] == 15
    assert summary["names_ok"] < summary["needs_naming"]   # the sample has problems on purpose
    rows = read_csv(copy / MASTER_FILE)
    reference = [r for r in rows if r["path"].startswith("Reference/")]
    assert reference and all(r["needs_naming"] == "no" for r in reference)  # triage kept


# ---------------------------------------- M1.1: severity, WIP watchlist, issue purposes
def test_wrong_name_in_wip_is_only_info(tmp_path):
    make(tmp_path, "WIP/Section sketch v2.pdf")
    row = build_master(tmp_path, [], "2026-12-29")[0]
    assert row["name_ok"] == "no"
    assert row["severity"] == "info"          # nobody is asked to rename work in progress


def test_wrong_name_in_shared_is_a_warning(tmp_path):
    make(tmp_path, "SHARED/Section sketch v2.pdf")
    assert build_master(tmp_path, [], "2026-12-29")[0]["severity"] == "warning"


def test_wip_watchlist_only_lists_documents_not_shared_yet(tmp_path):
    make(tmp_path, "WIP/NVN-JKR-ZZ-00-DR-A-0001_P03.pdf",   # also in SHARED -> not on the watchlist
         "SHARED/NVN-JKR-ZZ-00-DR-A-0001_P02.pdf",
         "WIP/NVN-JKR-ZZ-00-DR-A-0002_P01.pdf")              # only in WIP -> watchlist
    rows = by_path(build_master(tmp_path, [], "2026-12-29"))
    assert rows["WIP/NVN-JKR-ZZ-00-DR-A-0001_P03.pdf"]["wip_only"] == ""
    assert rows["WIP/NVN-JKR-ZZ-00-DR-A-0002_P01.pdf"]["wip_only"] == "yes"


def purpose_findings(tmp_path, folder, purpose):
    make(tmp_path, f"{folder}/{GOOD.replace('P01', 'C01') if folder == 'PUBLISHED' else GOOD}")
    first = build_master(tmp_path, [], "2026-12-29")
    first[0]["issue_purpose"] = purpose
    return build_master(tmp_path, first, "2026-12-29")[0]


def test_correct_issue_purpose_gives_no_finding(tmp_path):
    row = purpose_findings(tmp_path, "SHARED", "ifr")          # lower case is accepted
    assert row["findings"] == "" and row["issue_purpose"] == "IFR"


def test_missing_issue_purpose_is_info(tmp_path):
    row = purpose_findings(tmp_path, "SHARED", "")
    assert "No issue purpose yet" in row["findings"] and row["severity"] == "info"


def test_unknown_issue_purpose_is_a_warning(tmp_path):
    row = purpose_findings(tmp_path, "SHARED", "XYZ")
    assert "Unknown issue purpose 'XYZ'" in row["findings"] and row["severity"] == "warning"


def test_issue_purpose_in_the_wrong_state(tmp_path):
    row = purpose_findings(tmp_path, "PUBLISHED", "IFR")
    assert "IFR (issued for review) belongs in SHARED, not PUBLISHED" in row["findings"]
    assert row["severity"] == "warning"


def test_ifc_is_allowed_in_shared(tmp_path):
    """German project: IFC files can sit in SHARED (Justyna, 29 Dec 2026)."""
    assert purpose_findings(tmp_path, "SHARED", "IFC")["findings"] == ""


def test_published_with_ifc_is_fine(tmp_path):
    assert purpose_findings(tmp_path, "PUBLISHED", "IFC")["findings"] == ""


def test_summary_separates_action_from_info(tmp_path):
    make(tmp_path, "WIP/sketch.pdf", "SHARED/sketch.pdf")
    rows = build_master(tmp_path, [], "2026-12-29")
    s = summarize(rows, "2026-12-29")
    assert s["with_findings"] == 1 and s["info_only"] == 1 and s["wip_only"] == 1
