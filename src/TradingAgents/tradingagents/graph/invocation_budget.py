"""Per-run ceiling on LLM calls and tool calls (FR-009).

The ceiling is configuration, not the paper's observed call counts. When the
next call would pass the ceiling, that call is not made and the run stops with
``BUDGET_EXHAUSTED``. That signal is not ``REVIEW`` and not a Buy, Hold, or Sell.
"""

from __future__ import annotations

import threading
from typing import Any

from langchain_core.runnables import Runnable


class InvocationBudgetExhausted(Exception):
    """The next LLM or tool call would pass the configured ceiling."""

    def __init__(self, kind: str, count: int, limit: int):
        self.kind = kind
        self.count = count
        self.limit = limit
        super().__init__(f"{kind} call budget exhausted ({count} already used, limit {limit})")


class InvocationBudget:
    """Counts calls. ``None`` means that side is not capped."""

    def __init__(self, max_llm_calls: int | None, max_tool_calls: int | None):
        self.max_llm_calls = max_llm_calls
        self.max_tool_calls = max_tool_calls
        self.llm_calls = 0
        self.tool_calls = 0
        self._lock = threading.Lock()

    def reset(self) -> None:
        with self._lock:
            self.llm_calls = 0
            self.tool_calls = 0

    def charge_llm(self) -> None:
        self._charge("llm")

    def charge_tool(self) -> None:
        self._charge("tool")

    def _charge(self, kind: str) -> None:
        with self._lock:
            count = self.llm_calls if kind == "llm" else self.tool_calls
            limit = self.max_llm_calls if kind == "llm" else self.max_tool_calls
            if limit is not None and count >= limit:
                raise InvocationBudgetExhausted(kind, count, limit)
            if kind == "llm":
                self.llm_calls += 1
            else:
                self.tool_calls += 1


class BudgetedLLM(Runnable):
    """A runnable chat model that charges one LLM call per invocation.

    Analyst nodes pipe a prompt into ``bind_tools``, so this has to be a
    ``Runnable``. The charge happens before the inner call, and a ceiling
    stops that call.
    """

    def __init__(self, inner: Any, budget: InvocationBudget):
        super().__init__()
        self._inner = inner
        self._budget = budget

    def invoke(self, input, config=None, **kwargs):
        self._budget.charge_llm()
        return self._inner.invoke(input, config=config, **kwargs)

    def with_structured_output(self, schema, **kwargs):
        bound = self._inner.with_structured_output(schema, **kwargs)
        return BudgetedLLM(bound, self._budget)

    def bind_tools(self, tools, **kwargs):
        bound = self._inner.bind_tools(tools, **kwargs)
        return BudgetedLLM(bound, self._budget)

    def __getattr__(self, name: str):
        return getattr(self._inner, name)


def budget_exhausted_decision(kind: str, llm_calls: int, tool_calls: int, limit: int) -> str:
    """Prose that names the cause and does not look like a trade rating or REVIEW."""
    return "\n".join([
        f"Budget exhausted: {kind}",
        f"llm_calls={llm_calls} tool_calls={tool_calls} limit={limit}",
        "Outcome: BUDGET_EXHAUSTED.",
        "This is not a Buy, Hold, or Sell.",
        "This is not REVIEW for an invalid rating.",
    ])


RATING_BUDGET_EXHAUSTED = "BUDGET_EXHAUSTED"
