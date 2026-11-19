# CS5351 TradingAgents development plan

> **Status:** Execution plan. The five added requirements are confirmed for implementation, and their code is on this branch. The 20%, 25%, 90%, and 4.0/5 figures are not live measurements. A later round still needs a human approval before new product code. The repository layout follows project-introduction page 5; see ADR 002.
>
> **Basis:** Draft PRD `CS5351-TA-PRD` version `0.1-draft` in `docs/req/requirements.yaml` (English translation of the same draft; this plan does not replace it). Vendored TradingAgents pin `9fa1196fffbcfd9de5146d2dd2869df84ab99838` under `src/TradingAgents/` (ADR 001 and ADR 002). Course Project Requirement Sheet (`reference/CS5351-2026-2027-project.pdf`) and project introduction (`reference/project-intro.pdf`). The original system is described in `reference/2412.20138v7.pdf`.

## Requirement count for a team of five

The project introduction requires a group of N students to **add N meaningful functional or non-functional requirements**. The PDFs state that rule as N. They do not print this team's headcount. For this team, N is five, so the registry needs **five added** requirements.

An added requirement is new product behavior or a new quality target beyond the TradingAgents baseline. The following do **not** count toward the five:

- Baseline behavior the pinned system already provides (FR-001, FR-002, FR-003, FR-005, FR-006, FR-008, and the as-of rule NFR-REL-001).
- Course process, governance, and safety constraints (GOV-001, SEC-001, INV-001, INV-002, INV-003). Those are mandatory, and they are not the N enhancements.

**Five added requirements are now recorded.** On 2026-11-18 Shen Wang confirmed that these five are a team requirement and are to be implemented. The fifth was first proposed by the Cursor agent at Shen Wang's request the same day. It is not an instructor-mandated number.

| # | ID | Kind | What it adds | Status in the draft PRD |
|---|---|---|---|---|
| 1 | FR-004 | Functional | Structured discussion with stance, evidence, counterargument, uncertainty, and synthesis | `approved` |
| 2 | NFR-QUAL-001 | Non-functional | At least 90% structural compliance and a mean human score of at least 4.0/5 on a fixed set | `approved` |
| 3 | NFR-PERF-001 | Non-functional | End-to-end p95 latency at least 20% below a fixed baseline | `approved` |
| 4 | NFR-COST-001 | Non-functional | Mean token use at least 25% below a fixed baseline | `approved` |
| 5 | FR-009 | Functional | Per-analysis invocation budget: stop LLM and tool calls at a configured ceiling and return a visible degraded result | `approved` |

FR-009 is the invocation budget, not a restatement of the four above. FR-004 and NFR-QUAL-001 concern discussion structure and quality. NFR-PERF-001 is wall-clock time. NFR-COST-001 is token totals. FR-009 bounds how many LLM calls and tool calls one run may make. The TradingAgents paper reports about 11 LLM calls and more than 20 tool calls for one prediction, and it says that cost limited the backtest length. Those are observed counts, not a cap the paper or the instructor set. FR-007 still does not count: it records metrics, and it does not stop the run. Baseline IDs and INV, GOV, and SEC entries still do not count.

Two limits remain:

- The figures 20%, 25%, 90%, and 4.0/5, and the provisional call ceilings of 96 LLM calls and 160 tool calls, are registry proposals. The course PDFs do not set those numbers. The ten paired runs in `docs/baseline/evaluation-protocol.md` have not been executed, so those percentages are not measured results.
- Other members' names, student IDs, and role assignments are not recorded here.

Gate G0's count and the implementation decision are closed. Shen Wang confirmed the five for implementation on 2026-11-18. The evaluation protocol follows the paper's 1 January 2024–29 March 2024 window (Apple, Nvidia, Microsoft, Meta, Google, plus Amazon from Table 1). The paired course runs use AAPL on 2024-03-28. See `docs/baseline/evaluation-protocol.md`.

## 1. Goals and working rules

Build traceable course enhancements on one fixed version of TradingAgents. Keep the existing multi-source analysis, bull/bear research, trade proposal, risk review, memory, reporting, and backtest. The candidate additions are:

1. Turn the free-text bull/bear exchange into a fixed sequence that cites analysis evidence already collected in that run.
2. Write runtime, model-call counts, obtainable token usage, and stage timings into the report, and use those measurements to judge efficiency under matched conditions.
3. Enforce FR-009, a configured per-run budget of LLM calls and tool calls. When either budget is hit, stop further calls and return a visible degraded result. Shen Wang confirmed this item for implementation on 2026-11-18. It was first proposed by the Cursor agent at Shen Wang's request the same day. The budget integers are not instructor-mandated.

The first two candidates come from the current PRD and the course examples. The third comes from the paper's call-volume limit and from Shen Wang's request to fill the fifth slot. Step 0 confirmed all three for implementation on 2026-11-18. “Cut end-to-end p95 by at least 20%” and “cut mean tokens by at least 25%” are proposals, not measured promises. The baseline paired runs are still unmeasured. The team can still change the thresholds.

Working rules:

- **Plan, then code.** The coding agent first produces traceability, module interfaces, change scope, a test plan, and steps. The team approves that plan before code is generated.
- **The introduction names OpenCode. This team uses Cursor.** The introduction requires agent-generated code and forbids non-agentic edits to that code. People direct the agent, interrupt it, approve or reject its output, and record why. They do not quietly rewrite generated product code by hand. `AGENTS.md`, `docs/architecture/permission-model.md`, and `.agent/rules.md` specify that control. ADR 003 removed `.opencode/` because no session runs OpenCode.
- **A human gate on every round.** Scope, architecture, safety-related changes, the test plan, and merge approval are reviewed by a team member, with a reason left in the record.
- **Tests before implementation.** The verification cases for a code or prompt change are reviewed and approved before that round starts.
- **Extend a fixed baseline.** Do not replace the TradingAgents pin. An upgrade or a further structural move needs an ADR and human approval. ADR 001 vendors the pin. ADR 002 places it at `src/TradingAgents/`.
- **Measure in steps.** Do not skip evidence collection, the opposing argument, or risk review in order to save time or tokens.
- **Keep the trail from the first round.** `AGENT_LOG.md` records prompts and work. `docs/ai-use-log.yaml` is the course AI-use log. Update it in the same change as code or prompts. Do not backfill either file at the end.
- **No live trading.** Output is for research and simulation. No code path may connect to a broker or submit a live order. The paper’s trader role “places orders”; this course overrides that with INV-001.

The lifecycle the course grades is human–agent interaction, complexity control, and defect repair: requirements, architecture candidates, an approved plan, a build, verification, and an architecture change backed by test evidence. Handing the whole project to an agent is out of scope.

## 2. Baseline code and PRD trace

The pinned submodule already implements much of what this project must keep. Before coding, compare that code with the fit criteria. Do not rebuild a satisfied baseline feature. Add or verify only the gap.

The paper (section 4) already separates two communication styles. Analyst reports, the trader decision, and the facilitator’s record are structured documents. Bull/bear research and the three risk perspectives debate in natural language for a configured number of rounds. The draft enhancement FR-004 applies structure to that remaining natural-language debate. It does not invent the analyst-report structure the paper already describes.

| PRD item | What the pinned baseline already has | Development plan |
|---|---|---|
| FR-001 Input, ticker, and date | `src/TradingAgents/tradingagents/graph/trading_graph.py` checks the trade-date format and rejects a future date. Ticker identity is split across context, dataflow, and the CLI. | Acceptance cases for both the CLI and the programmatic entry. Close gaps for an invalid ticker, bad configuration, and error text. Historical runs stay inside the as-of boundary. |
| FR-002 Multi-source analysis | `tradingagents/graph/setup.py` and `graph/analyst_execution.py` assemble the selected analysts and run them in parallel. Analysts live under `agents/analysts/`. | Enabled coverage, data sources, the analysis date, and missing-data status must be visible in the report. Partial coverage must not look like a full analysis. |
| FR-003 Bull and bear discussion | `agents/researchers/`, `graph/conditional_logic.py`, and `graph/setup.py` already run a bull/bear discussion with a round cap. | Keep the round cap, the opening behavior, and the routing. Limit this project’s structural change to the interface an ADR approves. |
| FR-004 Structured, evidenced discussion | `agents/structured.py` and `agents/schemas.py` already exist. The research manager, trader, portfolio manager, and part of the analyst output already use structured responses. The bull/bear exchange is still mostly natural-language history. | Reuse the Pydantic / structured-output pattern. Add fields, checks, and report rendering only for discussion stages the team has approved. A fallback path must be detectable and included in evaluation. |
| FR-005 Trade proposal | `TraderProposal` in `agents/schemas.py`. `agents/trader/trader.py` emits Buy, Hold, or Sell, plus optional numeric fields. | Keep the three actions and the optional-price rules. If a number is missing or unparseable, leave it empty. Do not guess. |
| FR-006 Risk review and final rating | `agents/risk_mgmt/`, `agents/managers/portfolio_manager.py`, and `agents/rating.py` already contain the risk debate, the five ratings, and the REVIEW signal. | Keep three risk perspectives, the five valid ratings, and the rule that an invalid rating becomes REVIEW. Do not map REVIEW to Hold. |
| FR-007 Report and run metrics | `cli/stats_handler.py` counts LLM calls, tool calls, and tokens when the provider returns them. `cli/display.py` shows total time and per-analyst time. `tradingagents/reporting.py` stores Markdown and HTML reports and the run settings. | Today the figures are mainly on the CLI. Before implementation, confirm which of them are already persisted. The enhancement is: both CLI and programmatic runs persist available metrics, an explicit unavailable state, and stage timings, and never persist credentials. Recording counts is not FR-009. FR-009 adds the stop. |
| FR-009 Per-analysis invocation budget | The same counters can observe LLM and tool calls. Nothing in the baseline stops a run at a configured ceiling or forces a degraded rating when that ceiling is hit. Debate rounds are capped, but retries and tool calls are not under one run-level budget. | After the team confirms FR-009, add a configured LLM-call budget and tool-call budget checked in deterministic code. On exhaustion, make no further model or tool call, record which budget was hit, and return REVIEW or another explicitly marked non-directional result. Do not adopt the paper's observed 11 and 20+ counts as the limits. |
| FR-008 Backtest and memory | `tradingagents/backtest.py` and `tradingagents/memory/` provide baseline backtest and settled-decision memory. | Reuse them. Do not rewrite them. Prove there is no look-ahead with as-of cases. Run backtest performance separately from a single analysis. |
| NFR-PERF-001 / NFR-COST-001 | The CLI already has timing and usage callbacks. Token support differs by provider. | Freeze the case, model, data snapshot, machine, and cache. At least 10 paired runs. If the provider returns no token count, record `unavailable`. Do not record that as an exact zero. |
| INV-001 / INV-002 / INV-003, SEC-001 | `agents/rating.py`, environment-based API credentials, redaction, and data-boundary tests are reusable. | Put INV-001, INV-002, and INV-003 on the invariant list. Keep SEC-001 with the security checks. Give each negative tests, a CI check, and a runtime fallback. None of these course rules is one of the five added requirements. Real secrets never appear in reports, logs, or commits. |

On the first baseline pass, read these tests and then decide which cases to add: `test_structured_agents.py`, `test_debate_opening.py`, `test_rating_integrity.py`, `test_date_boundaries.py`, `test_tool_date_enforcement.py`, `test_news_lookahead.py`, `test_social_lookahead.py`, `test_fundamentals_lookahead.py`, `test_memory_pointintime.py`, `test_backtest.py`, `test_reporting.py`, `test_api_key_env.py`, `test_get_scrubbed.py`, and `test_prompt_integrity.py`. All of those files are present under `src/TradingAgents/tests/`.

## 3. Staged plan

Before a stage ends, update the trace matrix, the AI-use log, and task status. A stage is finished only when its “pass evidence” is recorded. Open items name an owner, a decision date, and the requirement IDs they affect.

The introduction says to apply multiple rounds of ADD and does not expand the acronym. The previous draft headed Steps 3 and 9 “Architecture Decision Design (ADD)”. The steps name architectural drivers, compare at least two candidates, and record the decision. This plan keeps the course abbreviation ADD for that activity and does not treat either English expansion as instructor text.

### Step 0. Team start and scope confirmation

**Purpose:** Turn candidate directions, assumptions, and course delivery rules into a scope the team has approved.

1. Confirm whether this enhancement will implement both “structured discussion” and “efficiency and cost visibility”, or replace either candidate with something else.
2. Review the fifth added requirement, FR-009 (per-analysis invocation budget). It is already in `docs/req/requirements.yaml` as `proposed_by_agent`. The team accepts, changes, or defers it. Do not replace it with a baseline ID or with INV, GOV, or SEC.
3. Decide AQ-01 through AQ-03 one by one: the final added scope, how the baseline will be measured, and which providers return real token usage.
4. Before any AI coding session, agree how sessions are recorded, who updates `docs/ai-use-log.yaml`, and each member’s tasks and role rotation. `AGENT_LOG.md` remains the prompt log; it does not replace the course AI-use log.
5. Name a requirements owner, an architecture owner, a coding-agent supervisor, a verification owner, and an integration and release owner. Choose tasks by consensus. Rotate duties, as the requirement sheet asks.
6. Confirm the safety boundary: simulation and research only. No live broker, no live order, no committed API key, and no wording that presents output as personal investment advice.
7. Check member names, student IDs, who is responsible for the five session transcripts the submission requires, and the split of the final report. Keep personal reflections and contribution notes during the work, not only at the end.

**Outputs:** A reviewed scope decision, a responsibility table, an open-issue list, and a first method for recording contribution.

**Gate G0:** The count is closed. Five added requirements are recorded and confirmed for implementation: FR-004, NFR-QUAL-001, NFR-PERF-001, NFR-COST-001, and FR-009 (per-analysis invocation budget). Shen Wang confirmed that set for the team on 2026-11-18. FR-009 was first proposed by the Cursor agent at Shen Wang's request the same day. Its budget figures are not instructor-mandated numbers. The 20%, 25%, 90%, and 4.0/5 thresholds stay proposals until the paper-based paired runs are measured.

### Step 1. Pin the code baseline and inventory the current system

**Purpose:** Every person and every coding agent works from the same code, configuration, data, and verification picture.

1. Record the course repository `main` commit and the TradingAgents pin. The pin is `9fa1196fffbcfd9de5146d2dd2869df84ab99838`, vendored as ordinary files. It is not a submodule pointer.
2. List the module boundaries: CLI, graph workflow, analysts, research debate, trader, risk analysts, portfolio manager, data vendors, memory, reporting, and backtest.
3. For each Must requirement, write one row: existing implementation, gap, code location, existing test, and new evidence still required. Keep pure baseline requirements separate from proposed additions.
4. Decide how source layout will meet D8. The course tree requires full source under `src/` and both `test/offline` and `test/live`. ADR 001 vendors the pin. ADR 002 places that tree at `src/TradingAgents/` so the pin's tests keep their sibling layout. Course checks that are not part of the pin stay in `test/`.
5. Choose a fixed offline test environment, a dependency lock, and at least one repeatable ticker and date set. Live checks that need APIs stay in an isolated directory. They are not a precondition for offline tests.
6. For the efficiency baseline, freeze the model, analysts, debate rounds, prompt version, data snapshot, cache state, machine, and concurrency. Run the same inputs at least 10 times as paired runs.
7. Record baseline p50 and p95 total time, stage time, LLM calls, tool calls, input and output tokens, success rate, structural compliance, and a human quality score. Where a field cannot be measured, write why.

**Outputs:** A baseline inventory, a description of the fixed evaluation set, D8 source-delivery options, and a baseline result someone else has reproduced.

**Gate G1:** Another member can reproduce the offline checks and the baseline record from the notes. An ADR has decided the code-origin policy. ADR 001 and ADR 002 are that decision. The live baseline record is still missing, so the gate is not passed.

A draft inventory is in `docs/baseline/inventory.md`. The evaluation case is in `docs/baseline/evaluation-protocol.md`. ADR 001 vendors the pinned tree. ADR 002 moves that tree to `src/TradingAgents/`. Gate G1 is not passed: no live baseline timing has been reproduced.

### Step 2. Finish D1 requirements and machine-readable checks

**Purpose:** Requirements, implementation, tests, and run evidence can be traced in both directions.

1. Review every entry in `docs/req/requirements.yaml`. Each ID is unique. The type is one of the course types. The statement is clear. The fit criterion is checkable. MoSCoW priority and an explicit tradeoff are present.
2. Mark FR-004, NFR-PERF-001, NFR-COST-001, NFR-QUAL-001, and FR-009 as approved, modified, or deferred, with the person and the date. Leave unconfirmed 20% and 25% thresholds, and any FR-009 call budgets, marked as proposals. The registry schema must allow the status `proposed_by_agent` and must not treat that status as team approval.
3. Mark the origin of each entry: baseline, course process or safety rule, candidate inferred from a course example, or confirmed addition. Do not write an inference as if the course had mandated it.
4. Add `docs/req/req-schema.json`. The schema constrains the schema version, the fields needed for unique IDs, enumerations, MoSCoW, and, for quality requirements, metric, threshold, and verification. Invariants need a zero-tolerance fit criterion.
5. In that schema, every quality requirement has a metric, a threshold, and a verification method. Every invariant has a zero-tolerance acceptance rule. Every requirement links to a source or a decision record.
6. Define the change rule: if an ID, a threshold, or the scope changes, update the ADR or blueprint, the verification constraints, the trace matrix, the evaluation set, and the AI-use record in the same change. Update context rules within one sprint.
7. Validate the current registry against the schema. Fix every error. The requirements owner then reviews and freezes the version.

The requirement sheet’s prose mentions both a PRD and a registry, in YAML. The required tree shows a single `docs/req/requirements.yaml` plus `req-schema.json`. Keep one registry file unless the team records a reason to split it.

**Outputs:** A frozen `requirements.yaml`, `req-schema.json`, a requirement-diff note, and the change rule.

**Gate G2:** CI can validate the registry. Every fit criterion has at least one test or a planned evidence row. Every open assumption is traceable.

A draft checker exists: `docs/req/req-schema.json`, `docs/req/validate_registry.py`, and `docs/req/change-rule.md`. The registry status is still `draft`. The checker does not treat `proposed_by_agent` as approval. Root `.github/workflows/ci.yml` runs the checker. The requirements owner has not frozen the registry. Gate G2 is not passed.

### Step 3. ADD round 1: structured research discussion

**Purpose:** Compare discussion-flow designs before changing code, and state what the model output is allowed to decide.

1. Take the architectural drivers from FR-003, FR-004, and NFR-QUAL-001: a claim can be traced to evidence, both sides remain, the round count is capped, tokens are bounded, and missing evidence is labeled as missing.
2. Write at least two candidates. For example: controlled prompts plus a deterministic parser; or a new Pydantic discussion object called through the existing structured-output wrapper. Compare quality, provider compatibility, call cost, backward compatibility, and testability.
3. Using the introduction’s Osborn example, decide whether the flow is “propose, group, test against evidence, challenge from the other side, synthesize.” The team chooses the method. The example is not an approved requirement by default.
4. Design the discussion contract. Cover the five FR-004 contents: stance, evidence, counterargument, uncertainty, and synthesis. Evidence may cite only analysis reports or data sources collected in the current run. If evidence is absent, say so.
5. Define deterministic fallbacks for: no structured output from the model, schema validation failure, a missing report, an invalid evidence citation, and hitting the round cap.
6. Draw the flow: input check, parallel analysts, structured bull/bear discussion, research manager, trader, three risk reviews, portfolio manager, report and memory. When FR-009 is in scope, a deterministic check stops further model and tool calls at the configured budget and records exhaustion before any later call.
7. The team reviews the candidate table and the risks and approves ADR-001. A change to a safety invariant needs its own ADR and human approval.
8. ADR-001 also records the AI context design the requirement sheet places in the architecture decision: the layered context supplied on every model turn (identity, standing constraints, retrieved knowledge, conversation history, resumable state, and the current task); the assembly pipeline (deduplicate, prioritize, budget, compact, assemble); the token-budget cap and its compaction threshold; and the rule for putting critical constraints back after compaction.

**Outputs:** ADR-001, a draft discussion schema, a prompt-version policy, a data-flow diagram, and the failure-path decisions.

**Gate G3:** The ADR records alternatives, why one was chosen, consequences, what would reopen it, and the reviewer. An unapproved ADR is not implemented.

### Step 4. Finish the D2 architecture constraints

**Purpose:** The coding agent can read the architecture rules, and every code change can be checked against them.

1. Write `architecture-blueprint.md`: scope, architectural drivers, system boundaries, modules, dependency direction, what the model may advise versus what deterministic code decides, workflow, permissions, verification strategy, observability, and change policy.
2. Write the ADRs and the candidate table. Separate baseline capabilities, candidate enhancements, and rejected options. State why this architecture was chosen, including the layered-context and token-budget contents from Step 3.
3. Write `docs/architecture/invariants.md` for the invariant entries only: INV-001, INV-002, and INV-003. For each, record the source requirement ID, the enforcing module, the negative test, the runtime monitor, and the concrete fallback action if the invariant fails. The fallback is an action, not “fix the bug.” Record SEC-001 with the security constraints. It is a course security rule, not an invariant and not one of the five added requirements.
4. Write `docs/architecture/trace-matrix.md`. Map every FR, NFR, INV, GOV, and SEC entry to an implementing module, test evidence, a CI gate, and a runtime monitor field.
5. Write `docs/architecture/memory-design.md`: state that survives across runs, checkpoints, memory writes and reads, as-of filtering, ownership, retention, deletion, and privacy.
6. Write `docs/architecture/permission-model.md`: for each agent role and path, what may be read, written, or is forbidden. Default is no read and no write. Protect credential configuration, the release process, and safety-critical code.
7. Write `docs/architecture/runtime-policy-catalog.md`: the response for provider errors, no data, rate limits, a model with no structured output, an invalid rating, FR-009 call-budget exhaustion, a report-write failure, a stale cache, and a failed checkpoint restore. Budget exhaustion must name the budget that was hit and must stay distinguishable from INV-002, which turns an invalid rating into REVIEW.
8. Write `docs/architecture/evaluation-table.md`. D2's prose marks the evaluation logbook, risk list, and option ledger as optional, while the required-tree figure still lists those three files. Keep the artifacts D2 does not mark optional. The team may also keep the three optional files.
9. The two course PDFs disagree on the blueprint path. The prose puts every architecture file under `docs/architecture/`. The required tree puts `architecture-blueprint.md` at the repository root. Use the root file as the single master document. Put the other architecture files in `docs/architecture/`. Point README and `AGENTS.md` at the root blueprint. Do not keep two blueprints with different contents.

**Outputs:** Reviewable architecture constraints, a module map, failure handling, and an architecture acceptance list.

**Gate G4:** Invariants, components, permissions, and verification paths agree. Each new function has one owning module.

The files named in this step are in the tree, with one blueprint at the repository root. Gate G4 is not passed until a person reviews them. The three files D2 marks optional (evaluation logbook, risk list, option ledger) are kept because the required tree lists them.

### Step 5. D3 coding-agent governance and the D9 startup prompt

**Purpose:** Supervised agent development is a set of files, allowed paths, and stop points.

1. Create root `AGENTS.md`: target, code baseline, reading order, readable / modifiable / frozen paths, module layout, interface contracts, architecture references, and every verification requirement.
2. Create `docs/code-governance/structural-constraints.md`: one module per architectural component; extend the pinned baseline rather than replacing it without a reason; dependency direction, interface boundaries, and who owns safety.
3. Create `docs/code-governance/mcp-tool-manifest.md`: which tools each agent role may call. No unrelated external writes.
4. Create `.agent/rules.md`. The rules cover abstraction limits, dependency rules, at least one negative test per feature, context updates, and the rule that safety-critical code changes need an ADR and human approval. The initial tree also created `.opencode/permissions.jsonc` and `.opencode/rules.md` for the agent named in the introduction. ADR 003 removed that directory. Do not add it back unless a later ADR says the team is running OpenCode.
5. Create root `Prompt.md` as the only startup prompt. It tells the agent to emit an execution plan and a verification plan first, to stop and ask the team when requirements and architecture conflict, to wait for human approval before code, and to report evidence at the end of each round. The prompt launches the agent. It does not run the agent unattended to the end.
6. Put runtime prompt versions in `prompts/`. Each prompt change records the version, the source requirement, the model, and the semantic evaluation cases.
7. Two members separately review path permissions, forbidden actions, and the startup prompt. A check with no secrets confirms the agent cannot write outside the allow-list.

**Outputs:** D3 governance files, static `Prompt.md`, and the versioning rule for runtime prompts.

**Gate G5:** Human review has passed. The coding agent that has read `AGENTS.md` plans first and stops for approval before generating code. This team starts Cursor, not OpenCode.

`AGENTS.md`, `Prompt.md`, `prompts/prompt_v1.0.yaml`, `prompts/prompt_v1.1.yaml`, and `.agent/rules.md` exist. The initial tree also created `.opencode/`. ADR 003 removed that directory on 2026-11-19 because the team uses Cursor and does not run OpenCode. Gate G5 is not passed: no second member has signed the permissions, and these sessions were Cursor sessions.

### Step 6. D4 verification rules and approval of this round’s tests

**Purpose:** Define “pass” before any new implementation, so the course blocking gates have something to enforce.

1. Create `docs/code-governance/verification-constraints.md`: every fit criterion has a test; every invariant has a negative test that fails when the invariant is broken; every test cites the requirement ID; historical regression does not go backwards.
2. Three verification layers, for the pinned baseline and for new code:
   - **Structural:** imports, module boundaries, the permission allow-list, schema, dependencies and interfaces, and architecture fitness checks.
   - **Regression:** the offline and historical suites all pass. Live API tests are isolated and labeled separately.
   - **Behavioral:** structural-discussion compliance, evidence-citation rate, human quality score, efficiency thresholds, the REVIEW boundary, and time boundaries.
3. For FR-004, prepare a fixed input set and a score sheet: all five fields present, factual claims cite a source already collected, both sides are real, and the conclusion is explicit. At least two members score independently and record how disagreements are resolved.
4. Prepare negative tests without treating these course rules as added requirements. INV-001: an attempted broker call or order write. INV-002: a missing, invalid, or forged rating. INV-003 and SEC-001: planted secrets in logs, reports, sample configuration, and the diff. NFR-REL-001: a future-dated input. FR-009, once confirmed, gets its own budget-exhaustion case and does not replace INV-002.
5. For FR-007 and the efficiency NFRs, prepare a run-metrics contract and a paired-comparison template. Define how `unavailable` is written when the provider has no usage, where a stage starts and stops, and how cache hits and retries are treated.
6. The verification owner approves this round’s pull-request test plan before implementation. Write that approval into the session notes and the AI-use log.
7. Create templates for `docs/review-memo.md`, `docs/debt-register.md`, and `docs/bug-diary.md`. Each pull request can then record spec, architecture, code, tests, security, efficiency, and operational metadata. A bug entry records symptom, reproduction, classification, root cause, fix, and which invariant gap it exposed. The debt register uses the course categories: prompt rot, hallucinated dependencies, untouchable code, hidden dependencies, agent-induced bloat, evaluation debt, guardrail debt, and human or cognitive debt.

**Outputs:** Acceptance cases, a fixed semantic evaluation set, the three-layer rules, an approved test plan for this round, and the quality-record templates.

**Gate G6:** This round’s tests and acceptance bars were approved before code started. No test approval means that round does not start.

`docs/code-governance/verification-constraints.md`, `docs/review-memo.md`, `docs/debt-register.md`, and `docs/bug-diary.md` exist. The review memo is pending. It is not an approval, so gate G6 is not passed.

### Step 7. Implement a structured, evidenced discussion (FR-004)

**Purpose:** Deliver the first end-to-end enhancement without changing graph routing or the downstream decision interfaces.

1. The agent first writes this round’s plan: requirement IDs, modules to change, interface contract, data fields, test files, allowed paths, fallback, and token impact. The team approves it, then the agent codes.
2. On the existing `agents/schemas.py` and `agents/structured.py` pattern, implement the research-argument schema ADR-001 approved. Fields cover stance, evidence source ID, counterargument, and uncertainty. The research manager emits the synthesis.
3. Define schema failure in the open. If structured output is unavailable or parsing fails, do not silently present the result as structurally compliant. Either recover with one bounded retry or parse, or mark a degraded state and enter human review.
4. Change the bull and bear prompts so they cite only the analysis reports and sources they were given. If a claim cannot be supported, label it “no evidence” or “unconfirmed.” Do not invent a citation. Keep the current opening behavior when the other side has not spoken yet.
5. Keep `investment_debate_state` compatible: `bull_history`, `bear_history`, `history`, `current_response`, `count`, and the speaker label still feed routing, the report, and the downstream managers. A new field updates the ADR and the trace matrix first.
6. Wire the schema and the rendering through `graph/setup.py`, the researchers, and the research manager. Do not change unrelated analysts, the trader, risk nodes, or data vendors.
7. Record the prompt change as a version. Retries and schema checks must not let the configured round cap grow into unbounded model calls.
8. Implement the offline tests approved at G6: complete schema, missing field, wrong field type, invalid source citation, empty evidence, natural-language fallback, bilingual output, bull/bear alternation, round cap, graph routing, and report rendering.
9. A person reviews sample outputs. Check that the model does not cite a source that was not collected, drop the opposing view, or dress uncertainty up as fact. Write findings in the bug diary and then revise the prompt or the ADR through the agent.

**Outputs:** The structured discussion, unit, integration, and negative tests, the prompt version, evaluation samples, and the review record.

**Gate G7:** Structural compliance meets the approved PRD value (the current proposal is at least 90%). Blind human review meets the approved quality bar (the current proposal is a mean of at least 4.0/5). Otherwise do not start efficiency tuning and do not claim an improvement.

### Step 8. Persist runtime and token visibility (FR-007 and the efficiency NFRs)

**Purpose:** Promote the CLI’s transient counters into comparable run metadata that can be saved and that does not leak credentials.

1. The agent submits the metrics contract and the test plan. The team approves them before coding. The contract covers total duration, stage and analyst duration, LLM call count, tool call count, input and output tokens, whether provider usage was available, a configuration summary, the prompt version, and run status.
2. Reuse the thread-safe callbacks in `cli/stats_handler.py` and the timers in `cli/display.py`. Define one data structure shared by the CLI and the `TradingAgentsGraph` programmatic entry so the two paths do not drift.
3. Define when each stage starts and stops. When analysts run in parallel, report each node’s time and the wall-clock total. Do not add parallel node times and call the sum the end-to-end time.
4. Save the metrics as machine-readable run metadata in that run’s result directory, and show the same summary in the Markdown and HTML reports. Reuse the shared writer in `tradingagents/reporting.py` so CLI and programmatic output match.
5. Distinguish a true zero, “provider did not return usage,” “collection failed,” and “provider does not support usage.” Do not estimate missing tokens. Do not report a default zero as exact consumption.
6. The configuration summary is an allow-list: model and provider type, analysts, debate rounds, data-source names, and prompt version. Exclude API keys, bearer tokens, credential-bearing URLs, authorization headers, and personal paths.
7. A failed metrics write must not overwrite the analysis conclusion or any credential. The report marks a metrics save failure. `runtime-policy-catalog.md` defines the operator hint and the retry bound.
8. Offline tests cover concurrent callback totals, empty usage, retry counts, parallel analyst timing, report save, CLI and programmatic agreement, redaction scans, and compatibility with an older report.

**Outputs:** Metrics schema and implementation, report metadata, redaction rules, metrics tests, and the failure policy.

**Gate G8:** On the fixed cases, the metric source can be checked, unavailable is explicit, and logs and reports contain no credentials. The stored data and the displayed summary match.

### Step 9. Efficiency changes and ADD round 2

**Purpose:** Find the slow or token-heavy steps from measurements, then compare fixes. Do not cut function by guesswork.

1. Re-run the frozen evaluation set at least 10 paired times. Compute p50 and p95 total time, stage time, LLM calls, tool calls, input and output tokens, structural compliance, the human quality score, and the failure rate.
2. Locate cost and wait: repeated context, long prompts, extra calls, provider latency, serial tools, retries, cache hits, or data fetch. Write the hypothesis and the evidence in the evaluation logbook.
3. Compare ADD candidates for each proposed change. Examples: drop repeated context, fetch independent data in parallel, cut useless retries, or cache inside the as-of boundary. State the effect on freshness, coverage, quality, explainability, and resource cost.
4. Any idea that reduces debate rounds, drops a risk perspective, weakens the evidence rule, or moves a data time boundary needs a new ADR and human approval first. A performance target must not bypass risk review.
5. Ship one attributable change at a time. Each pull request has test approval, then a plan, implementation by the coding agent, human review, offline regression, and a behavioral evaluation.
6. Re-run the same evaluation set. Pair the runs on the same model, prompts, data snapshot, cache, and machine. Record p95 and mean tokens before and after. Check quality, coverage, error rate, and time boundaries.
7. If an approved threshold is missed, record the gap and the cause. The team chooses to keep optimizing, change the threshold, or cut scope. Do not claim an unsupported gain in the report or the demo.

The introduction’s higher-grade notes also mention token use while the coding agent generates the application, and more than one ADD round. That is a grading consideration for how the team runs OpenCode. It is not an extra product requirement. The fifth added requirement is FR-009.

**Outputs:** ADR-002 or the matching decision, an experiment log, the paired-run report, and the quality-versus-cost result.

**Gate G9:** The approved NFR thresholds pass, or the team formally revises scope or thresholds and keeps the failed evidence and the reason. In either case the safety invariants pass.

### Step 10. Integration, safety boundaries, and full regression

**Purpose:** Show that the enhancements do not break baseline behavior or the course safety boundaries.

1. Replay the full chain offline and deterministically: valid input, parallel analysis, bull/bear discussion, research plan, Buy/Hold/Sell proposal, three-perspective risk debate, five-level final rating or REVIEW, then Markdown, HTML, and run metadata.
2. Check runtime policy for an invalid ticker, an invalid or future date, bad configuration, no analysis data, provider rate limits, schema failure, an invalid rating, a bad report directory, checkpoint restore, and a stale cache.
3. For a historical analysis, news publication time, the time a filing was available, the price window, social data, and memory lessons are all on or before the trade date. The look-ahead violation count is 0.
4. Check INV-001 statically and dynamically: the repository has no live order API or call, and an AI trade proposal does not write an account or a balance.
5. Check INV-002: every invalid or unreadable rating becomes REVIEW or a clear failure, and never becomes Hold by default. Check INV-003 and SEC-001 by scanning planted credentials, reports, message logs, sample configuration, and the commit diff.
6. Run structural, regression, and behavioral verification. Confirm that each new negative test fails when its invariant is broken.
7. Someone who did not implement the change samples every Must requirement on the trace matrix and checks that the requirement, module, test report, CI status, and runtime monitor line up.

**Outputs:** The full verification record, negative-test evidence, the security scan, an updated trace matrix, and bug and debt notes.

**Gate G10:** Every approved Must requirement and every zero-tolerance invariant passes. No unexplained regression and no credential leak.

### Step 11. D7 GitHub blocking gates and branch protection

**Purpose:** Make the process the team already follows into repository rules.

1. Add `.github/workflows/ci.yml`. Path filters may select extra checks. Every commit still runs lint, type-check, dependency checks, registry schema validation, and the existing regression suite.
2. Add a **test approval gate**: the new tests for a pull request were approved before implementation started. Link that evidence to the pull request and the session record.
3. On a pull request that touches a safety-relevant path, run interface-contract, security, permission, API-surface, and architecture-fitness checks. A safety-critical path needs a human reviewer and an ADR.
4. When `prompts/`, model configuration, or structured-output logic changes, run the fixed semantic evaluation set. A missed quality threshold blocks the merge and reports why.
5. Every change runs this round’s tests and the full prior regression suites. The course regression gate is the full prior suites. A path filter must not replace that gate. Any regression blocks the merge.
6. A code or prompt change must update `docs/ai-use-log.yaml`. If the log has no matching record, block the merge.
7. Configure GitHub branch protection: CI must pass, the required human review must be present, and a safety-path change must include an ADR. Show that the rules actually reject a bad pull request.
8. In the README, state what each blocking gate is for, which paths trigger it, and how to run the offline, live, and full suites.

**Outputs:** The CI workflow, branch-protection settings, a short gate design, and one recorded check that the gates can be re-checked.

**Gate G11:** Deliberately good and deliberately bad pull requests show that CI blocks a schema error, a test failure, a missing AI-use log update, and an unreviewed safety change.

Root `.github/workflows/ci.yml` runs the registry check, the AI-use-log and ADR diff checks, the pin unit suite, ruff, and `test/offline`. It does not fail an unmeasured 90% or 4.0/5. It does not enable branch protection. Gate G11 is not passed until a bad pull request has been shown to fail and the repository owner has required the checks.

### Step 12. Course process evidence, report, demo, and the submission bundle

**Purpose:** Deliver the product and the supervision record together, covering D5, D6, D7, D8, and D9.

1. Keep `docs/ai-use-log.yaml` current for the whole project. Record the agent, the task, the date, requirement IDs, paths changed, the human reviewer, whether the result was approved, rejected, or corrected, and the verification result.
2. Produce the five full raw agent-session transcripts the submission model requires. Store them at `transcripts/<student-id>-<student-name>.md`. On each raw session, mark where a member intervened, interrupted, redirected, approved, or rejected, and why. Together the transcripts cover requirements classification, architecture candidate evaluation, plan approval before code, the build, verification, and an architecture revision based on evidence. D5’s opening sentence says “one” transcript “from scratch.” The submission model on the same sheet asks for five annotated transcripts, and the introduction says to enhance TradingAgents rather than replace it or extend the lecture VHIS example. Follow the five-transcript submission model and the pinned-baseline extension. Do not restart the system from an empty tree.
3. For each pull request, keep a `docs/review-memo.md` record covering specification, architecture, code and test quality, security, efficiency, and operational metadata, with a verdict of `APPROVE`, `CHANGES REQUIRED`, or `REJECT`.
4. Keep `docs/bug-diary.md` and `docs/debt-register.md` as defined in Step 6. Bug fixing is part of the lifecycle: a failed check or a bad model output is classified, reproduced, traced to a requirement or an invariant, and fixed through the agent under review.
5. Update the README: purpose and architecture in a few paragraphs, directory layout, where the upstream code comes from, the GitHub URL, how to run offline tests, live tests, and the full suite, and the blocking-gate design.
6. Write root `Report.md`: at most 10,000 words excluding diagrams, and more than 15 pages at 12 pt with single spacing. Include process-quality evidence, how requirements changed and how ambiguity was resolved, defect trends, how artifacts were kept in step, what human review caught that the agent did not, each member’s name and student ID, a 300–500 word reflection per member, and relative contribution weights.
7. Record a 10-minute demo. Compare behavior before and after the new requirements. Show an original software-engineering idea, traceability from requirement to test and runtime monitor, agent permissions and human approval, the quality result, and an efficiency change that has evidence. The introduction states that a new business requirement is not, by itself, an original software-engineering idea. No API key appears in the demo materials.
8. Check D1 through D9 against the course tree: submodule and full-source strategy, `src/`, `test/offline`, `test/live`, `.github/workflows/ci.yml`, architecture and governance files, prompts, the report, and the transcripts.
9. Build the repository zip. Leave the demo video out of the zip, as the course instructs. Scan Git history, configuration, logs, test output, and the archive again. No API key or access token.

**Outputs:** The course repository, five session transcripts, the process report, the demo video, the zip, and a final submission checklist.

**Gate G12:** A member who was not the main implementer checks the tree, report length, test instructions, CI status, contribution figures, and the secret scan against the course list. The submission owner records the final approval.

## 4. Rules for requirement, implementation, and evidence

A development task card has every field below. If one is empty, the agent does not start writing code.

| Field | Required content |
|---|---|
| Requirement | One or more PRD IDs. Say whether each is Must or Should, and whether it is an approved enhancement. |
| Architecture | The blueprint or ADR, the owning module, the paths that may change, and the interface contract. |
| Tests | Test names approved before this round, positive and negative cases, fixed inputs, and the pass threshold. |
| Agent plan | Files to change, data flow, permissions, dependencies, token and runtime impact, failure fallback, and what will not be done. |
| Human gate | Who approved the plan, who reviews the code, who reviews a safety path, and when. |
| Result evidence | CI run, evaluation result, a report sample, blind human scores, and any defect or debt record. |
| Artifacts kept in step | Which of the requirements, ADR, trace matrix, AI-use log, session transcript, and README were updated. |

When a pull request closes, the trace matrix can walk from a requirement ID to the implementing component, the test, the CI gate, the runtime monitor, the review record, and the AI session. If a feature has no runnable monitor and no reasoned “not applicable,” it is not complete.

## 5. Final acceptance checklist

- [x] Five added requirements are recorded: FR-004, NFR-QUAL-001, NFR-PERF-001, NFR-COST-001, and FR-009. Shen Wang confirmed them for implementation on 2026-11-18. The thresholds are still proposals, not live results. FR-009 is not an instructor-mandated number.
- [x] The upstream pin is explicit. ADR 001 records the vendor decision. ADR 002 records full source under `src/TradingAgents/`.
- [ ] D1 through D9, the five transcripts, the process logs, and the directory tree have been checked.
- [ ] Every requirement has a fit criterion, a component, verification evidence, and a runtime-monitor mapping.
- [ ] Structured discussion meets the approved structure and quality bars on the fixed set, and missing evidence stays labeled.
- [ ] Efficiency comparisons use the same inputs, model, cache, and machine. A provider with no usage data is marked unavailable.
- [ ] Look-ahead violations are 0. Live order calls are 0. An invalid rating does not skip REVIEW. Credential leaks are 0.
- [ ] CI blocking gates, branch protection, and human review have been shown to work. The AI-use log is current.
- [ ] Another member can follow the README and reproduce offline, live, and full verification.
- [ ] The final report, demo, and zip meet the page, word, duration, and content rules. The zip contains no video and no API key.

## 6. Sources and code map

### Course materials

- `reference/CS5351-2026-2027-project.pdf` — D1 through D9, architecture, governance, verification, five annotated transcripts in the submission model, blocking gates, branch protection, the report, and the submission tree.
- `reference/project-intro.pdf` — Enhance TradingAgents; add N functional or non-functional requirements for N students; the one-stock latency and token example; free-form sub-agent discussion and the Osborn example; OpenCode under human direction; the 10-minute demo. A new business requirement is not counted as an original software-engineering idea.

### Paper and pinned upstream

- `reference/2412.20138v7.pdf` — Analyst team (fundamentals, sentiment, news, technical), bull and bear researchers, trader, risk team (risk-seeking, neutral, and risk-conservative in the paper; aggressive, neutral, and conservative in the pinned code), and fund manager. Natural-language debate is limited to the researcher team and the risk team. Analyst reports and the facilitator record are structured. Experiments forbid look-ahead. The paper’s own cost note is about 11 LLM calls and more than 20 tool calls per prediction. Live order placement in the paper is out of scope for this course.
- Project PRD: `docs/req/requirements.yaml`.
- Upstream baseline: vendored pin `9fa1196fffbcfd9de5146d2dd2869df84ab99838` at `src/TradingAgents/`. Not a submodule pointer.
- Workflow: `src/TradingAgents/tradingagents/graph/setup.py`, `graph/trading_graph.py`, `graph/conditional_logic.py`, `graph/analyst_execution.py`, `agents/state.py`.
- Structured agents: `src/TradingAgents/tradingagents/agents/structured.py`, `agents/schemas.py`, `agents/researchers/`, `agents/managers/`, `agents/trader/`, `agents/risk_mgmt/`, `agents/rating.py`.
- Metrics and reports: `src/TradingAgents/cli/stats_handler.py`, `cli/display.py`, `tradingagents/reporting.py`, `tradingagents/report_html.py`.
- Memory and backtest: `src/TradingAgents/tradingagents/memory/`, `tradingagents/backtest.py`.
- Reusable tests: `src/TradingAgents/tests/test_structured_agents.py`, `test_debate_opening.py`, `test_reporting.py`, `test_rating_integrity.py`, and the date, look-ahead, memory, backtest, provider, and credential tests named in Section 2.

### Group process log

- `AGENT_LOG.md` records who ran which agent, when, the prompt, and the work. See that file for how to append an entry.
