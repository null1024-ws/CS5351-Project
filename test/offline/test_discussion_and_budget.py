"""Offline checks for the structured discussion and the call budget.

Run from the repository root:

    PYTHONPATH=src/TradingAgents python3 -m pytest test/offline -q
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src" / "TradingAgents"))

from tradingagents.agents.schemas import (
    DebateTurn,
    EvidenceItem,
    discussion_record_compliant,
    render_debate_turn,
)
from tradingagents.graph.invocation_budget import (
    InvocationBudget,
    InvocationBudgetExhausted,
)
from tradingagents.graph.run_metrics import paired_comparison


def test_a_discussion_record_needs_every_structured_part():
    turn = DebateTurn(
        stance="Long.",
        evidence=[EvidenceItem(source_id="news", note="one headline")],
        counterargument="The other side has not spoken.",
        uncertainty="One headline is not a quarter.",
    )
    text = render_debate_turn("Bull Analyst", turn)
    plan = "**Recommendation**: Hold\n\n**Rationale**: thin evidence."
    assert text.startswith("Bull Analyst:")
    assert discussion_record_compliant(text, text, plan)
    assert not discussion_record_compliant(text, "free text", plan)


def test_the_next_call_past_the_ceiling_is_refused():
    budget = InvocationBudget(max_llm_calls=1, max_tool_calls=None)
    budget.charge_llm()
    try:
        budget.charge_llm()
    except InvocationBudgetExhausted as exc:
        assert exc.kind == "llm" and exc.limit == 1
    else:
        raise AssertionError("the second call was allowed")


def test_paired_ratios_come_only_from_the_samples():
    ratios = paired_comparison([10, 20], [5, 10], [40, 60], [30, 30])
    assert ratios["p95_seconds_ratio"] == 0.5
    assert ratios["mean_token_ratio"] == 0.6
