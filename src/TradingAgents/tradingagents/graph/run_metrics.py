"""Wall-clock and token record for one run.

A missing provider usage field is ``unavailable``, not a numeric zero.
Partial usage is labelled separately (FR-007, NFR-COST-001).
The comparison helpers validate supplied samples (NFR-PERF-001).
They do not invent a live measurement.
"""

from __future__ import annotations

import math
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
    """Keep known subtotals, but do not label incomplete usage as measured.

    Existing numeric fields are retained for report consumers. A partial
    subtotal must not be used as a complete per-run cost measurement.
    """
    with callback._lock:
        observations = callback.usage_observations
        tokens_in = callback.tokens_in
        tokens_out = callback.tokens_out
    if llm_calls > 0 and observations == 0:
        return {"status": "unavailable"}
    status = "none"
    if observations:
        status = "measured" if observations == llm_calls else "partial"
    result = {
        "status": status,
        "input": tokens_in,
        "output": tokens_out,
        "total": tokens_in + tokens_out,
    }
    if status == "partial":
        result["usage_observations"] = observations
        result["expected_llm_calls"] = llm_calls
    return result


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
    """Nearest-rank percentile; 0 returns the minimum and 100 the maximum."""
    if not values:
        raise ValueError("percentile requires at least one value")
    if not math.isfinite(pct) or not 0 <= pct <= 100:
        raise ValueError("percentile must be between 0 and 100")
    if any(not math.isfinite(value) for value in values):
        raise ValueError("percentile values must be finite")
    ordered = sorted(values)
    rank = max(1, math.ceil(pct / 100 * len(ordered)))
    return ordered[rank - 1]


def paired_comparison(
    baseline_seconds: list[float],
    enhanced_seconds: list[float],
    baseline_tokens: list[float],
    enhanced_tokens: list[float],
) -> dict[str, float]:
    """Compare matched samples; token inputs must be complete measurements.

    Time and token sample counts may differ, but each metric needs equally
    many baseline and enhanced samples. Below 1 means the enhanced side
    used less. This helper does not establish a live acceptance result.
    """
    for metric, baseline, enhanced in (
        ("seconds", baseline_seconds, enhanced_seconds),
        ("tokens", baseline_tokens, enhanced_tokens),
    ):
        if not baseline or not enhanced:
            raise ValueError(f"{metric} requires non-empty paired samples")
        if len(baseline) != len(enhanced):
            raise ValueError(f"{metric} requires equal baseline and enhanced sample counts")
        if any(not math.isfinite(value) or value < 0 for value in (*baseline, *enhanced)):
            raise ValueError(f"{metric} samples must be finite and non-negative")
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
