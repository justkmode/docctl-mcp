# Enterprise twin: how would this work with Microsoft tools?

DocCtl is built with free, open tools. Organisations often use Microsoft 365 and Power Platform instead. For each lab, this folder records **how the same capability would look in an enterprise setting**, and what is different: identity, permissions, governance, licensing and support.

This is a **learning comparison**, not a deployment. It uses synthetic data in a personal sandbox. Nothing here runs against real project data, and no tool is installed in a work environment without approval.

## First comparison map (capabilities, not exact equivalents)

| Capability | Lab tool | Microsoft pattern | Main difference to document |
|---|---|---|---|
| Scheduled workflow | n8n | Power Automate | Power Automate cloud flows can't run Python on a laptop; they read DocCtl's **output file** instead |
| File + metadata store | Project folder | SharePoint / Microsoft Lists | Metadata columns, permissions and versioning are built in |
| Dashboard | Streamlit / HTML report | Power BI | Refresh, sharing and licensing |
| Agent / assistant | MCP clients (Claude Desktop, Ollama) | Copilot Studio | Governance, connectors, identity |
| Model evaluation | Hugging Face + Ollama | Azure AI Foundry | Hosting, data handling, cost |
| Governance | Git history, tests | Purview (retention, data loss prevention), audit logs | Policy is enforced centrally |

## Per comparison

One file per lab, for example `n8n-vs-power-automate.md`: setup steps, screenshots, what was easy, what was hard, and what would need approval at work.
