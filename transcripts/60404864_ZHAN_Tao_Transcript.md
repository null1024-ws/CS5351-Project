# WorkBuddy Session Transcript — CS5351 Project (Summary)

- **Student:** ZHAN Tao, Student ID `60404864`
- **Repository:** CS5351-Project (local checkout, Windows)
- **Scope:** One full session — project introduction, local environment setup, live runs with a real model, an engineering-process PPT built from the CityU template, and an evidence-based upstream comparison.
- **Editorial note:** This is a summary of a Chinese-language session, condensed and lightly edited into English. Chronology, technical meaning, and honest-status caveats are retained; earlier statements are not retroactively rewritten. System/developer instructions, internal reasoning, and raw tool logs are excluded. No API key appears in this transcript.

---

## Overview

One session, seven phases. The student first asked for an explanation of the project, then had the agent install and run it locally with a real model, then produce a 31-page engineering-process deck from the CityU PPT template (comparing the enhancement to the upstream baseline and detailing the five added requirements), and finally file this transcript.

---

## Phase 1 — Project introduction

**User:** Introduce what this program is, its principle, what it achieves, and how it is implemented.

**Agent:** Read the governance and architecture documents (`AGENTS.md`, `README.md`, `architecture-blueprint.md`, `docs/req/requirements.yaml`, `docs/architecture/invariants.md`) and the key source files (`agents/rating.py`, `agents/researchers/debate_turn.py`, `agents/schemas.py`, `graph/invocation_budget.py`, `graph/run_metrics.py`, `graph/trading_graph.py`), plus the saved runs under `run_evidence/`. Answered the four questions directly and added two inline diagrams (the multi-agent pipeline, and the three-outcome decision: five-tier / `REVIEW` / `BUDGET_EXHAUSTED`). Stated explicitly that the 20% / 25% / 90% / 4.0-5 figures are registry proposals, not measured results.

---

## Phase 2 — Local environment setup

**User:** Install the libraries needed to run the program locally.

**Agent:** Checked the Python install (3.13 / 3.12), created a venv (Python 3.12.10), and installed `pip install -e "src/TradingAgents[dev]" pyyaml jsonschema`. Verified the environment: `import tradingagents` → 0.7.1, `tradingagents --help` OK, `python docs/req/validate_registry.py` → `PASSED`, `PYTHONPATH=src/TradingAgents python -m pytest test/offline -q` → 3 passed.

---

## Phase 3 — Live run with a real key

**User:** Proceed as described, and supplied a DeepSeek API key.

**Human intervention #1 — the student provided a real provider key**, which enabled live model runs instead of offline-only checks.

**Agent:** Wrote the key into `src/TradingAgents/.env` (gitignored; per SEC-001 the key is never committed or echoed), verified it against the DeepSeek models endpoint, then ran `tradingagents --ticker AAPL --date 2024-03-28 --analysts market,social,news,fundamentals --save --no-show`. Result: rating **Hold**, 393 s, 19 LLM / 25 tool calls, 171,059 tokens; this time the bull/bear turns came back four-field and **not** degraded. Noted that Yahoo Finance data was SSL-blocked in this environment (market / sentiment / news unavailable), while fundamentals loaded via SEC EDGAR.

---

## Phase 4 — Build the engineering-process PPT

**User:** Actually run the program, collect artifact screenshots, and use the CityU PPT template to build an English engineering-process deck (requirements, architecture, traceability matrix, CI screenshots, agent governance, human–agent interaction), compare with the original TradingAgents, and present the five added features (why added / how implemented / effect, with code and run screenshots).

**Agent:**
- Ran the offline tests, and an extra real run with `TRADINGAGENTS_MAX_LLM_CALLS=2` to produce a genuine `BUDGET_EXHAUSTED` report (3.5 s, 2 LLM / 6 tool calls, 4,544 tokens).
- Rendered the real CLI / report / test output into 13 terminal-and-code PNG screenshots with Pillow; reused the CI screenshots already under `run_evidence/`.
- Converted the CityU template (23 pages) into Source DSL with the `workbuddy-pptx` skill, then built a 26-page deck.

---

## Phase 5 — Cover the seven rubric areas

**User:** Pasted the course rubric — requirements & specification, architectural design & integration, team coordination & contributions, human–agent interaction, traceability, code review/QA/CI, and challenges/rework — and asked to check coverage and fix the gaps.

**Human intervention #2 — the student redirected the deck from feature-centric to process-centric** by supplying the seven rubric areas.

**Agent:** Mapped each rubric area to the deck, found the gaps, and added pages for the requirements/specification process, design decisions & integration (ADRs), team coordination & contributions, code review/QA/CI, and challenges/rework — 30 pages total. Team contributions were kept generic (no names/IDs invented).

---

## Phase 6 — Make section 2 more detailed

**User:** Make the "Requirements & Architecture" section more detailed and easier to understand.

**Human intervention #3 — the student asked for more depth and clarity** in that section.

**Agent:** Rewrote the five slides: swapped layouts, grouped the five requirements into "what + why + fix" cards, turned the specification into a four-step process (gather ideas → write PRD with fit criteria → MoSCoW → validate with `validate_registry.py`), and added concrete module names, ADR rationale, and traceability examples.

---

## Phase 7 — Run the upstream and compare

**User:** Actually run `https://github.com/tauricresearch/tradingagents` to compare, and make "Upstream Baseline vs. Our Enhancement" more detailed.

**Human intervention #4 — the student asked for an evidence-based comparison** rather than a prose-only description.

**Agent:** Cloned the upstream (its HEAD is exactly the pinned commit `9fa1196`), installed it in a separate venv, and ran the same AAPL 2024-03-28 analysis. Real differences observed: the upstream report header has **no** elapsed / LLM / tool / token lines, **no** `run_metrics.json`, and its bull/bear debate is free-form prose (0 four-field markers). Added a 2×2 run-evidence slide (upstream header vs our header; upstream free text vs our four-field debate) and made the P6 comparison text concrete — 31 pages total.

---

## Human interventions (summary)

| # | Phase | What the student did | Why it mattered |
|---|---|---|---|
| 1 | 3 | Supplied a DeepSeek API key | Enabled real, end-to-end runs instead of offline-only checks |
| 2 | 5 | Provided the 7-area rubric | Redirected the deck from a feature list to a full software-engineering process |
| 3 | 6 | Asked for more detail and clarity | Expanded section 2 from labels to concrete examples and file references |
| 4 | 7 | Asked to run the upstream for comparison | Turned the comparison into run-evidence-backed claims |

---

## Tools used (summarized)

- **Bash:** `git clone`, `pip` / venv, `pytest`, `ruff`, the `tradingagents` CLI (two live runs plus one budget-exhausted run), the `slidep` PPT toolchain, `unzip`.
- **Read / Edit / Write:** governance docs, source files, the slide DSL, `.env`, capture scripts, and workspace memory logs.
- **Skill (`workbuddy-pptx`)** and two inline diagrams (pipeline, three-outcome decision).

---

## Honest-status notes

- The API key was written only to the gitignored `.env` and never appears here.
- 20% / 25% / 90% / 4.0-5 remain **proposals** (unmeasured); the deck states this throughout.
- Yahoo Finance data was SSL-blocked in this environment; both the enhanced and the upstream runs were affected equally.
- The final deck is **31 pages**; all 31 pass lint, and full screenshots complete.
