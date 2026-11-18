# Evaluation protocol

This protocol fixes the cases used for the course latency and token comparison. It follows the TradingAgents paper (`reference/2412.20138v7.pdf`, arXiv:2412.20138v7) for the market study, and it keeps that study separate from the course wall-clock and token metrics.

No live 20% latency result, 25% token result, or 4.0/5 human score is claimed here. Those thresholds stay the registry's adopted proposals until the paired runs below are executed with provider credentials.

## What the paper did

Section 5.1 runs a backtest from 1 January 2024 through 29 March 2024. Agents may use only data available up to each trading day. Section 5.2 names the multi-asset set as Apple, Nvidia, Microsoft, Meta, Google, and more. Table 1 reports cumulative return (CR), annualized return (ARR), Sharpe ratio (SR), and maximum drawdown (MDD) for AAPL, GOOGL, and AMZN.

The paper's model split is deep-thinking `o1-preview` for analysts, researchers, and traders, and quick `gpt-4o` / `gpt-4o-mini` for retrieval and summarization. A footnote records about 11 LLM calls and more than 20 tool calls per prediction. Those counts explain why the published backtest is short. They are not a cap, and they are not this project's acceptance numbers.

The paper leaves the number of debate rounds to the facilitator. It does not publish a latency p95 or a token total for one analysis.

## Market study

Use the paper window and names, mapped to tickers:

| Paper name | Ticker | Where it appears |
|---|---|---|
| Apple | AAPL | Section 5.1 and Table 1 |
| Nvidia | NVDA | Section 5.1 |
| Microsoft | MSFT | Section 5.1 |
| Meta | META | Section 5.1 |
| Google | GOOGL | Section 5.1 and Table 1 |
| Amazon | AMZN | Table 1 |

Window: 2024-01-01 through 2024-03-29, as-of each date, with no look-ahead. 29 March 2024 was Good Friday, so the last US session in the window is 2024-03-28.

Market metrics, when a backtest is run, stay the paper's CR, ARR, Sharpe ratio, and maximum drawdown. They are not substitutes for the course latency and token gates.

## Paired latency and token runs

NFR-PERF-001 and NFR-COST-001 compare one frozen case, repeated, with the same settings on both sides of the pair.

| Setting | Value |
|---|---|
| Ticker | AAPL |
| Date | 2024-03-28 |
| Analysts | `market`, `social`, `news`, `fundamentals` |
| Research debate rounds | 1 (one bull turn and one bear turn; this pin's default) |
| Risk discussion rounds | 1 |
| Repeats | 10 on each side of the pair |
| Course metrics | End-to-end wall-clock p95, and mean input plus output tokens |
| Models | The same models on both sides |

This pin's default models are `gpt-6-sol` (deep) and `gpt-6-luna` (quick). Paired runs use those defaults unless both sides are overridden to the same named models. `gpt-6-sol` and `gpt-6-luna` are not the 2024 paper models. A run that names `o1-preview`, `gpt-4o`, or `gpt-4o-mini` is reproducing the paper's published stack, and it must say so. It is not a silent rename of the pin defaults.

A provider response with no usage metadata is recorded as `unavailable`. It is not filled in as zero tokens.

These ten pairs have not been executed. They need API credentials and a shared data snapshot. Offline tests check the comparison helper on synthetic samples only.

## Structural quality

NFR-QUAL-001 counts a discussion record as structurally compliant when the bull speech, the bear speech, and the research plan each contain their required parts: stance, evidence, counterargument, and uncertainty on each speech, and recommendation plus rationale as the synthesis. A free-text fallback is marked `Structured output: degraded` and does not count. The 90% rate and the 4.0/5 human score are not filled in by an offline fixture. The human blind review is still open.

## Invocation ceiling

FR-009's default ceiling in this tree is 96 LLM calls and 160 tool calls. Both sit above the paper's observed counts so a normal analysis is not cut off by those observations. `TRADINGAGENTS_MAX_LLM_CALLS=0` or `TRADINGAGENTS_MAX_TOOL_CALLS=0` leaves that side uncapped. The numbers are provisional configuration, not a measured optimum and not an instructor target.
