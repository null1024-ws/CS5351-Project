# Runtime policy catalog

Each row is what the running analysis does. It is not a coding-agent policy.

| Condition | Response |
|---|---|
| Trade date missing, not `YYYY-MM-DD`, or in the future | Raise `ValueError` before any model call. |
| Provider error or rate limit | The client retry budget applies. If the call still fails, the run fails and the checkpoint is kept so a later run can resume. |
| No data from a vendor | The tool result says so. The analyst does not invent the missing series. |
| Structured output unavailable or invalid | One free-text fallback. Bull and bear mark `Structured output: degraded`. Managers keep their existing free-text fallback. The degraded speech is not structurally compliant. |
| Invalid or unreadable final rating | `REVIEW`. Not Hold. The CLI says the run is for review. |
| FR-009 LLM or tool ceiling reached | The next call is not made. `final_rating` is `BUDGET_EXHAUSTED`. The decision names which budget was hit. The memory log does not store it. This is not `REVIEW`. |
| Report write fails | The in-memory decision is unchanged. The operator sees the write error. No credential is added to the error text. |
| Metrics usage missing | Token status `unavailable`. Counts of calls may still be present. |
| Stale cache or checkpoint signature mismatch | The checkpoint is not resumed. The run starts fresh. |
| Checkpoint restore fails | The run starts fresh and logs the failure. It does not replay a different configuration's state. |
| Historical as-of data unavailable | The datum is omitted or marked unavailable. It is not replaced with a later value. |
