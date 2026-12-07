from docctl_mcp.config import project_paths
from docctl_mcp.naming import check_naming

# Same project folder as the MCP server: DOCCTL_PROJECT, or the sample project
documents, _ = project_paths()
for f in sorted(documents.iterdir()):
    print(f.name, check_naming(f.name))
