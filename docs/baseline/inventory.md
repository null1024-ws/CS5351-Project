# Baseline inventory

Step 1 of `development-plan.md`. Shen Wang confirmed the five added requirements for implementation on 2026-11-18. ADR 001 vendors the pin. ADR 002 places it at `src/TradingAgents/`. This file still has no live baseline timing.

## Pin

| Item | Value |
|---|---|
| Course repository commit recorded for this inventory | `6065bd38bb774fdad9534470af958d668f79c51a` on `main` |
| `TradingAgents` upstream pin | `9fa1196fffbcfd9de5146d2dd2869df84ab99838` |
| Upstream | `https://github.com/TauricResearch/TradingAgents` |

The vendored tree started from that pin. ADR 001 records why it is ordinary files rather than a submodule pointer. ADR 002 records the move from the repository root to `src/TradingAgents/`. The pin commit was not changed.

## Module boundaries

| Area | Location |
|---|---|
| CLI | `src/TradingAgents/cli/` (`main.py`, `run.py`, `stats_handler.py`, `display.py`) |
| Graph workflow | `src/TradingAgents/tradingagents/graph/` (`setup.py`, `trading_graph.py`, `conditional_logic.py`, `analyst_execution.py`, `propagation.py`) |
| Analysts | `src/TradingAgents/tradingagents/agents/analysts/` (market, sentiment, news, fundamentals) |
| Research debate | `src/TradingAgents/tradingagents/agents/researchers/` |
| Trader | `src/TradingAgents/tradingagents/agents/trader/` |
| Risk analysts | `src/TradingAgents/tradingagents/agents/risk_mgmt/` (aggressive, neutral, conservative) |
| Portfolio manager | `src/TradingAgents/tradingagents/agents/managers/portfolio_manager.py` |
| Data vendors | `src/TradingAgents/tradingagents/dataflows/vendors/` (Yahoo, Alpha Vantage, SEC EDGAR, Reddit, Stocktwits, FRED, Polymarket) |
| Memory | `src/TradingAgents/tradingagents/memory/` |
| Reporting | `src/TradingAgents/tradingagents/reporting.py`, `report_html.py` |
| Backtest | `src/TradingAgents/tradingagents/backtest.py` |

The pin's tests stay in `src/TradingAgents/tests/`, beside the package. Course checks that are not part of the pin are `test/offline/` and `test/live/`.

## Must requirements

The five added requirements are implemented on this branch. The rows below are the baseline and the course rules. They are not the five additions.

| ID | Status | Where it already lives | Existing tests | Gap still open |
|---|---|---|---|---|
| FR-001 | `baseline_requirement` | `trading_graph.py` `_validate_trade_date` rejects a non `YYYY-MM-DD` value and a future date. Ticker identity is resolved outside that function. | `test_date_boundaries.py` and related date tests | One acceptance pass that covers both the CLI and the programmatic entry for an invalid ticker and a bad configuration is not established as a course `test/offline` case. |
| FR-002 | `baseline_requirement` | `graph/setup.py` and `graph/analyst_execution.py` assemble the selected analysts. Analyst modules are under `agents/analysts/`. | Analyst and data-vendor tests under `src/TradingAgents/tests/` | Report coverage of enabled analysts versus missing data is baseline behavior. Do not treat partial coverage as a new requirement. |
| FR-003 | `baseline_requirement` | `agents/researchers/`, `graph/conditional_logic.py`, `graph/setup.py` | `test_debate_opening.py` | Keep the round cap. Structural changes wait for an approved ADR. |
| FR-005 | `baseline_requirement` | `TraderProposal` in `agents/schemas.py`; `agents/trader/trader.py` | `test_structured_agents.py` | Keep Buy/Hold/Sell. Do not guess missing prices. |
| FR-006 | `baseline_requirement` | `agents/risk_mgmt/`, `agents/managers/portfolio_manager.py`, `agents/rating.py` (`REVIEW` is not Hold) | `test_rating_integrity.py` | Keep three risk perspectives and the five ratings. |
| FR-007 | `baseline_plus_proposed_metrics` | `reporting.py` writes the shared Markdown report tree for CLI and programmatic runs. `cli/stats_handler.py` counts LLM calls, tool calls, and tokens in memory. `reporting.py` header stores date, rating, models, analysts, rounds, and vendor names. It does not write token totals or stage timings. | `test_reporting.py` | Persisting available metrics is still a proposal inside this baseline requirement. It is not FR-009 and it is not one of the five added requirements by itself. |
| FR-008 | `baseline_requirement` (Should, not Must) | `backtest.py`, `memory/` | `test_backtest.py`, `test_memory_pointintime.py` | Reuse. Do not rewrite. Not part of the five additions. |
| NFR-REL-001 | `baseline_invariant` | As-of handling in the graph and data tools | `test_news_lookahead.py`, `test_social_lookahead.py`, `test_fundamentals_lookahead.py`, `test_tool_date_enforcement.py` | Violation count target remains 0. This is a baseline rule, not an added requirement. |
| INV-001 | `zero_tolerance` | No live-order path is part of this course project | Not a new test in this change | Stays a course safety rule. |
| INV-002 | `zero_tolerance` | `agents/rating.py` maps an unreadable rating to `REVIEW` | `test_rating_integrity.py` | Stays a course safety rule. FR-009 must not reuse this signal without saying the cause is budget exhaustion. |
| INV-003 | `zero_tolerance` | Report writer does not take API keys as report fields | `test_get_scrubbed.py`, `test_api_key_env.py` | Stays a course safety rule. |
| GOV-001 | `course_process_requirement` | `AGENT_LOG.md` and `docs/ai-use-log.yaml` exist. Root CI checks that a code or prompt diff includes the AI-use log. | `.github/check_course_gates.py` | Course process rule, not an added product requirement. A human has not signed the log. |
| SEC-001 | `course_security_requirement` | LLM clients read credentials from the environment | `test_api_key_env.py` | Course security rule, not an added product requirement. |

The five added requirements are approved for implementation: FR-004, NFR-QUAL-001, NFR-PERF-001, NFR-COST-001, and FR-009. Their code is on this branch. The percentage and human-score thresholds are not live measurements.

## D8 source layout

Decided in ADR 001 and ADR 002. The pinned tree is vendored under `src/TradingAgents/`. Course offline checks are under `test/offline/`. Live runs are under `test/live/` and stay skipped unless a person sets `TRADINGAGENTS_LIVE=1`. The package and the pin's tests stay siblings so the existing suite still imports them.

## What was not measured

The evaluation case is frozen in `docs/baseline/evaluation-protocol.md`: the paper's 1 January 2024–29 March 2024 universe, and ten paired course runs of AAPL on 2024-03-28 with this pin's default models on both sides. Those live runs were not executed. p50, p95, token totals, success rate, a 90% structural rate on that set, and a human quality score are therefore not available. Missing token totals must not be written as zero later.

Gate G1 is not passed. Another member cannot reproduce a live baseline number from this note, because no live baseline number was produced. The D8 decision is ADR 001 together with ADR 002.
