"""docctl-mcp: an MCP server that audits construction document folders."""
from mcp.server.mcpserver import MCPServer

from docctl_mcp.config import document_files, project_paths
from docctl_mcp.naming import check_naming as _check_naming
from docctl_mcp.register import compare_folder_to_register, load_register
from docctl_mcp.states import document_list as _document_list
from docctl_mcp.states import scan_states

mcp = MCPServer("docctl", version="0.1.0")


@mcp.tool()
def check_naming(filename: str) -> dict:
    """Check one filename against the project's ISO 19650-style naming convention.
    Returns whether it is compliant and a list of human-readable errors."""
    errors = _check_naming(filename)
    return {"filename": filename, "compliant": not errors, "errors": errors}


@mcp.tool()
def list_documents(only_problems: bool = False) -> list[dict]:
    """List all documents in the project folder with their naming check result.
    Set only_problems=True to return only non-compliant files."""
    documents, _ = project_paths()  # which project? decided in config.py
    results = []
    for f in document_files(documents):  # skips system files and sub-folders
        errors = _check_naming(f.name)
        if only_problems and not errors:
            continue
        results.append({"filename": f.name, "compliant": not errors, "errors": errors})
    return results

@mcp.tool()
def audit_folder() -> dict:
    """Audit the whole project folder: naming problems, files missing from the register, register entries without a file, revision mismatches, and drawings that are in the folder in more than one revision."""
    documents, register_file = project_paths()  # which project? decided in config.py
    filenames = []
    naming_issues = []
    for f in document_files(documents):  # skips system files and sub-folders
        filenames.append(f.name)
        errors = _check_naming(f.name)
        if errors:
            naming_issues.append({"filename": f.name, "errors": errors})
        
    register = load_register(register_file)
    comparison = compare_folder_to_register(filenames, register)

    return {
        "naming_issues": naming_issues,
        "not_in_register": comparison["not_in_register"],
        "missing_files": comparison["missing_files"],
        "revision_mismatch": comparison["revision_mismatch"],
        "duplicate_revisions": comparison["duplicate_revisions"],
}



@mcp.tool()
def cde_document_list() -> list[dict]:
    """Document list across the CDE states WIP, SHARED and PUBLISHED (folders inside documents/).
    One row per document: its revision in each state, the register revision, and findings
    such as a P revision in PUBLISHED, a C revision in SHARED or a document that is only in WIP.
    Every file is listed, also files whose name does not follow the naming convention."""
    documents, register_file = project_paths()  # which project? decided in config.py
    return _document_list(scan_states(documents), load_register(register_file))


if __name__ == "__main__":
    mcp.run()