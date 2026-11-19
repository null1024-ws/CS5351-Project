# Permission model

Default for the coding agent: no read and no write, except the paths listed here. A path that is not listed is forbidden. This file is the permission model. ADR 003 removed `.opencode/permissions.jsonc`, which was a copy for an agent this team does not run.

| Role | Read | Write | Forbidden |
|---|---|---|---|
| Coding agent | `src/TradingAgents/`, `test/`, `docs/`, `prompts/`, root governance markdown, `reference/` | `src/TradingAgents/` except vendored license and upstream issue templates, `test/`, `docs/` except this permission model when a human has not asked for a permission change, `prompts/`, `AGENT_LOG.md` | `.env`, credential files, `transcripts/` names that invent a student, live broker code |
| Verification | The same read set, plus CI logs | Test output only. No product source | Editing `src/` while a review is the assigned task |
| Human reviewer | The whole repository | Any path, including this permission model | Committing a real API key |

Safety-critical paths, which need an ADR and a human approval before a change, are:

- `src/TradingAgents/tradingagents/agents/rating.py`
- `src/TradingAgents/tradingagents/graph/invocation_budget.py`
- `src/TradingAgents/tradingagents/graph/trading_graph.py` where the budget stop or the memory write is decided
- `docs/architecture/invariants.md`

The project introduction names OpenCode. This team uses Cursor, and ADR 003 removed `.opencode/`. These rules still apply to the coding agent that is started. They do not grant that agent permission to finish a round without the stop in `Prompt.md`.
