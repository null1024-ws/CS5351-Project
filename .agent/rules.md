# Project covenant

- Abstraction: one module owns each architectural element. Do not add a second graph, a second rating parser, or a second reporter.
- Dependencies: extend the pin. A new library needs an ADR. Agents do not import the CLI.
- Tests: at least one negative test per feature. Tests cite the requirement they check. A later round runs the earlier suite.
- Safety: a change to an invariant, the call ceiling, or the rating parser needs an ADR and a human approval. The agent does not approve its own safety change.
- Context freshness: when an ID, a threshold, or the scope changes, update the registry, the blueprint or ADR, the trace matrix, the verification constraints, and `docs/ai-use-log.yaml` in the same change. Update `AGENTS.md`, `.opencode/rules.md`, and this file within one sprint. `.opencode/rules.md` is edited by a human.
- Evidence: do not write a measured result that was not measured. Do not write a student identity that was not supplied.
