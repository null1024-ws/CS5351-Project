# Invariant register

Only INV-001, INV-002, and INV-003 are invariants. SEC-001 is a course security rule. It is listed after the register so it is not counted as an invariant or as one of the five added requirements. NFR-REL-001 is a baseline quality attribute with a zero threshold. It is not an invariant ID.

## INV-001

- Statement: model output is research and a simulated proposal. The system does not connect to a live broker or submit a live order.
- Source: INV-001. Also SRC-03 and SRC-04.
- Enforcing component: no order client exists in `src/TradingAgents/tradingagents/`. The portfolio manager writes a rating and a decision text.
- Verification: repository search for a live order call, and review that a proposal does not write an account balance.
- Runtime monitor: a completed run's `final_trade_decision` is text in the report. It is not an order acknowledgement.
- Fallback if violated: stop the run, do not retry the order, and record the event in `docs/bug-diary.md` before any further use of that path. The fallback is to refuse the call, not to "fix the bug" later.

## INV-002

- Statement: an invalid or unreadable final rating becomes `REVIEW`. It is not rewritten as Hold or as any other tradeable rating.
- Source: INV-002.
- Enforcing component: `tradingagents/agents/rating.py` (`parse_rating`, `run_rating`, `is_review`).
- Verification: `src/TradingAgents/tests/test_rating_integrity.py`.
- Runtime monitor: the report header line `- Rating:`. `REVIEW` is printed as a review case by the CLI, not as a position.
- Fallback if violated: do not store the forged rating as a position. Keep the decision text, set the signal to `REVIEW`, and leave the memory entry distinguishable from a real Hold.

`BUDGET_EXHAUSTED` is not this invariant. FR-009 uses that signal when a call ceiling is hit. The decision text names the budget. It must not be reported as `REVIEW`.

## INV-003

- Statement: reports and logs do not contain API keys, access tokens, or other credentials.
- Source: INV-003.
- Enforcing component: `TradingAgentsGraph.run_settings` writes an allow-list. Endpoints and local paths are omitted.
- Verification: `src/TradingAgents/tests/test_reporting.py` (`test_run_settings_record_the_run_without_endpoints_or_paths`) and the credential tests named in the development plan.
- Runtime monitor: the saved `run_settings` object and the report header.
- Fallback if violated: do not publish the report, remove the credential from the artifact, and record the leak path in the bug diary before the next run.

## SEC-001 (security rule, not an invariant)

Credentials enter only through environment variables or the provider's sign-in flow. They are not hard-coded in code, prompts, samples, or tests. The fallback is the same as INV-003: do not commit or display the value.
