# Risk list

The requirement sheet marks this list optional. The required tree still lists it.

| Assumption | How it becomes a defect | Review trigger |
|---|---|---|
| 96 and 160 calls are enough for one full analysis | A real provider run stops as `BUDGET_EXHAUSTED` and looks like a finished decision if the report is skimmed | First live AAPL 2024-03-28 run |
| `gpt-6-sol` and `gpt-6-luna` are acceptable paired-run models | A reader treats them as the paper's `o1-preview` and `gpt-4o` | Any result table that omits the model names |
| Structured output returns `DebateTurn` | A provider returns a dict or prose, the fallback fires, and compliance is counted anyway | A report that lacks the degraded marker after a fallback |
| The nested `src/TradingAgents/` path satisfies D8 | A grader expects `src/tradingagents/` with no extra directory | Submission checklist against section 5 |
| Student names and IDs can be filled in later | `Report.md` and `transcripts/` miss D5 and D6 | Before the zip is built |
| Branch protection is a repository setting | CI files exist and `main` can still be pushed without them | Repository owner enables protection |
| OpenCode is the course agent | Sessions run in a different agent and the transcripts do not match D5 | Each transcript is filed |
