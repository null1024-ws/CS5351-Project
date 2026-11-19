# Evaluation logbook

The requirement sheet marks this logbook optional. The required tree still lists it, so it is kept. Entries are evidence, not targets.

## 2026-11-18 — Paper protocol

Source: `reference/2412.20138v7.pdf`, sections 5.1 and 5.2, Table 1, and the footnote on call counts. Recorded in `docs/baseline/evaluation-protocol.md`.

The market window is 1 January 2024 through 29 March 2024. Names in the text are Apple, Nvidia, Microsoft, Meta, and Google. Table 1 also reports Amazon. The paired course case is AAPL on 2024-03-28. Ten live pairs were not run.

## 2026-11-18 — Offline suite

On this machine the pin's unit suite, run from `src/TradingAgents`, passed 1426 tests, skipped 1 (optional Bedrock), and deselected the integration mark. `test/offline` passed 3 tests. Those runs do not produce a p95 or a token total for a live model.

## Not yet evidence

- Ten paired wall-clock samples.
- Ten paired token totals from provider usage.
- A structural-compliance rate on that live set.
- A human blind-review mean.

Until those exist, NFR-PERF-001, NFR-COST-001, and the human half of NFR-QUAL-001 have no result to enter here.
