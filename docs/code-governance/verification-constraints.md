# Verification constraints

## Rules

- Every fit criterion has at least one check. Where the check is not yet a live measurement, the trace matrix says so.
- Every invariant has a negative test, or an explicit review step, that fails when the invariant is broken. INV-002's negative cases are in `tests/test_rating_integrity.py`. INV-003's negative case is a planted secret that must not appear in `run_settings`. INV-001's check is the absence of an order client. A new broker import fails review.
- A test name or its module docstring should make the requirement ID findable. New tests for FR-004 and FR-009 are in `tests/test_added_requirements.py` and `test/offline/test_discussion_and_budget.py`.
- A new round runs the previous offline suite. A failure blocks the round.

## Three layers

| Layer | What it checks | Where it runs |
|---|---|---|
| Structural | Registry schema, import of the package, ruff on the pin, permission file present | `.github/workflows/ci.yml` |
| Regression | The pin's unit suite and `test/offline` | Same workflow, Python 3.12 |
| Behavioral | Structured discussion, `BUDGET_EXHAUSTED` distinct from `REVIEW`, tokens `unavailable` rather than a fake zero | Unit tests. The 90%, 4.0/5, 20%, and 25% thresholds are not this layer until `docs/baseline/evaluation-protocol.md` has live samples |

The semantic gate does not fail a pull request for an unmeasured 90% or 4.0/5. Failing a threshold that has no samples would block every prompt edit without evidence. When `prompts/` or the debate schema changes, the workflow still runs the structural discussion tests. A live miss, once samples exist, is recorded in the evaluation logbook and blocks a claim of success. It does not get invented as a pass.

## This round's tests

The directory alignment does not change product behavior. The regression suite and `test/offline` are the checks. They were already passing before the move. Re-run them after the move.
