"""Which project folder should DocCtl audit? One place decides it."""
import os
from pathlib import Path

# Used when no folder is configured: the demo project that ships with this repo
SAMPLE_PROJECT = Path(__file__).resolve().parents[2] / "sample_project"


def project_paths() -> tuple[Path, Path]:
    """Return (documents folder, register file) of the project to audit.

    Set the environment variable DOCCTL_PROJECT to a folder that contains
    a 'documents' folder and a 'register.csv'. If it is not set, the sample project is used.
    """
    # "or": an empty DOCCTL_PROJECT counts as "not set" too
    root = Path(os.environ.get("DOCCTL_PROJECT") or SAMPLE_PROJECT)
    documents = root / "documents"
    register = root / "register.csv"

    # Check before we rely on it -> a clear message instead of a crash later
    if not documents.is_dir():
        raise ValueError(f"No 'documents' folder found in {root}")
    if not register.is_file():
        raise ValueError(f"No 'register.csv' found in {root}")
    return documents, register
