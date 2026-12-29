# ADR-003: MCP tools only read; writing files is done by a command the user runs

**Status:** accepted · **Date:** 2026-12-29

## Context
DocCtl is used by AI assistants through MCP (Claude Desktop, a local Ollama agent). The master document list, however, is written into the project folder (`docctl_master.csv`, `docctl_history.csv`). An AI assistant that can write into project folders is a bigger risk than one that can only read.

## Decision
- All **MCP tools are read-only**: they check and report.
- **Writing** happens only through a command the document controller runs on purpose: `scripts/build_master.py`.
- Columns that a person filled in are never overwritten by DocCtl.

## Consequences
- "Human in the loop" stays true: a person decides when files are written and what to fix.
- Automation (for example a nightly n8n run) uses the same command, on a folder the user chose.
- If an MCP tool that writes is ever added, it needs a new ADR with the safety rules.
