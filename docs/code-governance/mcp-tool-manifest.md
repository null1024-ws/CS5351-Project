# MCP tool manifest

This repository does not grant the coding agent a project MCP server of its own. The tools below are the ones a session may use. A tool that is not listed is out of scope for the course work.

| Tool class | Who may call it | Constraint |
|---|---|---|
| Read and search the repository | Coding agent, verification | Read the allow-list in `docs/architecture/permission-model.md` |
| Edit source, tests, docs, and prompts | Coding agent, after `Prompt.md` approval for a new round | No edits to `.opencode/rules.md`. No credential files |
| Shell for pytest, ruff, and the registry validator | Coding agent, verification | Do not print environment variables that hold keys |
| Git commit and push of the working branch | Coding agent when the human asked for the change | Do not commit or push `main` |
| GitHub pull-request update | Coding agent | Preserve a human edit of the title or the description |
| Web fetch for public course or upstream docs | Coding agent | No authenticated broker or trading endpoint |
| Application data vendors (Yahoo, SEC EDGAR, and the others configured in the pin) | The running analysis, not the coding agent | As-of the trade date. No order endpoint |
| Live model providers | The running analysis, and only in `test/live` when a person sets `TRADINGAGENTS_LIVE=1` | Keys come from the environment. They are not written into the repository |

The coding agent does not get a tool that posts to a broker, sends mail to the course leader, or writes another student's transcript.
