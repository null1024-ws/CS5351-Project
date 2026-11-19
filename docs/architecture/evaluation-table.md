# Candidate evaluation table

This table is the comparison that justifies the choices already in the code. It is not a live performance result.

## Discussion record (FR-004)

| Candidate | Quality | Provider fit | Cost | Compatibility | Tests | Decision |
|---|---|---|---|---|---|---|
| Free-text debate plus a regex that hunts for stance and evidence | Brittle. Wording changes look like missing fields | Any chat model | One call | Keeps today's prompts | Easy to fool | Rejected |
| Pydantic `DebateTurn` through the existing structured-output path, with a marked free-text fallback | Fields are explicit. A failure is visible | Providers that support structured output; others use the fallback | One structured call, or one extra call when it falls back | Speaker prefix still starts with `Bull` or `Bear`, so the router is unchanged | `test_added_requirements.py`, debate-opening tests | Chosen |

The introduction's Osborn example is a requirements technique for making a free-form debate more effective. The implemented flow is stance, evidence, counterargument, uncertainty, then the research manager's synthesis. The example was not copied as a fifth stage with its own agent.

## Source layout (D8)

| Candidate | Submission tree | Pin's tests | Decision |
|---|---|---|---|
| Submodule pointer only | Clone lacks the source | Work inside the submodule | Rejected. ADR 001 |
| Vendored tree at repository root | `src/` still missing | Unchanged | Superseded. ADR 002 |
| Vendored tree at `src/TradingAgents/` | Full source is under `src/` | Sibling layout preserved | Chosen. ADR 002 |

## Call ceiling (FR-009)

| Candidate | Effect | Decision |
|---|---|---|
| Use the paper's observed ~11 LLM calls and 20+ tool calls as the cap | Cuts off a normal run of this pin | Rejected. Those counts are observations |
| No ceiling | The requirement is unmet | Rejected |
| Provisional 96 LLM calls and 160 tool calls, overridable, with `0` meaning uncapped | A normal scripted run finishes. A one-call ceiling stops in a test | Chosen until a measured baseline replaces it |
