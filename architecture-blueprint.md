# Architecture blueprint

This is the single master constraint document. The requirement-sheet prose also names `docs/architecture/` for the architecture set. The required tree in the project introduction (page 5) and in requirement-sheet section 5 puts this blueprint at the repository root. The other architecture files live under `docs/architecture/`. There is not a second blueprint.

## Scope

Enhance the pinned TradingAgents research system. Do not extend the lecture VHIS example. The product is stock research and a simulated decision. It does not send a live order.

The five added requirements are FR-004, NFR-QUAL-001, NFR-PERF-001, NFR-COST-001, and FR-009. Baseline behavior and the course rules INV-001, INV-002, INV-003, GOV-001, and SEC-001 stay in force and do not count as those five. The figures 20%, 25%, 90%, and 4.0/5 are registry proposals. They are not instructor-set numbers and they are not live measurements.

## Architectural drivers

- A claim in the bull/bear discussion can be traced to a report collected in that run.
- Both sides remain, and the round count stays the configured cap.
- One analysis stops at a configured LLM-call and tool-call ceiling.
- Wall-clock time and tokens are recorded. Missing token usage is `unavailable`, not zero.
- A historical run does not read data from after the analysis date.
- Model prose does not become a broker order, a forged rating, or a leaked credential.

## System boundary

In scope: the vendored application under `src/TradingAgents/`, course tests under `test/`, and the governance files at the repository root.

Out of scope: live brokerage, personalized investment advice, a promised return, and treating VHIS as the code baseline.

Upstream origin: `https://github.com/TauricResearch/TradingAgents` at `9fa1196fffbcfd9de5146d2dd2869df84ab99838`. Course repository: `https://github.com/null1024-ws/CS5351-Project`.

## Components and dependency direction

Dependencies point inward from the interface to the graph, then to agents, then to data vendors. Agents do not import the CLI. Data vendors do not import agents.

| Component | Path under `src/TradingAgents/` | Owns |
|---|---|---|
| CLI | `cli/` | One interactive run, display, and the stats callback |
| Graph | `tradingagents/graph/` | Date check, analyst wiring, debate routing, budget stop, run metrics |
| Analysts | `tradingagents/agents/analysts/` | Market, sentiment, news, fundamentals reports |
| Researchers | `tradingagents/agents/researchers/` | Bull and bear turns |
| Managers | `tradingagents/agents/managers/` | Research plan and portfolio decision |
| Trader | `tradingagents/agents/trader/` | Buy, Hold, or Sell proposal |
| Risk | `tradingagents/agents/risk_mgmt/` | Aggressive, neutral, and conservative review |
| Rating | `tradingagents/agents/rating.py` | Five-tier parse, or `REVIEW` when none can be read |
| Data | `tradingagents/dataflows/` | Vendor routing inside the as-of window |
| Memory | `tradingagents/memory/` | Decisions and settled lessons |
| Reporting | `tradingagents/reporting.py` | Markdown and HTML, plus `run_metrics.json` |

## Authority

The model may advise. Deterministic code decides the following:

- Whether the trade date is a real `YYYY-MM-DD` not in the future.
- Whether the next LLM or tool call is still inside the configured ceiling.
- Whether a bull or bear speech counts as structured. The marker `Structured output: degraded` means it does not.
- Whether a final rating is one of Buy, Overweight, Hold, Underweight, Sell, or `REVIEW`. `BUDGET_EXHAUSTED` is a separate stop, not a rating and not `REVIEW`.
- Whether a report or log contains a credential.
- That no code path submits a live order.

## Workflow

Input check, then analysts. The memory step settles due lessons beside the analysts. Bull and bear speak for the configured rounds. The research manager writes the plan. The trader proposes. Three risk perspectives speak. The portfolio manager writes the decision. The graph saves the state log and, unless the outcome is `BUDGET_EXHAUSTED`, the memory entry. Reports are written by the shared reporter.

## Permissions, verification, observability, change policy

Permissions are `docs/architecture/permission-model.md`. ADR 003 removed the OpenCode copy. Verification is `docs/code-governance/verification-constraints.md`. A run records elapsed seconds, LLM calls, tool calls, and tokens in the report header and in `run_metrics.json`.

A change to an ID, a threshold, or the scope follows `docs/req/change-rule.md` in the same change. A change to INV-001, INV-002, INV-003, or the call-budget stop needs an ADR and a human approval before the code changes. The coding agent reads `AGENTS.md`, then this file, and stops at the gates in `Prompt.md`.
