# Process report

This file is the course report location. It is not the graded report yet.

Requirement-sheet D6 asks for more than 15 pages at 12 pt with single spacing, at most 10,000 words excluding diagrams, every member's name and student number, a 300–500 word reflection from each member, and relative contribution weights. Those facts are not in this repository. Inventing names, student numbers, reflections, or weights would make the report false. The introduction's contribution example (a Zhou, a Wang, and a Chan) is an illustration, not this team's roster.

## What is already true

- The team size used for the requirement count is five. The five added requirements are FR-004, NFR-QUAL-001, NFR-PERF-001, NFR-COST-001, and FR-009. Shen Wang confirmed that set for implementation on 2026-11-18.
- The 20%, 25%, 90%, and 4.0/5 figures are proposals. The ten paired runs in `docs/baseline/evaluation-protocol.md` have not been executed.
- Source layout is ADR 001 (vendor the pin) and ADR 002 (`src/TradingAgents/`).
- One defect from the build is in `docs/bug-diary.md`: the call-budget wrapper was not a LangChain runnable, so the graph could not bind tools. The fix is recorded there.
- The directing human for the sessions in `AGENT_LOG.md` is Shen Wang. The coding agent for those sessions is Cursor. The course introduction names OpenCode as the coding agent. These sessions were not OpenCode sessions. Other members are not named here because this agent was not given their names or IDs.

## What the final report still needs from the team

- Legal names and student numbers.
- One reflection of 300–500 words from each member, written by that member.
- Relative contribution weights against the team mean, with the hours or story points behind them.
- The defect trend and the review findings once more than one round has a human verdict. `docs/review-memo.md` is pending. It is not an approval.
- The page count. Padding this draft to 15 pages would not meet D6.

Until those are filled in, do not submit this file as the finished report.
