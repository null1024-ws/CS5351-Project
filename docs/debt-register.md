# Debt register

Course categories, including the ones that are empty.

| Category | Item |
|---|---|
| Prompt rot | `prompts/prompt_v1.0.yaml` describes the pre-change debate behavior. It is not a verbatim copy of the pin's prompt strings. A later edit should diff it against `debate_turn.py` if the wording drifts. |
| Hallucinated dependencies | None recorded. The course CI installs the pin's existing `dev` extra plus `pyyaml` and `jsonschema` for the registry check. |
| Untouchable code | The pin's tests assume `tradingagents/` and `tests/` are siblings. That is why the tree is `src/TradingAgents/` and not a flattened `src/tradingagents/`. See ADR 002. |
| Hidden dependencies | The editable install must point at `src/TradingAgents`. An older install from `TradingAgents/` at the repository root will import the wrong tree. |
| Agent-induced bloat | The governance files required by the tree are present. Do not add a second blueprint under `docs/architecture/`. |
| Evaluation debt | The ten paired AAPL 2024-03-28 runs were not executed. NFR-PERF-001, NFR-COST-001, and the human half of NFR-QUAL-001 have no live result. |
| Guardrail debt | GitHub branch protection is not enabled by the workflow file. The owner has to require the CI checks and a human review. `.opencode/rules.md` is not enforced by a running OpenCode process in these Cursor sessions. |
| Human / cognitive debt | Student names, student IDs, the five transcripts, and the reflections in `Report.md` are unfilled. The review memo is pending. |
