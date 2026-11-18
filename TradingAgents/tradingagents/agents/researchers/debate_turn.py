"""One structured bull or bear speech, with a visible free-text fallback.

The graph still routes on a speaker prefix (``Bull`` / ``Bear``). A structured
turn renders that prefix and the four fields. A failed structured call is
marked degraded so it is not counted as compliant.
"""

from __future__ import annotations

from typing import Any

from tradingagents.agents.context import (
    get_instrument_context_from_state,
    opponent_argument_or_opening,
    report_or_absent,
)
from tradingagents.agents.schemas import (
    DEGRADED_TURN_MARKER,
    DebateTurn,
    render_debate_turn,
)
from tradingagents.agents.structured import NO_EXTERNAL_TOOLS

_SPEAKERS = {
    "bull": ("Bull Analyst", "bear analyst", "bull_history"),
    "bear": ("Bear Analyst", "bull analyst", "bear_history"),
}


def history_for_prompt(history: str, current_response: str) -> str:
    """Drop a history that only repeats the opponent turn already quoted below.

    The bear prompt used to paste the bull speech twice: once as history and
    once as the last argument. Keeping one copy leaves the evidence in place
    and shortens the prompt. A history that contains more than that last turn
    is kept.
    """
    prior = (history or "").strip()
    latest = (current_response or "").strip()
    if not prior or prior == latest:
        return ""
    return history


def build_researcher_prompt(
    *,
    side: str,
    instrument_context: str,
    market: str,
    sentiment: str,
    news: str,
    fundamentals: str,
    history: str,
    opponent: str,
    target_label: str,
    fundamentals_label: str,
    language_instruction: str = "",
) -> str:
    """Prompt for one side. Reports are included once; history is not a second copy of the opponent."""
    role = (
        f"You are a Bull Analyst advocating for investing in the {target_label}."
        if side == "bull"
        else f"You are a Bear Analyst making the case against investing in the {target_label}."
    )
    shown_history = history_for_prompt(history, opponent)
    history_block = f"Earlier debate, not repeated below:\n{shown_history}\n" if shown_history else ""
    return f"""{role}

Speak in four fields only:
- Stance: your position.
- Evidence: cite only these collected reports by source id (market, sentiment, news, fundamentals). If a report says it is not available, cite source id none and do not invent the missing fact.
- Counterargument: answer the other side. If they have not spoken, say so. Do not invent their view.
- Uncertainty: what these reports do not establish.

{NO_EXTERNAL_TOOLS}

{instrument_context}
Market research report: {market}
Social media sentiment report: {sentiment}
Latest world affairs news: {news}
{fundamentals_label}: {fundamentals}
{history_block}Last opposing argument: {opponent}
""" + (language_instruction or "")


def _as_turn(value: Any) -> DebateTurn | None:
    return value if isinstance(value, DebateTurn) else None


def _structured_turn(llm: Any, prompt: str) -> DebateTurn | None:
    try:
        bound = llm.with_structured_output(DebateTurn)
    except (AttributeError, NotImplementedError, TypeError):
        return None
    try:
        return _as_turn(bound.invoke(prompt))
    except Exception:
        return None


def run_debate_speaker(llm: Any, state: dict, side: str, language_instruction: str = "") -> dict:
    """Append one bull or bear speech and keep the debate-state keys the graph already uses."""
    speaker, opponent_name, own_key = _SPEAKERS[side]
    other_key = "bear_history" if side == "bull" else "bull_history"
    debate = state["investment_debate_state"]
    history = debate.get("history", "")
    own_history = debate.get(own_key, "")
    opponent = opponent_argument_or_opening(debate.get("current_response", ""), opponent_name)
    asset_type = state.get("asset_type", "stock")
    prompt = build_researcher_prompt(
        side=side,
        instrument_context=get_instrument_context_from_state(state),
        market=report_or_absent(state.get("market_report"), "market"),
        sentiment=report_or_absent(state.get("sentiment_report"), "sentiment"),
        news=report_or_absent(state.get("news_report"), "news"),
        fundamentals=report_or_absent(state.get("fundamentals_report"), "fundamentals"),
        history=history,
        opponent=opponent,
        target_label="stock" if asset_type == "stock" else "asset",
        fundamentals_label=(
            "Company fundamentals report"
            if asset_type == "stock"
            else "Asset fundamentals report (may be unavailable for crypto)"
        ),
        language_instruction=language_instruction,
    )
    turn = _structured_turn(llm, prompt)
    if turn is None:
        content = getattr(llm.invoke(prompt), "content", "")
        argument = f"{speaker}: {content}\n\n{DEGRADED_TURN_MARKER}"
    else:
        argument = render_debate_turn(speaker, turn)

    updated = {
        "history": history + "\n" + argument,
        "current_response": argument,
        "count": debate["count"] + 1,
        own_key: own_history + "\n" + argument,
        other_key: debate.get(other_key, ""),
    }
    return {"investment_debate_state": updated}
