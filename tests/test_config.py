import pytest

from docctl_mcp.config import SAMPLE_PROJECT, project_paths


def test_uses_sample_project_when_nothing_is_set(monkeypatch):
    # monkeypatch = change something only for this one test, then put it back
    monkeypatch.delenv("DOCCTL_PROJECT", raising=False)
    documents, register = project_paths()
    assert documents == SAMPLE_PROJECT / "documents"
    assert register == SAMPLE_PROJECT / "register.csv"


def test_uses_project_folder_from_environment(monkeypatch, tmp_path):
    # tmp_path = an empty temporary folder pytest makes for this test
    (tmp_path / "documents").mkdir()
    (tmp_path / "register.csv").write_text("doc_number,title,revision,status\n")
    monkeypatch.setenv("DOCCTL_PROJECT", str(tmp_path))

    documents, register = project_paths()
    assert documents == tmp_path / "documents"
    assert register == tmp_path / "register.csv"


def test_friendly_error_when_documents_folder_is_missing(monkeypatch, tmp_path):
    monkeypatch.setenv("DOCCTL_PROJECT", str(tmp_path))  # empty folder, no documents/
    with pytest.raises(ValueError, match="documents"):
        project_paths()


def test_friendly_error_when_register_is_missing(monkeypatch, tmp_path):
    (tmp_path / "documents").mkdir()
    monkeypatch.setenv("DOCCTL_PROJECT", str(tmp_path))  # documents/ but no register.csv
    with pytest.raises(ValueError, match="register.csv"):
        project_paths()


def test_document_files_skips_system_files_and_folders(tmp_path):
    from docctl_mcp.config import document_files

    (tmp_path / "NVN-JKR-ZZ-00-DR-A-0001_P01.pdf").touch()  # a real document
    (tmp_path / "Thumbs.db").touch()                        # Windows thumbnail cache
    (tmp_path / "desktop.ini").touch()                      # Windows folder settings
    (tmp_path / ".DS_Store").touch()                        # Mac folder settings
    (tmp_path / "~$Specification.docx").touch()             # Word lock file while a file is open
    (tmp_path / "WIP").mkdir()                              # a sub-folder

    names = [f.name for f in document_files(tmp_path)]
    assert names == ["NVN-JKR-ZZ-00-DR-A-0001_P01.pdf"]
