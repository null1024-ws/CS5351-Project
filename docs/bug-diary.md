# Bug diary

## 2026-11-18 — BudgetedLLM was not a Runnable

- Symptom: the end-to-end graph test raised `TypeError: Expected a Runnable, callable or dict. Instead got BudgetedLLM` while building `prompt | llm.bind_tools(tools)`.
- Reproduction: run `src/TradingAgents/tests/test_graph_end_to_end.py` with the wrapper as a plain object that only implements `invoke` and `bind_tools`.
- Classification: interface break. The pin's researcher node requires a LangChain runnable. FR-009's wrapper had the methods and not the type.
- Root cause: `BudgetedLLM` did not subclass `langchain_core.runnables.Runnable`, so the pipe operator rejected it before any budget check.
- Fix: subclass `Runnable`, implement `invoke`, and charge the LLM budget inside `invoke` before the inner call. `bind_tools` returns another wrapped runnable.
- Invariant gap: none of INV-001, INV-002, or INV-003 failed. The gap was that a safety control (the call ceiling) was unreachable because the graph would not start.
- Requirement: FR-009.
- Status: fixed in the implementation commit, then covered by the one-call budget test.
