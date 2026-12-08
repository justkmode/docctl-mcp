window.DOCCTL_DATA = {
  "generated": "2026-12-08 11:29",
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
  }
};
