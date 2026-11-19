# Bug diary

Defects in the course additions. None of these entries is a live 20%, 25%, 90%, or 4.0/5 measurement. The reproductions below were checked against the function bodies before the named fix commits.

## 2026-11-18 — BudgetedLLM was not a Runnable

- Symptom: the end-to-end graph test raised `TypeError: Expected a Runnable, callable or dict. Instead got BudgetedLLM` while building `prompt | llm.bind_tools(tools)`.
- Reproduction: run `src/TradingAgents/tests/test_graph_end_to_end.py` with the wrapper as a plain object that only implements `invoke` and `bind_tools`.
- Classification: interface break. The pin's researcher node requires a LangChain runnable. FR-009's wrapper had the methods and not the type.
- Root cause: `BudgetedLLM` did not subclass `langchain_core.runnables.Runnable`, so the pipe operator rejected it before any budget check.
- Fix: subclass `Runnable`, implement `invoke`, and charge the LLM budget inside `invoke` before the inner call. `bind_tools` returns another wrapped runnable.
- Invariant gap: none of INV-001, INV-002, or INV-003 failed. The gap was that a safety control (the call ceiling) was unreachable because the graph would not start.
- Requirement: FR-009.
- Status: fixed in the implementation commit, then covered by the one-call budget test.

## 2026-11-19 — Partial token usage was reported as a complete total

- Symptom: when only some model calls returned usage, the saved metrics still said the token total was measured, and the report header printed `Tokens: input …, output …, total …` with no statement that the total was incomplete.
- Reproduction: in `token_report` as of `4003485` (the body before `2a69dfc`), any positive `usage_observations` selected `status: measured`. The second half of `test_missing_usage_is_unavailable_not_zero` records one usage message (3 input tokens, 4 output tokens) and calls `token_report(callback, llm_calls=2)`. That call returned `{"status": "measured", "input": 3, "output": 4, "total": 7}`. The test asserts only `total == 7`, so it stayed green. Before `7a1e38c` the header had lines for `measured` and `unavailable` only, so status `measured` printed a complete-looking total.
- Classification: measurement label. A partial subtotal was stored as a full run cost.
- Root cause: `token_report` did not compare the observation count with `llm_calls`. A missing usage field on every call was already `unavailable`. A mix of calls was not. The header had no partial line. The three counters were also read without the callback lock.
- Fix: `2a69dfc` sets status `partial` when `0 < observations < llm_calls`, keeps the known subtotals, records both counts, and reads the counters under the lock. `7a1e38c` prints those figures as a partial subtotal and says they are not a complete run total.
- Invariant gap: INV-001, INV-002, and INV-003 did not fail. None of them requires a token total to be complete. The gap is in FR-007 and NFR-COST-001: an incomplete cost could be read as the run total.
- Requirement: FR-007, NFR-COST-001.
- Status: fixed on main by `2a69dfc` and `7a1e38c`, merged in pull request #2 (`83804a3`). No test asserts `status == "partial"`.

## 2026-11-19 — Nearest-rank p95 used round

- Symptom: `percentile` was documented as nearest-rank, but the rank was `round(pct / 100 * n)`. For eleven sorted samples at the 95th percentile the product is 10.45, so the helper returned the 10th value. A percentile outside 0–100 raised `IndexError`. A non-finite sample was not rejected.
- Reproduction: the body before `2a69dfc` does `rank = max(1, round(pct / 100 * len(ordered)))`. `percentile(list(range(1, 12)), 95)` returned `10`. `percentile([1.0, 2.0], 200)` raised `IndexError: list index out of range` because the rank was 4. `percentile([float("nan")], 95)` returned `nan`. The paired-comparison test uses four time samples, and `round(0.95 * 4)` and `ceil(0.95 * 4)` are both 4, so that test did not see the rank change.
- Classification: wrong rank formula, and no rejection of a bad percentile or a non-finite sample.
- Root cause: nearest-rank was implemented with `round`. The only guard was an empty list.
- Fix: `2a69dfc` uses `math.ceil`, rejects a non-finite percentile outside 0–100, and rejects a non-finite sample. Percentile 0 still returns the minimum and 100 the maximum. The eleven-sample call now returns `11`.
- Invariant gap: INV-001, INV-002, and INV-003 did not fail. They do not define p95. The gap is in the NFR-PERF-001 helper: it could understate a percentile, raise `IndexError`, or return NaN.
- Requirement: NFR-PERF-001.
- Status: fixed in `2a69dfc`, merged in pull request #2 (`83804a3`). No unit test covers the eleven-sample rank or the rejected inputs.

## 2026-11-19 — Paired comparison accepted unmatched samples

- Symptom: `paired_comparison` returned a p95 ratio and a mean-token ratio when the two sides of one metric had different lengths, or when a sample was non-finite or negative.
- Reproduction: the body before `2a69dfc` divided the two p95 values and the two means with no length check. `paired_comparison([10, 20], [8], [100, 200], [50])` returned a seconds ratio of `0.4` and a token ratio of `1/3`. Those sides are not a pair: the seconds percentile is 20 against 8, and the token means are 150 against 50. `paired_comparison([10], [8], [float("nan")], [10])` returned a token ratio of `nan`, because `nan <= 0` is false and the existing positive-baseline check did not catch it. `paired_comparison([10], [8], [100], [-5])` returned a token ratio of `-0.05`. An empty token list reached `ZeroDivisionError` inside the mean. A negative baseline already raised `ValueError`; that case was not the hole.
- Classification: missing input check on the comparison helper.
- Root cause: after the positive-baseline check, any remaining numbers were turned into ratios. Equal counts and finite non-negative samples were not required.
- Fix: `2a69dfc` rejects an empty side, unequal baseline and enhanced counts, and a non-finite or negative sample, separately for seconds and for tokens. A seconds list may still have a different length from a tokens list. The helper still does not establish a live acceptance result.
- Invariant gap: INV-001, INV-002, and INV-003 did not fail. The gap is that an NFR-PERF-001 or NFR-COST-001 ratio could be computed from samples that are not a pair.
- Requirement: NFR-PERF-001, NFR-COST-001.
- Status: fixed in `2a69dfc`, merged in pull request #2 (`83804a3`). `test_paired_comparison_uses_the_supplied_samples_only` still passes equal finite samples only.

## 2026-11-19 — Empty debate sections counted as structured

- Symptom: a bull or bear speech counted as structured when the four headings were present and a field was empty. A research plan counted as a synthesis when `Recommendation` and `Rationale` were present and empty. A later empty turn in the same history was hidden by an earlier filled turn.
- Reproduction: before `f9f4670`, `turn_is_structured` returned true when each of `**Stance**:`, `**Evidence**:`, `**Counterargument**:`, and `**Uncertainty**:` occurred anywhere and the degraded marker was absent. This text returned true:

  ```text
  **Stance**:
  **Evidence**:
  **Counterargument**:
  **Uncertainty**:
  ```

  `plan_has_synthesis("**Recommendation**:\n\n**Rationale**:")` returned true. A history with one filled turn and a later turn whose four fields are empty also returned true, because the check was `heading in text`. The current `_has_nonempty_sections` returns false for each of those inputs, and still returns true for four non-empty fields. `test_a_rendered_turn_keeps_the_router_prefix_and_four_fields` uses non-empty fields, so it did not catch this.
- Classification: structural predicate too weak. Heading presence was treated as section content.
- Root cause: `turn_is_structured` and `plan_has_synthesis` searched for heading strings. They did not require text in each section, and one occurrence covered every later turn.
- Fix: `f9f4670` checks every occurrence of each heading and rejects a section whose text up to the next heading is empty. A free-text fallback still carries `Structured output: degraded` and still fails the check. The model schema is unchanged. This remains a structural check, not a factual-evidence score.
- Invariant gap: INV-001, INV-002, and INV-003 did not fail. INV-002 is the final rating, not an empty debate field. The gap is in FR-004 and NFR-QUAL-001: a labeled part with no text counted as a complete structured turn.
- Requirement: FR-004, NFR-QUAL-001.
- Status: fixed in `f9f4670`, merged in pull request #2 (`83804a3`). No unit test passes an empty heading.
