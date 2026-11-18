"""FR-004 structured debate, FR-009 call budget, and the measurement helpers.

These tests do not claim a live 20% latency cut, a 25% token cut, or a 4.0/5
human score. They check the machinery those comparisons use.
"""

from __future__ import annotations

from unittest.mock import MagicMock

import pytest
from langchain_core.messages import AIMessage
from langchain_core.outputs import ChatGeneration, LLMResult

from tradingagents.agents.rating import RATING_REVIEW, extract_rating, is_review, run_rating
from tradingagents.agents.researchers.bull_researcher import create_bull_researcher
from tradingagents.agents.researchers.debate_turn import history_for_prompt, run_debate_speaker
from tradingagents.agents.schemas import (
    DEGRADED_TURN_MARKER,
    DebateTurn,
    EvidenceItem,
    compliance_rate,
    discussion_record_compliant,
    render_debate_turn,
)
from tradingagents.default_config import build_default_config
from tradingagents.graph.invocation_budget import (
    RATING_BUDGET_EXHAUSTED,
    BudgetedLLM,
    InvocationBudget,
    InvocationBudgetExhausted,
    budget_exhausted_decision,
)
from tradingagents.graph.run_metrics import UsageCallback, paired_comparison, token_report
from tradingagents.reporting import write_report_tree


def _turn() -> DebateTurn:
    return DebateTurn(
        stance="The collected reports support a long view.",
        evidence=[EvidenceItem(source_id="market", note="RSI 61")],
        counterargument="The other side has not established a cash-flow problem.",
        uncertainty="The reports do not settle the next quarter.",
    )


def test_a_rendered_turn_keeps_the_router_prefix_and_four_fields():
    text = render_debate_turn("Bull Analyst", _turn())
    assert text.startswith("Bull Analyst:")
    assert "**Stance**:" in text
    assert "**Evidence**:" in text and "market: RSI 61" in text
    assert "**Counterargument**:" in text
    assert "**Uncertainty**:" in text
    plan = "**Recommendation**: Overweight\n\n**Rationale**: The bull evidence was stronger."
    assert discussion_record_compliant(text, text.replace("Bull", "Bear"), plan)


def test_a_free_text_fallback_is_not_counted_as_structured():
    llm = MagicMock()
    llm.with_structured_output.side_effect = NotImplementedError
    llm.invoke.return_value = MagicMock(content="prose only")
    state = {
        "company_of_interest": "AAPL", "asset_type": "stock", "instrument_context": "AAPL",
        "market_report": "RSI 61", "sentiment_report": "", "news_report": "", "fundamentals_report": "",
        "investment_debate_state": {
            "history": "", "bull_history": "", "bear_history": "", "current_response": "", "count": 0,
        },
    }
    result = run_debate_speaker(llm, state, "bull", "")
    speech = result["investment_debate_state"]["current_response"]
    assert speech.startswith("Bull Analyst:")
    assert DEGRADED_TURN_MARKER in speech
    assert not discussion_record_compliant(speech, speech, "**Recommendation**: Hold\n\n**Rationale**: x")


def test_duplicate_history_is_omitted_and_a_longer_history_is_kept():
    latest = "Bear Analyst: valuation is stretched"
    assert history_for_prompt(latest, latest) == ""
    longer = "Bull Analyst: first case\n" + latest
    assert "first case" in history_for_prompt(longer, latest)


def test_the_bull_prompt_still_quotes_a_real_opponent_once():
    captured = {}
    llm = MagicMock()
    llm.with_structured_output.side_effect = NotImplementedError
    llm.invoke.side_effect = lambda prompt: captured.__setitem__("prompt", prompt) or MagicMock(content="argument")
    state = {
        "company_of_interest": "AAPL", "asset_type": "stock", "instrument_context": "",
        "market_report": "m", "sentiment_report": "s", "news_report": "n", "fundamentals_report": "f",
        "investment_debate_state": {
            "history": "Bear Analyst: valuation is stretched",
            "bull_history": "", "bear_history": "Bear Analyst: valuation is stretched",
            "current_response": "Bear Analyst: valuation is stretched", "count": 1,
        },
    }
    create_bull_researcher(llm)(state)
    assert captured["prompt"].count("valuation is stretched") == 1
    assert "has not spoken yet" not in captured["prompt"]


def test_compliance_rate_is_the_share_of_complete_records():
    good = render_debate_turn("Bull Analyst", _turn())
    plan = "**Recommendation**: Hold\n\n**Rationale**: balanced"
    assert compliance_rate([]) == 0.0
    assert compliance_rate([(good, good, plan), (good, "prose", plan)]) == 0.5


def test_the_llm_ceiling_blocks_the_call_that_would_pass_it():
    inner = MagicMock()
    budget = InvocationBudget(max_llm_calls=1, max_tool_calls=None)
    wrapped = BudgetedLLM(inner, budget)
    wrapped.invoke("first")
    with pytest.raises(InvocationBudgetExhausted) as caught:
        wrapped.invoke("second")
    assert caught.value.kind == "llm"
    assert inner.invoke.call_count == 1


def test_the_tool_ceiling_blocks_the_next_tool_before_it_is_counted():
    budget = InvocationBudget(max_llm_calls=None, max_tool_calls=1)
    usage = UsageCallback(budget)
    usage.on_tool_start({}, "")
    with pytest.raises(InvocationBudgetExhausted) as caught:
        usage.on_tool_start({}, "")
    assert caught.value.kind == "tool"
    assert usage.tool_calls == 1
    assert budget.tool_calls == 1


def test_budget_exhaustion_is_not_a_rating_and_not_review():
    text = budget_exhausted_decision("llm", 1, 0, 1)
    assert extract_rating(text) is None
    assert not is_review(RATING_BUDGET_EXHAUSTED)
    assert run_rating({"final_rating": RATING_BUDGET_EXHAUSTED, "final_trade_decision": text}) == "BUDGET_EXHAUSTED"
    assert RATING_REVIEW != RATING_BUDGET_EXHAUSTED
    assert "Budget exhausted: llm" in text


def test_missing_usage_is_unavailable_not_zero():
    callback = UsageCallback()
    assert token_report(callback, llm_calls=2) == {"status": "unavailable"}
    message = AIMessage(
        content="ok",
        usage_metadata={"input_tokens": 3, "output_tokens": 4, "total_tokens": 7},
    )
    callback.on_llm_end(LLMResult(generations=[[ChatGeneration(message=message)]]))
    assert token_report(callback, llm_calls=2)["total"] == 7


def test_paired_comparison_uses_the_supplied_samples_only():
    ratios = paired_comparison([10, 20, 30, 40], [8, 16, 24, 32], [100, 100], [80, 60])
    assert ratios["p95_seconds_ratio"] == pytest.approx(0.8)
    assert ratios["mean_token_ratio"] == pytest.approx(0.7)


def test_default_ceilings_are_above_the_paper_observations_and_zero_means_uncapped(monkeypatch):
    import tradingagents.default_config as config_module

    for key in config_module._ENV_OVERRIDES:
        monkeypatch.delenv(key, raising=False)
    config = build_default_config()
    assert config["max_llm_calls"] > 11
    assert config["max_tool_calls"] > 20
    monkeypatch.setenv("TRADINGAGENTS_MAX_LLM_CALLS", "0")
    monkeypatch.setenv("TRADINGAGENTS_MAX_TOOL_CALLS", "0")
    uncapped = build_default_config()
    assert uncapped["max_llm_calls"] is None
    assert uncapped["max_tool_calls"] is None


def test_the_report_records_elapsed_time_and_refuses_to_invent_tokens(tmp_path):
    state = {
        "trade_date": "2024-03-28",
        "final_trade_decision": "**Rating**: Hold\n\nWait.",
        "final_rating": "Hold",
        "market_report": "M",
        "run_metrics": {
            "elapsed_seconds": 1.5,
            "llm_calls": 4,
            "tool_calls": 2,
            "tokens": {"status": "unavailable"},
            "budget_exhausted": None,
        },
    }
    text = write_report_tree(state, "AAPL", tmp_path, html=False).read_text()
    assert "Elapsed seconds: 1.5" in text
    assert "Tokens: unavailable" in text
    assert "Tokens: input 0" not in text
    saved = (tmp_path / "run_metrics.json").read_text()
    assert '"status": "unavailable"' in saved


def test_a_budget_stop_is_not_written_into_the_memory_log(tmp_path):
    from tradingagents.graph.trading_graph import TradingAgentsGraph
    from tradingagents.memory import TradingMemoryLog

    graph = object.__new__(TradingAgentsGraph)
    graph.config = {"memory_log_path": str(tmp_path / "m.md")}
    graph.memory_log = TradingMemoryLog(graph.config)
    graph._log_state = lambda *a, **k: None
    graph.record_decision("AAPL", "2024-03-28", {
        "final_rating": RATING_BUDGET_EXHAUSTED,
        "final_trade_decision": budget_exhausted_decision("tool", 2, 1, 1),
    })
    assert graph.memory_log.load_entries() == []
