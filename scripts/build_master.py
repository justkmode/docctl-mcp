"""Build or refresh the master document list for a project folder.

Usage (in the VS Code terminal, from the repo folder):
    uv run python scripts/build_master.py                      -> the sample folder
    uv run python scripts/build_master.py "C:\\path\\to\\folder"  -> your own folder

What it does:
    1. finds every file in the folder (and its sub-folders)
    2. writes/refreshes docctl_master.csv IN that folder
       (columns you filled in yourself are kept)
    3. adds today's numbers to docctl_history.csv
Open docctl_master.csv in Google Sheets, LibreOffice or Excel.
"""
import sys
from pathlib import Path

from docctl_mcp.master import MASTER_FILE, update_master

REPO = Path(__file__).resolve().parents[1]


def main() -> None:
    folder = Path(sys.argv[1]) if len(sys.argv) > 1 else REPO / "sample_project_delivery"
    if not folder.is_dir():
        sys.exit(f"Folder not found: {folder}")

    s = update_master(folder)
    print(f"Master list written: {folder / MASTER_FILE}")
    print(f"  {s['files']} files | {s['names_ok']} of {s['needs_naming']} names OK"
          f" | {s['with_findings']} need action | {s['info_only']} info only"
          f" | {s['wip_only']} on the WIP watchlist | {s['missing']} missing")


if __name__ == "__main__":
    main()
