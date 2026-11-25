# Enhancing an LLM-Based Multi-Agent Stock Research System: Structured Discussion, Invocation Budget, and Efficiency Observability under Auditable Human Supervision

**Course:** CS5351 Agentic Software Engineering, City University of Hong Kong
**Team:** Group 9

**Members:**

- Shen Wang (60216681) — Main development / directing human
- Heqing Liang (60731980) — Report writing and review records
- Liuwei Fu (61151880) — Requirements analysis, code review, and verification evidence
- Xindi Wang (60724835) — Demo video and requirement checklist
- ZHAN Tao (60404864) — Local setup, live runs, and upstream comparison

---

## Abstract

This project extends the pinned TradingAgents baseline (upstream commit `9fa1196fffbcfd9de5146d2dd2869df84ab99838`), a LangGraph workflow coordinating specialist analysts, bull/bear researchers, a trader, three risk perspectives, and a portfolio manager. Under auditable human supervision, an AI coding agent produced five enhancements: a structured evidence-based debate flow (FR-004), a discussion-quality check (NFR-QUAL-001), wall-clock observability (NFR-PERF-001), token-consumption observability (NFR-COST-001), and a per-run LLM/tool-call ceiling (FR-009).

Alongside the code, the team produced a machine-readable requirements registry, architecture artifacts and ADRs, permission and behavioral rules, an MCP tool manifest, verification constraints, a trace matrix, review/debt/bug records, and an AI-use log. A CI pipeline enforces the schema, regression, and AI-use log gates on every pull request and push. Deterministic code, not the model, owns the date check, call ceiling, structured-compliance judgment, rating parse, and credential redaction; the system writes only a simulated decision and never connects to a live broker or submits an order.

The 20% latency, 25% token, 90% structural-compliance, and 4.0/5 blind-review thresholds remain proposal targets: the ten paired live runs and two-person blind review have not been executed, so no measured results are reported for them. Offline fixtures and the recorded demonstration runs verify the mechanisms, safety boundaries, and governance record; paired measurements and human scoring stay open.

---

## I. Introduction

### A. Motivation

Multi-agent LLM systems can explore a decision from several perspectives, but in stock research they tend to be slow, token-intensive, and loosely structured. The baseline (arXiv:2412.20138) debates among sub-agents whose speeches are largely free-form; one prediction historically issues on the order of eleven LLM calls and more than twenty tool calls. The discussion is then hard to review because claims are not tied to collected evidence, and runtime and token use are neither bounded nor observable.

The course asks each team to design, build, verify, and maintain an AI-enabled application using an AI coding agent under auditable human supervision. The emphasis is not handing the project to an agent, but specifying the controls around it: machine-readable requirements, architecture artifacts that constrain agent behavior, governance rules, verification evidence, and a traceable record of human interruptions, redirects, approvals, and rejections.

### B. Problem Statement

Our goal was to take the pinned TradingAgents baseline and:

1. constrain the bull/bear debate into explicit, reviewable parts (stance, evidence, counterargument, uncertainty) with a visible degraded fallback;
2. record runtime, call counts, and token availability per run so efficiency can later be compared against a fixed baseline;
3. bound each analysis with a configurable ceiling on LLM and tool calls, returning a deterministic degraded result when the ceiling is reached; and
4. carry this out under governance that keeps safety-critical code under human approval and keeps every requirement traceable to an enforcing component, a test, and a runtime monitor.

### C. Scope and Boundaries

**In scope:** enhancing the pinned baseline under `src/TradingAgents/`; the five added requirements listed above; course governance documents; offline deterministic tests and API-dependent live tests; and the supervision record captured in the AI-use log and agent activity log.

**Out of scope:** connecting to a live broker, submitting live orders, or managing real money; promising returns or accuracy; presenting model output as personalized investment advice; and treating the lecture reference implementation (VHIS) as our code baseline.

### D. Contributions of This Report

The contributions span five layers. Requirements: a schema-validated registry covering functional, invariant, quality, performance, cost, governance, and security entries, each tied to a fit criterion, tradeoff, and source. Architecture: the pinned tree vendored under `src/`, with dependency direction, context assembly, invariants, and permission model recorded as ADRs. Governance: covenant rules, a startup prompt, an MCP tool manifest, and AI-use/review/debt/bug records defining what the agent may read, modify, or freeze and where human approval is required. Verification: a three-tier layout separating offline deterministic tests, the pin regression suite, and opt-in live tests, with a trace matrix linking each requirement to its enforcing module, test, and monitor. Process: supervised phases from reference setup through requirement inventory, baseline pin and schema gate, governance and implementation, to verification and reporting, recording each human interruption, redirect, approval, or rejection.

---

## II. Related Work and Baseline Analysis

### A. The Upstream TradingAgents Framework

The baseline decomposes stock research into specialist roles wired by a LangGraph graph. Analysts collect market technical indicators, fundamentals, news, and sentiment; bull and bear researchers debate for a configured number of rounds; a research manager summarizes the discussion into a plan; a trader proposes Buy, Hold, or Sell; three risk perspectives review it; and a portfolio manager writes a final five-level rating and conclusion. Settled decisions are kept in a memory log, and a backtest module evaluates decisions against a benchmark over a date grid.

The upstream source was pinned at commit `9fa1196fffbcfd9de5146d2dd2869df84ab99838` and vendored as ordinary files rather than a submodule pointer. ADR 001 rejected the submodule approach: a clone would contain only a pointer, and feature commits inside it would not be fetchable from upstream. ADR 002 places the tree at `src/TradingAgents/`: the course tree requires source under `src/`, while the pin's tests locate the package as a sibling of its own `tests/` directory, so flattening would break that import relationship.

### B. Requirements Identified from the Existing System

Baseline analysis inventoried the pinned modules and their tests (`docs/baseline/inventory.md`). Baseline requirements FR-001 through FR-008, NFR-REL-001, invariants INV-001 to INV-003, governance GOV-001, and security SEC-001 were mapped to their enforcing components and existing evidence; these are pre-existing baseline rules, not among the five added requirements. Registry sources are the course requirement sheet, project introduction, upstream repository and paper, and activity log (SRC-01 through SRC-06 in `docs/req/requirements.yaml`).

### C. Position Relative to the Course Reference Implementation

The lecture's VHIS example is a demonstration pattern, not a project to extend. Our baseline is the TradingAgents framework identified in the project introduction; our additions are layered on that baseline and documented against it.

---

## III. Requirements Engineering

### A. Machine-Readable Requirements Registry

The requirements are recorded in `docs/req/requirements.yaml`, validated against `docs/req/req-schema.json` by `docs/req/validate_registry.py`. Each entry carries an ID, type, statement, machine-checkable fit criterion, MoSCoW priority, explicit tradeoff, status, and source references. The registry covers functional behavior, invariants (zero-tolerance rules), quality, performance, cost, governance, and security; non-functional entries are expressed as metric + threshold + verification.

The registry currently holds 18 requirement entries. The five added requirements are:

| ID | Type | Statement (summary) | Priority | Status |
|---|---|---|---|---|
| FR-004 | Functional | The enhanced debate presents stance, evidence, counterargument, uncertainty, and synthesis as separate parts. | Should | Approved |
| NFR-QUAL-001 | Quality attribute | The discussion stays structurally complete, evidence remains traceable, and a real opposing assessment is included. | Should | Approved; human score not yet scored |
| NFR-PERF-001 | Performance | At equal coverage and quality, the enhancement shortens end-to-end analysis time. | Should | Approved; baseline not yet measured |
| NFR-COST-001 | Cost | The enhancement lowers model token consumption for an equivalent task. | Should | Approved for implementation; baseline not yet measured |
| FR-009 | Functional | Each analysis enforces a configured LLM-call and tool-call budget and stops further calls when either is reached, returning a deterministic degraded result. | Should | Approved |

FR-007 (persist report, config, usage, and timings without credentials) is a baseline-plus-proposed-metrics entry held at Must with status `baseline_plus_proposed_metrics`; it is not counted among the five added requirements.

### B. Prioritization and Tradeoffs

Priorities use MoSCoW; the registry records only Must and Should, with no Could or Won't entries, and deferred candidates will be registered explicitly rather than left implicit. FR-004 trades some free-form discussion flexibility for readability and evaluability, keeping a short natural-language explanation field. FR-009 trades early debate/data-collection termination for a hard, visible bound; exhaustion must stay visible and must not be silently dropped from risk review or presented as a normal rating.

### C. Thresholds That Are Proposals, Not Measured Results

The 20% latency reduction, 25% token reduction, 90% structural-compliance rate, and 4.0/5 human quality score are recorded as registry proposals. The ten paired AAPL 2024-03-28 runs defined in `docs/baseline/evaluation-protocol.md` have not been executed, and the human blind review has not been conducted. Until those samples exist, these figures are targets, not measured outcomes; the offline tests check comparison helpers on synthetic samples only.

---

## IV. Architecture Design

### A. Architectural Drivers and System Boundary

The architecture is driven by the following constraints: a claim in the bull/bear discussion must trace to a report collected in that run; both sides must remain and the round count must stay at the configured cap; one analysis must stop at a configured call ceiling; wall-clock time and tokens must be recorded, with missing token usage marked `unavailable` rather than zero; a historical run must not read data published after the analysis date; and model prose must never become a broker order, a forged rating, or a leaked credential.

The master constraint document is `architecture-blueprint.md`. It defines the system boundary, the component map, the boundary between advisory model output and authoritative deterministic code, the agent workflow, permissions, verification strategy, observability, and change policy.

### B. Component Map and Dependency Direction

Dependencies point inward: CLI → graph → agents → data vendors. Agents do not import the CLI; data vendors do not import agents. The component-to-path ownership list is in Appendix Table B.1.

### C. Authority Boundary: Advisory Model vs. Deterministic Code

The model may advise; deterministic code decides:

- whether the trade date is a real `YYYY-MM-DD` value that is not in the future;
- whether the next LLM or tool call is still inside the configured ceiling;
- whether a bull or bear speech counts as structured (the marker `Structured output: degraded` means it does not);
- whether a final rating is one of Buy, Overweight, Hold, Underweight, Sell, or `REVIEW`; `BUDGET_EXHAUSTED` is a separate stop, neither a rating nor `REVIEW`;
- whether a report or log contains a credential; and
- that no code path submits a live order.

### D. Layered Context Assembled for Each Model Turn

Each model turn receives an assembled context rather than the raw state (`tradingagents/agents/context.py`, `agents/state.py`):

1. **Instrument identity.** `resolve_instrument_identity` best-effort resolves company name, sector, industry, and exchange for the ticker; on vendor failure it falls back to ticker-only context without blocking the run. For a historical date only the current name is carried as an identity aid; today's sector/exchange is withheld.
2. **Standing constraints.** The output-language instruction keeps the labelled rating and proposal lines in English while localizing prose; debate and analyst prompts restrict evidence to reports collected in that run, and the structured path calls no external tools.
3. **Retrieved reports.** Each analyst report is injected through `report_or_absent`: an absent source renders an explicit "not available, not an empty finding" marker rather than a blank section the next agent fills from recollection.
4. **Opponent's latest argument.** `opponent_argument_or_opening` returns the opponent's current response, or an explicit "has not spoken yet" opening marker; the first speaker opens its own case instead of refuting a fabricated position.
5. **Resumable debate state.** Shared debate history, each side's history, the current response, and the turn count survive interruptions; `history_for_prompt` drops only the message repeating the opponent's latest turn, and collected reports are never discarded.
6. **Current task and portfolio context.** The role-specific prompt states the current task; `get_portfolio_context_from_state` supplies optional holdings, or an explicit "no portfolio provided" notice that prevents sizing as if the book were flat.

The per-run budget (provisionally 96 LLM calls, 160 tool calls) is the deterministic stop on the turn sequence; on reaching it the decision records `BUDGET_EXHAUSTED`, neither a trade rating nor `REVIEW`.

### E. Architectural Decisions and Alternatives

Two ADRs cover source layout. **ADR 001** vendors the pinned tree: a submodule-only pointer was rejected because a clone would lack source, and upstream merges are applied as patches onto the vendored tree with a new pin note. **ADR 002** places the tree under `src/`: leaving it at the root would miss the required `src/` tree, and splitting the package would break path-sensitive pin tests.

The candidate evaluation table (`docs/architecture/evaluation-table.md`) compares alternatives for the debate-record format (free-text plus regex vs. Pydantic `DebateTurn` through the structured-output path with a marked fallback), the source layout, and the call ceiling (paper-observed counts as the cap, no ceiling, or a provisional overridable ceiling). The selected options favor explicit fields with a visible failure state and a conservative, configurable bound above the paper's observed counts.

### F. Invariants and Fallbacks

The invariant register (`docs/architecture/invariants.md`) records each invariant with its statement, source requirement ID, enforcing component, verification method, runtime monitor, and a concrete operational fallback:

- **INV-001 — No live order.** No order client exists in the source; the portfolio manager writes a rating and decision text. Fallback: stop the run, do not retry the order, record the event in the bug diary before any further use of that path.
- **INV-002 — Invalid rating becomes `REVIEW`.** `agents/rating.py` maps an unreadable rating to `REVIEW`; it must not be forged into Hold or any other tradeable rating. Fallback: do not store the forged rating as a position, keep the decision text, set the signal to `REVIEW`.
- **INV-003 — No credential in artifacts.** The report writer uses an allow-list for `run_settings`; endpoints and local paths are omitted. Fallback: do not publish the report, remove the credential from the artifact, record the leak path in the bug diary.

### G. Memory and State Design

State that survives across sessions, interruptions, and versions is in `docs/architecture/memory-design.md`: the decision log (markdown, persisted until pruned), the per-ticker SQLite checkpoint (deleted after a successful finish), the data cache, the per-run debate state, and the run metrics in `run_metrics.json`. A `BUDGET_EXHAUSTED` run is written to the state log but not the memory log, so a later run must not treat that stop as a Buy/Hold/Sell lesson. The operator owns the log and cache; the log stores ticker, date, decision text, and rating, never API keys.

### H. Permission Model

The coding agent defaults to no read and no write; every accessible path is explicitly whitelisted (`docs/architecture/permission-model.md`, machine-readable copy `.opencode/permissions.jsonc`). It may read the listed source, test, docs, prompts, and root governance markdown, and write only the listed product source, tests, docs, prompts, and logs after the approval gate in `Prompt.md`. It may not edit `.opencode/rules.md` (human-only), `.env`, or credential files. Safety-critical paths — `rating.py`, `invocation_budget.py`, the budget branch in `trading_graph.py`, `invariants.md`, and `permissions.jsonc` — require an ADR and human approval before a change.

### I. Runtime Policy Catalog

The runtime policy catalog (`docs/architecture/runtime-policy-catalog.md`) specifies the response to each degraded or failure path: an invalid or future date raises before any model call; rate limits use the client retry budget and keep the checkpoint for resume; missing vendor data is reported missing rather than invented; structured-output failure triggers one free-text fallback marked degraded; an unreadable rating becomes `REVIEW`; the ceiling stops the next call and records `BUDGET_EXHAUSTED`; a report write failure leaves the in-memory decision unchanged and adds no credential to the error text; missing usage is `unavailable`; a stale or mismatched checkpoint starts fresh; unavailable historical data is omitted or marked unavailable rather than replaced with a later value.

---

## V. Coding Governance and Human Supervision

### A. Governance Entry Point and Reading Order

`AGENTS.md` is the single entry point the coding agent reads on every session. It declares the build target, the reading order (`Prompt.md` → blueprint → requirements registry → invariants → ADRs → structural and verification constraints → permission model), the readable/modifiable/frozen baseline, the module organization, the integration contracts that must keep working, and the verification the generated code must satisfy. Frozen without an ADR and human approval are the rating parser's `REVIEW` rule, the `BUDGET_EXHAUSTED` stop, the absence of a live broker, `.opencode/rules.md`, and the upstream pin identity.

### B. Project Covenant and Always-On Rules

`.agent/rules.md` records the covenant: one module owns each architectural element; new work extends the pin, and a new library needs an ADR; at least one negative test per feature, citing the requirement checked; safety-critical code requires an ADR and human approval; context freshness requires the registry, blueprint/ADR, trace matrix, verification constraints, and AI-use log to move in the same change; and no measured result or student identity may be written without evidence. `.opencode/rules.md` is the human-only always-on behavioral rule file.

### C. Static Startup Prompt

`Prompt.md` is the one launch instruction after `AGENTS.md`. It instructs the agent to: read `AGENTS.md` and the blueprint; write an execution plan naming requirement IDs, modules, interface contract, scope boundary, tests, and steps; stop and ask the human if the registry, blueprint, and code disagree; and stop to wait for human approval before creating or editing product code, prompts, or tests. After approval it implements only the approved scope, runs verification, appends the activity and AI-use logs, and stops again for human review before the round is declared done. The prompt does not run the agent unattended to completion.

### D. MCP Tool Manifest

The MCP tool manifest (`docs/code-governance/mcp-tool-manifest.md`) lists the tools a session may use and which roles may call them: repository read/search, source/test/doc/prompt editing after approval, shell for pytest/ruff/registry validation, git commit and push on the working branch, GitHub PR updates, public web fetch, application data vendors (used by the running analysis, not the coding agent), and live model providers (only in `test/live` with opt-in). The agent receives no tool that posts to a broker, sends mail to the course leader, or writes another student's transcript.

### E. Supervision Record and Agent Identity

The supervision record consists of `AGENT_LOG.md` (one entry per prompt: who directed the work, which agent ran, the time in Asia/Shanghai, the prompt, and what was done) and `docs/ai-use-log.yaml` (the course AI-use log tied to requirement IDs, changed paths, reviewer, verdict, and verification).

The AI-use log holds three entries tied to requirement IDs, changed paths, reviewer, verdict, and verification: `AI-2026-11-18-implementation` (Cursor; Shen Wang; FR-004, NFR-QUAL-001, NFR-PERF-001, NFR-COST-001, FR-009, FR-007), `AI-2026-11-18-directory` (Cursor; Shen Wang; GOV-001), and `AI-2026-11-19-metrics-validation` (Codex; branch `cursor/metrics-validation-fixes`; verification limited to browser-side diff review, with no local rerun and no live call). A non-coding reviewer signed the memo and the first two log entries `APPROVED after non-coding review`; the metrics-validation entry remains `pending_human_review`, classified as a review finding pending local/CI reproduction rather than a confirmed diary defect.

The course introduction names OpenCode as the coding agent; this names the supervised agent environment for the project, it does not require every build or review session to run under OpenCode. The audit session recorded for this submission ran under OpenCode 1.18.29 against the school LiteLLM gateway (`CS5351/DeepSeek-V4-Flash`); its annotated Markdown transcript is filed under `transcripts/`. The log also retains two earlier agent interfaces used during build and review: a Cursor session (Shen Wang, 60216681, 2026-11-17 to 2026-11-19: requirements review, planning, baseline/vendor implementation, PR #2 review, README guide) and one browser-operated Codex session (Liuwei Fu, 61151880, 2026-11-18 to 2026-11-19: PRD drafting, static review, metrics/discussion fixes on `cursor/metrics-validation-fixes`, checklist consolidation, requirement-to-test mapping). Two further read-and-run sessions were filed under their student IDs: a DeepSeek-V4-Flash read-only architecture and evidence Q&A (Xindi Wang, 60724835) and one WorkBuddy session covering local setup, live runs, and the engineering-process deck (ZHAN Tao, 60404864). These are kept as historical process records with their real agent named, not relabeled as OpenCode sessions. The five filed records are listed in Appendix B, Tables B.2–B.6; the OpenCode audit read the repository read-only and made no product-code change.

### F. Human Interventions

The three build, review, and audit records S1–S3 show where the team interrupted, redirected, approved, or rejected the agent's work. S1 is the Cursor agent session with Shen Wang (2026-11-17 to 2026-11-19): a pre-coding scope gate, a held-back fifth requirement until human approval, a cross-check against the course PDFs, branch discipline, a pre-merge PR review, and evidence discipline in the README. S2 is the browser-operated Codex review (2026-11-18 to 2026-11-19): a source-of-truth correction back to `main`, separation of confirmed defects from risks to verify, scope-limited safe fixes, withdrawal of an unsupported branch-protection claim, and an evidence-based acceptance status. S3 is the read-only OpenCode 1.18.29 audit (2026-11-20), which flagged an open permission-model gap without changing policy. S4 is the read-only DeepSeek-V4-Flash Q&A session with Xindi Wang (60724835), whose prompts fixed the evidence boundary: separate enforced, instrumented-only, and unverified claims, and treat the two saved runs as uncontrolled smoke evidence rather than paired measurements. S5 is the WorkBuddy session with ZHAN Tao (60404864): the student supplied a real provider key for live runs, redirected the deck from a feature list to the seven rubric areas, asked for a deeper requirements/architecture section, and asked for an upstream baseline run before comparison. The annotated per-entry tables, with the agent action, human decision, and reason for each intervention, are in Appendix B, Tables B.2–B.6; entries marked static review, offline evidence, or smoke run are not treated as live verification.

**Remaining supervision gaps.** The ten paired live runs and human blind review have not been executed; branch protection is confirmed not enabled. The final merged commit on `main` referenced in this report is `e4fc5342e7c22fd03fdf963f45d083bd46508b8d` (PR #22); the merged SHA should be re-checked against the tip of `main` at submission time. All five session records and per-member reflections are filed under student ID.

**Session-to-repository mapping.** S1 traces to the Cursor working branches and PRs logged in `AGENT_LOG.md` (PR #2 pre-merge review, PR #3 log-only, PR #4 README guide, PR #5 Shen Wang transcript, PR #17 README layout); S2 traces to branch `cursor/metrics-validation-fixes` with the early failing pushes `2a69dfc`, `7a1e38c`, `f9f4670` (CI runs #5, #6); S3 made no commit or push and traces to its archived transcript; S4 made no commit or PR and traces to its archived transcript; S5 made no product-code commit or PR and traces to its archived transcript plus the local run and screenshot artifacts. The PR numbers, branch names, and commit hashes above should be re-checked against the GitHub repository at submission time.

---

## VI. Implementation of the Added Requirements

### A. Structured Debate Turn (FR-004)

Bull and bear speeches are rendered through a Pydantic `DebateTurn` carrying stance, evidence, counterargument, and uncertainty. The researcher prompt asks each side to cite only collected reports by source ID, to answer the other side, and to state what the reports do not establish. If the provider cannot return the structured schema, one free-text fallback fires and the speech is marked `Structured output: degraded`; a degraded speech does not count as structurally compliant. The speaker prefix (`Bull Analyst` / `Bear Analyst`) is preserved so the existing graph routing is unchanged. The research manager's plan carries a Recommendation and a Rationale.

**Observed in the 2026-11-20 demonstration run.** Both bull and bear speeches contained the four labeled parts in prose, with Evidence citing collected reports by source ID (`fundamentals`, `market`, `sentiment`, `news`, and `none` where unavailable), and the plan carried an explicit Recommendation and Rationale. Nevertheless both speeches were tagged `Structured output: degraded`, because the provider reply did not parse cleanly into the `DebateTurn` schema; per the course rule these two turns are non-compliant despite the four visible headings. This is an observed gap in the structured-output path, not a passed FR-004 result; the same marker appeared in the 2026-11-19 run.

### B. Discussion Quality Check (NFR-QUAL-001)

A structural compliance check verifies that a discussion record contains the required parts on each speech and the recommendation/rationale in the plan; an empty or unmatched section fails the check. The 90% structural-compliance threshold and the 4.0/5 human blind-review score are not yet evaluated: the offline fixtures check the structural helper, and the two-person independent human scoring has not been conducted.

### C. Run Metrics and Efficiency Observability (NFR-PERF-001, NFR-COST-001)

The run records elapsed seconds, LLM call counts, tool call counts, and token usage when the provider returns it. When only some calls return usage, the report labels the known numbers a partial subtotal rather than a complete run total; when no usage is returned, the header records `Tokens: unavailable`. Missing usage is never stored as zero. The comparison helper computes a p95 time ratio and a mean token ratio over paired samples; in CI it runs only on synthetic samples. The 20% and 25% targets remain proposals until the paired live runs exist.

**Two single demonstration runs observed during development.** Beyond the offline fixtures, the system was exercised twice on the frozen case (AAPL, 2024-03-28, analysts `market, social, news, fundamentals`) to confirm a saved report and inspect the recorded metrics. These are single demonstration runs, not the ten paired protocol samples, and are not evidence that the 20% latency or 25% token targets were met.

| Run | Provider / model | Rounds (debate / risk) | Elapsed (s) | LLM / Tool calls | Tokens in / out / total | Rating |
|---|---|---|---|---|---|---|
| 2026-11-19 21:04 (coding machine, mainland-China IP) | deepseek; quick `deepseek-flash`, deep `deepseek-v4-pro` | 3 / 3 | 783.26 | 33 / 27 | 380,041 / 102,283 / 482,324 | Hold |
| 2026-11-20 15:05 (reviewer machine, HK network) | openai_compatible gateway; `CS5351/DeepSeek-V4-Flash` both tiers | 1 / 1 | 128.38 | 24 / 28 | 152,264 / 22,355 / 174,619 | Underweight |

![Completion page of the 2026-11-20 15:05 rerun on the reviewer machine, showing the frozen case, gateway model, per-analyst timings, and saved report directory.](run_evidence/AAPL_20261120_150521/cli_completion.png)

In neither run was the invocation ceiling reached (`budget_exhausted: null`); both stayed well below the provisional 96-LLM / 160-tool caps. The two runs are not like-for-like: they differ in model, round count, machine, and network. The 783-second first run was dominated by repeated 429 retries against the data feeds from a mainland-China IP; the shorter second run benefited from a Hong Kong network where vendors responded promptly. The elapsed-time gap therefore reflects vendor reachability and retry behavior more than model efficiency, and it is not a paired-protocol measurement.

In the second run the analyst wall times were Market 27.02s, Sentiment 9.31s, News 23.35s, Fundamentals 24.46s. Sentiment and news/macro again returned explicit `unavailable` placeholders rather than fabricated evidence, matching the designed fallback: missing data is marked missing, never imputed.

### D. Per-Run Invocation Ceiling (FR-009)

`tradingagents/graph/invocation_budget.py` implements an `InvocationBudget` that counts LLM and tool calls under a lock; when either configured limit is reached, the next call raises `InvocationBudgetExhausted` and is not made. A `BudgetedLLM` wrapper subclasses the LangChain `Runnable` so the graph's prompt → `bind_tools` pipe accepts it, charging the LLM budget before the inner call. When exhausted, the decision is `BUDGET_EXHAUSTED`: the report names which budget was hit, states that the outcome is not Buy/Hold/Sell, and states that it is distinct from `REVIEW`. A `BUDGET_EXHAUSTED` result is not written to the memory log. The provisional ceilings are 96 LLM calls and 160 tool calls, above the paper's observed counts; setting either side to `0` leaves that side uncapped. These numbers are provisional configuration, not a measured optimum or an instructor target.

### E. Verified Deterministic Boundaries

The date check rejects non-`YYYY-MM-DD` values and future dates before any model call; the rating parser maps unreadable text to `REVIEW` rather than Hold; `run_settings` writes an allow-list that omits API keys, credential-bearing URLs, and home-directory paths; and no live-order path exists in the source.

**Observed fallback behavior in the two demonstration runs.** When a vendor returned no usable data, the deterministic boundary held: the analysts reported the source as unavailable instead of inventing prices, indicators, or catalysts. In the 2026-11-20 run the sentiment analyst recorded a null retrieval rather than a balanced 5.0/neutral sentiment call, and the news analyst declined to fill gaps from recollection. Where structured output did not parse, the speech fell back to free text and carried the `Structured output: degraded` marker rather than being counted as compliant. Neither run produced a forged rating, a leaked credential, or an order instruction.

---

## VII. Verification and Quality Assurance

### A. Three-Tier Verification

Verification follows three layers (`docs/code-governance/verification-constraints.md`):

- **Structural:** registry schema validation, package import, ruff lint on the pin, and permission file presence.
- **Regression:** the pin's unit suite plus the course offline suite; every new round runs the previous offline suite, and a failure blocks the round.
- **Behavioral:** structured discussion compliance, `BUDGET_EXHAUSTED` distinct from `REVIEW`, tokens marked `unavailable` rather than a fake zero. The 90%, 4.0/5, 20%, and 25% thresholds are not this layer until live samples exist.

### B. Test Layout

`test/offline/` holds deterministic checks that call no model provider: structured-turn compliance, the budget ceiling refusing the next call past the limit, and the paired-ratio comparison on synthetic samples. `test/live/` holds the credentialed paired-run record and stays skipped unless `TRADINGAGENTS_LIVE=1` is set; it does not itself call a provider. The pin's own tests remain under `src/TradingAgents/tests/` beside the package.

**Verification status.** On the reviewer machine (WSL Ubuntu 22.04, Python 3.11, virtualenv `.venv`), the registry validator prints `PASSED` with 18 requirements; the course offline suite passes 3 tests in 1.32s, and `test/live` stays skipped (1 skipped in 0.01s). A local re-run of the pin unit suite reports `1426 passed, 1 skipped, 1 deselected, 24 warnings, 100 subtests passed in 24.45s`, and the Ruff step reports `All checks passed!`; the single skip is `tests/test_bedrock_provider.py` because `langchain_aws` is not installed, and the deselected item is the integration test. In the recorded CI runs on `main`, the `pin unit suite and ruff` job succeeded on the same pytest counts; CI run duration follows the Actions record and is not compared against the local WSL timing. The two demonstration runs in Section VI.C completed and saved their reports under `~/.tradingagents/logs/reports/`, with `run_metrics.json` recorded in each.

![Unit-suite log from the `pin unit suite and ruff` CI job: 1426 passed, 1 skipped, 1 deselected, 24 warnings, 100 subtests passed; the single skip is test_bedrock_provider.py (missing langchain_aws).](run_evidence/unit-suite-1426.png)

![Ruff step from the same `pin unit suite and ruff` job: All checks passed.](run_evidence/unit-suite-ruff.png)

### C. Traceability Matrix

The trace matrix (`docs/architecture/trace-matrix.md`) maps every requirement to its enforcing module, its test or evidence, its CI treatment, and its runtime monitor. Offline evidence is a test or code path; it is not a claim that a threshold passed. The matrix currently marks INV-001's check as a review plus absence of an order API rather than a separate CI job. The five added requirements are traced in Appendix Table C.1; status values are **Pass (offline)**, **Pending live**, and **Pending review**.

**Coverage notes recorded honestly.** No test exercises `build_run_metrics` end-to-end; only its helpers (`token_report`, `paired_comparison`, `UsageCallback`) are covered, so the end-to-end entry is recorded N/A: the aggregation logic is exercised through helpers on synthetic fixtures, and a full graph-level metrics test remains future work. The blind review, 90% compliance, 4.0/5 score, 20% latency, and 25% token ratios remain unmeasured until the ten paired AAPL 2024-03-28 runs and two-person review in `docs/baseline/evaluation-protocol.md` are completed.

### D. Review Memo, Bug Diary, and Debt Register

- **Review memo and AI-use log (`docs/review-memo.md`, `docs/ai-use-log.yaml`):** a non-coding reviewer (LIANG heqing, student ID 60731980, 2026-11-20) checked the three safety paths (`agents/rating.py`, `graph/invocation_budget.py`, and the budget branch in `graph/trading_graph.py`) against the current code and recorded an `APPROVED after non-coding review` verdict: an unreadable rating falls back to `REVIEW` rather than Hold; a budget stop emits `BUDGET_EXHAUSTED`, is kept out of the memory log, and stays distinct from `REVIEW`; saved settings use an allow-list with no endpoint, key, or path; and no broker or order path exists. In the AI-use log, the implementation entry and the directory-layout entry are both signed off by the same reviewer; the third entry (the Codex metrics-validation branch) remains `pending_human_review` because its directing identity was not independently confirmed and its changes were not re-run locally, so it is not counted as an approved change.
- **Bug diary (`docs/bug-diary.md`):** the file currently records one confirmed defect; two review findings and one observed live limitation are tracked separately and have not yet been backfilled into the diary. (1) Confirmed interface break tied to FR-009: the initial `BudgetedLLM` wrapper was not a LangChain `Runnable`, so the prompt pipe rejected it with `TypeError: Expected a Runnable...` before any budget check; the fix subclassed `Runnable`, implemented `invoke`, and charged the budget before the inner call, covered by the one-call budget test. (2) Review finding — P95 nearest-rank: `round()` could select the wrong nearest-rank entry for the p95 time ratio; corrected on the metrics-validation branch, diff-only with no local rerun, pending reproduction before it is entered as a diary defect. (3) Review finding — partial token reporting: `token_report()` could mark usage `measured` from a single record, so a partial subtotal could be mistaken for a complete total; corrected to mark partial usage explicitly, also pending reproduction. (4) Observed live limitation, not a confirmed defect: in both demonstration runs the bull and bear speeches were tagged `Structured output: degraded` because the provider reply did not parse cleanly into the `DebateTurn` schema; the free-text fallback fired and the turns are recorded as non-compliant. INV-001, INV-002, and INV-003 have not failed. Confirmed diary entries record symptom, reproduction, classification, root cause, fix, and the invariant gap exposed.
- **Debt register (`docs/debt-register.md`):** debt is tracked across the AI-era categories: prompt rot, hallucinated dependencies, untouchable code, hidden dependencies, agent-induced bloat, evaluation debt, guardrail debt, and human/cognitive debt. Open debt includes the unexecuted paired runs, branch protection not yet enabled, and `.opencode/rules.md` not enforced by a running OpenCode process.

---

## VIII. CI/CD Blocking Gates

### A. Pipeline Configuration

`.github/workflows/ci.yml` defines three jobs that run on every `pull_request` and on pushes to `main` and any `cursor/**` branch: `gates` (registry and course gate checks; Python 3.12, installs pyyaml and jsonschema, runs `python .github/check_course_gates.py origin/main`), `pin-tests` (the pin unit suite `python -m pytest -q` plus `ruff check .`, with the working directory set to `src/TradingAgents`), and `course-offline` (`pytest test/offline -q`; the `test/live` suite stays skipped). The gate script `.github/check_course_gates.py` compares HEAD with the merge base of the base ref, validates the registry schema, fails a code/prompt/test change that omits `docs/ai-use-log.yaml`, and fails a safety-path change that does not also touch an ADR in the same diff. Branch protection is a repository setting, not something this workflow file enables.

### B. Gate-by-Gate Status Against the Course Requirements

The course requires six blocking gates plus branch protection. Current implementation status:

| Course gate | Status in this repository | Evidence / gap |
|---|---|---|
| 1. Test approval gate — tests for a change approved before implementation | **Not enforced in CI** | The workflow does not record or verify pre-implementation test approval; no PR template or CODEOWNERS file exists to capture it. |
| 2. Static analysis gate — lint, type-check, dependency checks on every commit; contract/security/API-surface/permission checks on safety-path PRs | **Partial** | `ruff check` runs; there is no type-check job (no mypy/pyright) and no dependency/contract/security/API-surface/permission check on safety-path PRs. |
| 3. Schema gate — requirements registry validated against JSON schema | **Implemented** | `validate_registry.py` runs in the gate job; local run prints `PASSED`. |
| 4. Semantic evaluation gate — fixed evaluation set replayed against quality thresholds on prompt/model change; failure blocks | **Not yet enforced as a threshold gate** | Prompt/schema changes run the offline structural tests; the 90% and 4.0/5 thresholds are explicitly not CI failures because no live evaluation set exists. |
| 5. Regression gate — full prior suites run on every change; regression blocks merge | **Implemented** | Pin unit suite and course offline suite run on every PR/push. |
| 6. AI-use log gate — code/prompt change without an AI-use log entry is blocked | **Implemented** | The gate script fails when `src/`, `prompts/`, or `test/` changes without `docs/ai-use-log.yaml` in the diff. |
| Branch protection — require passing CI; safety-critical changes need human review with an ADR | **Not enabled (confirmed by the repository owner)** | The workflow file does not enable branch protection; the owner confirmed in the repository settings that no branch protection rule is configured, and there is no CODEOWNERS file or PR template. |

### C. Observed CI Results

The `course-ci` workflow recorded multiple CI runs across `main` and working branches. On commits merged to `main` (for example `49cb4f7`, PR #3, and `56a18c3`, PR #1), all three jobs succeeded: `registry and course gates`, `pin unit suite and ruff`, and `course offline tests`. Three early pushes on branch `cursor/metrics-validation-fixes` (`2a69dfc`, `7a1e38c`, `f9f4670`) failed only the `registry and course gates` job; the pin unit/ruff and offline jobs passed each time. The gate failure was corrected in later commits, and the branch subsequently merged to `main` with a green run. Recorded run durations range from about 43s to 1m 17s. The unit-suite pytest counts are confirmed from the job log in Section VII.B: `1426 passed, 1 skipped, 1 deselected, 24 warnings, 100 subtests passed`.

![Green `course-ci` run on `main` (push `5931fa8`, PR #10): all three jobs — registry and course gates, pin unit suite and ruff, course offline tests — succeeded.](run_evidence/ci-main-green.png)

![Early failed run on `cursor/metrics-validation-fixes` (`f9f4670`, run #6): only the registry and course gates job failed; the pin unit/ruff and offline tests passed.](run_evidence/ci-early-gates-fail-6.png)

![Earlier failed run on `cursor/metrics-validation-fixes` (`7a1e38c`, run #5): the registry and course gates job failed; pin unit/ruff and offline tests passed.](run_evidence/ci-early-gates-fail-5.png)

### D. Open CI/CD Work

Open items: the test-approval gate and type-check/security-path checks are not yet enforced in CI; the semantic threshold gate cannot block until the paired live evaluation set exists; and branch protection, CODEOWNERS, and a PR template are not configured. No type-check tool (mypy/pyright) and no separate dependency, contract, API-surface, or permission check runs on safety-path PRs.

---

## IX. Software Process and Team Workflow

### A. Process Overview

The project ran in short sequential phases rather than fixed sprints; the `AGENT_LOG.md` timestamps (Asia/Shanghai) and `development-plan.md` record the following phases. The phase dates below are reconstructed from the repository log; member-level hours remain to be declared in Section XII.

1. **Phase 1 — Reference setup and process record (2026-11-17).** The first sessions created the reference area for the course PDFs, the upstream repository, and the TradingAgents paper, and set up the agent activity log that records time, directing human, agent, prompt, and work for every session.
2. **Phase 2 — Requirement inventory and scope confirmation (2026-11-18 morning).** The agent reviewed the course PDFs and the draft PRD, translated the registry into English, and checked the count of added requirements. The fifth added requirement (FR-009) was proposed by the agent at the directing human's request and recorded as `proposed_by_agent`; the team confirmed the five-requirement scope later the same day.
3. **Phase 3 — Baseline pin, inventory, and schema gate (2026-11-18 midday).** On a separate working branch the baseline inventory, the JSON schema, the registry validator, and the change rule were added; the local checker passed. The upstream pin was vendored under `src/TradingAgents/` per ADR 001 and ADR 002.
4. **Phase 4 — Governance tree and implementation (2026-11-18 to 2026-11-19).** The required course tree was assembled (blueprint, invariants, trace matrix, permission model, verification constraints, review memo, bug diary, debt register, AI-use log, `.opencode/` and `.agent/` rules, CI workflow, versioned prompts, `test/live/`). Product code for the five requirements was implemented on working branches, followed by a metrics/validation fixes branch and a README run-guide branch; PRs were opened for review rather than pushed directly to `main`.
5. **Phase 5 — Verification, reproduction, and reporting (2026-11-20 onward).** The reviewer-side environment was reproduced locally (WSL Ubuntu 22.04, Python 3.11, project virtualenv), the offline suite and registry validator were re-run, two single demonstration runs were recorded, and a read-only OpenCode audit of the codebase and governance documents was conducted and exported as a session transcript. The paired live evaluation, human blind review, branch protection, and final report consolidation remain open.

### B. Requirement Volatility, Defect Trends, and Ambiguity Resolution

**Requirement volatility.** The registry's statuses were tightened during Phase 2 rather than expanding scope. FR-009 entered as `proposed_by_agent` and was later marked approved-for-implementation; the four efficiency/quality proposals kept their proposal status. The 20% latency, 25% token, 90% compliance, and 4.0/5 figures were repeatedly confirmed as registry proposals, never as instructor-set numbers or measured results.

**Defect trend.** The diary's one logged defect is the FR-009 interface break: the initial `BudgetedLLM` wrapper was not a LangChain `Runnable`, so the prompt pipe rejected it with `TypeError: Expected a Runnable...` before any budget check; the fix subclassed `Runnable`, implemented `invoke`, and charged the budget before the inner call, covered by the one-call budget test. The later browser-operated Codex review on `cursor/metrics-validation-fixes` identified two review findings — partial-token reporting could be mistaken for a complete total, and the P95 nearest-rank used `round()` and could select the wrong rank — plus metric-input validation and empty-section rejection. That review was diff-only, with no local rerun and no live call, so its findings are recorded under the review session rather than as confirmed diary defects pending local/CI reproduction.

**Ambiguity resolution.** Three classification ambiguities were resolved explicitly in the registry and log: SEC-001 is a security rule, not an invariant and not an added requirement; FR-007 is the baseline report/metrics requirement, not the fifth added requirement; INV/GOV/SEC entries and baseline FR-001/002/003/005/006/008 do not count toward the five enhancements. The degraded-stop semantics were also pinned down: `BUDGET_EXHAUSTED` must remain distinct from INV-002's `REVIEW`, and a budget stop is not written to the memory log.

### C. Keeping Artifacts Co-Evolving

The `.agent/rules.md` freshness rule requires the registry, blueprint/ADR, trace matrix, verification constraints, and AI-use log to move in the same change; the CI AI-use log gate blocks a diff touching `src/`, `prompts/`, or `test/` without updating `docs/ai-use-log.yaml`. In practice, the implementation branch carrying the five requirements (`cursor/step1-baseline-and-schema-810e`, merged through PR #1) shipped product source with the registry, trace matrix, and AI-use entry naming requirement IDs and changed paths; the metrics-validation fixes on `cursor/metrics-validation-fixes` (PR #2) carried the matching source, test, and log updates in the same diff. The README run-guide branch changed only `README.md` and `AGENT_LOG.md`, so the log was correctly left unchanged.

### D. What Human Oversight Caught That the Agent Did Not

The logged sessions show several points at which human direction or review bounded agent output rather than accepting it verbatim:

- **Scope count.** A sixth requirement was not added; the directing human and review sessions repeatedly separated baseline behavior and course governance rules from the five counted enhancements, and rejected reclassifying INV/GOV/SEC or FR-007 as an added requirement.
- **Proposal vs. approval vs. measured result.** Human review corrected plan/registry wording that overstated the course text: the paper's observed call counts are observations, not a required cap; the percentage thresholds are proposals; and "proposed by agent" is not team approval.
- **Safety-path freeze.** The rating parser's REVIEW rule, the `BUDGET_EXHAUSTED` stop, the absence of a live broker, `.opencode/rules.md`, and the pin identity were kept frozen; changes to safety-critical paths require an ADR and human approval.
- **Review of proposed merges.** PR #2 was reviewed by a human-directed session for diff scope, requirement count, untouched safety paths, and AI-use log co-update before any merge conclusion.
- **P95 rank and partial-token findings caught in review.** The Codex review surfaced two metric problems the agent had not caught on its own: the P95 nearest-rank calculation used `round()` and could select the wrong rank, and `token_report()` marked usage `measured` from a single record, so a partial subtotal could be mistaken for a complete token total. Both were corrected on the metrics-validation branch; they remain recorded as review findings pending local/CI reproduction, not as confirmed diary defects.

The concrete session-level interventions (who directed what, which agent acted, the correction or approval, and the reason) are annotated in Section V.F, sessions S1–S5, with the corresponding transcript files under `transcripts/`, named by student ID and name (`60216681-Shen-Wang.md`, `61151880-liuwei-fu.md`, `opencode-60731980-Heqing-LIANG-20261120.md`, `60724835-Xindi-Wang.md`, `60404864_ZHAN_Tao_Transcript.md`). Sessions S4 and S5 were read-only Q&A and a local setup/run-and-deck session respectively; their entries are process and evidence summaries, not dialogue-level product-code evidence.

**Coverage of the six supervised pipeline stages across filed sessions S1–S5.** Stages without a recorded intervention are marked not covered rather than inferred.
| Pipeline stage | S1 — Cursor (Shen Wang) | S2 — Codex review | S3 — OpenCode audit | S4 — DeepSeek Q&A (Xindi Wang) | S5 — WorkBuddy (ZHAN Tao) |
|---|---|---|---|---|---|
| Requirements classification | Covered: scope gate, fifth-requirement hold, SEC-001/FR-007/INV-GOV-SEC classification against course PDFs (S1-1, S1-2, S1-4) | Covered: requirement-to-test mapping; defect vs. risk separation | Not covered | Covered: per-requirement enforced / instrumented-only / unverified status against docs and saved artifacts (S4-1, S4-2) | Partially covered: deck mapped against the seven rubric areas; no new requirement classification decision |
| Architecture candidate generation and evaluation | Covered: `docs/architecture/evaluation-table.md` plus ADR 001/002 compare alternatives for the debate-record format, source layout, and call ceiling | Not covered | Not covered | Covered: candidate architectures compared on boundary determinism, portability, cost, router/test compatibility, and discriminating tests; evidence-favored option recorded (S4-3) | Not covered |
| Plan approval before code | Covered: pre-coding gate held unconfirmed requirements out of code until approval (S1-1) | Not covered | Not covered | Covered: a reviewer-gated execution plan scoped to non-frozen files, with human approval points and frozen paths listed (S4-4) | Not covered |
| Build | Covered: baseline/vendor implementation and five requirements on working branches (PR #1, README guide PR #4) | Not covered | Not covered | Not covered: read-only Q&A, no product-code change | Covered: local environment setup, offline tests, two live runs and one budget-exhausted run, and the 31-page deck built from the CityU template (S5-1, S5-4) |
| Verification compliance | Covered: PR #2 pre-merge review of scope, requirement count, untouched safety paths, AI-use log co-update | Covered: static review against `main`; metric/discussion fixes; evidence-based acceptance | Covered: read-only audit of registry, governance docs, graph wiring, added-requirement tests | Covered: artifact-level evidence audit separating controlled facts, uncontrolled smoke runs, and uncomputable claims (S4-2) | Partially covered: real CLI/report/test output captured as 13 screenshots; upstream comparison run on the pinned baseline; no paired acceptance measurement |
| Architecture revision based on test evidence | Covered: `BudgetedLLM` revised to subclass LangChain `Runnable` after the prompt-pipe `TypeError` surfaced by the end-to-end graph test, covered by the one-call budget test | Partially covered: P95 rank and partial-token corrections came from review findings, pending local/CI reproduction | Not covered | Partially covered: a revised ADR-form decision proposed to make FR-004 compliance run-time observable; proposed only, not implemented in code | Not covered |

---

## X. Evaluation

### A. Evaluation Protocol

The fixed case is frozen in `docs/baseline/evaluation-protocol.md`, following the paper's market window (2024-01-01 to 2024-03-29; last US session 2024-03-28). The paired comparison repeats one case — AAPL 2024-03-28, analysts `market, social, news, fundamentals`, one debate and one risk round — ten times on each side, with the same model, analyst set, data snapshot, machine, and cache state. Metrics are end-to-end wall-clock p95 and mean input-plus-output tokens; structural compliance and the human quality score use the same fixed sample.

### B. Results Status

As of this draft, the ten paired AAPL 2024-03-28 runs and the two-person blind review have **not** been executed; there are therefore no measured p95 times, paired token totals, 90% compliance rate, or 4.0/5 quality score. The 20%, 25%, 90%, and 4.0/5 figures remain registry proposals only, not achieved results.

What has been verified at the offline level: the structural-compliance helper, the budget-ceiling refusal past the limit, and the paired-ratio comparison helper pass on synthetic fixtures. At the live level, two single demonstration runs completed end-to-end and saved reports (Section VI.C); neither reached the call ceiling, and both bull and bear speeches carried the four labeled parts in prose but were still marked `Structured output: degraded`, so under the course rule neither turn counts as compliant. This is an observed limitation, not a passed quality threshold.

The second run's decision was **Underweight** (trim to roughly two-thirds of normal weight at ~169.50; no adds on the bounce; 165.14 as a zone-based review trigger); the first was **Hold**. These are single-run outcome observations, not protocol-level evaluation results.

### C. Requirement Validation Matrix

The full 18-entry requirement-by-requirement validation matrix is in Appendix Table C.2. Offline evidence is a test or code path, not a claim that a threshold passed. The five added requirements pass the offline structural and budget helpers; the paired live measurements, the human blind review, and INV-001's reviewer verdict remain pending.

---

## XI. Conclusion and Future Work

### A. Conclusion

Under a supervised agent-development workflow, the team built on the pinned TradingAgents baseline (`9fa1196fffbcfd9de5146d2dd2869df84ab99838`) rather than replacing it. The delivered enhancements are a structured bull/bear debate with a detectable degraded fallback, per-run discussion-quality checks, wall-clock and token observability with an explicit unavailable state, and a configurable LLM/tool ceiling returning a deterministic `BUDGET_EXHAUSTED` stop. Around the code, the team produced a machine-readable registry, architecture artifacts, permission and behavioral rules, verification constraints, a trace matrix, review/debt/bug records, an AI-use log, and an offline/live-separated test layout. CI enforces the schema, regression, and AI-use log gates; local reproduction recorded a passing registry validation (18 requirements) and a passing offline suite of three tests.

The evidence supports these claims only to the level actually measured. The two demonstration runs did not reach the call ceiling, but both debate turns were marked `Structured output: degraded` and do not count as compliant. The ten paired runs, two-person blind review, remaining blocking gates, and branch protection have not been completed; the 20%, 25%, 90%, and 4.0/5 figures remain proposal targets, not verified outcomes.

### B. Future Work

- Execute the ten paired AAPL runs, record p95 time and token totals, and validate the 20% and 25% thresholds against the measured baseline.
- Conduct the two-person independent blind review and record the 4.0/5 score and disagreements.
- Complete the remaining gates: pre-implementation test approval, type-check and dependency/security/API-surface checks, and the threshold-based semantic replay.
- Enable branch protection with required CI and human review on safety-critical paths, together with CODEOWNERS and a pull-request template.
- Extend the evaluation set beyond AAPL and version prompts so each iteration replays against recorded compliance and quality baselines.
- Add a type-check tool (mypy or pyright) and a dedicated safety-path review check to CI.
- Record an explicit application-architecture ADR covering the chosen architecture, alternatives considered, consequences, and reopen conditions, to complement the two source-layout ADRs.
- Add a graph-level end-to-end test for `build_run_metrics`, covering the aggregation path rather than only its helper functions.
- If the agent mix is revisited, run one real code-change session under OpenCode and file its transcript, so the coding-agent evidence covers a build session in addition to the read-only audit recorded here.

---

## XII. Team Contribution and Reflection

### A. Relative Contribution

Contribution factors are computed against the team average, following the course formula:

```
Contribution Factor = Individual Total (productive hours or story points) / Team Average Total
```

| Member | Primary Role | Total (hrs / SP) | Factor |
|---|---|---|---|
| Shen Wang (60216681) | Main development / directing human | Equal share | 1.00 |
| Heqing Liang (60731980) | Report writing and review records | Equal share | 1.00 |
| Liuwei Fu (61151880) | Requirements analysis, code review, and verification evidence | Equal share | 1.00 |
| Xindi Wang (60724835) | Demo video and requirement checklist | Equal share | 1.00 |
| ZHAN Tao (60404864) | Local setup, live runs, and upstream comparison | Equal share | 1.00 |
| **Average** | — | Equal share | 1.00 |

> The team agreed to an equal contribution split across the five members; each member's productive total is the same, so every factor equals the team average of 1.00. Sprint/phase breakdown per member is in Appendix Table D.1. Input without a tangible output does not count toward contribution; if a member's actual hours differ from this agreed split, the factor must be recomputed as individual total ÷ team average before submission.

### B. Member Biographies and Self-Reflection

**Shen Wang (60216681) — Main development / directing human**

*Bio.* I am Shen Wang (60216681). In our group, I took the main development role. I directed the secondary development of TradingAgents: which requirements we would add after discussion, where the source would sit, how a teammate would run one analysis, and which draft was allowed to remain. I used a coding agent to produce the drafts.

*Self-Reflection.* First, we needed five added requirements, so I added a limit on calls in one run and kept it as my proposal, not an instructor number. The percentage and score targets stayed proposals as well, because we had not measured them. I downloaded all the code for the repository we are extending, TradingAgents, and had the agent read and understand it. On that basis, I started on the development plan. To be clear, I did not write the initial version of this plan myself. Another team member, one of our coders, put it together. I went through and revised it so that it matched the course documents and the five requirements we had discussed. Once the plan was locked down, I started to implement the new trading agents on a branch, and I wrote how a teammate runs one analysis.

Of course, I ran into a few issues along the way. The first was a lack of formal software development processes, and a lack of awareness of these standards, especially since this is our first time developing something like this. I dealt with that by working in a fixed order: settle the requirements, revise the plan, then implement, and keep a log of what I asked the agent to do and what I accepted. Secondly, when using agents to write code, some of them can occasionally hallucinate. A draft can drop a file I asked to keep or add a sentence I did not mean. A run did succeed on my machine, and that claim was written into the README. I removed it, because one local check is not the course measurement. I also asked for a layout like the course slide. The draft removed the original table and left out the edit log, so I sent it back and kept the tree, the table, and the log. The only solution I can think of for a hallucinated draft, besides reading it myself, is to spin up multiple agent instances for cross-validation. In this project I relied on reading the diff and deciding what was allowed to remain.

**Heqing Liang (60731980) — Report writing and review records**

*Bio.* I am Heqing Liang (60731980). In our group I took the report-writing and review-records role. I kept the review memo and AI-use log clear about what was verified and what was still pending, ran a read-only audit of the registry, governance docs, graph wiring, and added-requirement tests, and drafted the final report so each claim matched the repository.

*Self-Reflection.* Most of my work was putting the project record together. I drafted the final report, checked each section against the actual files in the repository, and signed the memo and AI-use log entries with a verdict and date. I also ran an OpenCode read-only audit, reading the registry, governance docs, wiring, and tests without changing product code or pushing anything. Alongside the report, I matched the cited evidence screenshots and demo run folders against what was actually saved under run_evidence, so a claim in the report had a corresponding record to point to.

The main difficulty was keeping a measured result separate from a proposal or an agent suggestion. Early draft wording overstated the course text: the paper's observed call counts are observations, not a required cap, the percentage and score thresholds are proposals, and proposed_by_agent is not team approval. I corrected these lines so the report claims only what the offline fixtures and the two recorded demonstration runs actually verified. I also checked the saved artifacts for credentials, endpoints, and personal paths before they went into the submission. A Codex review run by another teammate flagged two metric problems, and I recorded them in the report as review findings pending local or CI reproduction, rather than writing them up as confirmed diary defects.

What I took away is that this work mostly comes down to evidence and provenance: say what was verified, and leave open what has not been reproduced. I had to be careful not to let a polished draft read as a finished result, when the paired runs and blind review had not yet been done. I checked each claim against the registry, trace matrix, logs, and run evidence, and left anything unreproduced marked pending instead of closing it early. Next time I would write down the review checklist from the start, instead of reconstructing it after the fact.

**Liuwei Fu (61151880) — Requirements analysis, code review, and verification evidence**

*Bio.* I am Liuwei Fu (61151880). My role covered requirements analysis, code review, targeted maintenance, and verification evidence. I helped translate the course requirements and the existing TradingAgents implementation into a requirements document and a detailed development plan. Later, I directed a coding agent to review the team's implementation, identify limited improvements, and prepare changes for review. I also helped organize the testing evidence, outstanding submission materials, and development records.

*Self-Reflection.* My work began with understanding the upstream system and separating its existing capabilities from our proposed enhancements. I used the repository's course documents and implementation as references when directing the agent to prepare the requirements and development steps, which gave a clearer basis for evaluating the team's later work.

During code review, I asked the agent to assess the implementation against our existing course requirements. When its response focused too narrowly on a testing proposal, I redirected it toward the broader requirements review. I also required the agent to inspect the repository through the browser without downloading the code, which meant our conclusions depended on static inspection and the existing execution records rather than a local reproduction.

The review flagged problems in token-usage reporting, percentile calculation, comparison-input validation, and discussion-structure checks. I authorized localized changes while requiring that the overall architecture stay unchanged, and I kept all modifications on one branch. The changes were submitted through PR #2 and later merged by the repository owner. This process gave me practical experience in controlling an agent's scope and keeping the changes reviewable.

A significant challenge was judging how strong the verification evidence really was. An early review missed an existing model-budget end-to-end test, and later checks still needed to include the root-level offline tests and the experiment logbook. I asked for repeated checks of the main branch and its experimental records, and the resulting assessment separated the offline test results, a teammate's confirmation of a successful local run, and the paired performance and token experiments that had not yet been executed.

I learned that passing CI does not establish that every requirement has been accepted. In particular, our maintenance changes lacked dedicated tests for several new boundary conditions, and offline calculations could not demonstrate real performance improvements. My main engineering lesson was to connect each claim to specific evidence, keep uncertainty where the evidence is incomplete, and review an agent's conclusions as carefully as its code. In future work I would request targeted regression tests and reproducible runtime artifacts alongside each change.

**Xindi Wang (60724835) — Demo video and requirement checklist**

*Bio.* I am Xindi Wang (60724835). Our group's project was secondary development on a pinned version of the open-source multi-agent trading framework TradingAgents. The original system uses multiple LLM agents to handle market, sentiment, news, and fundamentals analysis; bull and bear researchers then debate, a research manager forms a plan, a trader proposes Buy/Hold/Sell, a risk team reviews it, and a portfolio manager produces the decision, with memory and report generation. We did not rewrite the system; instead we added five requirements on this baseline: FR-004 structured bull/bear debate, NFR-QUAL-001 discussion quality, NFR-PERF-001 latency, NFR-COST-001 token cost, and FR-009 invocation budget. My task was to complete the ten-minute demo video and check every assessment point in the requirement sheet item by item; the video had to cover the old-versus-new system comparison, the software-engineering approach, traceability and agent governance, CI/CD gates, human–agent interaction, and code review.

*Self-Reflection.* My work unfolded from two things: first turning the course requirements into an item-by-item checklist, then designing the video's narrative and shots from it. The video is not a simple screen recording of features; in ten minutes it has to explain what we did, why we did it this way, and why it should be trusted. I therefore organized the content as problem–architecture–process–evidence, linking the demo, architecture diagrams, CI screenshots, review records, and human–agent interaction into one thread, and I wrote the storyboard and narration in advance to avoid piling up content on the spot.

There were two main difficulties. The first was the tension between information density and the time budget: the system involves multiple agents, governance artifacts, and gates, so covering everything would overrun, while poor trade-offs would feel empty. I first fixed the assessment points that had to be hit, assigned each a fixed time slot, and kept secondary content as brief background. The second was occasional inconsistency with teammates. Using a shared checklist and recording template, I walked through key wording with the report and slide owners before recording, aligning terms and conclusions in time so the deliverables told the same story.

This role made me realize that a demo is essentially communication, not display: explaining boundaries and trade-offs is more convincing than listing features. Checking the assessment points also reinforced my engineering habit of finding evidence before drawing conclusions, separating demonstrable behavior from provable process, and staying restrained about what I am unsure of. In past projects I focused more on implementation details; this time, from a delivery and review perspective, I understood the weight of traceability, document consistency, and human–agent supervision in engineering projects, and learned to make justified trade-offs within limited time.

**ZHAN Tao (60404864) — Local setup, live runs, and upstream comparison**

*Bio.* I am ZHAN Tao (60404864). My responsibilities covered three areas: running the original upstream program to establish a baseline, reproducing and verifying our enhanced version on a local machine, and producing the engineering-process presentation pages — requirements, architecture, the traceability matrix, CI screenshots, agent governance, and human–agent interaction — together with the supporting screenshot artifacts.

*Self-Reflection.* My first task was to run the original program. I cloned the upstream repository, confirmed that its HEAD matched our pinned commit `9fa1196`, installed it in a separate virtual environment, and executed the same AAPL 2024-03-28 analysis with one debate round. This produced a concrete baseline: the upstream report header carries no elapsed time, call counts, or token usage, it writes no `run_metrics.json`, and the bull/bear debate is free-form prose rather than structured fields. Those differences became the core of our comparison slide.

Next I reproduced and verified our enhanced version. I built a virtual environment, installed the dependencies, configured the DeepSeek provider, and ran the identical analysis. The enhanced run reported a five-tier rating and recorded elapsed seconds, LLM calls, tool calls, and tokens. When I forced the call ceiling down to two, the run stopped cleanly with `BUDGET_EXHAUSTED`, exactly as FR-009 requires. I also ran the offline tests and the registry check, both of which passed.

The third task was assembling the engineering-process deck and its artifacts. I collected terminal captures, code excerpts, and CI screenshots, then built the slides on the CityU template covering requirements, architecture, traceability, CI gates, agent governance, and human–agent interaction, including a feature-by-feature comparison against upstream with real run evidence.

I encountered several real problems. The data vendors were rate-limited or SSL-blocked in my environment, so market and news data came back unavailable; I learned to treat this as an environment fault rather than a code defect and to report missing data as "unavailable" rather than zero. While reorganising slide files, a wrong copy order silently corrupted several pages, which I only caught by re-inspecting the output; I recovered by regenerating those pages, and I now copy files in descending order and keep backups. The editor also locked the deck file, so I built to a new filename and renamed it once the lock released.

The main engineering lessons I take away are: deterministic code should own safety decisions while the model only advises; every requirement must map to a module, a test, and a runtime signal; and results should be reported honestly — the 20%, 25%, 90%, and 4.0/5 figures remain proposals, so I did not present them as achieved.

---

## References

[1] Tauric Research, *TradingAgents: Multi-Agents LLM Financial Trading Framework*, upstream commit `9fa1196fffbcfd9de5146d2dd2869df84ab99838`. https://github.com/TauricResearch/TradingAgents

[2] Y. Xiao, E. Sun, D. Luo, and W. Wang, "TradingAgents: Multi-Agents LLM Financial Trading Framework," arXiv:2412.20138, 2025. https://arxiv.org/abs/2412.20138

[3] City University of Hong Kong, CS5351 Agentic Software Engineering, *Project Requirement Sheet (2026–2027)*. Course reference document in `reference/CS5351-2026-2027-project.pdf`.

[4] City University of Hong Kong, CS5351 course introduction, *Assessment 3: Group Stock Trading Agent Enhancement*. Course reference document in `reference/project-intro.pdf`.

[5] LangChain Inc., *LangChain Core* documentation. https://python.langchain.com/docs/concepts/architecture/

[6] LangChain Inc., *LangGraph* documentation — graph-based multi-agent orchestration. https://langchain-ai.github.io/langgraph/

[7] JSON Schema, *JSON Schema Specification* (draft 2020-12), used to validate the requirements registry. https://json-schema.org/specification/

[8] OpenCode, *OpenCode AI coding agent* documentation, version 1.18.x. https://opencode.ai/docs/

---

## Appendix. Repository Deliverable Map

**Table D.9 — Repository deliverable map** (verify each path against the course directory structure before zipping; the zip must contain no API key, and the demonstration video is submitted separately, not in the zip).

| Deliverable | Path in repository | Status |
|---|---|---|
| Final report | `Report.md` | This report; Word draft is a working copy |
| Agent entry point / prompt | `AGENTS.md`, `Prompt.md`, `AGENT_LOG.md` | Committed |
| Architecture blueprint | `architecture-blueprint.md` | Committed |
| Development plan | `development-plan.md` | Committed |
| Requirements registry + schema | `docs/req/requirements.yaml`, `docs/req/req-schema.json`, `docs/req/validate_registry.py` | Validated `PASSED`, 18 entries |
| ADRs and evaluation table | `docs/architecture/adr/001-*.md`, `002-*.md`, `docs/architecture/evaluation-table.md` | Committed; application-architecture ADR still open |
| Invariants, memory, permission, risk, policy | `docs/architecture/invariants.md`, `memory-design.md`, `permission-model.md`, `risk-list.md`, `runtime-policy-catalog.md` | Committed |
| Verification constraints, trace matrix | `docs/code-governance/structural-constraints.md`, `verification-constraints.md`, `docs/architecture/trace-matrix.md` | Committed |
| Review memo, bug diary, debt register, AI-use log | `docs/review-memo.md`, `docs/bug-diary.md`, `docs/debt-register.md`, `docs/ai-use-log.yaml` | Memo signed off; two log entries approved, one metrics-validation entry pending; diary backfill pending (see coding checklist) |
| Governance rules | `.agent/rules.md`, `.opencode/rules.md`, `.opencode/permissions.jsonc` | Committed; `.opencode/rules.md` is human-only |
| MCP tool manifest | `docs/code-governance/mcp-tool-manifest.md` | Committed |
| Tests | `src/TradingAgents/tests/`, `test/offline/`, `test/live/` | Pin suite 1426 passed; offline 3 passed; live skipped |
| Session transcripts | `transcripts/` | All five filed under student ID |
| CI workflow | `.github/workflows/ci.yml` | Three jobs; gates/regression/AI-use log enforced |
| Demonstration evidence | `run_evidence/`; run folders under `~/.tradingagents/logs/reports/` | Two single demo runs archived |

> **[RED — gap to fill]** [Gap: before zipping, re-verify each Section 5 deliverable against the course directory structure; confirm no API key, endpoint, or home-directory path is committed, and submit the demonstration video separately.]

### A. Demonstration Run Evidence Index

Two single demonstration runs are archived as evidence; neither is a paired protocol sample.

**Table A.1 — Demonstration run evidence index**

| Run directory | Case | Provider / model | Key metrics | Outcome |
|---|---|---|---|---|
| `AAPL_20261119_210428/` | AAPL 2024-03-28, 3 debate / 3 risk rounds | deepseek, `deepseek-flash` / `deepseek-v4-pro` | 783.26s; 33 LLM; 27 tool; 482,324 tokens measured | Hold; bull/bear degraded |
| `AAPL_20261120_150521/` | AAPL 2024-03-28, 1 debate / 1 risk round | openai_compatible gateway, `CS5351/DeepSeek-V4-Flash` both tiers | 128.38s; 24 LLM; 28 tool; 174,619 tokens measured | Underweight; bull/bear degraded |

Each run folder contains `complete_report.md`, `complete_report.html`, `run_metrics.json`, and the five section directories `1_analysts/`, `2_research/`, `3_trading/`, `4_risk/`, `5_portfolio/` described in the README. The reviewer-side local verification was run under WSL Ubuntu 22.04, Python 3.11, in the project `.venv`; the registry validator reported `PASSED` (18 requirements), the offline suite passed 3 tests, and the local pin re-run reported `1426 passed, 1 skipped, 1 deselected, 24 warnings, 100 subtests passed in 24.45s` with Ruff `All checks passed!`.

### B. Component and Intervention Detail Tables

**Table B.1 — Component map and dependency direction** (cited in Section IV.B)

| Component | Path under `src/TradingAgents/` | Owns |
|---|---|---|
| CLI | `cli/` | One interactive run, display, stats callback |
| Graph | `tradingagents/graph/` | Date check, analyst wiring, debate routing, budget stop, run metrics |
| Analysts | `tradingagents/agents/analysts/` | Market, sentiment, news, fundamentals reports |
| Researchers | `tradingagents/agents/researchers/` | Bull and bear turns |
| Managers | `tradingagents/agents/managers/` | Research plan, portfolio decision |
| Trader | `tradingagents/agents/trader/` | Buy/Hold/Sell proposal |
| Risk | `tradingagents/agents/risk_mgmt/` | Aggressive, neutral, conservative review |
| Rating | `tradingagents/agents/rating.py` | Five-tier parse, or `REVIEW` when none can be read |
| Data | `tradingagents/dataflows/` | Vendor routing inside the as-of window |
| Memory | `tradingagents/memory/` | Decisions and settled lessons |
| Reporting | `tradingagents/reporting.py` | Markdown and HTML report, `run_metrics.json` |

**Table B.2 — Session S1 interventions: Cursor agent, Shen Wang (60216681), 2026-11-17 to 2026-11-19** (`transcripts/60216681-Shen-Wang.md`).

| # | Human intervention / correction | Agent action | Reason and boundary |
|---|---|---|---|
| S1-1 | Scoping gate before coding. | Set up `reference/` and the shared `AGENT_LOG.md`; no product code started. | Unconfirmed scope is held out of the codebase until a human approves. |
| S1-2 | Held the fifth requirement as a team decision; the agent did not invent one. | First review left four proposals (FR-004, NFR-QUAL-001, NFR-PERF-001, NFR-COST-001); baseline items and INV/GOV/SEC rules were not counted toward the five. | The five additions are the team's own SE decision; a fabricated fifth would overstate the registry. |
| S1-3 | Human directed the fifth requirement after review. | Added FR-009 (per-analysis invocation budget) as `proposed_by_agent`; the 96/160 call figures are provisional defaults, not paper-mandated or experimentally optimal. | A human authorized the addition; provenance and uncertainty stay explicit. |
| S1-4 | Cross-check against the course PDFs. | Corrected mismatches: N is the course rule and five is the team size; the paper's ~11 LLM / 20+ tool calls are observations, not a required cap; SEC-001 is a security rule, not an added requirement; FR-009's degraded result stays distinct from INV-002's `REVIEW`. | Review caught wording that overstated the course text; the plan and registry were aligned to the PDFs. |
| S1-5 | Branch discipline. | Implementation went to working branches (`cursor/step1-baseline-and-schema-810e`, `cursor/metrics-validation-fixes`, `cursor/readme-run-guide-77d5`); nothing was pushed directly to `main`. | Protecting `main`; review and merge happen through PRs. |
| S1-6 | PR review before merge. | Reviewed PR #2 for diff scope, requirement count, untouched safety paths, and AI-use log co-update; returned a merge verdict with CI evidence and did not merge itself; the owner merged PR #2 at 12:35 and the log-only PR #3 at 12:38. | A human-directed review preceded the merge; the agent's verdict was advisory. |
| S1-7 | Evidence discipline in the README. | The run guide documented install, provider keys, the CLI, and what each addition does, but did not claim the 20%, 25%, 90%, or 4.0/5 targets were measured; the ten paired runs were recorded as unexecuted. | A run guide must not turn proposed thresholds into measured results. |

**Table B.3 — Session S2 interventions: Codex review, Liuwei Fu (61151880), browser-operated review, 2026-11-18 to 2026-11-19** (`transcripts/61151880-liuwei-fu.md`; 101 entries, 29 user / 72 assistant).

| # | Human intervention / correction | Agent action | Reason and boundary |
|---|---|---|---|
| S2-1 | Source-of-truth correction. | First reviewed an implementation branch 18 commits behind `main`; after the human said to check `main`, it re-mapped requirement-to-test ownership against `main` and added the omitted `test/offline/test_discussion_and_budget.py`. | A stale branch would misattribute later fixes; the human redirected the source of truth. |
| S2-2 | Distinguishing review findings from risks to verify. | Flagged two review findings: P95 nearest-rank used `round()` and could select the wrong rank; `token_report()` marked usage `measured` from a single record, so a partial total could be mistaken for complete cost. Tool-budget propagation was left as a risk needing tests, not a confirmed failure; the two findings await local/CI reproduction before they are diary defects. | Review conclusions separate what the code shows from what still needs reproduction. |
| S2-3 | Scope-limited safe fixes. | At the human's instruction to keep only clearly safe changes, on `cursor/metrics-validation-fixes` it marked complete vs. partial token usage, corrected the P95 rank and comparison validation, and rejected blank discussion fields; interfaces, report fields, model calls, and trade flow were preserved. | Low-risk repair under human direction; cross-module budget-exception changes were deferred for separate verification. |
| S2-4 | Self-correction of an overstatement. | It had implied branch protection could be assessed; it corrected that it had not inspected repository settings, so protection must be reported as "not verified" at that point. The owner later checked settings and confirmed no protection rule exists, the basis for the current "not enabled" status. | Review surfaced an unsupported claim; the agent withdrew it, and the owner check closed the gap. |
| S2-5 | Evidence-based acceptance status. | Concluded the five additions have implementation and varying offline verification plus a human-confirmed local run, but quality, paired runtime, and paired token targets are not measured, and the complete tool-execution blocking path still lacks evidence; `test/live/test_paired_runs.py` remains a skip-only placeholder. | Passing offline checks and CI are not proof of live acceptance. |
| S2-6 | Review correction vs. reproduced bug. | The checklist paired each earlier incomplete statement with its correction and evidence, and warned not to relabel a review correction as a reproduced software defect. | Keeping the defect diary honest about what was actually broken in code. |

**Table B.4 — Session S3 interventions: OpenCode 1.18.29, read-only audit, Heqing LIANG (60731980), 2026-11-20** (`transcripts/opencode-60731980-Heqing-LIANG-20261120.md`; raw JSON alongside).

| # | Human intervention / correction | Agent action | Reason and boundary |
|---|---|---|---|
| S3-1 | Read-only audit mandate. | Read the registry, governance docs, graph wiring, and added-requirement tests; no product-code change and no push. | The audit's purpose is independent review of the codebase and governance record, not further generation. |
| S3-2 | Permission-model gap surfaced for human follow-up. | Found that `permissions.jsonc`'s edit deny list did not cover some safety-critical files (`rating.py`, `invocation_budget.py`, the budget branch of `trading_graph.py`) as strictly as the ADR-plus-human-approval rule requires; recorded as an open governance item, not silently fixed. | A permission gap is a human decision to tighten; the audit flags it rather than editing policy itself. |

**Table B.5 — Session S4 interventions: DeepSeek-V4-Flash read-only Q&A, Xindi Wang (60724835)** (`transcripts/60724835-Xindi-Wang.md`; session `ses_dfdb59fcaffezX5q1sqN0McAe0`). No product-code change, no commit or PR; entries trace to the transcript turns rather than an `AGENT_LOG.md` code-entry record.

| # | Human intervention / correction | Agent action | Reason and boundary |
|---|---|---|---|
| S4-1 | Evidence-status separation in the first prompt. | Asked the agent to read the README, ADRs, requirement registry, and `run_evidence`, then classify each added requirement as enforced, instrumented-only, or unverified, with the file or artifact supporting that status. | The prompt forced a sourced status per requirement instead of a general "implemented" summary; the 20% / 25% / 90% / 4.0-5 figures were kept as proposals, not measured results. |
| S4-2 | Boundary on what the two saved runs can prove. | Asked to treat only the saved artifacts as evidence and split controlled measurements from uncontrolled smoke runs and what is simply not computable; the answer distinguished intrinsic per-run facts (instrumentation records real values, ceiling configured but not hit, checker rejects degraded turns, pipeline completes) from confounded cross-run comparisons and uncomputable baseline, p95, 90%, and 4.0/5 claims. | Single, differently configured runs are n=1 observations; no paired baseline exists, so no before/after improvement may be inferred from them. |
| S4-3 | Ambiguity and risk-ranking before any redesign. | Asked for the architectural decision each requirement forces and the risk of an agent misreading it, treating the four-vs-five FR-004 parts, FR-007's hybrid status, the proposal thresholds, and `BUDGET_EXHAUSTED` vs. INV-002 `REVIEW`; compared candidate architectures on boundary determinism, provider portability, cost, router/test compatibility, and the test that would distinguish them. | Architecture evaluation stays evidence-based; the agent ranked state-corrupting and invisible errors above visible reporting errors, and did not rewrite frozen safety paths. |
| S4-4 | Reviewer-gated approval scope. | Asked for the execution plan a human reviewer would need before approving the favored candidate: requirement IDs, in-scope modules, interface contracts, scope boundary, verification steps, stop conditions, and the points a human must decide; the answer named the rating parser, invocation budget, budget branch, and invariants as out of scope. | Approval covers only the in-scope debate-path and observability change; frozen paths need their own ADR and a human who is not the coding agent. |
| S4-5 | Honest status instead of a pass claim. | Asked to treat the degraded records and uncontrolled runs as test evidence, state what should have failed but did not, and record the honest status where live baseline, human score, or permission-enforcement evidence is unavailable. | The permitted record is "implemented / instrumented / structurally checked / unmeasured / not a pass / pending human review," never "approved" or "passed." |

**Table B.6 — Session S5 interventions: WorkBuddy local setup, live runs, and deck, ZHAN Tao (60404864)** (`transcripts/60404864_ZHAN_Tao_Transcript.md`; summary of a Chinese-language session, condensed and lightly edited into English). No product-code commit or PR; the session produced local runs, screenshots, and the engineering-process deck.

| # | Human intervention / correction | Agent action | Reason and boundary |
|---|---|---|---|
| S5-1 | Real provider key supplied for live runs. | Wrote the key only to the gitignored `.env` (never committed or echoed), verified it against the provider endpoint, and ran an end-to-end AAPL 2024-03-28 analysis; later an extra run with `TRADINGAGENTS_MAX_LLM_CALLS=2` produced a genuine `BUDGET_EXHAUSTED` report. | The key enabled live runs instead of offline-only checks; per SEC-001 the credential stays out of transcripts, settings, and any committed file. |
| S5-2 | Deck redirected from feature-centric to process-centric. | Supplied the seven course rubric areas (requirements & specification, architectural design & integration, team coordination & contributions, human–agent interaction, traceability, code review/QA/CI, challenges/rework) and asked to close the gaps; the deck was remapped to those areas, with team contributions kept generic (no names or IDs invented). | The deliverable must cover the software-engineering process the rubric grades, not only a feature list. |
| S5-3 | Depth and clarity requested in the requirements/architecture section. | Rewrote the five slides: layout swap, five requirements grouped into "what + why + fix" cards, the specification shown as a four-step process (gather ideas → write PRD with fit criteria → MoSCoW → validate with `validate_registry.py`), with concrete module names, ADR rationale, and traceability examples. | A section of labels alone would not show the design decisions and traceability; examples and file references make it checkable. |
| S5-4 | Upstream run required before comparison. | Cloned the upstream repository (HEAD matching the pinned commit `9fa1196`), installed it in a separate venv, and ran the same AAPL 2024-03-28 analysis; observed the upstream report has no elapsed/call/token lines and no `run_metrics.json`, and its debate is free-form prose with no four-field markers. The comparison slide used the two run headers and the two debate records side by side. | The baseline comparison rests on an actual upstream run under the same case, not a prose-only description; SSL-blocked Yahoo data affected both sides equally and was noted. |
| S5-5 | Evidence and proposal discipline retained through the deck. | The 31-page deck stated throughout that the 20% / 25% / 90% / 4.0-5 figures remain unmeasured proposals; all 31 pages passed lint and full screenshots were captured. | A process deck must not turn proposed thresholds into measured results, and its evidence pages must be reproducible from saved artifacts. |

### C. Traceability and Validation Matrices

**Table C.1 — Traceability of the five added requirements** (cited in Section VII.C). Status: **Pass (offline)** — covered by a deterministic offline/pin test on synthetic fixtures; **Pending live** — the mechanism exists but the protocol-level paired measurement has not been run; **Pending review** — requires a human verdict that has not been recorded.

| Requirement | Enforcing module / file | Covering test(s) | Status |
|---|---|---|---|
| FR-004 — Structured bull/bear debate; degraded fallback not compliant | `agents/researchers/debate_turn.py`; `agents/schemas.py` | `test_added_requirements.py`; `test/offline/test_discussion_and_budget.py` | Pass (offline); real-run compliance not measured, both demos degraded |
| NFR-QUAL-001 — Discussion quality and traceable evidence | `agents/schemas.py` (compliance helpers) | `test_added_requirements.py`; offline structural check | Pass (offline) helper; 90% rate and 4.0/5 score pending live/review |
| NFR-PERF-001 — End-to-end wall-clock observability | `graph/run_metrics.py`; `reporting.py` header | `test_added_requirements.py`; offline paired-ratio test | Pass (offline) machinery; 20% latency target pending live |
| NFR-COST-001 — Token consumption observability | `graph/run_metrics.py` (`UsageCallback`, `token_report`); `reporting.py` | `test_added_requirements.py` | Pass (offline) machinery; 25% token target pending live |
| FR-009 — Per-run LLM/tool ceiling → `BUDGET_EXHAUSTED` | `graph/invocation_budget.py`; `graph/trading_graph.py`; `default_config.py` (96/160; 0 uncapped) | `test_added_requirements.py`; offline budget test | Pass (offline); ceilings provisional, not a measured optimum |

**Table C.2 — Requirement validation matrix** (cited in Section X.C). Status: **Pass (offline)** — deterministic offline or pin test on synthetic fixtures; **Pending live** — mechanism exists, paired live sample not yet recorded; **Pending review** — requires a human verdict.

| Requirement | Test scenario / evidence | Layer | Status |
|---|---|---|---|
| FR-001 — Valid ticker/date; reject malformed or future date | `test_date_boundaries.py`, `test_tool_date_enforcement.py` | Regression | Pass (offline) |
| FR-002 — Multi-source selected analysts produce reports | Analyst and vendor tests; analyst wiring | Regression | Pass (offline) |
| FR-003 — Bull/bear discussion with round cap and opening behavior | `test_debate_opening.py`, `test_graph_end_to_end.py` | Regression | Pass (offline) |
| FR-004 — Structured four-field debate; degraded fallback not compliant | `test_added_requirements.py`; `test/offline/test_discussion_and_budget.py` | Regression + offline | Pass (offline); real-run compliance pending live |
| FR-005 — Trader proposal Buy/Hold/Sell with optional numeric fields | `test_structured_agents.py` | Regression | Pass (offline) |
| FR-006 — Three risk perspectives; five-tier rating; invalid → REVIEW | `test_rating_integrity.py`, graph end-to-end test | Regression | Pass (offline) |
| FR-007 — Persist report, config, usage, timings; no credential | `test_reporting.py`, elapsed/token tests in `test_added_requirements.py` | Regression + offline | Pass (offline); registry status `baseline_plus_proposed_metrics`, not approved |
| FR-008 — Backtest and as-of memory; no look-ahead | `test_backtest.py`, `test_memory_pointintime.py` | Regression | Pass (offline) |
| FR-009 — Per-run LLM/tool ceiling; stop before next call; `BUDGET_EXHAUSTED` ≠ `REVIEW`; not in memory | `test_added_requirements.py`; `test/offline/test_discussion_and_budget.py` | Regression + offline | Pass (offline); ceilings provisional |
| NFR-PERF-001 — End-to-end p95 time on fixed set | Elapsed record; paired-ratio helper on synthetic samples | Offline helper | Pending live — ten paired runs not executed |
| NFR-COST-001 — Mean total tokens; missing usage `unavailable` | `token_report` unavailable-not-zero test; paired-ratio helper | Offline helper | Pending live — paired token baseline not measured |
| NFR-QUAL-001 — Structural completeness; traceable evidence; opposing assessment | Compliance-rate helper; offline structural examples | Offline helper | Pending live / review — 90% rate and 4.0/5 score not measured |
| NFR-REL-001 — Zero historical data-boundary violations | `test_news_lookahead.py`, `test_social_lookahead.py`, `test_fundamentals_lookahead.py` | Regression | Pass (offline) |
| INV-001 — No live order | Review plus absence of an order API; no broker client in source | Review / code absence | Pending review (no separate CI job yet) |
| INV-002 — Unreadable rating → `REVIEW`, never forged to Hold | `test_rating_integrity.py` | Regression | Pass (offline) |
| INV-003 — No credential in saved artifacts | `test_reporting.py` allow-list test | Regression | Pass (offline) |
| GOV-001 — AI-use log updated with code/prompt change | AI-use log gate in `.github/workflows/ci.yml` | CI gate | Implemented; memo signed off, two log entries approved, one metrics-validation entry still pending |
| SEC-001 — Environment-based credentials; no secret in run settings | `test_api_key_env.py` | Regression | Pass (offline) |

### D. Contribution Breakdown

**Table D.1 — Per-member sprint/phase contribution** (cited in Section XII.A). Hours or story points are declared by each member; only tangible output counts.

| Member | Primary Role | Phase 1 | Phase 2 | Phase 3 | Phase 4 | Total | Factor |
|---|---|---|---|---|---|---|---|
| Shen Wang (60216681) | Main development / directing human | Equal share | Equal share | Equal share | Equal share | Equal share | 1.00 |
| Heqing Liang (60731980) | Report writing and review records | Equal share | Equal share | Equal share | Equal share | Equal share | 1.00 |
| Liuwei Fu (61151880) | Requirements analysis, code review, and verification evidence | Equal share | Equal share | Equal share | Equal share | Equal share | 1.00 |
| Xindi Wang (60724835) | Demo video and requirement checklist | Equal share | Equal share | Equal share | Equal share | Equal share | 1.00 |
| ZHAN Tao (60404864) | Local setup, live runs, and upstream comparison | Equal share | Equal share | Equal share | Equal share | Equal share | 1.00 |
| **Average** | — | — | — | — | — | Equal share | 1.00 |


