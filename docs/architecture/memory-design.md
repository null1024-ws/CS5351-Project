# Memory and state design

## What survives

| State | Where | Survives |
|---|---|---|
| Decision log | `memory_log_path`, a markdown log | Across runs and versions of the process, until pruned |
| Checkpoint | SQLite under `data_cache_dir`, one file per ticker | An interrupted run, until a successful finish deletes it |
| Data cache | `data_cache_dir` | Later runs on the same machine |
| Debate state | In the graph state for one run | That run only, then the state JSON and the report |
| Run metrics | `run_metrics.json` and the state log | The saved report directory |

A `BUDGET_EXHAUSTED` run is written to the state log and is not appended to the memory log. A later run must not treat that stop as a Buy, Hold, or Sell lesson.

## Reads and writes

The graph's memory step settles due decisions for every ticker, then loads lessons whose resolution date is on or before the trade date when the run is historical. A current-date run does not apply that cutoff, so older entries without a resolution date still load. Researchers do not receive the caller's portfolio. The trader and the portfolio manager do.

## Ownership, retention, privacy

The operator owns the log and the cache on the machine that runs the analysis. `memory_log_max_entries` can drop the oldest resolved entries. Pending entries are not pruned. The log stores the ticker, the date, the decision text, and the rating. It does not store API keys. `run_settings` uses an allow-list and omits endpoints and home-directory paths.

Deletion is a file delete of the memory log, the checkpoint, or the report directory by the operator. The application does not ship a remote deletion API.
