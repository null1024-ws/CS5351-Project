# AGENTS.md

Single entry point for the coding agent. The project introduction names OpenCode. This repository uses Cursor, and ADR 003 removed `.opencode/`. Read this file first on every session.

## Build target

A course enhancement of TradingAgents, pin `9fa1196fffbcfd9de5146d2dd2869df84ab99838`, checked out as ordinary files under `src/TradingAgents/`. The install and the unit suite run from that directory. Do not rebuild the system from an empty tree, and do not extend the lecture VHIS example.

## Reading order

1. `Prompt.md` — plan first, then stop for a human approval before new code.
2. `architecture-blueprint.md` — the master constraints.
3. `docs/req/requirements.yaml` — the registry. Do not add a sixth added requirement.
4. `docs/architecture/invariants.md` — INV-001, INV-002, INV-003.
5. `docs/architecture/adr/002-source-under-src.md`, ADR 001, and ADR 003.
6. `docs/code-governance/structural-constraints.md` and `verification-constraints.md`.
7. `docs/architecture/permission-model.md`.

## Code baseline

Readable: the whole repository except credential files.

Modifiable, after the approval in `Prompt.md`: `src/TradingAgents/tradingagents/`, `src/TradingAgents/cli/`, `src/TradingAgents/tests/`, `test/`, `docs/`, `prompts/`, `AGENT_LOG.md`, and this file when the human asks.

Frozen without an ADR and a human approval: the rating parser's `REVIEW` rule, the `BUDGET_EXHAUSTED` stop, the absence of a live broker, and the upstream pin identity. ADR 003 is the record that removed `.opencode/rules.md`.

## Modules and contracts

The module map is the table in `architecture-blueprint.md`. Contracts that must keep working:

- Debate routing keys: `bull_history`, `bear_history`, `history`, `current_response`, `count`. A bull or bear speech starts with `Bull` or `Bear`.
- `run_rating` returns the state's `final_rating` when it is set, otherwise a five-tier rating or `REVIEW`.
- `BUDGET_EXHAUSTED` is not stored in the memory log and is not reported as `REVIEW`.
- `run_settings` never includes an API key, a credential-bearing URL, or a home-directory path.

## Verification the generated code must satisfy

From `src/TradingAgents`: `python -m pytest -q` (the pin's unit suite; integration tests stay deselected).

From the repository root: `PYTHONPATH=src/TradingAgents python -m pytest test/offline -q`.

`python docs/req/validate_registry.py` prints `PASSED`.

Do not claim a live 20%, 25%, 90%, or 4.0/5 result. Do not invent a student name, a student ID, or an API key.
