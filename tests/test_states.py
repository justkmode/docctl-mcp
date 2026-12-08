from docctl_mcp.states import document_list, scan_states

REGISTER = {
    "NVN-JKR-ZZ-00-DR-A-0001": {"title": "Ground floor plan", "revision": "C01"},
    "NVN-JKR-ZZ-01-DR-A-0002": {"title": "First floor plan", "revision": "P01"},
    "NVN-JKR-ZZ-ZZ-DR-A-0005": {"title": "Facade detail", "revision": "P01"},
}


def row_for(rows, doc_number):
    # Helper: find the one row for a document number
    return next(r for r in rows if r["doc_number"] == doc_number)


def test_scan_states_reads_wip_shared_published(tmp_path):
    for state in ["WIP", "SHARED", "PUBLISHED"]:
        (tmp_path / state).mkdir()
    (tmp_path / "SHARED" / "NVN-JKR-ZZ-00-DR-A-0001_P02.pdf").touch()
    (tmp_path / "SHARED" / "Thumbs.db").touch()  # system file -> ignored
    states = scan_states(tmp_path)
    assert states == {"WIP": [], "SHARED": ["NVN-JKR-ZZ-00-DR-A-0001_P02.pdf"], "PUBLISHED": []}


def test_one_row_per_document_across_states():
    # The same drawing at three steps of its journey = ONE row
    states = {
        "WIP": ["NVN-JKR-ZZ-00-DR-A-0001_P03.pdf"],
        "SHARED": ["NVN-JKR-ZZ-00-DR-A-0001_P02.pdf"],
        "PUBLISHED": ["NVN-JKR-ZZ-00-DR-A-0001_C01.pdf"],
    }
    row = row_for(document_list(states, REGISTER), "NVN-JKR-ZZ-00-DR-A-0001")
    assert row["title"] == "Ground floor plan"
    assert (row["WIP"], row["SHARED"], row["PUBLISHED"], row["register"]) == ("P03", "P02", "C01", "C01")
    assert row["findings"] == []


def test_p_revision_in_published_is_flagged():
    states = {"WIP": [], "SHARED": [], "PUBLISHED": ["NVN-JKR-ZZ-01-DR-A-0002_P01.pdf"]}
    row = row_for(document_list(states, REGISTER), "NVN-JKR-ZZ-01-DR-A-0002")
    assert any("PUBLISHED" in f and "P revision" in f for f in row["findings"])


def test_c_revision_in_shared_is_flagged():
    states = {"WIP": [], "SHARED": ["NVN-JKR-ZZ-01-DR-A-0002_C01.pdf"], "PUBLISHED": []}
    row = row_for(document_list(states, REGISTER), "NVN-JKR-ZZ-01-DR-A-0002")
    assert any("SHARED" in f and "C revision" in f for f in row["findings"])


def test_register_revision_differs_from_latest_shared_or_published():
    states = {"WIP": [], "SHARED": ["NVN-JKR-ZZ-01-DR-A-0002_P02.pdf"], "PUBLISHED": []}
    row = row_for(document_list(states, REGISTER), "NVN-JKR-ZZ-01-DR-A-0002")
    assert any("Register says P01" in f for f in row["findings"])


def test_only_in_wip_is_listed_as_not_shared_yet():
    states = {"WIP": ["NVN-JKR-ZZ-02-DR-A-0004_P01.pdf"], "SHARED": [], "PUBLISHED": []}
    row = row_for(document_list(states, REGISTER), "NVN-JKR-ZZ-02-DR-A-0004")
    assert any("not shared yet" in f.lower() for f in row["findings"])


def test_register_entry_without_any_file():
    states = {"WIP": [], "SHARED": [], "PUBLISHED": []}
    row = row_for(document_list(states, REGISTER), "NVN-JKR-ZZ-ZZ-DR-A-0005")
    assert row["title"] == "Facade detail"
    assert any("no file" in f.lower() for f in row["findings"])


def test_badly_named_wip_file_is_still_listed():
    # Overview first: a sketch with a free name still shows up in the list
    states = {"WIP": ["Section sketch v2.pdf"], "SHARED": [], "PUBLISHED": []}
    rows = document_list(states, {})
    assert rows == [{
        "doc_number": None,
        "title": "Section sketch v2.pdf",
        "WIP": "Section sketch v2.pdf",
        "SHARED": "",
        "PUBLISHED": "",
        "register": "",
        "findings": ["Name does not follow the naming convention"],
    }]
