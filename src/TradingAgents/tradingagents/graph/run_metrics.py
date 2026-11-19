"""Wall-clock and token record for one run.

A missing provider usage field is ``unavailable``, not a numeric zero.
``percentile`` is the comparison helper for the paired-run protocol. It does
not invent a live measurement.
"""

from __future__ import annotations

import threading
from typing import Any

from langchain_core.callbacks import BaseCallbackHandler
from langchain_core.messages import AIMessage
from langchain_core.outputs import LLMResult


class UsageCallback(BaseCallbackHandler):
    """Count calls and remember whether the provider actually returned usage."""

    def __init__(self, budget=None) -> None:
        super().__init__()
        self.budget = budget
        self._lock = threading.Lock()
        self.llm_calls = 0
        self.tool_calls = 0
        self.tokens_in = 0
        self.tokens_out = 0
        self.usage_observations = 0

    def reset(self) -> None:
        with self._lock:
            self.llm_calls = 0
            self.tool_calls = 0
            self.tokens_in = 0
            self.tokens_out = 0
            self.usage_observations = 0

    def on_tool_start(self, serialized, input_str, **kwargs) -> None:
        if self.budget is not None:
            self.budget.charge_tool()
        with self._lock:
            self.tool_calls += 1

    def on_llm_end(self, response: LLMResult, **kwargs) -> None:
        try:
            generation = response.generations[0][0]
        except (IndexError, TypeError):
            return
        message = getattr(generation, "message", None)
        usage = getattr(message, "usage_metadata", None) if isinstance(message, AIMessage) else None
        if not usage:
            return
        with self._lock:
            self.usage_observations += 1
            self.tokens_in += int(usage.get("input_tokens") or 0)
            self.tokens_out += int(usage.get("output_tokens") or 0)


def token_report(callback: UsageCallback, llm_calls: int) -> dict[str, Any]:
    """Exact totals only when at least one response carried usage metadata.

    A run that called a model and received no usage is ``unavailable``. It is
    not recorded as zero tokens.
    """
    if llm_calls > 0 and callback.usage_observations == 0:
        return {"status": "unavailable"}
    return {
        "status": "measured" if callback.usage_observations else "none",
        "input": callback.tokens_in,
        "output": callback.tokens_out,
        "total": callback.tokens_in + callback.tokens_out,
    }


def build_run_metrics(
    *,
    elapsed_seconds: float,
    callback: UsageCallback,
    llm_calls: int,
    tool_calls: int,
    budget_kind: str | None = None,
) -> dict[str, Any]:
    return {
        "elapsed_seconds": round(elapsed_seconds, 6),
        "llm_calls": llm_calls,
        "tool_calls": tool_calls,
        "tokens": token_report(callback, llm_calls),
        "budget_exhausted": budget_kind,
    }


def percentile(values: list[float], pct: float) -> float:
    """Nearest-rank percentile. ``pct`` is 0–100."""
    if not values:
        raise ValueError("percentile requires at least one value")
    ordered = sorted(values)
    rank = max(1, round(pct / 100 * len(ordered)))
    return ordered[rank - 1]


def paired_comparison(
    baseline_seconds: list[float],
    enhanced_seconds: list[float],
    baseline_tokens: list[float],
    enhanced_tokens: list[float],
) -> dict[str, float]:
    """Ratios of enhanced to baseline. Below 1 means the enhanced side used less."""
    base_p95 = percentile(baseline_seconds, 95)
    new_p95 = percentile(enhanced_seconds, 95)
    base_tokens = sum(baseline_tokens) / len(baseline_tokens)
    new_tokens = sum(enhanced_tokens) / len(enhanced_tokens)
    if base_p95 <= 0 or base_tokens <= 0:
        raise ValueError("baseline totals must be positive")
    return {
        "p95_seconds_ratio": new_p95 / base_p95,
        "mean_token_ratio": new_tokens / base_tokens,
    }
