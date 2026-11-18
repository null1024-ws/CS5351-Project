# CS5351-Project

Secondary development of [TradingAgents](https://github.com/TauricResearch/TradingAgents) for CS5351 at City University of Hong Kong. The course repository is [https://github.com/null1024-ws/CS5351-Project](https://github.com/null1024-ws/CS5351-Project).

The system researches one ticker as of a trade date and writes a simulated decision. It does not send a live order. A group of five adds five requirements beyond the pinned baseline: a structured bull/bear discussion (FR-004), a structural and human quality bar (NFR-QUAL-001), a wall-clock comparison (NFR-PERF-001), a token comparison (NFR-COST-001), and a per-run ceiling on LLM and tool calls (FR-009). The figures 20%, 25%, 90%, and 4.0/5 are proposals in `docs/req/requirements.yaml`. They are not instructor-set numbers, and this repository does not claim they have been measured.

## Architecture

The pinned application is one graph. Analysts collect market, sentiment, news, and fundamentals reports. Bull and bear researchers debate for a configured number of rounds. A research manager writes the plan, a trader proposes Buy, Hold, or Sell, three risk perspectives review it, and a portfolio manager writes the decision. Memory stores settled lessons. Reports are Markdown and HTML.

Deterministic code, not the model, decides the trade-date check, the call ceiling, whether a debate turn counts as structured, the rating parse, and credential redaction. An unreadable rating becomes `REVIEW` and is never rewritten as Hold (INV-002). When the call ceiling is hit, the run stops before the next call and records `BUDGET_EXHAUSTED`. That stop names the budget and is not `REVIEW`. Missing token usage is recorded as `unavailable`, not as zero.

The master constraints are `architecture-blueprint.md`. Other architecture files are under `docs/architecture/`. There is one blueprint. `AGENTS.md` is the coding-agent entry. `Prompt.md` tells the agent to plan and to wait for a person before new code.

## Where the code comes from

Upstream pin `9fa1196fffbcfd9de5146d2dd2869df84ab99838` is vendored as ordinary files under `src/TradingAgents/`. ADR 001 records why it is not a submodule pointer. ADR 002 records why the tree sits at `src/TradingAgents/` rather than at the repository root: the course tree asks for `src/`, and the pin's tests import a sibling `tradingagents` package, so the package root was not flattened. Do not push course commits to `TauricResearch/TradingAgents`.

## Repository layout

The tree follows project-introduction page 5 and requirement-sheet section 5.

| Path | What it is |
|---|---|
| `README.md` | This file |
| `AGENTS.md` | Coding-agent entry (D3) |
| `architecture-blueprint.md` | Master architecture constraints (D2) |
| `Prompt.md` | Static startup prompt (D9) |
| `Report.md` | Process report. The graded 15-page report is not filled in yet |
| `docs/req/requirements.yaml` | Requirement registry, with `req-schema.json` |
| `docs/architecture/` | ADRs, invariants, trace matrix, memory, permissions, policies, evaluation table, and the three optional logs |
| `docs/code-governance/` | Structural rules, verification rules, MCP tool manifest |
| `docs/ai-use-log.yaml` | Course AI-use log |
| `docs/review-memo.md`, `docs/debt-register.md`, `docs/bug-diary.md` | Quality records |
| `.opencode/permissions.jsonc`, `.opencode/rules.md` | Path allow-list. `rules.md` is human-only after this initial copy |
| `.agent/rules.md` | Project covenant |
| `.github/workflows/ci.yml` | Course CI. The copy inside `src/TradingAgents/.github/` is the upstream pin and does not run for this repository |
| `prompts/prompt_v1.0.yaml`, `prompts/prompt_v1.1.yaml` | Debate prompt versions |
| `src/TradingAgents/` | Full application source and the pin's own tests |
| `test/offline/` | Course checks that do not call a model provider |
| `test/live/` | Credentialed paired runs. Skipped unless a person opts in |
| `transcripts/` | Placeholder only. Student transcripts are not invented here |
| `reference/` | Course PDFs and the paper |
| `development-plan.md` | Staged plan |
| `AGENT_LOG.md` | Who directed which agent, when, the prompt, and the work |

## How to run the tests

Use Python 3.11 or newer. The commands below were run with Python 3.12. From the repository root:

```bash
python -m pip install -e "src/TradingAgents[dev]"
python -m pip install pyyaml jsonschema
```

Offline course checks, no provider and no key:

```bash
python -m pytest test/offline -q
```

Live paired runs. This does not call a provider. It stays skipped unless you set `TRADINGAGENTS_LIVE=1` on a machine where you intend to record the protocol in `docs/baseline/evaluation-protocol.md`. The ten AAPL runs have not been executed in this repository.

```bash
python -m pytest test/live -q
```

Full suite: the pin's unit tests and ruff, the registry check, the course offline tests, and the live file (it skips). Integration tests that need a live provider stay deselected by the pin's pytest options.

```bash
python docs/req/validate_registry.py
python -m pytest test/offline test/live -q
(cd src/TradingAgents && python -m pytest -q && python -m ruff check .)
```

## Blocking gates

These are the checks a pull request is expected to pass. `.github/workflows/ci.yml` runs the ones a workflow can run. It does not enable GitHub branch protection. The repository owner turns that on so a failing check cannot merge, and so a safety-path change needs a human review. This file does not claim that protection is already on.

| Gate | What it is for | What triggers it | What CI does |
|---|---|---|---|
| Test approval | New tests are named before the code they check | Any change under `src/`, `prompts/`, or `test/` | Does not invent an approval. `docs/review-memo.md` records the pending human verdict |
| Static analysis | The pin stays lint-clean | `src/TradingAgents/` | `ruff check .` inside that directory. The pin does not ship a separate type-check job |
| Schema | The registry still matches `req-schema.json` | Every pull request | `docs/req/validate_registry.py` |
| Semantic evaluation | A prompt or schema change still produces a structured discussion | `prompts/`, `debate_turn.py`, or `schemas.py` | The offline structural tests run. CI does not fail an unmeasured 90% or 4.0/5 |
| Regression | Earlier behavior still passes | Every pull request | Pin unit suite on Python 3.12, plus `test/offline` |
| AI-use log | A code or prompt change has a course log entry | `src/`, `prompts/`, or `test/` | The workflow fails if `docs/ai-use-log.yaml` is not in the same diff |
| Safety path | Rating parse, call ceiling, and invariants stay reviewed | `rating.py`, `invocation_budget.py`, the budget branch, `invariants.md`, `.opencode/permissions.jsonc` | The diff must also touch `docs/architecture/adr/`. A person still has to review it |

`BUDGET_EXHAUSTED` and `REVIEW` stay distinct. A live 20% or 25% claim is out of CI until `docs/baseline/evaluation-protocol.md` has the ten paired samples.
