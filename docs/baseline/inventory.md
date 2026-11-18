# Baseline inventory

Step 1 of `development-plan.md`, items that can be recorded without a team decision. Gate G0 is still open. This file does not approve FR-004, NFR-QUAL-001, NFR-PERF-001, NFR-COST-001, or FR-009, and it does not choose the D8 layout.

## Pin

| Item | Value |
|---|---|
| Course repository commit recorded for this inventory | `6065bd38bb774fdad9534470af958d668f79c51a` on `main` |
| `TradingAgents` submodule | `9fa1196fffbcfd9de5146d2dd2869df84ab99838` |
| Upstream | `https://github.com/TauricResearch/TradingAgents` |

The submodule pointer matches the pin required by the development plan. It was not moved.

## Module boundaries

| Area | Location |
|---|---|
| CLI | `TradingAgents/cli/` (`main.py`, `run.py`, `stats_handler.py`, `display.py`) |
| Graph workflow | `TradingAgents/tradingagents/graph/` (`setup.py`, `trading_graph.py`, `conditional_logic.py`, `analyst_execution.py`, `propagation.py`) |
| Analysts | `TradingAgents/tradingagents/agents/analysts/` (market, sentiment, news, fundamentals) |
| Research debate | `TradingAgents/tradingagents/agents/researchers/` |
| Trader | `TradingAgents/tradingagents/agents/trader/` |
| Risk analysts | `TradingAgents/tradingagents/agents/risk_mgmt/` (aggressive, neutral, conservative) |
| Portfolio manager | `TradingAgents/tradingagents/agents/managers/portfolio_manager.py` |
| Data vendors | `TradingAgents/tradingagents/dataflows/vendors/` (Yahoo, Alpha Vantage, SEC EDGAR, Reddit, Stocktwits, FRED, Polymarket) |
| Memory | `TradingAgents/tradingagents/memory/` |
| Reporting | `TradingAgents/tradingagents/reporting.py`, `report_html.py` |
| Backtest | `TradingAgents/tradingagents/backtest.py` |

Tests today live in `TradingAgents/tests/`, not in a course `test/offline` and `test/live` split.

## Must requirements

Proposed additions are listed only so they stay separate. They are not implemented here.

| ID | Status | Where it already lives | Existing tests | Gap still open |
|---|---|---|---|---|
| FR-001 | `baseline_requirement` | `trading_graph.py` `_validate_trade_date` rejects a non `YYYY-MM-DD` value and a future date. Ticker identity is resolved outside that function. | `test_date_boundaries.py` and related date tests | One acceptance pass that covers both the CLI and the programmatic entry for an invalid ticker and a bad configuration is not established as a course `test/offline` case. |
| FR-002 | `baseline_requirement` | `graph/setup.py` and `graph/analyst_execution.py` assemble the selected analysts. Analyst modules are under `agents/analysts/`. | Analyst and data-vendor tests under `TradingAgents/tests/` | Report coverage of enabled analysts versus missing data is baseline behavior. Do not treat partial coverage as a new requirement. |
| FR-003 | `baseline_requirement` | `agents/researchers/`, `graph/conditional_logic.py`, `graph/setup.py` | `test_debate_opening.py` | Keep the round cap. Structural changes wait for an approved ADR. |
| FR-005 | `baseline_requirement` | `TraderProposal` in `agents/schemas.py`; `agents/trader/trader.py` | `test_structured_agents.py` | Keep Buy/Hold/Sell. Do not guess missing prices. |
| FR-006 | `baseline_requirement` | `agents/risk_mgmt/`, `agents/managers/portfolio_manager.py`, `agents/rating.py` (`REVIEW` is not Hold) | `test_rating_integrity.py` | Keep three risk perspectives and the five ratings. |
| FR-007 | `baseline_plus_proposed_metrics` | `reporting.py` writes the shared Markdown report tree for CLI and programmatic runs. `cli/stats_handler.py` counts LLM calls, tool calls, and tokens in memory. `reporting.py` header stores date, rating, models, analysts, rounds, and vendor names. It does not write token totals or stage timings. | `test_reporting.py` | Persisting available metrics is still a proposal inside this baseline requirement. It is not FR-009 and it is not one of the five added requirements by itself. |
| FR-008 | `baseline_requirement` (Should, not Must) | `backtest.py`, `memory/` | `test_backtest.py`, `test_memory_pointintime.py` | Reuse. Do not rewrite. Not part of the five additions. |
| NFR-REL-001 | `baseline_invariant` | As-of handling in the graph and data tools | `test_news_lookahead.py`, `test_social_lookahead.py`, `test_fundamentals_lookahead.py`, `test_tool_date_enforcement.py` | Violation count target remains 0. This is a baseline rule, not an added requirement. |
| INV-001 | `zero_tolerance` | No live-order path is part of this course project | Not a new test in this change | Stays a course safety rule. |
| INV-002 | `zero_tolerance` | `agents/rating.py` maps an unreadable rating to `REVIEW` | `test_rating_integrity.py` | Stays a course safety rule. FR-009 must not reuse this signal without saying the cause is budget exhaustion. |
| INV-003 | `zero_tolerance` | Report writer does not take API keys as report fields | `test_get_scrubbed.py`, `test_api_key_env.py` | Stays a course safety rule. |
| GOV-001 | `course_process_requirement` | `AGENT_LOG.md` exists. `docs/ai-use-log.yaml` does not. | None | Course process rule, not an added product requirement. |
| SEC-001 | `course_security_requirement` | LLM clients read credentials from the environment | `test_api_key_env.py` | Course security rule, not an added product requirement. |

Separate proposed additions, unchanged and not implemented: FR-004 (`proposed_from_course_examples`), NFR-QUAL-001 (`proposed`), NFR-PERF-001 (`proposed_threshold`), NFR-COST-001 (`proposed_threshold`), FR-009 (`proposed_by_agent`).

## D8 source layout

Not decided. The submodule was not copied, deleted, or rewritten.

Options for a later ADR:

1. Keep the submodule as the only source tree and explain the course `src/` and `test/` paths in the ADR.
2. Vendor the pinned upstream tree into `src/` and `test/` while recording the upstream commit, without moving the submodule until the ADR says so.
3. Make `src/` a thin wrapper that imports the submodule, and keep tests split into `test/offline` and `test/live`.

## What was not measured

No fixed evaluation ticker or date was chosen. No model, analyst set, debate-round count, prompt version, data snapshot, cache state, or machine was frozen. The ten paired baseline runs were not executed. Live model calls need provider credentials and a team-chosen configuration. p50, p95, token totals, success rate, structural compliance, and a human quality score are therefore not available. Missing token totals must not be written as zero later.

Gate G1 is not passed. Another member cannot reproduce a baseline number from this note, because no baseline number was produced. The D8 decision is still open.
