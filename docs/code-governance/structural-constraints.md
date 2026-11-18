# Structural constraints

1. Each architectural element in `architecture-blueprint.md` maps to one module. A new behavior extends that module. It does not start a second copy of the graph, the rating parser, or the reporter.
2. New work extends the pinned baseline at `9fa1196fffbcfd9de5146d2dd2869df84ab99838`. Replacing the baseline, or moving the package root, requires an ADR.
3. A module that implements an added requirement names that requirement in its docstring or in the trace matrix. Safety-critical changes name the invariant and the ADR.
4. Dependency direction follows the blueprint: CLI to graph to agents to data. Agents do not import `cli`. Data vendors do not import agents.
5. The model advises. Deterministic code owns the date check, the call ceiling, the structured-compliance marker, the rating parse, credential redaction, and the absence of a live order.
6. `BUDGET_EXHAUSTED` and `REVIEW` stay distinct. A change that collapses them is a break of FR-009 and INV-002.
