"""Export real DocCtl results for the demo page (docs/demo/).

Runs the same engine as the MCP server on the two sample projects and writes
docs/demo/data.js. The page loads that file, so it works on GitHub Pages and
also when you just double-click index.html (no web server needed).

Run from the repo root:  uv run python scripts/export_demo.py
"""
import json
from datetime import datetime
from pathlib import Path

from docctl_mcp.config import SAMPLE_PROJECT, document_files
from docctl_mcp.master import MASTER_FILE, build_master, read_csv, summarize
from docctl_mcp.naming import check_naming
from docctl_mcp.register import compare_folder_to_register, load_register
from docctl_mcp.states import STATES, document_list, scan_states

REPO = Path(__file__).resolve().parent.parent
CDE_PROJECT = REPO / "sample_project_cde"
DELIVERY_PROJECT = REPO / "sample_project_delivery"
OUTPUT = REPO / "docs" / "demo" / "data.js"


def build_demo_data() -> dict:
    """Everything the demo page shows, as one dictionary."""
    # 1. Naming + register check on the flat sample project
    files = [f.name for f in document_files(SAMPLE_PROJECT / "documents")]
    naming_issues = [{"filename": f, "errors": check_naming(f)} for f in files if check_naming(f)]
    register = load_register(SAMPLE_PROJECT / "register.csv")
    comparison = compare_folder_to_register(files, register)

    # 2. Document list across the CDE states (WIP / SHARED / PUBLISHED)
    states = scan_states(CDE_PROJECT / "documents")
    rows = document_list(states, load_register(CDE_PROJECT / "register.csv"))

    # 3. Master document list (read only here: the export never writes into the sample folder)
    now = datetime.now().astimezone()
    master = build_master(DELIVERY_PROJECT, read_csv(DELIVERY_PROJECT / MASTER_FILE), now.date().isoformat())

    return {
        "generated": now.strftime("%Y-%m-%d %H:%M"),
        "naming": {
            "project": "sample_project",
            "total": len(files),
            "compliant": len(files) - len(naming_issues),
            "issues": naming_issues,
            "register": comparison,
        },
        "cde": {
            "project": "sample_project_cde",
            "counts": {state: len(states[state]) for state in STATES},
            "rows": rows,
            "with_findings": sum(1 for r in rows if r["findings"]),
        },
        "master": {
            "project": "sample_project_delivery",
            "summary": summarize(master, now.date().isoformat()),
            "rows": master,
        },
    }


if __name__ == "__main__":
    data = build_demo_data()
    # "window.DOCCTL_DATA = {...}" -> a normal <script> can load it, even from file://
    OUTPUT.write_text("window.DOCCTL_DATA = " + json.dumps(data, indent=2) + ";\n", encoding="utf-8")
    print(f"Wrote {OUTPUT.relative_to(REPO)}: {data['naming']['total']} files checked, "
          f"{len(data['cde']['rows'])} documents in the CDE list")
