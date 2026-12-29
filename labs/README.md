# Labs: trying out tools around DocCtl

This folder is the **lab track**: small, time-boxed experiments with tools such as n8n, Hugging Face, Streamlit or OpenClaw. The **product** (the DocCtl engine) lives in `src/` and is not changed by labs.

## Rules for every lab

1. **One question.** Each lab answers one question, for example "Can n8n run DocCtl every night and email a summary?"
2. **Use DocCtl from the outside only.** Run its command, read its output files (`docctl_master.csv`, `docctl_history.csv`) or call its MCP tools. Never edit `src/` from a lab.
3. **Synthetic data only.** Use the sample projects in this repo. No real project files, exports or credentials.
4. **Time-boxed.** One or two sessions.
5. **Ends with a decision:** keep, adapt, reject, or promote into the product.

## Folder per lab

```
labs/
└── <lab-name>/
    ├── README.md      question, setup, result, screenshot, decision
    └── ...            files the lab needs (workflow export, notebook, script)
```

## Planned labs

| # | Lab | Question | Status |
|---|---|---|---|
| L0 | Jira | Can findings become Jira issues without duplicates? | Done (`scripts/jira_client.py`) |
| L1 | n8n | Can n8n run DocCtl on a schedule and email a summary (warnings + WIP watchlist)? | Next |
| L2 | Hugging Face + Ollama | Which local model picks the right DocCtl MCP tool and answers correctly? | Planned |
| L3 | Streamlit | Is an interactive dashboard on the master list useful for a project manager? | Planned |
| L4 | GitHub Actions | Can a scheduled run on the sample project publish the demo automatically? | Planned |
| L5 | OpenClaw | What does an extra MCP client add, and how do we keep it read-only and safe? | Later |

Each lab is compared with a Microsoft enterprise pattern in [`docs/enterprise-twin/`](../docs/enterprise-twin/).
