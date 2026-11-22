**Session ID:** ses_dfdb59fcaffezX5q1sqN0McAe0
**Model:** CS5351/DeepSeek-V4-Flash

---

## User

Based on README.md, AGENTS.md, architecture-blueprint.md, docs/req/requirements.yaml,
the ADRs, and the run_evidence folder, explain what this project actually changed
relative to pinned TradingAgents 9fa1196. Which changes are runtime behavior, which
are governance artifacts, and which are only claims? For the five added requirements,
state for each whether it is enforced, instrumented-only, or unverified, and point
to the file or run artifact that supports that status. 

---

## Assistant

## What CS5351-Project actually changed vs. pin `9fa1196`

Start from ADR 001/002: the pin is **vendored unmodified** as ordinary files at `src/TradingAgents/`. So "the change" is whatever sits on top of that vendored tree. Comparing `TradingAgents-main/tradingagents` to `CS5351-Project/src/TradingAgents/tradingagents` whitespace-insensitively, only these source files really differ, plus 3 new files:

- `agents/researchers/bull_researcher.py`, `bear_researcher.py` — refactored to call a new helper.
- `agents/schemas.py` — adds `DebateTurn`/`EvidenceItem` and compliance helpers.
- `default_config.py` — adds `max_llm_calls`/`max_tool_calls`.
- `graph/trading_graph.py` — wires budget + metrics into the run.
- `reporting.py` — writes metrics header + `run_metrics.json`.
- **New:** `agents/researchers/debate_turn.py`, `graph/invocation_budget.py`, `graph/run_metrics.py`.

Everything else in `tradingagents/`, `cli/`, and `tests/` is byte-equivalent apart from line endings. That means the CLI, data vendors, memory, backtest, and the pin's own tests are the **pin's code, not course code**.

### Three buckets

**1. Runtime behavior changes (executable, alter what a run does)**
- Bull/bear turns now go through `run_debate_speaker` → structured `DebateTurn` (Stance/Evidence/Counterargument/Uncertainty), with `Structured output: degraded` fallback (`debate_turn.py`, `schemas.py`).
- A per-run LLM/tool call counter stops the run with `BUDGET_EXHAUSTED`, excluded from the memory log (`invocation_budget.py`, `trading_graph.py:402-424,468-472`).
- Each run records elapsed seconds, call counts, and token status into state/report (`run_metrics.py`, `reporting.py`, `trading_graph.py:383-418`).
- Config defaults `max_llm_calls=96`, `max_tool_calls=160` (`default_config.py`).

**2. Governance artifacts (documents/CI, not executed by an analysis)**
- `AGENTS.md`, `Prompt.md`, `architecture-blueprint.md`, `.agent/rules.md`.
- `docs/req/requirements.yaml` + `req-schema.json` + `validate_registry.py`; `docs/req/change-rule.md`.
- `docs/architecture/*`: ADR 001–003, `invariants.md`, `trace-matrix.md`, `evaluation-table.md`, `runtime-policy-catalog.md`, `permission-model.md`, `memory-design.md`, `risk-list.md`, `option-ledger.md`, `evaluation-logbook.md`.
- `docs/code-governance/*`, `docs/review-memo.md`, `docs/debt-register.md`, `docs/bug-diary.md`, `docs/ai-use-log.yaml`, `AGENT_LOG.md`.
- `.github/workflows/ci.yml` + `.github/check_course_gates.py` (gates run in CI, not in a trading run).
- `prompts/prompt_v1.0.yaml`, `prompt_v1.1.yaml` (prompt text consumed by agents — arguably runtime, but they're versioned governance records).
- Course scaffolding: `test/`, `transcripts/`, `reference/`, `README.md`.

**3. Claims only (asserted in prose, not enforced and not measured)**
- The thresholds **20%** (NFR-PERF-001), **25%** (NFR-COST-001), **90%** structural, **4.0/5** human (NFR-QUAL-001). The docs repeatedly say these are *proposals, not measured, not instructor-set* (`requirements.yaml:166-259`, `evaluation-protocol.md`, README §"five added requirements").
- "Ten paired AAPL 2024-03-28 runs" — explicitly **not executed** (`test/live/test_paired_runs.py` just skips; README says unmeasured).
- Human blind review score — **not scored** anywhere.
- The 96/160 ceilings being "an optimum" — explicitly *provisional, not measured* (`evaluation-table.md` "Call ceiling" row; `default_config.py` comments).

### The five added requirements: status

| Req | Status | Evidence |
|---|---|---|
| **FR-004** structured discussion + synthesis | **Enforced** (structurally) | `schemas.py` (`turn_is_structured`, `discussion_record_compliant`), `debate_turn.py:101-141`, tested in `tests/test_added_requirements.py` and `test/offline/test_discussion_and_budget.py`. Both `run_evidence` runs show the four headings *and* the `Structured output: degraded` marker, so the deterministic check correctly fails-compliance on real output. The **90% citation share is unverified**. |
| **NFR-QUAL-001** discussion quality | **Structural part enforced; human part unverified** | Structural compliance is `discussion_record_compliant`/`compliance_rate` (`schemas.py`), exercised offline. The **4.0/5 human blind review is a claim** — no scored artifact exists (`evaluation-logbook.md`, README). |
| **NFR-PERF-001** wall-clock | **Instrumented-only** | `run_metrics.py` records `elapsed_seconds`; `reporting.py` prints "Elapsed seconds"; both runs carry it (`run_evidence/.../run_metrics.json`: 783.26 s, 128.38 s). The **p95 / 20% comparison is not measured**; `paired_comparison` is a helper tested on synthetic samples only. |
| **NFR-COST-001** tokens | **Instrumented-only** | `run_metrics.py` `token_report` + `UsageCallback`; header prints input/output/total; both runs show `"status": "measured"` with totals (482,324 and 174,619). The **25% reduction is a claim** — no baseline pair run. Missing usage → `unavailable`, not zero (enforced). |
| **FR-007** run metadata (supporting NFR-PERF/COST) | **Enforced + instrumented** | `reporting.py` writes header + `run_metrics.json`; `trading_graph.py` `attach_run_metrics`. Actual artifact: `run_evidence/AAPL_20261120_150521/run_metrics.json`. |
| **FR-009** call ceiling | **Enforced** | `invocation_budget.py` (`BudgetedLLM`, `InvocationBudget`), wired in `trading_graph.py:467-472` and `record_decision` skips memory for `BUDGET_EXHAUSTED`. Unit test in `tests/test_added_requirements.py`, offline test in `test/offline/`. **No run artifact actually hit the ceiling** (both runs: 24/28 and 33/27 calls, `budget_exhausted: null`), so enforcement is proven by test, not by the saved runs. The **96/160 numbers are provisional claims**. |

### Summary

- **Runtime changes:** structured debate (`debate_turn.py`, `schemas.py`), call-ceiling (`invocation_budget.py` + `trading_graph.py`), and metrics recording (`run_metrics.py` + `reporting.py`).
- **Governance artifacts:** the whole `docs/`, `AGENTS.md`, `Prompt.md`, ADRs, CI gates, logs — course process, not product behavior.
- **Claims only:** 20%, 25%, 90%, 4.0/5, the "ten paired runs," the human review, and any notion the 96/160 ceilings are optimal. The run_evidence folder proves *instrumentation works and produced real numbers* (elapsed + tokens), but it does **not** prove any improvement target, because there is no paired baseline run to compare against — and both saved runs even came back `Structured output: degraded`, so they would score 0% on the FR-004 structural metric as artifacts.

---

## User

Looking only at the saved artifacts, explain what the two run_evidence runs can and
cannot prove. Both bull and bear records end with "Structured output: degraded"; the
elapsed time and token totals differ sharply; and no baseline run appears to exist.
Separate what is a controlled measurement, what is an uncontrolled smoke run, and
what is simply not computable. 

---

## Assistant

## What the two saved runs actually are

Both are **AAPL / 2024-03-28**, but under **different configurations**:

| | Run 1 (`AAPL_20261119_210428`) | Run 2 (`AAPL_20261120_150521`) |
|---|---|---|
| Provider | `deepseek` | `openai_compatible` (relay to DeepSeek) |
| Models | deep `deepseek-v4-pro`, quick `deepseek-flash` | deep **and** quick `CS5351/DeepSeek-V4-Flash` |
| Debate rounds | 3 research / 3 risk | 1 research / 1 risk |
| Elapsed | 783.26 s | 128.38 s |
| LLM calls / tool calls | 33 / 27 | 24 / 28 |
| Tokens (in/out/total) | 380,041 / 102,283 / 482,324 | 152,264 / 22,355 / 174,619 |
| Rating | Hold | Underweight |
| `budget_exhausted` | null | null |

They also differ in a subtler way the raw metrics hide: **Run 1's bull/bear prose is in Chinese**, Run 2's is in English. So the output language was not held fixed either.

## What the artifacts can prove (controlled / verifiable facts)

These are **observed facts intrinsic to each run** — no baseline needed, because each statement is about that single run's own recorded data:

- **The instrumentation works and records real values.** `run_metrics.json` in both folders contains elapsed seconds, call counts, and token totals with `"status":"measured"`; the identical numbers appear in each `complete_report.md` header. So FR-007 / the measurement plumbing is demonstrably producing numbers, not zeros or `unavailable`.
- **A budget was configured and not hit.** Both files show `"budget_exhausted": null` with calls (33/24 LLM, 27/28 tool) well under 96/160. So the ceiling *path exists and did not fire* — but see below for what that does *not* prove.
- **The structural-compliance check behaves correctly on this output.** Both `bull.md` and `bear.md` in both runs contain the four headings *and* end with `Structured output: degraded`. Per `schemas.py` (`turn_is_structured` returns False if `DEGRADED_TURN_MARKER` present), the deterministic verdict for these artifacts is **non-compliant**. So the artifacts prove the *marker/fallback path works and the checker would reject these turns* — i.e., the guardrail fires.
- **The decision pipeline completes end-to-end** and emits a parseable rating (Hold; Underweight in the decision files). So FR-001/FR-006 produce a normal five-tier decision, not `REVIEW` or `BUDGET_EXHAUSTED`.

## What they are (uncontrolled smoke runs)

- **They are smoke tests, not measurements.** The two runs are **not paired**: provider, models, debate depth, and language all changed between them. Any difference (elapsed, tokens, rating, Chinese vs English) is **confounded** — you cannot attribute the 783→128 s or the 482k→175k token drop to "the enhancement," because the configuration also changed (3→1 rounds, different model pair, different provider path). They are simply two executions of the system that happened to finish.
- **The performance/cost numbers are uncontrolled observations, not measurements of any requirement.** NFR-PERF-001 (20% / p95) and NFR-COST-001 (25%) require the *same settings on both sides of a pair* (`docs/baseline/evaluation-protocol.md`, `paired_comparison` "equal baseline and enhanced sample counts"). Two differently-configured runs are one sample each with no fixed axis, so the 783 vs 128 s and 482k vs 175k are **not a valid before/after** and support **no reduction claim**.
- **Single samples.** For each config it is n=1; p95 is undefined for one observation.

## What is simply not computable from these artifacts

- **Any comparison to a baseline.** There is **no baseline run** in `run_evidence/` (only the two enhanced-style runs plus CI screenshots). Without a pinned-baseline execution under identical settings, "improvement," p95 ratio, and mean-token ratio are **not computable** — `paired_comparison` would raise on unequal/empty input, and here there is no baseline side at all.
- **FR-004 / NFR-QUAL-001 compliance rate.** Both bull and bear in both runs are `degraded`, so on these artifacts the structural pass rate is **0/4 turns = 0%**. That demonstrates the *checker rejects free-text fallback*, but it **cannot** support the 90% target — you cannot compute a 90%-of-records compliant rate from four known-failing turns.
- **The 4.0/5 human score.** No score sheet exists; not computable.
- **The 20% / 25% thresholds.** No paired samples and no baseline ⇒ not computable (and the existing n=2 are also differently configured, so even treating them as a pseudo-pair is invalid).
- **FR-009 enforcement against a live run.** `budget_exhausted: null` proves the ceiling *was not reached*, **not** that it works. The stop behavior is evidenced only by unit/offline tests, not by any saved artifact. To prove it from artifacts you would need a run that actually reports `budget_exhausted` — none exists.
- **Whether structured output "would have worked."** The degraded marker plus Chinese output suggests the provider/relay did not honor the structured path for Run 1; that's a plausible reading, but the artifacts only let you say "it fell back," not diagnose why.

## Bottom line

- **Controlled/provable from artifacts:** the metrics pipeline records real numbers; the ceiling was configured and not hit; the structured-debate checker correctly marks these four turns non-compliant; the decision pipeline completes and parses a five-tier rating.
- **Uncontrolled smoke runs:** both folders are single, differently-configured executions of AAPL 2024-03-28; their time/token differences are confounded by provider, model pair, debate depth, and language, so they are observations, not experiments.
- **Not computable:** baseline comparison, p95 / 20% latency, mean-token / 25% cost, the 90% structural rate (these artifacts actually show 0%, not 90%), the 4.0/5 human score, and a live demonstration of the `BUDGET_EXHAUSTED` stop.

The saved runs therefore demonstrate that the *instrumentation and guardrails operate and record real data*; they do **not** demonstrate any of the improved-requirement thresholds, because no matched baseline exists and the two runs are not a controlled pair.

---

## User

For each of FR-004, NFR-QUAL-001, NFR-PERF-001, NFR-COST-001, and FR-009, what
architectural decision does it force, and what is the risk if an agent misreads it?
Treat these specific ambiguities: FR-004 four parts versus five; FR-007's
baseline_plus_proposed_metrics status; the 20%/25%/90%/4.0 figures as proposals;
and BUDGET_EXHAUSTED versus INV-002's REVIEW. Rank the decisions by the cost of
getting them wrong. 

---

## Assistant

## The five ambiguities, resolved against the docs

**FR-004: four parts vs five.** The requirement statement says *"stance, evidence, counterargument, uncertainty, **and synthesis**"* — five. But the code (`schemas.py:406`) enforces `DEBATE_HEADINGS = (Stance, Evidence, Counterargument, Uncertainty)` — four — and moves synthesis into `plan_has_synthesis` (`Recommendation`/`Rationale`) on the **research manager's plan**, not the speech (`schemas.py:453-463`; `debate_turn.py:391` docstring: "The research manager's plan is the synthesis. This object does not repeat it"). So "five kinds of content" is satisfied *across the record* (4 speech fields + manager synthesis), not *per speech*. The architectural decision this forces: **synthesis must live in the manager node, as a distinct deterministic check, not bolted onto the researcher schema.** An agent misreading it as "five fields per bull/bear turn" would either add a redundant synthesis field to `DebateTurn` (duplicating the manager, breaking the "router prefix + one structured call" budget) or, worse, *drop* the manager synthesis check while believing four fields suffice — silently failing the requirement while tests still pass on the four-part check.

**FR-007: `baseline_plus_proposed_metrics`.** This is a non-standard hybrid status sitting between `baseline_requirement` and `approved`. Read plainly: the *report-saving* is baseline (pin already writes reports + `run_settings`), but *runtime/token metrics* on top are **proposed** and were newly added. The architectural decision: metrics must be **additive and non-breaking** — `reporting.py` writes `run_metrics.json` only `if final_state.get("run_metrics") is not None`, and the header lines are appended conditionally. An agent misreading this as fully "baseline" would treat missing metrics as a bug to force/fabricate; misreading it as fully "proposed" would let it delete the baseline report guarantees or skip the `unavailable`-not-zero rule. The status is a warning: **do not conflate the pin's existing report contract with the new metrics contract.**

**The 20%/25%/90%/4.0 figures as proposals.** Every one is flagged in `requirements.yaml` `proposal_note` as *not instructor-set and not measured*, and `evaluation-protocol.md`/README repeat it. Architectural decision: **thresholds must never be encoded as code that fails CI or gates a merge.** This is why `verification-constraints.md` says CI must *not* fail a PR on an unmeasured 90% or 4.0/5, and the semantic gate only runs structural tests. An agent misreading "approved" (or the number itself) as a passing target would hard-code `assert compliance_rate >= 0.90` into tests, turning a *proposal* into a false acceptance gate that any normal degraded run (the two saved runs: 0%) would "fail" — manufacturing a failure that the project explicitly refuses to claim.

**BUDGET_EXHAUSTED vs INV-002's REVIEW.** INV-002 (`invariants.md:14-23`) is a **zero-tolerance invariant**: an unreadable rating becomes `REVIEW` and is *never* rewritten as Hold. FR-009's `BUDGET_EXHAUSTED` is a **separate, non-directional stop** — `invocation_budget.py:5,89,99` and `trading_graph.py:408,423` make it distinct, exclude it from memory, and the decision prose literally says "This is not REVIEW." The architectural decision: **two independent sentinels, two independent code paths, and a doctrine "never collapse them."** `structural-constraints.md:6` states collapsing them is a break of both FR-009 and INV-002. An agent misreading `BUDGET_EXHAUSTED` as "just another REVIEW" (e.g., routing it through `parse_rating` default, or letting `is_review` catch it) would either (a) record a budget-cut run as a *reviewable rating* (masking that a run was truncated and incomplete), or (b) let a budget stop masquerade as a parse failure — both violate the "incomplete run must not look like a normal rating" tradeoff, and (a) additionally risks storing it in memory, poisoning future reflections.

## Architectural decision each requirement forces

| Req | Forced decision | Misread risk |
|---|---|---|
| **FR-004** | Synthesis is a **separate manager-node check**; researcher schema stays 4 fields; both checkable deterministically | Duplicate synthesis into schema (cost/prefix drift) or drop manager-synthesis check (silent non-compliance) |
| **NFR-QUAL-001** | Split **structural** (deterministic, CI-able) from **human 4.0/5** (not scored); never merge | Treat 4.0/5 as enforced ⇒ fake pass or blocked builds; or treat structural check as sufficient and claim quality |
| **NFR-PERF-001** | Runtime **recorded per run**, comparison only over **equal paired samples** with p95 | Report a single elapsed as "20% faster"; run `paired_comparison` on mismatched configs (it raises) or misread its ratio as live result |
| **NFR-COST-001** | Token usage **recorded faithfully** (`measured`/`partial`/`unavailable`, never 0); 25% only from complete pairs | Estimate missing tokens as 0 and "prove" a saving; treat partial subtotal as run total |
| **FR-009** | Two independent sentinels; ceiling stops *before* next call; exclude from memory | Collapse with REVIEW; or cap so high it can't fire / so low it truncates normal runs |

## Ranked by cost of getting it wrong (highest first)

1. **FR-009 / BUDGET_EXHAUSTED vs REVIEW (highest).** Zero-tolerance invariant adjacency + frozen-without-ADR. Collapsing them corrupts memory (wrong lessons persist across runs) and mislabels incomplete runs. Blast radius: *every later run* that reads the memory log. Recovery needs an ADR + human approval, and bad memory entries are hard to retract.
2. **FR-004 four-vs-five.** Code-enforced and tested; a misread silently changes what "compliant" means. Wrong-but-green tests are the worst failure mode (false confidence), and it also perturbs call budget (extra structured call) if synthesis is duplicated. High because it's *invisible* — tests pass either way unless the checker is read carefully.
3. **NFR-QUAL-001 90%/4.0 split.** Misreading merges an unmeasurable human score into a CI gate → either a permanently-red build or an invented pass (both embarrassing in a graded, audit-logged project). Moderate because structural and human parts are already physically separated in code/docs, so the misread is catchable.
4. **NFR-COST-001 25% / `unavailable`-not-zero.** Faking zero tokens gives a *plausible but false* cost win; contained because `token_report` already encodes the rule and tests pin `unavailable`. Lower than #3 only because the failure is local to reporting, not pipeline logic.
5. **NFR-PERF-001 20% / pairing (lowest).** Worst case is a misleading number in a report; `paired_comparison` raises on bad input, so the code resists the most common misread. Least catastrophic because no state/memory is corrupted and the error is visible in the artifact.

The ordering principle: **state-corrupting and invisible errors (memory poisoning, silently-relaxed checks) rank above visible reporting errors.** FR-009 and FR-004 sit at the top because getting them wrong doesn't throw — it produces plausible, green, persistent wrongness.

---

## User

Compare two or three realistic candidate architectures for (a) making FR-004
structured output hold across providers, (b) enforcing FR-009 without confusing it
with REVIEW, and (c) placing the source under src/. Evaluate on determinism of the
safety boundary, provider portability, cost, compatibility with the pin's
Bull/Bear router and tests, and how a test distinguishes candidates. Include the
option of provider capability preflight plus fail-closed, and the option of
prompt-based JSON with deterministic parsing. State which candidate the evidence
favors and what would reopen the choice. 

---

## Assistant

The existing capability table already encodes `preferred_structured_method` including `"none"` and per-model quirks (DeepSeek thinking-mode rejects `tool_choice`) — that materially changes the comparison. Here is the analysis.

## Constraints every candidate inherits (fixed, not optional)

- **Router contract:** `conditional_logic.py:19` routes on `current_response.startswith("Bull")`; the speaker label must stay first (`debate_turn.py:134-140`, `render_debate_turn` prefix). Any candidate must preserve `Bull Analyst:` / `Bear Analyst:` prefixes and the state keys `bull_history/bear_history/history/current_response/count`.
- **Existing capability table:** `capabilities.py` already declares per-model `preferred_structured_method` ∈ {`function_calling`, `json_mode`, `json_schema`, `none`} and quirks (DeepSeek thinking rejects `tool_choice`; `supports_json_schema=False`). This is a pre-built preflight substrate — the project does not need a new one; it needs to *use* it.
- **Existing tests to keep green:** `tests/test_debate_opening.py` (uses **MagicMock** LLMs; asserts prompt content and pass-through), `tests/test_added_requirements.py`, `test/offline/test_discussion_and_budget.py`.
- **Invariant adjacency:** FR-009's stop is separate from INV-002 REVIEW; `record_decision` excludes `BUDGET_EXHAUSTED` from memory (`trading_graph.py:423`).
- **ADR 002 constraint (for part c):** the pin's tests locate the package as `parents[1]/"tradingagents"`; moving only the package breaks them.

## (a) Making FR-004 structured output hold across providers

**A1 — Current: opportunistic `with_structured_output` + always-print degraded fallback.** `_structured_turn` tries `with_structured_output(DebateTurn)`; on any failure, free text + `DEGRADED_TURN_MARKER` (`debate_turn.py:90-131`).
- Determinism of safety boundary: **weak.** "Structured" is best-effort; a model that silently ignores the schema yields `content`, which still carries the marker and *looks* structured. Both run_evidence runs are `degraded` yet had the four headings — exactly this failure shape. The boundary is "did `.invoke` return a `DebateTurn` instance," which a relaying/weak provider defeats.
- Provider portability: **high** (never blocks), but portability bought by silently degrading.
- Cost: 1 call normally, +1 on fallback.
- Router/tests: compatible (prefix preserved; MagicMock path works because `.with_structured_output` on a MagicMock returns a MagicMock, not a `DebateTurn` → fallback fires, tests pass).
- Test distinguishing it: only checks "if you hand it a `DebateTurn`, it renders 4 fields" (`test_discussion_and_budget`). It **cannot** distinguish compliant from degraded on a real model.

**A2 — Provider capability preflight + fail-closed.** At graph build, consult `get_capabilities(model).preferred_structured_method`; if `"none"`, refuse the run (or mark it unmistakably) rather than silently degrading.
- Determinism: **strong at the boundary.** "Structured is supported" becomes a deterministic table lookup, not a runtime gamble. But "fail-closed" here means *abort/flag*, which conflicts with the pipeline-never-blocks ethos and with `test_debate_opening`'s MagicMock (no real capabilities attached).
- Portability: **medium** — table must be right per model; unknown model falls to `_DEFAULT` (`function_calling`) which may still fail for a relay.
- Cost: 0 extra calls; possible aborted runs.
- Router/tests: preserves prefix; but must special-case mocks or the offline tests break.
- Test distinguishing it: assert `preflight(BudgetedLLM(mock,_))` forces `degraded` deterministically; assert an A1 fallback that lacks a preflight declaration is rejected. **This test does not exist today.**

**A3 — Prompt-based JSON with deterministic parsing.** Ask for strict JSON in the prompt, parse with `json.loads`, validate to `DebateTurn`, render.
- Determinism: **medium-high on the parse, low on the model.** The *parser* is deterministic and provider-agnostic; the risk shifts to the model emitting valid JSON. Easier to *detect* (invalid JSON → explicit degraded) than A1's "schema ignored."
- Portability: **highest** — works on any chat model, including `"none"`-capability relays, because it uses no tool/response_format.
- Cost: 1 call (JSON slightly larger prompt/output).
- Router/tests: compatible, but `test_debate_opening` MagicMock returns `MagicMock.content` (a MagicMock, not JSON) → degraded path, still passes.

**Evidence favors:** a **hybrid A3 + capability preflight (A2's table as the router, A3 as the mechanism).** Rationale the repo supports: the capability table exists and already distinguishes `json_mode` from `function_calling` from `none` — the honest design is *preflight picks the method* (`function_calling` where `supports_tool_choice`, else `json_mode`/`json_schema`, else prompt-JSON), and **parsing is deterministic in every branch**, with degraded only when parse *and* validation fail. That collapses the two run_evidence failures into a *detectable* failure, which is what dominated the earlier analysis (invisible wrongness is the worst mode). A1 alone is what the artifacts show failing.

## (b) Enforcing FR-009 without confusing it with REVIEW

**B1 — Current: `Runnable` wrapper charges before call; exception caught at graph edge.** `BudgetedLLM.invoke` calls `budget.charge_llm()` *before* delegating; `InvocationBudgetExhausted` propagates to `_run_graph` (`trading_graph.py:467-472`), which builds `budget_exhausted_state` and sets `final_rating=BUDGET_EXHAUSTED`; `record_decision` returns early (no memory).
- Determinism: **strong.** Charge is synchronous, locked, before the call; the next call is *never* made past the ceiling. `budget_exhausted_decision` prose says "not REVIEW."
- Portability: neutral (LangChain `Runnable` abstraction).
- Cost: 0 extra calls.
- Tests: `test_discussion_and_budget::test_the_next_call_past_the_ceiling_is_refused` — deterministic, exact. **This is the model to emulate for FR-004.**
- Gap: no saved artifact proves it fires; only unit/offline tests.

**B2 — Callback-based counting (like `UsageCallback.on_llm_start`) and a post-hoc check.**
- Determinism: **weak.** `on_llm_start` fires *as* the call begins; you cannot *prevent* it cleanly, and async/multi-analyst parallelism makes "count so far" racy. Also nothing stops the *tool* side without wrapping tools.
- Cost/portability: fine, but the boundary is advisory.
- Verdict: **inferior**; `UsageCallback` (already present) is correctly used for *metrics*, not *enforcement*.

**B3 — Raise a sentinel exception whose type is distinct and map at output only, but reuse `REVIEW` string.**
- This is the trap the docs warn about (`structural-constraints.md:6`, `invariants.md:23`). Determinism is fine, but collapsing the *rating string* breaks INV-002 semantics and memory exclusion.
- Verdict: **rejected** — highest cost if misread.

**Evidence favors B1 (current).** The code already does the right thing: wrapper-charge-before-call + distinct exception + distinct rating + memory exclusion. The only improvement is **test/artifact coverage** (drive a one-call ceiling through the real graph and assert `budget_exhausted` in `run_metrics.json`), which is exactly what `evaluation-table.md` "one-call ceiling stops in a test" already promises and `test_added_requirements` partially delivers.

## (c) Placing the source under src/

**C1 — Vendored whole tree at `src/TradingAgents/` (current, ADR 002).** Package stays at `src/TradingAgents/tradingagents/`; pin tests unchanged (sibling layout).
- Determinism: yes (path is a tree fact). Portability: N/A. Cost: none. Router/tests: **zero breakage** — pin's `parents[1]/tradingagents` resolves.
- Test distinguishing: `(cd src/TradingAgents && pytest)` passes unchanged; `test/offline` inserts `parents[2]/src/TradingAgents` in `sys.path`.

**C2 — Split package to `src/tradingagents/`, move pin tests to `test/offline`.**
- Breaks `test_debate_opening`, `test_rating_integrity`, etc. (they import sibling package and per-path config). ADR 002 rejected this explicitly (`002-source-under-src.md` Alternative 2). Determinism high but **compatibility fails**.

**C3 — Submodule pointer only (ADR 001, superseded).** Clone lacks source; violates D8.

**Evidence favors C1.** It's already the accepted ADR and the only one that keeps the pin's tests importable; the offline tests are the distinguishing signal.

## Scorecard

| Option | Safety-boundary determinism | Provider portability | Cost | Router/test compat | Test that distinguishes it |
|---|---|---|---|---|---|
| a·A1 opportunistic+degraded | Low (artifacts show silent degraded) | High (by degrading) | 1(+1) | Pass | Only "DebateTurn→4 fields," can't see real degraded |
| a·A2 preflight fail-closed | High | Medium | 0 (may abort) | Needs mock guard | Preflight forces deterministic result |
| a·A3 prompt-JSON + deterministic parse | Med-High (parse det.) | **Highest** | 1 | Pass (mock→degraded) | Invalid JSON ⇒ explicit degraded, uniformly |
| b·B1 wrapper charge-before-call | **High** | Neutral | 0 | Pass | `test_the_next_call_past_the_ceiling_is_refused` |
| b·B2 callback + post-hoc | Low (racy) | Neutral | 0 | Pass | Needs a "must not fire" concurrency test |
| b·B3 collapse to REVIEW | High(cap)/**Wrong semantics** | Neutral | 0 | Pass | Memory-exclusion test would fail |
| c·C1 src/TradingAgents | High | N/A | 0 | **Pass** | `pytest` from `src/TradingAgents` |
| c·C2 split | High | N/A | 1 refactor | **Fail** | Pin tests red |
| c·C3 submodule | N/A | N/A | N/A | Fail (no source) | Clone has no package |

## Which the evidence favors

- **(a) hybrid: capability-preflight chooses method + deterministic prompt-JSON/validation as the universal fallback, degraded only on true validation failure.** This is favored because (i) the capability table already exists and distinguishes the exact method per model, (ii) the two run_evidence runs prove A1's *silent* degraded is the dominant failure mode, and (iii) A3's deterministic parser turns an invisible failure into a visible, testable one. It keeps the router prefix and MagicMock tests intact.
- **(b) B1 as-is**, with the missing piece being an end-to-end artifact test that drives a one-call ceiling and checks `budget_exhausted` — determinism is already correct; only evidence is missing.
- **(c) C1** — vendored tree under `src/TradingAgents/` per ADR 002; it is the only option that keeps the pin's tests green.

## What would reopen each choice

- **(a):** A provider you must support reports `preferred_structured_method="none"` *and* cannot reliably emit JSON even with a strict prompt → preflight would fail-closed on a grader-chosen model, forcing either an explicit "degraded-but-accepted" policy (new ADR, revisits the 90% claim) or a different extraction (constrained decoding / grammar). Also: if LangChain adds a portable structured-output shim that works on `"none"` providers, A2/A3 collapse back toward A1 but deterministically.
- **(b):** If budget must be enforced *across parallel analyst subgraphs* with a global cap (now each run resets one shared budget), async cancellation semantics could make wrapper-charging insufficient → reopen B1 vs a graph-level token broker. Also if a future requirement wants to *resume* a budget-exhausted run (checkpoint + budget) rather than stop, the exception-at-edge design needs revisiting.
- **(c):** A pin upgrade that changes the package root, or a course clarification that `src/` must contain the package with no nested project dir → new ADR (`002-source-under-src.md` "What would reopen this"). C1 is stable only while the pin's `parents[1]` import assumption holds.

---

## User

Attack the architecture that relies on provider structured output. Where does it
fail first when the provider lacks structured output, and what does the user
actually see? If the fallback degrades silently, which requirement or invariant is
violated, and what test would expose that instead of trusting the model? Separately,
where could a call-ceiling stop be mistaken for INV-002's REVIEW, and what
observable evidence separates the two outcomes? 

---

## Assistant

## Attacking the provider-structured-output architecture (FR-004 path)

### Where it fails first

Trace `_structured_turn` → `run_debate_speaker` (`debate_turn.py:90-141`). The **first** failure point is not the model — it is the binding step:

```
try:
    bound = llm.with_structured_output(DebateTurn)   # ← fails FIRST
except (AttributeError, NotImplementedError, TypeError):
    return None
```

If the provider wraps the LLM without `with_structured_output` (an OpenAI-compatible relay, an older local model, a `"none"`-capability model that raises attr error), the exception is **caught and discarded**, `turn = None`, and control drops straight to:

```
content = getattr(llm.invoke(prompt), "content", "")
argument = f"{speaker}: {content}\n\n{DEGRADED_TURN_MARKER}"
```

The second failure point is a model that *has* the method but ignores/returns non-`DebateTurn` — `_as_turn` returns `None`, same degraded branch, silently. A third: any exception mid-`invoke` is swallowed by bare `except Exception: return None`. **All three paths collapse to the identical degraded output**, so the failure is not distinguishable by cause at this layer. That is the architectural flaw: three different failures (unsupported, schema-ignored, transient crash) become one indistinguishable artifact.

### What the user actually sees

- The report/artifact: a free-text bull/bear speech *followed by the string* `Structured output: degraded`. The four headings may or may not be present (both run_evidence runs had them AND the marker — because the model wrote headings in prose but the parser path was still "not a `DebateTurn`").
- The **CLI completion**: nothing about degradation. `cli/run.py` only prints REVIEW/BUDGET branches. The marker is only inside the debate text, if the user scrolls there.
- The **report header / `run_metrics.json`**: **nothing** — I grepped `reporting.py` and `report_html.py`; neither surfaces degraded-ness or compliance. So the "did every turn hold?" answer is **invisible to anyone reading the saved report or the metrics.**
- The decision/rating: proceeds normally down the pipeline to a five-tier rating; the degradation is *not surfaced upward* and does not block or flag the final rating.

So the user sees a plausible, complete-looking report whose only sign of trouble is a lone text line buried inside the debate, with no header flag, no metrics field, and no CLI warning. That is the "silent-ish" degradation: visible only if you read the debate, invisible to the report summary and metrics.

### Which requirement / invariant is violated

- **NFR-QUAL-001 / FR-004 fit criterion:** "Every discussion record ... contains those five kinds of content" and the 90% structural line. When the turn degrades silently and the record is not *reported as non-compliant* anywhere but the text, the system is asserting structured output while delivering free text. The deterministic checker (`turn_is_structured`) exists, but **it is only called in offline tests** — never at write time. So the *invariant-less* requirement is satisfied on paper and violated in practice, with no signal to the operator. The stronger reading: it violates the **FR-004 contract that synthesis/fields are structurally present**, because "structured output: degraded" turns are explicitly *non-compliant* per `schemas.py:448` yet the run completes and is treated as normal.
- **Not INV-002.** REVIEW is untouched here; the rating parser reads a valid five-tier rating from the manager's decision regardless of whether the debate was structured. So this is a **quality/contract violation (FR-004/NFR-QUAL-001), not a safety-invariant violation** — which is exactly why it slips: no zero-tolerance invariant fires.

### A test that exposes it (instead of trusting the model)

The current tests only assert "a hand-built `DebateTurn` renders four fields" and "free text + plan fails compliance." They never check that a **provider that cannot bind structured output** is *reported*. The exposing test:

1. **Mock an LLM whose `with_structured_output` raises `AttributeError`** (a `"none"`-capability provider) and drive `create_bull_researcher(mock)(state)` through the graph.
2. **Assert the run surfaces degradation** at a place the report/metrics read: e.g., `final_state["run_metrics"]["degraded_turns"] >= 1`, or a header field `Structured turns: 0 compliant / 2 degraded`, or the CLI prints a warning.
3. **Assert the report/header/`run_metrics.json` contains that signal** — not just the in-text marker.
4. **Negative control:** a mock returning a real `DebateTurn` must yield `degraded_turns == 0`, and a mock returning a non-`DebateTurn` (schema ignored) must be counted as degraded *by cause*.

Today that test fails at step 2/3 because **no code computes or emits a compliance count at run time** — the checker is test-only. That failure *is* the finding: the architecture trusts the model and only verifies offline. The fix is to call `turn_is_structured`/`compliance_rate` at write time in `reporting.py` and surface it in the header/`run_metrics.json`, plus track `degraded_turns` in `UsageCallback`/state.

## Where a call-ceiling stop could be mistaken for INV-002's REVIEW

The two outcomes are separated in code (`invocation_budget.py:5,99`, `trading_graph.py:408,423`, `run.py:399-412`), but the separation relies on **exact string identity and a specific path**. The confusion surfaces at these points:

1. **`run_rating` fallback path.** `run_rating` returns `final_state.get("final_rating")` *or* `parse_rating(decision)`. If a budget stop ever fails to set `final_rating="BUDGET_EXHAUSTED"` (e.g., a checkpoint hands back a partial state, or an older path builds the state without the field), `run_rating` falls through to `parse_rating` on the `budget_exhausted_decision` prose. That prose contains no `Rating:` label, so `parse_rating` returns its default **`REVIEW`**. **This is the exact misidentification:** a budget stop becomes `REVIEW`. The check is `final_state.get("final_rating") or ...` — an empty/absent field silently degrades a budget stop into REVIEW.
2. **`is_review` is exact equality** (`signal == "REVIEW"`). If any path stored `"BUDGET_EXHAUSTED"` lowercased, or a different sentinel, `is_review` is False and it falls through as if it were a normal rating.
3. **Memory / settlement.** `record_decision` short-circuits on `final_state.get("final_rating") == RATING_BUDGET_EXHAUSTED`. If the field is absent (case 1), the budget stop would be recorded to memory as `REVIEW` — poisoning reflections with a fake reviewable call.

### Observable evidence that separates the two

The two outcomes carry **different, independently observable fields** — the separation is real *if and only if* those fields survive:

- **`run_metrics.json`:** budget stop ⇒ `"budget_exhausted": "llm"` (or `"tool"`) non-null; REVIEW ⇒ `"budget_exhausted": null`. This is the cleanest discriminator and is written by `reporting.py`.
- **State `budget_status`:** budget stop sets `{"kind","limit","llm_calls","tool_calls"}`; REVIEW does not (`trading_graph.py:409-415`).
- **Decision text:** budget stop contains `Outcome: BUDGET_EXHAUSTED.` and `This is not REVIEW` (`invocation_budget.py:88-96`); REVIEW is a normal decision with an unparseable rating line.
- **Final rating string:** `BUDGET_EXHAUSTED` vs `REVIEW` (distinct constants).
- **CLI:** the exact branch prints "BUDGET_EXHAUSTED ... not ... REVIEW" vs "No rating could be read ... recorded for review" (`run.py:399-412`).
- **Memory log:** budget stop ⇒ entry absent; REVIEW ⇒ entry present with tag `REVIEW`.

The observable that *most* robustly separates them is **`run_metrics.json.budget_exhausted` + presence of `budget_status`**, because those are written independently of the rating string and cannot be produced by the REVIEW path. A test that drives a one-call ceiling through the real graph and asserts `budget_exhausted == "llm"` AND `final_rating == "BUDGET_EXHAUSTED"` AND `memory entry absent` is the definitive separation test — and it would *also* catch case 1 (if `final_rating` were dropped, `run_rating` would return REVIEW and the assertion fails).

**One-line summary of the attack:** the FR-004 path swallows three distinct failures into one undetectable degraded marker that never reaches the report header, metrics, or CLI — a paper-satisfied but practice-violated FR-004/NFR-QUAL-001 whose exposing test must assert a *run-time* compliance count, not a mock render. The ceiling path is safe *only* while `final_rating="BUDGET_EXHAUSTED"` is always set; its observable separation is `run_metrics.json.budget_exhausted` + `budget_status`, and the risk is `run_rating`'s `or`-fallback silently turning a missed budget field into REVIEW.

---

## User

Describe in your answer the execution plan a human reviewer would need before
approving work on the candidate the comparison favors: requirement IDs, modules,
interface contracts, scope boundary, verification steps, stop conditions, and the
points a human must decide. Then answer the approval question directly: if this
plan is approved, what exactly is being approved, which parts remain proposals or
unmeasured, and which frozen paths — the rating parser, the invocation budget, the
budget branch — must remain out of scope? What is the smallest scope that still
produces checkable evidence? 

---

## Assistant

The gate documents define exactly what approval means here. Here is the execution plan a reviewer would need, then the direct answer.

## Execution plan for the favored candidate

The comparison favored: **(a) capability-preflight choosing method + deterministic parse, degraded only on true validation failure; (b) keep B1 budget enforcement as-is, add an end-to-end artifact test; (c) keep the vendored tree at `src/TradingAgents/`.** The only code-bearing part is (a)'s change to the debate path plus surfacing compliance at run time; (b) and (c) are verification/confirmation.

### Requirement IDs
- **Primary:** FR-004 (structured discussion), NFR-QUAL-001 (structural completeness).
- **Supporting/observability:** FR-007 (report carries the compliance signal), and it must *not* claim NFR-PERF-001/NFR-COST-001.
- **Touched by adjacency only, not changed:** FR-009, INV-002.
- No new requirement ID (AGENTS.md: "Do not add a sixth added requirement").

### Modules in scope
- `src/TradingAgents/tradingagents/agents/researchers/debate_turn.py` — replace blind `_structured_turn` with **capability-preflight → method selection → deterministic validation**, degrading only on genuine parse/validate failure; keep the `Bull Analyst:`/`Bear Analyst:` prefix and the five state keys.
- `src/TradingAgents/tradingagents/agents/schemas.py` — reuse `turn_is_structured`/`compliance_rate`; no schema-shape change to the router contract.
- `src/TradingAgents/tradingagents/reporting.py` (+ `report_html.py` header) — surface a **run-time compliance/degraded count** in the header and `run_metrics.json` (this is the missing observable identified in the attack).
- `src/TradingAgents/tradingagents/llm_clients/capabilities.py` — **read-only use** of `get_capabilities`; add entries only if a new model is introduced (needs its own justification).
- Tests: `src/TradingAgents/tests/test_added_requirements.py`, `test/offline/test_discussion_and_budget.py`.

### Interface contracts that must hold
- Debate state keys: `bull_history`, `bear_history`, `history`, `current_response`, `count`; speaker label first (`debate_turn.py:134-140`).
- `turn_is_structured` returns False when `DEGRADED_TURN_MARKER` present (`schemas.py:448`).
- `run_rating` returns `final_rating` else five-tier or `REVIEW`; **`BUDGET_EXHAUSTED` stays distinct from `REVIEW`**.
- `run_settings` never carries a key/credential-URL/home path.
- Dependency direction: agents do not import CLI; data vendors do not import agents.

### Scope boundary
- **In scope:** the debate path, its run-time compliance observable, and tests. Non-behavioral docs updates listed below.
- **Out of scope (do not touch):** `agents/rating.py`, `graph/invocation_budget.py`, the budget-stop/memory-write branch of `graph/trading_graph.py`, `docs/architecture/invariants.md`, any live broker, the upstream pin identity.
- No change to the five-tier vocabulary, the 4-field `DebateTurn` shape as consumed by the router, or the memory log semantics.

### Verification steps (from AGENTS.md / Prompt.md)
1. From `src/TradingAgents`: `python -m pytest -q` (pin suite stays green; `test_debate_opening.py` MagicMock path must still pass).
2. From repo root: `PYTHONPATH=src/TradingAgents python -m pytest test/offline -q`.
3. `python docs/req/validate_registry.py` prints `PASSED`.
4. `ruff check .` in `src/TradingAgents`.
5. **New discriminating tests:** a mock whose `with_structured_output` raises `AttributeError` must be counted `degraded` and surfaced in the header/`run_metrics.json`; a non-`DebateTurn` return counted degraded by cause; a real `DebateTurn` counted compliant; a direct assertion that a budget stop yields `run_metrics.budget_exhausted != null` and `final_rating == BUDGET_EXHAUSTED` with **no** memory entry (separates FR-009 from REVIEW).
6. Same-change doc updates per `change-rule.md`: `trace-matrix.md`, `verification-constraints.md`, `ai-use-log.yaml` + `AGENT_LOG.md`, and an ADR note for the debate-path method change if it crosses a frozen-approach line.

### Stop conditions
- Any pin-suite or offline test fails → stop, report, do not proceed (Prompt.md step 6).
- A needed change lands in rating.py / invocation_budget.py / the budget branch / invariants.md → **stop and ask** (frozen).
- Registry, blueprint, and code disagree → stop, do not pick a silent interpretation (Prompt.md step 3).
- Any temptation to write a 90% / 4.0/5 / 20% / 25% result → forbidden (`.agent/rules.md`: "do not write a measured result that was not measured").

### Points a human must decide
1. Whether the debate-path method change needs an **ADR** (it alters how a frozen-adjacent safety signal is produced).
2. Whether surfacing compliance in the report header counts as an FR-007 extension (doc update) or a new behavior needing scope sign-off.
3. Whether to add capability-table entries vs. rely on `_DEFAULT`.
4. Confirm the **frozen paths stay frozen** and whether any reviewer (not the coding agent) signs the safety review.
5. Whether degraded-but-valid runs should be *accepted as non-compliant evidence* or treated as a blocking failure — this is a policy call, not a code call.

## The approval question, answered directly

**If this plan is approved, what exactly is approved:**
The right to **edit `debate_turn.py`, the reporting header/`run_metrics.json` compliance field, and the named tests**, plus the same-change documentation updates — i.e., making FR-004's structured output *deterministic and observable at run time* while preserving the router contract and the five-state keys. It approves **a verification-and-observability change**, not a change to trading logic, the rating, or the budget.

**What remains proposals or unmeasured:**
- The **20%** (NFR-PERF-001), **25%** (NFR-COST-001), **90%** structural, and **4.0/5** human figures — all remain proposals; this plan produces *evidence machinery*, not a measured pass.
- The **96/160 call ceilings** remain provisional configuration, not a measured optimum.
- The **ten paired AAPL 2024-03-28 runs** and the human blind review remain unexecuted.
- Any claim that the new compliance counter *improves* quality — it only *reports* compliance honestly.

**Which frozen paths must stay out of scope:**
- `src/TradingAgents/tradingagents/agents/rating.py` (the `REVIEW` rule).
- `src/TradingAgents/tradingagents/graph/invocation_budget.py` (the `BUDGET_EXHAUSTED` stop).
- The budget-stop / memory-write **branch** of `graph/trading_graph.py`.
- `docs/architecture/invariants.md`.
- The absence of a live broker and the upstream pin identity.
Approval of this plan **does not** authorize touching any of these; a change there needs its own ADR and a human who is not the coding agent.

**Smallest scope that still produces checkable evidence:**
> **One module (`debate_turn.py`) + one observable (a run-time compliance/degraded count emitted into `run_metrics.json`/report header) + two tests (unsupported-provider ⇒ counted degraded and surfaced; budget-stop ⇒ `budget_exhausted≠null`, `BUDGET_EXHAUSTED` rating, no memory entry).**

That is the minimum that turns the attack's "invisible silent degradation" into a **falsifiable, artifact-backed signal** using only in-scope, non-frozen files — while leaving the rating parser, the invocation budget, the budget branch, and the invariants completely untouched. Anything smaller (e.g., only a test) leaves the run-time observable absent and reproduces the original silent-failure flaw; anything larger expands into frozen safety paths without adding checkable evidence.

---

## User

Treat the degraded structured-output records and the uncontrolled run_evidence as
test evidence. Explain what should have failed but did not, and whether the defect
is in code, test, or architecture artifact. Then give in your answer the revised
architecture decision: context, rejected alternatives, decision, consequences,
reopening condition, which ADR/invariant/trace-matrix row changes, and what new
test proves enforcement. If live baseline, human score, or permission enforcement
evidence is unavailable, state the honest status that must be recorded instead of
"approved" or "passed". 

---

## Assistant

This confirms the central finding. The tests verify the *helper* in isolation and never run the pipeline. Here is the evidence-based assessment and the revised decision.

## Treating the artifacts as test evidence: what should have failed but did not

The run_evidence artifacts are real executions whose bull/bear records all carry `Structured output: degraded` — i.e., as `test_added_requirements.py:72-73` itself asserts, `discussion_record_compliant(...)` would be **False** for every one. So on these artifacts the FR-004 structural rate is **0/4 = 0%**.

**What should have failed:**
1. **The compliance check should have flagged the run.** `turn_is_structured`/`discussion_record_compliant` would return `False` on these records — but **nothing at run time calls them**. They are only exercised in unit tests on hand-built inputs (`test_added_requirements.py:102-106`, `test_discussion_and_budget`). A degraded live run therefore completes with no failure, no header flag, no metrics field. **It should have surfaced `degraded_turns>=1` and failed or flagged; it did not.**
2. **The report header/metrics should have recorded non-compliance.** `reporting.py`/`report_html.py` never read the degraded marker (verified by grep earlier). The saved `complete_report.md` and `run_metrics.json` for both runs say nothing about structured output being degraded. **It should have; it did not.**
3. **A reviewer reading only the artifacts would conclude "structured output works."** Both runs produced four headings *and* ratings, so a naive check ("are the four headings present?") passes. The only true signal — `turn_is_structured` returning False — is buried inside the debate text and uncomputed. **The evidence looks like a pass while being a fail.**

**What passed that shouldn't count as a pass:** the CI semantic gate. `check_course_gates.py:73-75` explicitly *does not* fail an unmeasured 90% or 4.0/5 — correct by design — but that means **no gate would ever catch a 0% live compliance rate.** The gate says "prompt or debate schema changed," not "compliance measured."

### Is the defect in code, test, or architecture artifact?

It is **all three, in a specific compounding order**:

- **Architecture artifact (root cause):** `docs/architecture/trace-matrix.md` and `verification-constraints.md` claim FR-004/NFR-QUAL-001 are "enforced" with offline tests, but the *enforcement point* (a run-time compliance counter) was never an architectural element. The blueprint lists no component that computes compliance at run time. The artifact asserts enforcement that the architecture does not perform.
- **Code (the missing enforcement):** `debate_turn.py` writes `DEGRADED_TURN_MARKER` but nothing consumes it at run time; `reporting.py` omits it. The marker is a *breadcrumb*, not an *enforcement*.
- **Test (false confidence):** the tests assert the *helper* on synthetic input, never the *pipeline* on a degraded provider. `test_added_requirements.py:72-73` proves "a degraded string is judged non-compliant" — it does **not** prove "a degraded run is reported non-compliant." The test is green while the requirement is violated in production. This is the most dangerous layer: the test gives the appearance of enforcement.

**The run_evidence being uncontrolled is a separate defect:** two differently-configured runs (3 vs 1 rounds, different model pairs, different provider, different language) presented as if comparable, with no baseline. They are **smoke evidence that the marker appears**, not measurement — and the docs correctly refuse to call them a measurement, but the artifacts sit under `run_evidence/` where they *look* like evidence of success.

## Revised architecture decision (ADR form)

### Context
The pin's structured-output path (`bind_structured`/`invoke_structured`, and the debate's `_structured_turn`) degrades silently across three indistinguishable failures (unsupported provider, schema-ignored return, transient crash) and emits a text marker that no run-time consumer reads. Live artifacts show 0% structured compliance while reports and metrics stay silent. The trace matrix claims enforcement that does not exist at run time. The original decision (debate_turn.py opportunistic bind + marker) is therefore **insufficient as enforcement**.

### Rejected alternatives
1. **Keep as-is (marker + offline test).** Rejected: artifacts prove 0% compliance passes silently; the test is misleading.
2. **Fail-closed on any degradation (abort the run).** Rejected: conflicts with the never-block pipeline ethos and breaks `test_debate_opening` MagicMock path; also loses the analysis entirely for a recoverable formatting issue.
3. **Reuse `REVIEW` for degraded turns.** Rejected: violates INV-002's separation doctrine and would poison the rating signal.
4. **Rely on the CI semantic gate to catch it.** Rejected: `check_course_gates.py` explicitly does not fail unmeasured thresholds, and it cannot see run-time compliance.

### Decision
Make FR-004 enforcement **run-time observable and artifact-backed**: (i) `debate_turn.py` selects structured method via `get_capabilities(...).preferred_structured_method` (capability preflight), parses deterministically, and degrades only on true parse/validate failure; (ii) a run-time counter computes `turn_is_structured` per speech and aggregates `compliance_rate` into state; (iii) `reporting.py` writes `degraded_turns` / `structured_compliance` into the report header and `run_metrics.json`. Degradation remains non-blocking but is now **always surfaced**. The rating parser, invocation budget, and budget branch are untouched.

### Consequences
- A degraded run is now **visibly non-compliant** in the artifact a reviewer opens — the failure can no longer hide.
- Provider portability preserved (preflight picks `function_calling`/`json_mode`/prompt-JSON; no hard abort).
- Adds a small per-turn deterministic check (negligible cost) and new header/metric fields (FR-007 extension).
- The 90%/4.0-of-5 remain unmeasured; the change produces **evidence machinery**, not a pass.
- One more thing the reviewer can falsify — which is the point.

### Reopening condition
Reopen if (a) a required provider reports `preferred_structured_method="none"` *and* cannot emit JSON under a strict prompt, forcing an explicit degraded-accepted policy; (b) a future requirement wants degraded runs to *block* rather than be surfaced; (c) LangChain ships a portable structured shim that makes preflight unnecessary; or (d) the pin upgrade changes the debate state contract.

### Which ADR / invariant / trace-matrix row changes
- **ADR:** a **new ADR** (e.g. `004-runtime-structured-compliance.md`) recording this debate-path method change; it does **not** amend ADR 001/002/003 and does **not** touch `invariants.md`.
- **Invariants:** **no change** — INV-001/002/003 and the `BUDGET_EXHAUSTED` separation stay frozen. (This is deliberate: the decision adds an observable, it does not relax or alter a safety invariant.)
- **Trace-matrix row:** update **FR-004** and **NFR-QUAL-001** rows from "offline structural examples only" to name the run-time counter (`debate_turn.py` + `reporting.py`) and the new evidence; add `run_metrics.json` `structured_compliance` to the runtime-monitor column. Also touch **FR-007** to note the header now carries the compliance fields.
- **verification-constraints.md:** add the new behavioral test to the "Behavioral" layer.
- **change-rule.md steps 1–6:** registry note (no new ID), ADR 004, verification-constraints, trace matrix, ai-use-log + AGENT_LOG.

### What new test proves enforcement
> `test_degraded_turn_is_reported_at_run_time`: construct a `TradingAgentsGraph` with a mock LLM whose `with_structured_output` raises `AttributeError` (a `"none"`-capability provider); run `propagate`; assert `run_metrics["structured_compliance"]["degraded_turns"] >= 1` **and** that the written `complete_report.md` header and `run_metrics.json` contain the compliance field. Negative control: a mock returning a real `DebateTurn` yields `degraded_turns == 0`. A non-`DebateTurn` return is counted degraded *by cause*.

This test fails on the current code (the fields do not exist) and passes only when the enforcement is real — it cannot be satisfied by a green helper test. A companion test drives a one-call ceiling and asserts `run_metrics.budget_exhausted != null`, `final_rating == BUDGET_EXHAUSTED`, and **no memory entry**, proving the FR-009/REVIEW separation end to end.

## Honest status to record instead of "approved" or "passed"

Because live baseline, human score, and permission-enforcement evidence are unavailable, the correct recorded statuses are:

- **FR-004 / NFR-QUAL-001:** `implemented; run-time observable added in ADR 004; structural rate on saved artifacts = 0% (degraded); 90% threshold unmeasured — not a pass.`
- **NFR-PERF-001:** `instrumented; p95 / 20% unmeasured — no paired baseline — not a pass.`
- **NFR-COST-001:** `instrumented; 25% unmeasured — no paired baseline — not a pass.`
- **NFR-QUAL-001 human part:** `unscored — human blind review not executed — 4.0/5 not claimed.`
- **FR-009:** `enforced in code; demonstrated by unit/offline tests only; no artifact has hit the ceiling (budget_exhausted=null in both runs) — enforcement proven by test, not by saved run.`
- **Migration/eval protocol:** `not executed — ten paired AAPL 2024-03-28 runs pending.`
- **Permission enforcement / .agent gates:** `policy declared (`permission-model.md`, `check_course_gates.py`); branch protection not enabled by this repo; no runtime evidence that the agent stayed within paths — unproven.`
- **Registry `prd.status`:** remains `draft`; must not flip to `frozen` without the requirements owner (change-rule.md).

The permitted words are **"implemented," "instrumented," "structurally checked," "unmeasured," "not a pass," "pending human review"** — never "approved" or "passed." The CI gate is consistent with this: it does not treat the 90% or 4.0/5 as a failure, and neither should the written record treat its silence as success.
