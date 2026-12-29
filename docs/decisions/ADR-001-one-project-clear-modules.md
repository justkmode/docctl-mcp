# ADR-001: One project with clear modules

**Status:** accepted · **Date:** 2026-12-29 · **Decided by:** Justyna Krokowska

## Context
DocCtl started as a naming checker and is growing towards delivery tracking (planned vs actual), dashboards and integrations. At the same time there is a wish to try out many tools (n8n, Hugging Face, OpenClaw...) and to compare them with Microsoft enterprise tools. Splitting into several repositories early would duplicate code and leave several half-finished projects.

## Decision
- **One repository, one product.** The engine lives in `src/docctl_mcp/` as separate modules: `naming`, `register`, `states`, `master`, `rules`, `server` (MCP access layer).
- **Labs** (`labs/`) try out tools and use DocCtl only from the outside: its command, its output files or its MCP tools.
- **Enterprise twin** (`docs/enterprise-twin/`) documents how each capability would look with Microsoft tools.
- A part is split into its own repository only when it gets its own users or heavy infrastructure.

## Consequences
- The core stays small, tested and deterministic.
- Experiments can be playful without breaking the product.
- Each lab ends with a decision: keep, adapt, reject or promote into the product.
