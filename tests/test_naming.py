from docctl_mcp.naming import check_naming, parse_filename

VALID = "NVN-JKR-ZZ-00-DR-A-0001_P01.pdf"


def test_parse_valid_filename():
    doc = parse_filename(VALID)
    assert doc.project == "NVN"
    assert doc.originator == "JKR"
    assert doc.volume == "ZZ"
    assert doc.level == "00"
    assert doc.doc_type == "DR"
    assert doc.role == "A"
    assert doc.number == "0001"
    assert doc.revision == "P01"
    assert doc.extension == "pdf"
    assert doc.doc_number == "NVN-JKR-ZZ-00-DR-A-0001"


def test_valid_filename_has_no_errors():
    assert check_naming(VALID) == []


def test_wrong_number_of_fields():
    errors = check_naming("NVN-JKR-00-DR-A-0001_P01.pdf")
    assert any("fields" in e.lower() for e in errors)


def test_unknown_doc_type():
    errors = check_naming("NVN-JKR-ZZ-00-XY-A-0001_P01.pdf")
    assert any("type" in e.lower() for e in errors)


def test_bad_revision():
    errors = check_naming("NVN-JKR-ZZ-00-DR-A-0001_R1.pdf")
    assert any("revision" in e.lower() for e in errors)


def test_lowercase_is_invalid():
    assert check_naming("nvn-jkr-zz-00-dr-a-0001_P01.pdf") != []


def test_number_must_be_4_digits():
    errors = check_naming("NVN-JKR-ZZ-00-DR-A-01_P01.pdf")
    assert any("number" in e.lower() for e in errors)

def test_garbage_name_does_not_crash():
    errors = check_naming("holiday photo.jpg")
    assert errors != []

def test_bad_extension():
    errors = check_naming("NVN-JKR-ZZ-00-DR-A-0001_P01.exe")
    assert any("extension" in e.lower() for e in errors)


def test_no_extension_gives_friendly_message():
    # Before: "not enough values to unpack" -> now it should mention "extension"
    errors = check_naming("NVN-JKR-ZZ-00-DR-A-0001_P01")
    assert any("extension" in e.lower() for e in errors)
    assert not any("unpack" in e for e in errors)


def test_no_revision_gives_friendly_message():
    # No "_" before the revision -> should say "revision"
    errors = check_naming("NVN-JKR-ZZ-00-DR-A-0001.pdf")
    assert any("revision" in e.lower() for e in errors)
    assert not any("unpack" in e for e in errors)


def test_extra_underscore_gives_friendly_message():
    # "_old" at the end -> too many "_"
    errors = check_naming("NVN-JKR-ZZ-00-DR-A-0001_P01_old.pdf")
    assert any("_" in e for e in errors)
    assert not any("unpack" in e for e in errors)


def test_missing_field_says_how_many_found():
    # Only 6 fields -> the message should say how many it found
    errors = check_naming("NVN-JKR-00-DR-A-0001_P01.pdf")
    assert any("found 6" in e for e in errors)


def test_uppercase_extension_is_accepted():
    # Windows and scanners often save ".PDF" - that is still a valid PDF
    assert check_naming("NVN-JKR-ZZ-00-DR-A-0001_P01.PDF") == []


def test_windows_copy_gets_a_clear_message():
    # "(1)" at the end = Windows made a copy -> say that, not "revision does not match"
    errors = check_naming("NVN-JKR-ZZ-00-DR-A-0001_P01 (1).pdf")
    assert any("copy" in e.lower() for e in errors)
