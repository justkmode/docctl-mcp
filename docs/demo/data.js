window.DOCCTL_DATA = {
  "generated": "2026-12-29 20:31",
  "naming": {
    "project": "sample_project",
    "total": 21,
    "compliant": 15,
    "issues": [
      {
        "filename": "Ground floor plan FINAL v2.pdf",
        "errors": [
          "No revision found: add _ and a revision before the extension, e.g. _P01. Example of a correct name: NVN-JKR-ZZ-00-DR-A-0001_P01.pdf"
        ]
      },
      {
        "filename": "NVN-JKR-00-DR-A-0103_P01.pdf",
        "errors": [
          "Expected 7 fields separated by '-', found 6. Example of a correct name: NVN-JKR-ZZ-00-DR-A-0001_P01.pdf"
        ]
      },
      {
        "filename": "NVN-JKR-ZZ-00-DR-A-0104_R1.pdf",
        "errors": [
          "revision 'R1' does not match rule [PC]\\d{2}"
        ]
      },
      {
        "filename": "NVN-JKR-ZZ-00-DR-A-0105_P01.exe",
        "errors": [
          "extension 'exe' is not allowed (allowed: ['docx', 'dwg', 'ifc', 'pdf', 'rvt', 'xlsx'])"
        ]
      },
      {
        "filename": "NVN-JKR-ZZ-00-XY-A-0102_P01.pdf",
        "errors": [
          "doc_type 'XY' is not allowed (allowed: ['CA', 'DR', 'M3', 'MI', 'RP', 'SH', 'SP'])"
        ]
      },
      {
        "filename": "nvn-jkr-zz-00-dr-a-0101_P01.pdf",
        "errors": [
          "project 'nvn' does not match rule [A-Z0-9]{3,6}",
          "originator 'jkr' does not match rule [A-Z0-9]{3,6}",
          "volume 'zz' does not match rule [A-Z0-9]{2}",
          "doc_type 'dr' is not allowed (allowed: ['CA', 'DR', 'M3', 'MI', 'RP', 'SH', 'SP'])",
          "role 'a' is not allowed (allowed: ['A', 'C', 'E', 'M', 'S', 'W', 'Z'])"
        ]
      }
    ],
    "register": {
      "not_in_register": [
        "NVN-JKR-ZZ-00-DR-A-0104_R1.pdf",
        "NVN-JKR-ZZ-00-DR-A-0105_P01.exe",
        "NVN-JKR-ZZ-00-XY-A-0102_P01.pdf",
        "NVN-JKR-ZZ-02-DR-A-0201_P01.pdf",
        "nvn-jkr-zz-00-dr-a-0101_P01.pdf"
      ],
      "missing_files": [
        "NVN-JKR-ZZ-03-DR-A-0202"
      ],
      "revision_mismatch": [
        {
          "doc_number": "NVN-JKR-ZZ-00-DR-A-0001",
          "register": "P01",
          "folder": "P02"
        }
      ],
      "duplicate_revisions": []
    }
  },
  "cde": {
    "project": "sample_project_cde",
    "counts": {
      "WIP": 3,
      "SHARED": 2,
      "PUBLISHED": 2
    },
    "rows": [
      {
        "doc_number": "NVN-JKR-ZZ-00-DR-A-0001",
        "title": "Ground floor plan",
        "WIP": "P03",
        "SHARED": "P02",
        "PUBLISHED": "C01",
        "register": "C01",
        "findings": []
      },
      {
        "doc_number": "NVN-JKR-ZZ-01-DR-A-0002",
        "title": "First floor plan",
        "WIP": "",
        "SHARED": "C01",
        "PUBLISHED": "",
        "register": "P01",
        "findings": [
          "C revision in SHARED (C01) - shared documents should have P revisions",
          "Register says P01, latest shared/published is C01"
        ]
      },
      {
        "doc_number": "NVN-JKR-ZZ-02-DR-A-0004",
        "title": "",
        "WIP": "P01",
        "SHARED": "",
        "PUBLISHED": "",
        "register": "",
        "findings": [
          "Only in WIP - not shared yet"
        ]
      },
      {
        "doc_number": "NVN-JKR-ZZ-RF-DR-A-0003",
        "title": "Roof plan",
        "WIP": "",
        "SHARED": "",
        "PUBLISHED": "P02",
        "register": "P02",
        "findings": [
          "P revision in PUBLISHED (P02) - published documents should have C revisions"
        ]
      },
      {
        "doc_number": "NVN-JKR-ZZ-ZZ-DR-A-0005",
        "title": "Facade detail",
        "WIP": "",
        "SHARED": "",
        "PUBLISHED": "",
        "register": "P01",
        "findings": [
          "In the register, but no file in WIP, SHARED or PUBLISHED"
        ]
      },
      {
        "doc_number": null,
        "title": "Section sketch v2.pdf",
        "WIP": "Section sketch v2.pdf",
        "SHARED": "",
        "PUBLISHED": "",
        "register": "",
        "findings": [
          "Name does not follow the naming convention"
        ]
      }
    ],
    "with_findings": 5
  },
  "master": {
    "project": "sample_project_delivery",
    "summary": {
      "date": "2026-12-29",
      "files": 15,
      "needs_naming": 13,
      "names_ok": 10,
      "with_findings": 4,
      "info_only": 3,
      "wip_only": 3,
      "missing": 0
    },
    "rows": [
      {
        "path": "PUBLISHED/NVN-JKR-ZZ-00-DR-A-0100_C01.pdf",
        "uploaded_name": "NVN-JKR-ZZ-00-DR-A-0100_C01.pdf",
        "proposed_name": "NVN-JKR-ZZ-00-DR-A-0100_C01.pdf",
        "name_ok": "yes",
        "doc_number": "NVN-JKR-ZZ-00-DR-A-0100",
        "revision": "C01",
        "state": "PUBLISHED",
        "purpose": "deliverable",
        "issue_purpose": "IFC",
        "needs_naming": "yes",
        "discipline": "Architecture",
        "deliverable_id": "",
        "notes": "",
        "severity": "",
        "findings": "",
        "wip_only": "",
        "first_seen": "2026-12-29",
        "last_seen": "2026-12-29",
        "in_folder": "yes"
      },
      {
        "path": "PUBLISHED/NVN-JKR-ZZ-B1-DR-S-0200_P01.pdf",
        "uploaded_name": "NVN-JKR-ZZ-B1-DR-S-0200_P01.pdf",
        "proposed_name": "NVN-JKR-ZZ-B1-DR-S-0200_P01.pdf",
        "name_ok": "yes",
        "doc_number": "NVN-JKR-ZZ-B1-DR-S-0200",
        "revision": "P01",
        "state": "PUBLISHED",
        "purpose": "deliverable",
        "issue_purpose": "IFC",
        "needs_naming": "yes",
        "discipline": "Structural",
        "deliverable_id": "",
        "notes": "",
        "severity": "warning",
        "findings": "P revision in PUBLISHED - published documents should have C revisions",
        "wip_only": "",
        "first_seen": "2026-12-29",
        "last_seen": "2026-12-29",
        "in_folder": "yes"
      },
      {
        "path": "PUBLISHED/NVN-JKR-ZZ-ZZ-DR-W-0500_C01.pdf",
        "uploaded_name": "NVN-JKR-ZZ-ZZ-DR-W-0500_C01.pdf",
        "proposed_name": "NVN-JKR-ZZ-ZZ-DR-W-0500_C01.pdf",
        "name_ok": "yes",
        "doc_number": "NVN-JKR-ZZ-ZZ-DR-W-0500",
        "revision": "C01",
        "state": "PUBLISHED",
        "purpose": "deliverable",
        "issue_purpose": "AFC",
        "needs_naming": "yes",
        "discipline": "Contractor (e.g. logistics)",
        "deliverable_id": "",
        "notes": "",
        "severity": "",
        "findings": "",
        "wip_only": "",
        "first_seen": "2026-12-29",
        "last_seen": "2026-12-29",
        "in_folder": "yes"
      },
      {
        "path": "PUBLISHED/NVN-JKR-ZZ-ZZ-RP-M-0300_C01.pdf",
        "uploaded_name": "NVN-JKR-ZZ-ZZ-RP-M-0300_C01.pdf",
        "proposed_name": "NVN-JKR-ZZ-ZZ-RP-M-0300_C01.pdf",
        "name_ok": "yes",
        "doc_number": "NVN-JKR-ZZ-ZZ-RP-M-0300",
        "revision": "C01",
        "state": "PUBLISHED",
        "purpose": "deliverable",
        "issue_purpose": "IFC",
        "needs_naming": "yes",
        "discipline": "Mechanical (MEP)",
        "deliverable_id": "",
        "notes": "",
        "severity": "",
        "findings": "",
        "wip_only": "",
        "first_seen": "2026-12-29",
        "last_seen": "2026-12-29",
        "in_folder": "yes"
      },
      {
        "path": "Reference/Meeting minutes 2026-11-03.pdf",
        "uploaded_name": "Meeting minutes 2026-11-03.pdf",
        "proposed_name": "",
        "name_ok": "",
        "doc_number": "",
        "revision": "",
        "state": "",
        "purpose": "reference",
        "issue_purpose": "",
        "needs_naming": "no",
        "discipline": "",
        "deliverable_id": "",
        "notes": "",
        "severity": "",
        "findings": "",
        "wip_only": "",
        "first_seen": "2026-12-29",
        "last_seen": "2026-12-29",
        "in_folder": "yes"
      },
      {
        "path": "Reference/Site photo 001.jpg",
        "uploaded_name": "Site photo 001.jpg",
        "proposed_name": "",
        "name_ok": "",
        "doc_number": "",
        "revision": "",
        "state": "",
        "purpose": "reference",
        "issue_purpose": "",
        "needs_naming": "no",
        "discipline": "",
        "deliverable_id": "",
        "notes": "",
        "severity": "",
        "findings": "",
        "wip_only": "",
        "first_seen": "2026-12-29",
        "last_seen": "2026-12-29",
        "in_folder": "yes"
      },
      {
        "path": "SHARED/NVN-JKR-ZZ-00-DR-A-0101_P02.pdf",
        "uploaded_name": "NVN-JKR-ZZ-00-DR-A-0101_P02.pdf",
        "proposed_name": "NVN-JKR-ZZ-00-DR-A-0101_P02.pdf",
        "name_ok": "yes",
        "doc_number": "NVN-JKR-ZZ-00-DR-A-0101",
        "revision": "P02",
        "state": "SHARED",
        "purpose": "deliverable",
        "issue_purpose": "IFR",
        "needs_naming": "yes",
        "discipline": "Architecture",
        "deliverable_id": "",
        "notes": "",
        "severity": "",
        "findings": "",
        "wip_only": "",
        "first_seen": "2026-12-29",
        "last_seen": "2026-12-29",
        "in_folder": "yes"
      },
      {
        "path": "SHARED/NVN-JKR-ZZ-B1-DR-S-0201_P02.pdf",
        "uploaded_name": "NVN-JKR-ZZ-B1-DR-S-0201_P02.pdf",
        "proposed_name": "NVN-JKR-ZZ-B1-DR-S-0201_P02.pdf",
        "name_ok": "yes",
        "doc_number": "NVN-JKR-ZZ-B1-DR-S-0201",
        "revision": "P02",
        "state": "SHARED",
        "purpose": "deliverable",
        "issue_purpose": "IFA",
        "needs_naming": "yes",
        "discipline": "Structural",
        "deliverable_id": "",
        "notes": "",
        "severity": "",
        "findings": "",
        "wip_only": "",
        "first_seen": "2026-12-29",
        "last_seen": "2026-12-29",
        "in_folder": "yes"
      },
      {
        "path": "SHARED/NVN-JKR-ZZ-ZZ-DR-W-0502_P01 (1).pdf",
        "uploaded_name": "NVN-JKR-ZZ-ZZ-DR-W-0502_P01 (1).pdf",
        "proposed_name": "NVN-JKR-ZZ-ZZ-DR-W-0502_P01.pdf",
        "name_ok": "no",
        "doc_number": "NVN-JKR-ZZ-ZZ-DR-W-0502",
        "revision": "P01",
        "state": "SHARED",
        "purpose": "deliverable",
        "issue_purpose": "IFX",
        "needs_naming": "yes",
        "discipline": "Contractor (e.g. logistics)",
        "deliverable_id": "",
        "notes": "",
        "severity": "warning",
        "findings": "Looks like a copy made by Windows ('(1)' at the end) - remove the copy or rename it; Unknown issue purpose 'IFX' - use one of: FYI, IFR, IFA, IFT, IFC, AFC, ASB",
        "wip_only": "",
        "first_seen": "2026-12-29",
        "last_seen": "2026-12-29",
        "in_folder": "yes"
      },
      {
        "path": "SHARED/NVN-JKR-ZZ-ZZ-SP-A-0110_C01.docx",
        "uploaded_name": "NVN-JKR-ZZ-ZZ-SP-A-0110_C01.docx",
        "proposed_name": "NVN-JKR-ZZ-ZZ-SP-A-0110_C01.docx",
        "name_ok": "yes",
        "doc_number": "NVN-JKR-ZZ-ZZ-SP-A-0110",
        "revision": "C01",
        "state": "SHARED",
        "purpose": "deliverable",
        "issue_purpose": "IFC",
        "needs_naming": "yes",
        "discipline": "Architecture",
        "deliverable_id": "",
        "notes": "",
        "severity": "warning",
        "findings": "C revision in SHARED - shared documents should have P revisions; IFC (issued for construction) belongs in PUBLISHED, not SHARED",
        "wip_only": "",
        "first_seen": "2026-12-29",
        "last_seen": "2026-12-29",
        "in_folder": "yes"
      },
      {
        "path": "SHARED/nvn-jkr-zz-01-dr-e-0401_P01.pdf",
        "uploaded_name": "nvn-jkr-zz-01-dr-e-0401_P01.pdf",
        "proposed_name": "NVN-JKR-ZZ-01-DR-E-0401_P01.pdf",
        "name_ok": "no",
        "doc_number": "NVN-JKR-ZZ-01-DR-E-0401",
        "revision": "P01",
        "state": "SHARED",
        "purpose": "deliverable",
        "issue_purpose": "",
        "needs_naming": "yes",
        "discipline": "Electrical (MEP)",
        "deliverable_id": "",
        "notes": "",
        "severity": "warning",
        "findings": "project 'nvn' does not match rule [A-Z0-9]{3,6}; No issue purpose yet (e.g. IFR, IFA, IFC)",
        "wip_only": "",
        "first_seen": "2026-12-29",
        "last_seen": "2026-12-29",
        "in_folder": "yes"
      },
      {
        "path": "WIP/Facade detail draft.pdf",
        "uploaded_name": "Facade detail draft.pdf",
        "proposed_name": "",
        "name_ok": "no",
        "doc_number": "",
        "revision": "",
        "state": "WIP",
        "purpose": "deliverable",
        "issue_purpose": "",
        "needs_naming": "yes",
        "discipline": "",
        "deliverable_id": "",
        "notes": "",
        "severity": "info",
        "findings": "No revision found: add _ and a revision before the extension, e.g. _P01; Only in WIP - not shared yet (watchlist)",
        "wip_only": "yes",
        "first_seen": "2026-12-29",
        "last_seen": "2026-12-29",
        "in_folder": "yes"
      },
      {
        "path": "WIP/NVN-JKR-ZZ-00-DR-A-0101_P03.pdf",
        "uploaded_name": "NVN-JKR-ZZ-00-DR-A-0101_P03.pdf",
        "proposed_name": "NVN-JKR-ZZ-00-DR-A-0101_P03.pdf",
        "name_ok": "yes",
        "doc_number": "NVN-JKR-ZZ-00-DR-A-0101",
        "revision": "P03",
        "state": "WIP",
        "purpose": "deliverable",
        "issue_purpose": "",
        "needs_naming": "yes",
        "discipline": "Architecture",
        "deliverable_id": "",
        "notes": "",
        "severity": "",
        "findings": "",
        "wip_only": "",
        "first_seen": "2026-12-29",
        "last_seen": "2026-12-29",
        "in_folder": "yes"
      },
      {
        "path": "WIP/NVN-JKR-ZZ-01-DR-M-0301_P01.pdf",
        "uploaded_name": "NVN-JKR-ZZ-01-DR-M-0301_P01.pdf",
        "proposed_name": "NVN-JKR-ZZ-01-DR-M-0301_P01.pdf",
        "name_ok": "yes",
        "doc_number": "NVN-JKR-ZZ-01-DR-M-0301",
        "revision": "P01",
        "state": "WIP",
        "purpose": "deliverable",
        "issue_purpose": "",
        "needs_naming": "yes",
        "discipline": "Mechanical (MEP)",
        "deliverable_id": "",
        "notes": "",
        "severity": "info",
        "findings": "Only in WIP - not shared yet (watchlist)",
        "wip_only": "yes",
        "first_seen": "2026-12-29",
        "last_seen": "2026-12-29",
        "in_folder": "yes"
      },
      {
        "path": "WIP/NVN-JKR-ZZ-ZZ-SH-W-0501_P01.xlsx",
        "uploaded_name": "NVN-JKR-ZZ-ZZ-SH-W-0501_P01.xlsx",
        "proposed_name": "NVN-JKR-ZZ-ZZ-SH-W-0501_P01.xlsx",
        "name_ok": "yes",
        "doc_number": "NVN-JKR-ZZ-ZZ-SH-W-0501",
        "revision": "P01",
        "state": "WIP",
        "purpose": "deliverable",
        "issue_purpose": "",
        "needs_naming": "yes",
        "discipline": "Contractor (e.g. logistics)",
        "deliverable_id": "",
        "notes": "",
        "severity": "info",
        "findings": "Only in WIP - not shared yet (watchlist)",
        "wip_only": "yes",
        "first_seen": "2026-12-29",
        "last_seen": "2026-12-29",
        "in_folder": "yes"
      }
    ]
  }
};
