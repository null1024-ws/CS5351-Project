# OpenCode rules

Human-only file. The coding agent does not edit this file. A human edits it when a requirement change needs a context update, and does that within one sprint of the change.

- Read `AGENTS.md`, then `Prompt.md`. Plan, then wait.
- Do not write outside the allow-list in `docs/architecture/permission-model.md`.
- Do not add a dependency that the pin does not already use unless an ADR says so.
- Each new feature has at least one negative test: a case that must fail closed. For the call budget, the call past the ceiling is not made. For ratings, unreadable text is `REVIEW`, never Hold.
- Do not change `rating.py`, `invocation_budget.py`, or the budget branch in `trading_graph.py` without an ADR and a human approval.
- Do not print, commit, or paste an API key.
- Do not invent student names, student IDs, transcript files, or measured quality scores.
- Keep `BUDGET_EXHAUSTED` distinct from `REVIEW`.
