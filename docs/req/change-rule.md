# Requirement change rule

This rule applies when a requirement ID, a threshold, or the scope changes. It does not approve any requirement. `proposed_by_agent` is not team approval.

In the same change:

1. Update `docs/req/requirements.yaml`.
2. Update the ADR or `architecture-blueprint.md` when either file exists.
3. Update `docs/code-governance/verification-constraints.md` when it exists.
4. Update `docs/architecture/trace-matrix.md` when it exists.
5. Update the fixed evaluation set when one has been chosen.
6. Update `docs/ai-use-log.yaml` when that log exists. Until then, append `AGENT_LOG.md` with who, agent, time, prompt, and work.

Context rules in `AGENTS.md` and `.agent/rules.md` are updated within one sprint of the requirements change. Those files are not created by this rule. ADR 003 removed `.opencode/rules.md`.

The requirements owner reviews the registry before its `prd.status` changes from `draft` to `frozen`. No one else marks FR-004, NFR-QUAL-001, NFR-PERF-001, NFR-COST-001, or FR-009 as approved, modified, or deferred.
