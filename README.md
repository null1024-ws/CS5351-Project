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

The tree follows the project-directory figure on page 5 of `reference/project-intro.pdf`. The shape is that figure. Each name below is a path that exists in this repository.

```text
CS5351-Project/
├── README.md ← project intro
├── AGENTS.md ← coding-agent governance (D3)
├── architecture-blueprint.md ← master constraint document (D2.1)
├── Prompt.md ← static startup prompt (D9)
├── Report.md ← process report + student reflections (D6)
├── docs/
│   ├── req/
│   │   ├── requirements.yaml ← machine-readable PRD (D1)
│   │   └── req-schema.json ← CI validation schema (D1)
│   ├── architecture/ ← 11 artifact types (D2)
│   │   ├── adr/
│   │   │   ├── 001-source-layout.md
│   │   │   ├── 002-source-under-src.md
│   │   │   └── 003-remove-opencode.md
│   │   ├── invariants.md
│   │   ├── trace-matrix.md
│   │   ├── memory-design.md
│   │   ├── option-ledger.md
│   │   ├── permission-model.md
│   │   ├── evaluation-logbook.md
│   │   ├── risk-list.md
│   │   ├── evaluation-table.md
│   │   └── runtime-policy-catalog.md
│   ├── code-governance/ ← (D3, D4)
│   │   ├── structural-constraints.md
│   │   ├── verification-constraints.md
│   │   └── mcp-tool-manifest.md
│   ├── ai-use-log.yaml ← (D1)
│   ├── review-memo.md ← review records (D4)
│   ├── debt-register.md ← (D4)
│   └── bug-diary.md ← (D4)
├── .agent/
│   └── rules.md ← project covenant (D3)
├── .github/workflows/
│   └── ci.yml ← blocking gates (D4/D7)
├── prompts/
│   ├── prompt_v1.0.yaml ← versioned runtime prompts
│   └── prompt_v1.1.yaml
├── src/ ← full source (D8)
│   └── TradingAgents/
├── test/
│   ├── offline/ ← deterministic tests (D4/D8)
│   │   └── test_discussion_and_budget.py
│   └── live/ ← API-dependent tests
│       └── test_paired_runs.py
├── transcripts/
│   ├── 60216681-Shen-Wang.md
│   ├── 61151880-liuwei-fu.md
│   ├── opencode-60731980-Heqing-LIANG-20261120.md
│   ├── opencode-60731980-Heqing-LIANG-20261120-raw.json
│   └── README.md
└── AGENT_LOG.md ← edit log
```

The slide draws `.opencode/` next to `.agent/`. This repository does not contain that directory. The record is `docs/architecture/adr/003-remove-opencode.md`, and the covenant on disk is `.agent/rules.md`. The slide draws `src/` as the full source. The pin in this repository is `src/TradingAgents/`. The course workflow is `.github/workflows/ci.yml`. The copy at `src/TradingAgents/.github/workflows/ci.yml` is the upstream pin and does not run for this repository.

Other paths on main that the slide does not draw: `development-plan.md`, `reference/` (`reference/README.md`, `reference/project-intro.pdf`, `reference/CS5351-2026-2027-project.pdf`, `reference/2412.20138v7.pdf`), `docs/baseline/evaluation-protocol.md`, `docs/baseline/inventory.md`, `docs/req/change-rule.md`, `docs/req/validate_registry.py`, `.github/check_course_gates.py`, and `run_evidence/`.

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
| `.agent/rules.md` | Project covenant. ADR 003 removed the unused `.opencode/` directory |
| `.github/workflows/ci.yml` | Course CI. The copy inside `src/TradingAgents/.github/` is the upstream pin and does not run for this repository |
| `prompts/prompt_v1.0.yaml`, `prompts/prompt_v1.1.yaml` | Debate prompt versions |
| `src/TradingAgents/` | Full application source and the pin's own tests |
| `test/offline/` | Course checks that do not call a model provider |
| `test/live/` | Credentialed paired runs. Skipped unless a person opts in |
| `transcripts/` | Placeholder only. Student transcripts are not invented here |
| `reference/` | Course PDFs and the paper |
| `development-plan.md` | Staged plan |
| `AGENT_LOG.md` | Who directed which agent, when, the prompt, and the work |

## How to run an analysis

A run researches one ticker as of one trade date and writes a simulated decision. It sends no live order. The steps below are how a teammate repeats that kind of run. They do not record the course latency, token, or quality figures. Those stay the proposals in `docs/req/requirements.yaml` until the ten paired runs in `docs/baseline/evaluation-protocol.md` are executed and written up.

The pin's own manual is `src/TradingAgents/README.md`. It covers the same CLI, Docker, the Python API, and backtests. Course work uses the install in this section, from this repository, on pin `9fa1196fffbcfd9de5146d2dd2869df84ab99838`.

### Clone and install

Use Python 3.11 or newer.

```bash
git clone https://github.com/null1024-ws/CS5351-Project.git
cd CS5351-Project
python -m venv .venv
source .venv/bin/activate
python -m pip install -e "src/TradingAgents"
```

On Windows, activate with `.venv\Scripts\activate`. The editable install registers the `tradingagents` command. Install from the course root with that path. Do not point course runs at a separate clone of `TauricResearch/TradingAgents`.

The test commands later in this file also need the dev extra (`pytest`, `ruff`) and the registry checker:

```bash
python -m pip install -e "src/TradingAgents[dev]"
python -m pip install pyyaml jsonschema
```

### Where to put a provider key

Put the key in the shell environment, or in `src/TradingAgents/.env`. Leave the key out of git. The course submission excludes API keys. This README uses placeholders only.

A variable you export is kept. The package loads a `.env` file with `find_dotenv(usecwd=True)` and does not override a variable that is already set. The search starts at the current working directory and walks upward. It does not look inside child directories. Two consequences:

- `src/TradingAgents/.env` is read when you start `tradingagents` from `src/TradingAgents` or from a directory under it. Copy `src/TradingAgents/.env.example` to that path and fill in the key you use. `src/TradingAgents/.gitignore` already ignores `.env` and `.env.enterprise`.
- A start from the course root reads a `.env` in the course root, when one exists. The root `.gitignore` does not list `.env`. Do not `git add` it.

If the interactive CLI asks you to paste a key, it writes that key into the `.env` found by the same walk, or into `./.env` in the current directory when none exists. Paste a key while the working directory is `src/TradingAgents`, or export the variable yourself.

Saved reports record an allowlist of run settings. That allowlist omits API keys, credential-bearing URLs, and home-directory paths.

### Interactive CLI

From the activated environment:

```bash
tradingagents
```

The prompts ask for the ticker, the analysis date (`YYYY-MM-DD`), the output language, the analysts, the research depth, the provider, and the two models. Enter accepts the previous run's answer. The provider, model, language, and round-count variables in the table below skip their questions when they are set.

Analysts are `market`, `social` (the sentiment analyst), `news`, and `fundamentals`. Research depth is 1, 3, or 5. That number is both the bull/bear debate rounds and the risk-discussion rounds, unless `TRADINGAGENTS_MAX_DEBATE_ROUNDS` and `TRADINGAGENTS_MAX_RISK_ROUNDS` are set.

The quick model serves the analysts, the bull and bear researchers, the risk debaters, and the trader. The deep model serves the research manager and the portfolio manager. Set both model ids for the provider you chose. If only one of `TRADINGAGENTS_QUICK_THINK_LLM` and `TRADINGAGENTS_DEEP_THINK_LLM` is set, the unset one stays the package default, which is an OpenAI model id.

Provider ids and model ids are the catalog in `src/TradingAgents/tradingagents/llm_clients/model_catalog.py`. Key variable names are in `src/TradingAgents/.env.example` and `src/TradingAgents/tradingagents/llm_clients/api_key_env.py`. At the end the CLI asks whether to save the report and whether to print it.

### Flags for a run that asks nothing

Each flag answers one question. With no terminal, a missing answer stops the run before any model call and names the flag or variable to set. `tradingagents --help` lists the flags.

| Flag | What it answers |
|---|---|
| `--ticker` | Ticker, for example `AAPL` or `0700.HK` |
| `--date` | Analysis date, `YYYY-MM-DD` |
| `--analysts` | Comma-separated analysts: `market,social,news,fundamentals` |
| `--save` / `--no-save` | Write the report under the results directory |
| `--show` / `--no-show` | Print the full report at the end |
| `--html` / `--no-html` | Also write `complete_report.html`. A flagged save includes the page unless you pass `--no-html` |
| `--checkpoint` / `--no-checkpoint` | Resume from the last saved graph step |
| `--clear-checkpoints` | Delete saved checkpoints before the run |
| `--portfolio PATH` | JSON file of cash and holdings for this analysis |

These variables answer the remaining questions:

| Variable | What it sets |
|---|---|
| `TRADINGAGENTS_LLM_PROVIDER` | Provider id, for example `deepseek` or `openai` |
| `TRADINGAGENTS_QUICK_THINK_LLM` | Quick model id |
| `TRADINGAGENTS_DEEP_THINK_LLM` | Deep model id |
| `TRADINGAGENTS_OUTPUT_LANGUAGE` | Report language, for example `English` |
| `TRADINGAGENTS_MAX_DEBATE_ROUNDS` | Bull/bear rounds. Set this together with the next variable to skip the depth question |
| `TRADINGAGENTS_MAX_RISK_ROUNDS` | Risk-discussion rounds |

### DeepSeek

DeepSeek is provider id `deepseek`. The key variable is `DEEPSEEK_API_KEY`. The catalog's quick model is `deepseek-flash`. The catalog's deep model is `deepseek-v4-pro`. A hosted DeepSeek run uses `https://api.deepseek.com`. The catalog comment records that the older aliases `deepseek-chat` and `deepseek-reasoner` are deprecated and now map to V4 Flash. Use the two ids above.

From the course root, with the virtual environment active, export the key and the run settings, then start one analysis. Replace the placeholder. Do not commit the value.

```bash
export DEEPSEEK_API_KEY="paste-your-key-here"
export TRADINGAGENTS_LLM_PROVIDER=deepseek
export TRADINGAGENTS_QUICK_THINK_LLM=deepseek-flash
export TRADINGAGENTS_DEEP_THINK_LLM=deepseek-v4-pro
export TRADINGAGENTS_OUTPUT_LANGUAGE=English
export TRADINGAGENTS_MAX_DEBATE_ROUNDS=1
export TRADINGAGENTS_MAX_RISK_ROUNDS=1
tradingagents --ticker AAPL --date 2024-03-28 \
  --analysts market,social,news,fundamentals --save --no-show
```

The same values can live in `src/TradingAgents/.env`. Copy `src/TradingAgents/.env.example` to `src/TradingAgents/.env`, set the lines below, and start `tradingagents` from `src/TradingAgents` so the file is on the upward search:

```text
DEEPSEEK_API_KEY=paste-your-key-here
TRADINGAGENTS_LLM_PROVIDER=deepseek
TRADINGAGENTS_QUICK_THINK_LLM=deepseek-flash
TRADINGAGENTS_DEEP_THINK_LLM=deepseek-v4-pro
TRADINGAGENTS_OUTPUT_LANGUAGE=English
TRADINGAGENTS_MAX_DEBATE_ROUNDS=1
TRADINGAGENTS_MAX_RISK_ROUNDS=1
```

The command above is one simulated AAPL analysis for 2024-03-28. It is one research run. It is not the ten paired course measurements.

### Another provider: OpenAI, the course protocol pair

Other providers in the catalog use the same shape: that provider's key, `TRADINGAGENTS_LLM_PROVIDER` set to its id, and both model ids taken from `model_catalog.py`. OpenAI is the pair the evaluation protocol names for the ten AAPL 2024-03-28 runs. Those ten pairs have not been executed in this repository.

```bash
export OPENAI_API_KEY="paste-your-key-here"
export TRADINGAGENTS_LLM_PROVIDER=openai
export TRADINGAGENTS_QUICK_THINK_LLM=gpt-6-luna
export TRADINGAGENTS_DEEP_THINK_LLM=gpt-6-sol
export TRADINGAGENTS_OUTPUT_LANGUAGE=English
export TRADINGAGENTS_MAX_DEBATE_ROUNDS=1
export TRADINGAGENTS_MAX_RISK_ROUNDS=1
tradingagents --ticker AAPL --date 2024-03-28 \
  --analysts market,social,news,fundamentals --save --no-show
```

`gpt-6-luna` is the quick model and `gpt-6-sol` is the deep model. They are this pin's defaults. They are the models for the course paired runs. They are separate from the 2024 paper's published stack (`o1-preview`, `gpt-4o`, `gpt-4o-mini`). The protocol asks for ten repeats on each side of one comparison, with the same models, analysts (`market`, `social`, `news`, `fundamentals`), one debate round, and one risk round on both sides. One command is a single run of that case. It does not measure the 20% latency proposal or the 25% token proposal.

Prices and headlines for a normal stock run come from Yahoo Finance and do not need the LLM key. US filings come from SEC EDGAR, which asks for a contact address in `SEC_EDGAR_USER_AGENT`. `FRED_API_KEY` is optional and supplies the macro vendor.

### What the five added requirements do in a run

These five are the additions beyond the pinned baseline. The percentages and the 4.0/5 score below are registry proposals. This repository has not measured them.

**FR-004, structured discussion.** Each bull speech and each bear speech is written as four labeled parts: Stance, Evidence, Counterargument, and Uncertainty. The research manager's plan has a Recommendation and a Rationale. You read them in the research section of the saved report. A speech that falls back to free text is marked `Structured output: degraded`. A labeled part with no text does not count as a complete structured turn. The 90% line in the registry is a proposal about cited claims. It is unmeasured here.

**NFR-QUAL-001, discussion quality.** The same labeled parts are the structural check that a discussion is complete and that both sides spoke. The check reads the text of the run. The human blind review is still open. The 90% structural rate and the 4.0/5 human score are unmeasured.

**NFR-PERF-001, wall-clock time.** The saved report header includes `Elapsed seconds` for that one run. The course comparison is the 95th percentile of end-to-end time across ten paired AAPL 2024-03-28 runs, with the same settings on both sides. Those runs have not been executed. The 20% figure is the registry proposal.

**NFR-COST-001, tokens.** The same header records provider usage. When every model call returns usage, the header lists input, output, and total tokens. When only some calls return usage, the header says the known numbers are a partial subtotal and are not a complete run total. When no call returns usage, the header says `Tokens: unavailable`. A missing usage field is left unavailable. It is not stored as zero. The 25% figure is the registry proposal. No live token baseline has been measured.

**FR-009, call ceiling.** Each analysis stops before the next LLM call or tool call once it reaches 96 LLM calls or 160 tool calls. The decision is then `BUDGET_EXHAUSTED`. The report names which budget was exhausted, states that the outcome is not a Buy, Hold, or Sell, and states that it is separate from `REVIEW`. `REVIEW` is the outcome for an unreadable rating. `TRADINGAGENTS_MAX_LLM_CALLS=0` or `TRADINGAGENTS_MAX_TOOL_CALLS=0` leaves that side uncapped. The ceilings are provisional configuration. They sit above the paper's observed call counts so a normal analysis is not cut off by those observations. They are not a measured optimum.

### Where the reports go

The default results directory is `~/.tradingagents/logs`. Set `TRADINGAGENTS_RESULTS_DIR` to use another directory.

During every CLI run, the process writes a message and tool log, and the section text it has so far, under:

```text
~/.tradingagents/logs/<TICKER>/<analysis-date>/
```

That folder holds `message_tool.log` and a `reports/` directory of section files such as `market_report.md`.

When you save, at the prompt or with `--save`, the report you keep is a second tree:

```text
~/.tradingagents/logs/reports/<TICKER>_<YYYYMMDD_HHMMSS>/
```

That tree holds `complete_report.md`, `complete_report.html` (unless you declined the page), the section files under `1_analysts/`, `2_research/`, `3_trading/`, `4_risk/`, and `5_portfolio/`, and `run_metrics.json` when the run recorded metrics. The header of `complete_report.md` includes the ticker, the analysis date, the rating, the models, the analysts, the debate rounds, elapsed seconds, call counts, and the token status. It omits the API key.

A completed decision is also appended to `~/.tradingagents/memory/trading_memory.md`. Override that path with `TRADINGAGENTS_MEMORY_LOG_PATH`. A `BUDGET_EXHAUSTED` stop is left out of that memory log. With `--checkpoint`, step state is kept at `~/.tradingagents/cache/checkpoints/<TICKER>.db`. `TRADINGAGENTS_CACHE_DIR` changes the cache directory that holds `checkpoints/`.

## How to run the tests

The commands in this section check the tree. They are separate from the analysis CLI above.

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
| Safety path | Rating parse, call ceiling, and invariants stay reviewed | `rating.py`, `invocation_budget.py`, the budget branch, `invariants.md` | The diff must also touch `docs/architecture/adr/`. A person still has to review it |

`BUDGET_EXHAUSTED` and `REVIEW` stay distinct. A live 20% or 25% claim is out of CI until `docs/baseline/evaluation-protocol.md` has the ten paired samples.
