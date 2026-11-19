# ADR 002: Place the vendored tree under src/

## Status

Accepted on 2026-11-18, after the project introduction's directory page was checked against this repository.

## Context

Requirement-sheet section 5 and the project introduction, page 5, require:

```text
src/          full source (D8)
test/offline  deterministic tests
test/live     tests that need API access
```

ADR 001 vendored upstream `9fa1196fffbcfd9de5146d2dd2869df84ab99838` at the repository root as `TradingAgents/`. That made the source present, and it left `src/` missing. D8 says the full source lives in `src/`.

The pin's tests locate the package as the sibling of `tests/` (`Path(__file__).parents[1] / "tradingagents"`). Moving only `tradingagents/` up to `src/` and leaving `tests/` behind would break those tests. Replacing the package with a new layout would be a rewrite of the baseline, which the structural constraints forbid without a separate decision.

## Alternatives

1. Leave the tree at `TradingAgents/` and explain the mismatch in the README. Rejected: the required tree is the submission layout, not a suggestion.
2. Split the package into `src/` and move every upstream test into `test/offline`. Rejected for this change: path-sensitive tests would fail, and the pin's pytest configuration would no longer match the tree it ships.
3. Keep the pin's internal layout and move the whole tree to `src/TradingAgents/`. Chosen.

## Decision

`git mv` the vendored tree to `src/TradingAgents/`. Course checks that are not part of the pin stay in `test/offline/`. Live, credentialed runs are `test/live/` and stay skipped unless a person asks for them. The upstream commit pin does not change.

## Layered context for model turns

Each analyst, researcher, and manager turn receives, in order: instrument identity, standing constraints (no external tools on the structured path, evidence only from reports already collected, the rating labels that stay in English), retrieved reports, the opponent's latest argument, resumable debate state, and the current task. Assembly drops a history that only repeats the latest opposing argument, keeps a longer history, and does not drop a collected report. The per-run ceilings are 96 LLM calls and 160 tool calls. Those ceilings are the compaction stop: the next call is not made. After that stop, the critical constraint is re-injected as the decision text: the outcome is `BUDGET_EXHAUSTED`, not a trade rating and not `REVIEW`.

## What would reopen this

A pin upgrade that changes the package root, or a course clarification that `src/` must contain the package with no nested project directory. Either one needs a new ADR. Do not push this tree to `TauricResearch/TradingAgents`.
