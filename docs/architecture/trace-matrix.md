# Trace matrix

"Live measured" means a paired run with provider credentials has been recorded. None of the percentage thresholds are live measured. Offline evidence is a test or a code path, not a claim that the threshold passed.

| ID | Enforcing module | Test or evidence | CI | Runtime monitor |
|---|---|---|---|---|
| FR-001 | `graph/trading_graph.py` date check | `tests/test_date_boundaries.py`, `tests/test_tool_date_enforcement.py` | Regression suite | Rejected future or malformed date |
| FR-002 | `graph/setup.py`, `graph/analyst_execution.py` | Analyst and vendor tests | Regression suite | Report sections for the selected analysts |
| FR-003 | `agents/researchers/`, `agents/managers/research_manager.py` | `tests/test_debate_opening.py`, `tests/test_graph_end_to_end.py` | Regression suite | Bull history, bear history, investment plan |
| FR-004 | `agents/schemas.py`, `agents/researchers/debate_turn.py` | `tests/test_added_requirements.py`, `test/offline/test_discussion_and_budget.py` | Regression suite and offline tests | Four headings, or `Structured output: degraded` |
| FR-005 | `agents/trader/trader.py` | `tests/test_structured_agents.py` | Regression suite | Trader proposal fields |
| FR-006 | `agents/risk_mgmt/`, `agents/managers/portfolio_manager.py` | `tests/test_rating_integrity.py`, end-to-end graph test | Regression suite | Final rating line |
| FR-007 | `graph/run_metrics.py`, `reporting.py` | `tests/test_added_requirements.py`, `tests/test_reporting.py` | Regression suite | Report header and `run_metrics.json` |
| FR-008 | `tradingagents/backtest.py`, `memory/` | `tests/test_backtest.py`, `tests/test_memory_pointintime.py` | Regression suite | Backtest summary and memory log |
| FR-009 | `graph/invocation_budget.py`, `graph/trading_graph.py` | `tests/test_added_requirements.py`, end-to-end one-call budget test | Regression suite | `final_rating: BUDGET_EXHAUSTED` and the named budget |
| NFR-PERF-001 | `graph/run_metrics.py` elapsed time; history dedup in `debate_turn.py` | Comparison helper on synthetic samples only | Offline helper test | `elapsed_seconds` |
| NFR-COST-001 | Same history dedup; token record | `token_report` marks missing usage `unavailable` | Offline helper test | Token status in the report |
| NFR-QUAL-001 | `discussion_record_compliant` | Offline structural examples. Human 4.0/5 is not scored | Offline tests | Degraded marker fails the structural check |
| NFR-REL-001 | `dataflows/` as-of windows, memory as-of | `tests/test_news_lookahead.py`, `tests/test_social_lookahead.py`, `tests/test_fundamentals_lookahead.py` | Regression suite | Data window ending on the trade date |
| INV-001 | No broker client | Review plus absence of an order API | Not a separate job yet | Decision text is not an order |
| INV-002 | `agents/rating.py` | `tests/test_rating_integrity.py` | Regression suite | `REVIEW` versus a five-tier rating |
| INV-003 | `run_settings` allow-list | `tests/test_reporting.py` | Regression suite | Settings block in the report |
| GOV-001 | `AGENTS.md`, `Prompt.md`, `docs/ai-use-log.yaml` | AI-use log gate in `.github/workflows/ci.yml` | AI-use log gate | Log entry for a code or prompt change |
| SEC-001 | Environment-based credentials | `tests/test_api_key_env.py` | Regression suite | No secret in `run_settings` |

Paths are under `src/TradingAgents/` unless they start with `test/` or `docs/`.
