# DocCtl - Document Assistant

[![CI](https://github.com/justkmode/docctl-mcp/actions/workflows/ci.yml/badge.svg)](https://github.com/justkmode/docctl-mcp/actions/workflows/ci.yml)

**An AI document controller for construction projects.**
docctl-mcp checks a project folder against ISO 19650 naming rules and the document register. It runs as an MCP server, so you can ask an AI assistant in plain language: *"Which documents have problems?"*

Python · runs locally · no paid services.

**[▶ Live demo](https://justkmode.github.io/docctl-mcp/demo/)** — dashboard and document list with real results from the sample projects.

## How it works

```mermaid
flowchart LR
    U(["👷 You<br/>'Which documents<br/>have problems?'"])
    AI["🤖 AI assistant<br/>Claude Desktop or<br/>local Ollama model"]
    M["⚙️ docctl-mcp<br/>MCP server"]
    C1["📐 Naming check<br/>ISO 19650-style rules"]
    C2["📋 Register check<br/>folder vs register"]
    P[("📁 Project folder<br/>+ register.csv")]

    U -- asks --> AI
    AI -- picks a tool --> M
    M --> C1
    M --> C2
    C1 --> P
    C2 --> P
    M -. results .-> AI
    AI -. plain-language answer .-> U

    classDef person fill:#F4F2ED,stroke:#D6A36B,color:#111B2A
    classDef ai fill:#111B2A,stroke:#69CFC0,color:#F4F2ED
    classDef server fill:#69CFC0,stroke:#111B2A,color:#111B2A
    classDef check fill:#A9B99A,stroke:#111B2A,color:#111B2A
    classDef data fill:#F4F2ED,stroke:#111B2A,color:#111B2A
    class U person
    class AI ai
    class M server
    class C1,C2 check
    class P data
```

## Why ISO 19650

ISO 19650 is the international standard for managing information on building projects with BIM (Building Information Modelling). One of its basic ideas: every document gets a structured name, so everyone on the project can see at a glance what a file is, who made it and which revision it is. docctl-mcp checks file names against an ISO 19650-style naming convention.

## The problem

On construction projects, document control is mostly manual work. A document controller checks hundreds of files by hand:

- **Wrong names:** `Ground floor plan FINAL v2.pdf` instead of `NVN-JKR-ZZ-00-DR-A-0001_P01.pdf`
- **Unregistered files:** a drawing is in the folder, but nobody added it to the register
- **Missing files:** the register lists a drawing that isn't in the folder
- **Revision mismatches:** the register says `P01`, the file says `P02`, and someone builds from the wrong drawing
- **Duplicate revisions:** `P01` and `P02` of the same drawing sit side by side in the folder

These mistakes are easy to make, slow to find and expensive on site.

## What it does

docctl-mcp automates these checks and lets AI assistants use them as tools:

1. **Checks names** against the ISO 19650-style convention and explains exactly which field is wrong.
2. **Compares the folder with the register** and finds unregistered files, missing files, revision mismatches and duplicate revisions.
3. **Builds a master document list** for a whole project folder: every file, its CDE state, a proposed correct name and findings, written as a CSV next to the documents. Columns the document controller fills in are kept on every run.
4. **Gives the results to an AI client** (Claude Desktop or a local Ollama model), which picks the right tool and explains the answer in plain language.

The naming convention:

```
NVN-JKR-ZZ-00-DR-A-0001_P01.pdf
Project-Originator-Volume-Level-Type-Role-Number_Revision.Extension
```

## Demo

<details>
<summary>📸 See it in action: Claude Desktop using docctl-mcp (3 screenshots)</summary>

![Claude calling the list_documents tool](docs/images/claude-demo-list-documents.png)

![Claude's answer: naming problems with suggested fixes](docs/images/claude-demo-answer.png)

![Claude using check_naming on a single filename](docs/images/claude-demo-check-naming.png)

</details>

## Architecture

```mermaid
flowchart LR
    DC(["👷 Document controller<br/>(human in the loop)"])

    subgraph Clients
        CD["Claude Desktop"]
        OA["Local Ollama agent<br/>(agent_mcp.py)"]
    end

    subgraph Server["docctl-mcp server (read-only checks)"]
        S["server.py<br/>MCP tools"]
        R["register.py<br/>folder vs register"]
        N["naming.py<br/>rules engine"]
    end

    subgraph Data["Project folder"]
        D["documents/"]
        REG["register.csv"]
    end

    subgraph Follow["Follow-up"]
        J["jira_client.py<br/>(v0, run manually)"]
        JC["Jira Cloud"]
    end

    DC -- asks --> CD
    DC -- asks --> OA
    CD -- "MCP over stdio" --> S
    OA -- "MCP over stdio" --> S
    S --> R
    S --> N
    R --> N
    S -- reads --> D
    R -- reads --> REG
    CD -. "answer + suggested fixes" .-> DC
    DC -- "fixes files" --> D
    DC -- "updates register" --> REG
    DC -- "decides what needs a ticket" --> J
    J -- "REST API" --> JC
    S -. "planned v1: audit results to tickets" .-> J

    classDef person fill:#F4F2ED,stroke:#D6A36B,color:#111B2A
    classDef ai fill:#111B2A,stroke:#69CFC0,color:#F4F2ED
    classDef server fill:#69CFC0,stroke:#111B2A,color:#111B2A
    classDef data fill:#F4F2ED,stroke:#111B2A,color:#111B2A
    classDef follow fill:#A9B99A,stroke:#111B2A,color:#111B2A
    class DC person
    class CD,OA ai
    class S,R,N server
    class D,REG data
    class J,JC follow
```

docctl-mcp only reads and reports. A person always decides what to fix and what becomes a Jira ticket.

The code has three layers, each with one job:

- **`naming.py`: rules engine.** The naming standard is stored as data (regex patterns and lists of allowed values), not code. To change the standard, you edit the tables, not the logic.
- **`register.py`: reconciliation.** Compares the filenames in the folder with the register CSV. It reuses the parser from `naming.py` and doesn't write its own.
- **`server.py`: MCP interface.** Makes the checks available to any MCP client. The AI decides which tool to call by reading the tool descriptions.

## MCP tools

| Tool | What it does |
| --- | --- |
| `check_naming` | Checks one filename and lists every field that breaks the convention |
| `list_documents` | Lists all documents in the folder with their naming result (optionally only the problems) |
| `audit_folder` | Full audit in one call: naming problems, files not in the register, register entries without a file, revision mismatches and duplicate revisions |
| `cde_document_list` | Document list across the CDE states WIP, SHARED and PUBLISHED: one row per document with its revision in each state, the register revision and findings |

## How to run it

Requires [uv](https://docs.astral.sh/uv/). Run all commands from the repo root.

```bash
git clone https://github.com/justkmode/docctl-mcp.git
cd docctl-mcp
uv sync                                  # install dependencies
uv run python -m docctl_mcp.server       # start the MCP server (stdio)
uv run python scripts/check_folder.py    # quick naming check, no AI needed
```

The repo includes a sample project (`sample_project/`) with 21 files and a register. Some problems are planted on purpose: lowercase names, an unknown document type, a missing field, a wrong revision format, an `.exe` file and an unregistered drawing.

**Claude Desktop:** go to *Settings → Developer → Edit config* and add:

```json
{
  "mcpServers": {
    "docctl": {
      "command": "uv",
      "args": ["--directory", "PATH/TO/docctl-mcp", "run", "python", "-m", "docctl_mcp.server"]
    }
  }
}
```

**Use your own project:** by default DocCtl audits the sample project. To audit a real project, point the environment variable `DOCCTL_PROJECT` at a folder that contains a `documents/` folder and a `register.csv`. In Claude Desktop, add it to the config above:

```json
"env": { "DOCCTL_PROJECT": "C:/path/to/your/project" }
```

For a quick check in PowerShell:

```powershell
$env:DOCCTL_PROJECT = "C:\path\to\your\project"
uv run python scripts/check_folder.py
```

**CDE states (WIP / SHARED / PUBLISHED):** put the documents in `documents/WIP`, `documents/SHARED` and `documents/PUBLISHED`, and ask for the document list (`cde_document_list`). A document's number (its name without the revision) is its identity, so `..._P03` in WIP, `..._P02` in SHARED and `..._C01` in PUBLISHED become one row. Try it with the included example:

```powershell
$env:DOCCTL_PROJECT = "sample_project_cde"
```

| Doc number | Title | WIP | SHARED | PUBLISHED | Register | Findings |
|---|---|---|---|---|---|---|
| NVN-JKR-ZZ-00-DR-A-0001 | Ground floor plan | P03 | P02 | C01 | C01 | ✓ |
| NVN-JKR-ZZ-01-DR-A-0002 | First floor plan | | C01 | | P01 | C revision in SHARED · register says P01 |
| NVN-JKR-ZZ-02-DR-A-0004 | | P01 | | | | Only in WIP, not shared yet |
| NVN-JKR-ZZ-RF-DR-A-0003 | Roof plan | | | P02 | P02 | P revision in PUBLISHED |
| NVN-JKR-ZZ-ZZ-DR-A-0005 | Facade detail | | | | P01 | In the register, but no file |
| – | Section sketch v2.pdf | ✓ | | | | Name does not follow the convention |

Every file is listed, also sketches in WIP with a free name, so the list gives a full overview.

**Master document list:** point DocCtl at any project folder (for example a SharePoint folder synced to File Explorer):

```powershell
uv run python scripts/build_master.py "C:\path\to\your\project"
```

DocCtl finds every file in the folder and its sub-folders and writes two files into that folder:

- `docctl_master.csv`: one row per file, with the name as uploaded, a **proposed correct name** (only when the fix is certain, for example a Windows copy `(1)` or lower-case letters), the CDE state taken from the folder name (WIP / SHARED / PUBLISHED), the discipline suggested from the role code, and findings.
- `docctl_history.csv`: one line per day with the counts, as the start of a history over time.

The document controller fills in the **human columns** once: `purpose` (deliverable, reference...), `issue_purpose` (IFR, IFA, IFC...), `needs_naming` (`no` for photos, minutes and other reference files), `discipline`, `deliverable_id` and `notes`. DocCtl never overwrites them.

Every finding has a **severity**: `warning` needs action (a wrong name in SHARED, a P revision in PUBLISHED, an issue purpose in the wrong state such as IFR in PUBLISHED), `info` is only good to know. Names in WIP are info only, and files that exist only in WIP appear on the **WIP watchlist**, because they will probably reach SHARED later. See [docs/status-codes.md](docs/status-codes.md) for the issue purposes, the ISO 19650 status codes and the stages per country. A file that disappears stays in the list, flagged "no longer in folder". Open the CSV in Google Sheets, LibreOffice or Excel. Try it on the included example, `sample_project_delivery/`, with 15 files across architecture, structural, MEP and logistics.

**Fully offline with Ollama:** run `ollama serve` with the `qwen2.5:3b` model pulled, then:

```bash
uv run python scripts/agent_mcp.py
```

This agent starts the server as a real MCP client, converts the tools into Ollama's function-calling format and answers from the results.

## Tests and CI

```bash
uv run pytest           # test suite (naming, register, CDE states, master list)
uv run ruff check .     # lint
```

GitHub Actions runs `uv sync --locked`, `ruff` and `pytest` on every push and pull request (`.github/workflows/ci.yml`).

## Jira integration (v0)

`scripts/jira_client.py` is a first step towards turning audit results into tickets. It creates one Jira issue through the REST API, using basic auth with an API token.

Credentials are read from a local `.env` file, which git ignores:

```
JIRA_URL=https://your-site.atlassian.net
JIRA_EMAIL=you@example.com
JIRA_API_TOKEN=...
```

```bash
uv run python scripts/jira_client.py     # prints 201 and the new issue key
```

v0 is a proof of connection. Every run creates a new issue, which v1 will fix.

## Roadmap

- [x] Naming rules engine with tests
- [x] Folder vs register reconciliation (`audit_folder`)
- [x] MCP server working in Claude Desktop
- [x] Local Ollama agent over MCP, fully offline
- [x] CI with GitHub Actions
- [x] Jira v0: create an issue via REST API
- [x] **Jira v1, idempotent:** search for an open issue first and only create one if none exists, so repeated audits don't make duplicate tickets
- [x] **Duplicate revisions:** report a drawing that is in the folder in more than one revision
- [x] **Friendly error messages:** plain-language explanations for badly structured filenames
- [x] **Any project folder:** choose the project with `DOCCTL_PROJECT`
- [x] **Real folders:** ignore system files (Thumbs.db, desktop.ini, Office lock files) and sub-folders; accept `.PDF`; recognise Windows copies like `(1)`
- [x] **CDE states:** one document list across WIP, SHARED and PUBLISHED (P revisions shared, C revisions published)
- [x] **Demo page:** dashboard and CDE document list on GitHub Pages (`docs/demo/`), data exported by `scripts/export_demo.py`
- [x] **Master document list v1:** scan a whole project folder, propose correct names, keep the document controller's own columns, daily history (`scripts/build_master.py`)
- [x] **Issue purposes (M1.1):** `issue_purpose` column (IFR, IFA, IFC...) checked against the CDE state, severity (warning / info), WIP naming as info only, WIP watchlist
- [x] **Repository layout:** labs, enterprise twin and Architecture Decision Records (ADRs)
- [ ] **Project profile (M1.2):** issue purposes, stages and checkpoints per project (German, Danish, French...)
- [ ] **Excel working view (M1.3)** and **HTML report (M1.4)**
- [ ] **Deliverables v1:** a deliverables list with owner, YBL 18 phase and due date, then planned vs actual and expected dates
- [ ] **Status codes:** check S/A status codes against P/C revisions
- [ ] **n8n scheduled audit:** run `audit_folder` every night and write the results to Notion and Jira
- [ ] **Model evaluation:** compare local models (Ollama + Hugging Face) on choosing the right tool and getting the answer right

## Repository layout

One product, with room to experiment around it ([ADR-001](docs/decisions/ADR-001-one-project-clear-modules.md)):

```
docctl-mcp/
├── src/docctl_mcp/       the product: the DocCtl engine and its MCP server
├── tests/                tests for the engine
├── scripts/              commands you run (build the master list, export the demo, Jira)
├── sample_project*/      synthetic sample projects
├── labs/                 experiments with tools (n8n, Hugging Face, Streamlit...), using DocCtl from the outside
└── docs/
    ├── demo/             the demo page on GitHub Pages
    ├── decisions/        Architecture Decision Records: why DocCtl is built this way
    ├── enterprise-twin/  how each capability would look with Microsoft tools
    └── status-codes.md   issue purposes, ISO status codes, stages per country
```

## Tech

Python 3.12 · MCP Python SDK v2 · uv · pytest · ruff · GitHub Actions · Ollama · Jira REST API

## About

Built by [Justyna Krokowska](https://github.com/justkmode), Cloud & Automation Engineer, as a bridge between document control in construction and AI-powered automation.
It grew out of [document-control-automated](https://github.com/justkmode/document-control-automated), my first Python script for scanning project folders and checking PDF information.