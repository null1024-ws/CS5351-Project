# Agent activity log

Shared record for the CS5351 group. One entry is one prompt and the work done for it.

This file shows human–agent collaboration: who directed the work, which agent ran, what was asked, and what was actually done. It supports traceability and agent governance. It does not replace the course AI-use log at `docs/ai-use-log.yaml`, which the blocking gates will require once code or prompts change.

Times are Asia/Shanghai (CST, UTC+8).

## How to add an entry

Append a new entry at the bottom. Do this in the same session as the work, not at the end of the project. Leave earlier entries as they were, unless you are filling a field that was unknown and is now known from the repository history.

1. Take the time in Shanghai:

   ```bash
   TZ=Asia/Shanghai date '+%Y-%m-%d %H:%M %Z'
   ```

2. Copy the heading and the fields below. The heading carries the time. The fields are Who, Agent, Prompt, and Work. Keep those names so later entries stay comparable.

3. Write the prompt as a faithful summary. Keep the constraints and the requirements in the request. Do not shorten them away.

4. Under **Work**, list what was done, the files created or renamed, and anything left unfinished. If the result differs from the prompt, say so.

5. If the session changes product code or prompts, also update `docs/ai-use-log.yaml` once that file exists. A pull request that changes code or prompts without the course AI-use log is a blocking-gate failure.

```markdown
## YYYY-MM-DD HH:MM CST

- **Who:** Name of the person who gave the prompt.
- **Agent:** Which agent ran (product and kind of session).
- **Prompt:** Faithful summary of the request.
- **Work:**
  - What was done.
```

## 2026-11-17 19:57 CST

- **Who:** Shen Wang.
- **Agent:** Cursor Agent. The reference-folder commit is authored by Cursor Agent (`cursoragent@cursor.com`).
- **Prompt:** Before development, set up a place for reference files the group will upload by hand (requirements PDF, the original TradingAgents GitHub project and its published papers, and similar material). Also keep a file that records every prompt received and the work carried out, with the exact time, because agent control is part of the assessment and several people share this repository. The code base to extend is https://github.com/tauricresearch/tradingagents.
- **Work:**
  - Created `reference/` for those uploads, with `reference/README.md` describing what belongs there.
  - Created this log, `AGENT_LOG.md`.

## 2026-11-17 19:59 CST

- **Who:** Shen Wang.
- **Agent:** Cursor Agent. The PDF-copy commit is authored by Cursor Agent (`cursoragent@cursor.com`).
- **Prompt:** Put these uploaded files into the reference folder: `2412.20138v7.pdf`, `CS5351-2026-2027-project.pdf`, `project-intro.pdf`.
- **Work:**
  - Copied the three PDFs into `reference/` under those names.

## 2026-11-18 12:43 CST

- **Who:** Shen Wang.
- **Agent:** Cursor agent, used by Shen Wang. This session reviewed and revised documents. It did not implement product code and it did not commit or push.
- **Prompt:** After pulling teammates' latest code, fully understand the teammate's development document. Cross-check the requirement PDFs in `reference/`. Verify that a group of five has five added functional or non-functional requirements. Rename document names that are Chinese or that use KF as a stand-in for the Chinese word for development. Review, revise, and translate the development documentation into English. Extend this agent log so it records who used which agent, when, the prompt, and the work, and explain to other developers how to append entries. Keep human–agent collaboration, software-engineering thinking, code traceability, and agent governance in view: original software-engineering thinking, traceability, and agent governance. The process should show human–agent interaction, complexity management, and bug fixing as part of a full lifecycle, not handing the whole project to an agent. Maintain the agent log. Do not commit or push. Do not invent a requirement the documents do not support.
- **Work:**
  - Read `kf.md`, `docs/req/requirements.yaml`, `reference/CS5351-2026-2027-project.pdf`, `reference/project-intro.pdf`, `reference/2412.20138v7.pdf`, this log, and `README.md`. Checked the cited baseline paths against submodule commit `9fa1196fffbcfd9de5146d2dd2869df84ab99838`.
  - The five-requirement rule is not met. Four proposed additions are in the draft registry (FR-004, NFR-QUAL-001, NFR-PERF-001, NFR-COST-001). A fifth added requirement is missing. FR-007 is baseline reporting plus proposed metrics for the same efficiency theme, so it was not counted as that fifth item. The gap is stated in the English plan. No fifth requirement was invented.
  - Renamed `kf.md` to `development-plan.md` and rewrote it in English, keeping the staged plan and adding the course obligations the Chinese draft omitted (OpenCode with no hand-editing of generated code, the ADR layered-context and token-budget contents, human-only `.opencode/rules.md`, the full regression gate, five transcript paths, and the demo rule that a new business requirement is not by itself an original software-engineering idea).
  - Left `docs/req/requirements.yaml` in Chinese. It is the draft registry, not the development-steps document. Translating it here would risk changing requirement wording.
  - Pointed `README.md` at `development-plan.md` and at this log's fields.
  - Rewrote this log with the two existing entries, the fields above, and this section on how to append an entry.

## 2026-11-18 12:50 CST

- **Who:** Shen Wang.
- **Agent:** Cursor agent, used by Shen Wang.
- **Prompt:** Asked whether `requirements.yaml` was updated to English and whether five added requirements were met, and asked to print the requirements that were added. Translate `/workspace/docs/req/requirements.yaml` into English. Keep IDs, statuses, and meaning. Do not add a fifth functional or non-functional requirement and do not change the four proposals into confirmed requirements. Append an agent-log entry. Do not commit.
- **Work:**
  - Translated `/workspace/docs/req/requirements.yaml` into English. IDs, priorities, types, source references, and statuses are unchanged. `language` is now `en` because the text is English. The PRD status remains `draft`.
  - Five added requirements are still not met. Only four proposals exist, and no fifth was added. They remain proposals, not confirmed requirements: FR-004 (`proposed_from_course_examples`), NFR-QUAL-001 (`proposed`), NFR-PERF-001 (`proposed_threshold`), and NFR-COST-001 (`proposed_threshold`).
  - Updated the basis line in `/workspace/development-plan.md` so it no longer says the registry is still in Chinese. Did not commit.

## 2026-11-18 12:55 CST

- **Who:** Shen Wang.
- **Agent:** Cursor agent, used by Shen Wang.
- **Prompt:** "That is fine, just add them yourself. As long as you have five functional and non-functional requirements, that will do." Shen Wang explicitly asked the agent to choose and add the fifth functional or non-functional requirement. The existing four proposals stay as they are (FR-004, NFR-QUAL-001, NFR-PERF-001, NFR-COST-001). Do not reclassify baseline items or course rules (INV, GOV, SEC) as the fifth. Mark the new item as proposed by the agent at Shen Wang's request on 2026-11-18, not as a confirmed team decision and not as an instructor-mandated number. Update the requirements registry and the development plan, including gate G0. Do not commit.
- **Work:**
  - Added FR-009, "Per-analysis invocation budget," type `functional_behavior`, status `proposed_by_agent`, to `/workspace/docs/req/requirements.yaml`. Each analysis stops further LLM and tool calls when a configured budget is reached, records the exhaustion, and returns a deterministic degraded result. The four existing proposals and their statuses were left unchanged. No baseline ID and no INV, GOV, or SEC entry was reclassified as the fifth.
  - Updated `/workspace/development-plan.md` so the count section and gate G0 name five added requirements, including FR-009. The count gap is closed. Team confirmation of the five remains open, so unconfirmed items still do not enter coding.
  - Did not commit.

## 2026-11-18 12:59 CST

- **Who:** Shen Wang.
- **Agent:** Cursor agent, used by Shen Wang.
- **Prompt:** Cross-check and review all changes so far so the plan, requirements, modified files, and edit log comply with programme standards and stay strictly relevant to the project requirements. Read the two course PDFs, the TradingAgents paper, the development plan, the requirements registry, this log, and the README. Fix concrete mismatches: wrong counts, course rules mislabeled as added requirements, invented instructor numbers presented as facts, leftover Chinese or KF names, log entries that drop who, agent, time, prompt, or work, or plan text that contradicts the registry. Do not add a sixth requirement. Do not drop FR-009. Do not commit.
- **Work:**
  - Re-read the course PDFs, the paper, `/workspace/development-plan.md`, `/workspace/docs/req/requirements.yaml`, `/workspace/AGENT_LOG.md`, and `/workspace/README.md`. The five added requirements remain FR-004, NFR-QUAL-001, NFR-PERF-001, NFR-COST-001, and FR-009. No sixth requirement was added. FR-009 was kept as `proposed_by_agent`.
  - Corrected plan and registry wording that overstated the course text: N is the rule in the introduction, and five is this team's size; ADD is not expanded by the PDFs; the paper's call counts are observations, not a required cap; the D2 prose, not the tree figure, marks three architecture files optional; SEC-001 is a security rule, not an invariant and not an added requirement; FR-009's degraded result must stay distinguishable from INV-002. The registry header and AQ-01 now match FR-009. The log template now names time, who, agent, prompt, and work. Historical mentions of the old `kf.md` filename were left in place because they record the rename.
  - Did not commit.

## 2026-11-18 13:01 CST

- **Who:** Shen Wang.
- **Agent:** Cursor agent, used by Shen Wang.
- **Prompt:** Confirmed that N is 5 in this project, and that this is correct.
- **Work:** Recorded the confirmation. No document change. The plan and registry already treat five as this team's N, with added requirements FR-004, NFR-QUAL-001, NFR-PERF-001, NFR-COST-001, and FR-009.

## 2026-11-18 13:32 CST

- **Who:** Shen Wang.
- **Agent:** Cursor agent, used by Shen Wang.
- **Prompt:** "You can start implementing this based on the implementation plan. If you're unsure about anything, you can ask me, or refer to the files in the reference directory. Also, remember not to push directly to the main branch; make sure to create a new one."
- **Work:**
  - Read `development-plan.md` and `docs/req/requirements.yaml`. Gate G0 still says an unconfirmed direction does not enter coding, and the five additions are not marked approved. No product code was written for FR-004, NFR-QUAL-001, NFR-PERF-001, NFR-COST-001, or FR-009.
  - On branch `cursor/step1-baseline-and-schema-810e`, in a separate worktree so the shared `main` checkout was not committed: added `docs/baseline/inventory.md` (pin, module map, Must-requirement rows, undecided D8 options), `docs/req/req-schema.json`, `docs/req/validate_registry.py`, and `docs/req/change-rule.md`. The local checker passed. The registry stays `draft`. `proposed_by_agent` is not treated as approval. Gates G1 and G2 are not passed.
  - Left the evaluation set, the ten paired baseline runs, the D8 layout decision, role assignments, and any feature implementation. Those need the questions below.
  - Did not commit or push `main`.

## 2026-11-18 13:50 CST

- **Who:** Shen Wang.
- **Agent:** Cursor agent, used by Shen Wang.
- **Prompt:** The five added requirements are a project-team requirement and must be implemented in the existing TradingAgents repository. Decide roles, the evaluation set, and the D8 source layout using software-engineering practice and the original system. For the evaluation set, follow the original paper so the experimental data is solid. Do not commit or push `main`.
- **Work:**
  - Confirmed the five for implementation in the registry: FR-004, NFR-QUAL-001, NFR-PERF-001, NFR-COST-001, and FR-009. Thresholds stay the registry proposals. No live 20%, 25%, 90%, or 4.0/5 result is claimed. Other members' names and roles stay unassigned. Shen Wang is the directing human; this Cursor agent is the coding agent.
  - Wrote `docs/baseline/evaluation-protocol.md` from the paper: 1 January 2024 through 29 March 2024; Apple, Nvidia, Microsoft, Meta, Google, plus Amazon from Table 1; paired course runs are AAPL on 2024-03-28 (the last US session in the window). Paper models stay the published reference. This pin's `gpt-6-sol` and `gpt-6-luna` are the paired-run defaults and are not renamed into the 2024 models. The ten live pairs were not run.
  - ADR 001 vendors upstream `9fa1196fffbcfd9de5146d2dd2869df84ab99838` into `TradingAgents/` as ordinary files, then the feature commit sits on top. The shared `/workspace` checkout was not modified.
  - Implemented structured bull/bear turns, a per-run LLM and tool ceiling that returns `BUDGET_EXHAUSTED` rather than `REVIEW`, run metrics that mark missing tokens as unavailable, and a prompt change that drops a history copy which only repeats the latest opposing argument. Provisional ceilings are 96 LLM calls and 160 tool calls, above the paper's observed counts. The TradingAgents unit suite passed (1426 passed, 1 skipped).
  - Committed on `cursor/step1-baseline-and-schema-810e` and pushed that branch only. `main` was not updated.

## 2026-11-18 14:13 CST

- **Who:** Shen Wang.
- **Agent:** Cursor agent, used by Shen Wang. The course introduction names OpenCode as the coding agent. This session was Cursor. It is not recorded as an OpenCode session.
- **Prompt:** Read the project introduction PDF in `reference/`. One page describes the project directory organization. Align this repository with that page. Update the README. Follow the standards in the reference folder.
- **Work:**
  - Read `reference/project-intro.pdf` page 5, "Project Directory Organization," and the same tree in `reference/CS5351-2026-2027-project.pdf` section 5, plus the README and blocking-gate rules in that sheet.
  - Moved the vendored pin from `TradingAgents/` to `src/TradingAgents/` so the full source sits under `src/` and the pin's tests stay beside the package. ADR 002 records that choice. ADR 001 now points at it.
  - Added the tree the introduction lists: `README.md`, `AGENTS.md`, `architecture-blueprint.md` (one blueprint, at the root), `Prompt.md`, `Report.md`, `docs/architecture/` (invariants, trace matrix, memory, permissions, runtime policy, evaluation table, and the three optional logs), `docs/code-governance/`, `docs/ai-use-log.yaml`, `docs/review-memo.md`, `docs/debt-register.md`, `docs/bug-diary.md`, `.opencode/permissions.jsonc`, `.opencode/rules.md`, `.agent/rules.md`, root `.github/workflows/ci.yml`, `prompts/prompt_v1.0.yaml`, `prompts/prompt_v1.1.yaml`, `test/live/`, and `transcripts/README.md`.
  - `Report.md` is a draft. It does not invent student names, student numbers, reflections, or contribution weights. `transcripts/` has no fake transcript files. The review memo is pending human review, not an approval. CI does not fail an unmeasured 90% or 4.0/5, and it does not enable branch protection.
  - README now states the purpose, the architecture, the layout, the GitHub URL, how to run offline, live, and full tests, and what each blocking gate is for.
  - After the move, from `src/TradingAgents`: 1426 passed, 1 skipped, 1 deselected, and `ruff check .` passed. From the repository root, `test/offline` passed 3 and `test/live` skipped 1. `docs/req/validate_registry.py` printed PASSED.
  - Left unfilled: the five named transcripts, the graded 15-page report, the ten paired live runs, and repository branch protection. Gates G1, G7, and G9 are not passed.

## 2026-11-19 12:34 CST

- **Who:** Shen Wang.
- **Agent:** Cursor agent.
- **Prompt:** Review https://github.com/null1024-ws/CS5351-Project/pull/2 for whether it can merge into main. Repository https://github.com/null1024-ws/CS5351-Project, base main. Do not merge. Do not push to main. Read the pull request diff, the CI status, and the course constraints already on main: the five added requirements (FR-004, NFR-QUAL-001, NFR-PERF-001, NFR-COST-001, FR-009), the `src/TradingAgents` layout, no live orders, and the `AGENT_LOG.md` format (time Asia/Shanghai, who, agent, prompt, work). Give a merge or do-not-merge verdict with concrete reasons, and name the check if CI is failing. Then append an agent-log entry for this review on a new branch, not on main. Who: Shen Wang. Agent: Cursor agent. Prompt: review PR https://github.com/null1024-ws/CS5351-Project/pull/2 for merge into main, and update the agent log. Time from `TZ=Asia/Shanghai date`. Push only that new branch and open a pull request if the log change is the only commit. Do not commit the log onto the pull request #2 branch unless that is the cleanest way and the product code of that pull request is left unchanged.
- **Work:**
  - Read the pull request #2 diff (head `be4af722a346113ce1240c35dd95aa96e66c55ad`, five files, base `56a18c3e6e9992369a25652b883de9b1d987766d`), the GitHub Actions checks, and the constraints on main. Did not merge. Did not push `main`. Did not change the pull request #2 branch or its product code.
  - Verdict: merge. CI is not failing. On that head, both the push run (44457652923) and the pull-request run (44458494894) completed success for `registry and course gates`, `pin unit suite and ruff`, and `course offline tests`. GitHub reports the pull request mergeable and `mergeable_state` clean. The legacy combined commit status is pending only because no status contexts were posted.
  - The diff does not add a sixth requirement. `docs/req/requirements.yaml` is unchanged, so the five added requirements stay FR-004, NFR-QUAL-001, NFR-PERF-001, NFR-COST-001, and FR-009. FR-007 is the existing baseline reporting requirement, not a new one. Edits stay under `src/TradingAgents/tradingagents/` plus `docs/ai-use-log.yaml` and this log. No live-order path, and the rating parser, the `BUDGET_EXHAUSTED` stop, and the pin identity are untouched. The same diff updates the course AI-use log. No live 20%, 25%, 90%, or 4.0/5 result is claimed.
  - The pull request's own log entry uses Shanghai time, Who, and Agent. The request text and the work sit under Authorization and Changes rather than the template names Prompt and Work. That label drift does not drop the record and is not a failing check.
  - Appended this entry on `cursor/pr2-merge-review-log-dffb`. This commit changes only `AGENT_LOG.md`.
## 2026-11-19 12:19 CST

- **Who:** Current chat user; identity not independently confirmed.
- **Agent:** Codex, operating the user's browser.
- **Authorization:** "把明确能修改 且不会导致修改后运行不了的部分进行优化修改 不要修改整体大方向"; then "修改都放在一个分支里面 你修改完后把分支的链接给我".
- **Branch:** `cursor/metrics-validation-fixes`.
- **Scope and plan:** Maintain FR-004, FR-007, NFR-QUAL-001, NFR-PERF-001 and NFR-COST-001 through local measurement and structural-validation fixes. Preserve public function signatures, numeric token keys, model schemas, prompts, graph routing and dependency direction. Inspect existing `test_added_requirements.py` assertions and browser diffs for compatibility; rely on the repository's existing CI for its recorded results.
- **Changes:**
  - `run_metrics.py`: snapshot usage under the existing lock; label an observation/call-count mismatch `partial`; retain known subtotals; use `ceil` for nearest-rank percentiles; reject empty, unmatched or non-finite/negative metric samples. Time and token sample counts may still differ from each other.
  - `reporting.py`: explicitly display partial token subtotals and observation coverage instead of presenting them as a complete cost.
  - `schemas.py`: require content in each rendered discussion section and the recommendation/rationale; preserve inline bold content, existing schema definitions and valid render output. This remains a structural check, not factual-source verification.
- **Verification limits:** Browser-only changes and diff review; no clone, local test run, new tests or live provider calls. Check GitHub Actions for this branch's actual CI outcome. No live quality or efficiency improvement is claimed. Tool-budget enforcement and broad exception fallback remain separate work requiring execution-path verification.
- **Review:** Pending human review. No merge to `main`.

## 2026-11-19 13:04 CST

- **Who:** Shen Wang.
- **Agent:** Cursor agent.
- **Prompt:** The project already runs successfully on Shen Wang's machine. Update the README in detail so a teammate can run the secondary-development TradingAgents. Comply with the reference documents and the software-engineering guidelines. Work from a new branch off main. Do not push to main. Open a pull request. Document DeepSeek accurately: `DEEPSEEK_API_KEY`, `TRADINGAGENTS_LLM_PROVIDER=deepseek`, quick model `deepseek-flash`, deep model `deepseek-v4-pro`. Document that other providers work, with OpenAI as the course protocol pair (`gpt-6-luna` / `gpt-6-sol`) for the ten paired AAPL 2024-03-28 runs, which have not been executed in the repository. Do not claim that the 20%, 25%, 90%, or 4.0/5 figures have been measured. Cover clone, install from the course root with `python -m pip install -e "src/TradingAgents"` on Python 3.11+, where to put keys (the environment or `src/TradingAgents/.env`, never commit them), the interactive CLI `tradingagents`, non-interactive flags, a DeepSeek example, one other-provider example, what FR-004, NFR-QUAL-001, NFR-PERF-001, NFR-COST-001, and FR-009 do at runtime in user language, offline tests versus live tests, and where reports are saved when the upstream README says so. A run is research and a simulated decision, and it sends no live order. Keep the existing architecture and gate sections accurate. Write in English. Do not paste any real API key. Append this log in the same session. Time from `TZ=Asia/Shanghai date`. Who: Shen Wang. Agent: Cursor agent.
- **Work:**
  - Read `README.md`, `reference/project-intro.pdf`, `reference/CS5351-2026-2027-project.pdf`, `src/TradingAgents/README.md`, `src/TradingAgents/tradingagents/llm_clients/model_catalog.py`, `docs/baseline/evaluation-protocol.md`, and this log. The requirement sheet still asks the README for purpose, architecture, layout, offline, live, and full tests, the GitHub URL, and the blocking-gate design. Those sections stay.
  - Branched `cursor/readme-run-guide-77d5` from `origin/main` at `49cb4f7`. Did not push `main`.
  - Added "How to run an analysis" to `README.md`: clone and the editable install, key placement and the working-directory `.env` search, the interactive CLI, the non-interactive flags, a DeepSeek example, an OpenAI example for the unexecuted ten-pair protocol, what the five added requirements do during a run, and the report, memory-log, and checkpoint paths from the pin. The opening paragraph records Shen Wang's confirmation that a run succeeds on their machine. That confirmation is not a measured 20%, 25%, 90%, or 4.0/5 result. Placeholders stand in for keys.
  - Left the architecture section and the blocking-gate table in place. Added one lead-in sentence to the existing test section. Offline tests still call no provider. The live file still skips unless `TRADINGAGENTS_LIVE=1`, and it still does not call a provider.
  - This session changes `README.md` and `AGENT_LOG.md` only. `src/`, `prompts/`, and `test/` are unchanged, so `docs/ai-use-log.yaml` is unchanged.
  - Opened https://github.com/null1024-ws/CS5351-Project/pull/4 from `cursor/readme-run-guide-77d5` into `main`.

## 2026-11-19 20:30 CST

- **Who:** Shen Wang.
- **Agent:** Cursor agent.
- **Prompt:** Read the transcripts folder instructions; create a file named with student ID 60216681 and name Shen Wang; open a PR to upload the personal agent-interaction transcript. Follow `transcripts/README.md` on main: `transcripts/<student-id>-<student-name>.md`. Do not push to main. Paste the supplied transcript into that file with no polishing, optimisation, refinement, or wording change. Time from `TZ=Asia/Shanghai date`. Who: Shen Wang. Agent: Cursor agent.
- **Work:**
  - Read `transcripts/README.md` on main. The filename rule is `transcripts/<student-id>-<student-name>.md`.
  - Created `transcripts/60216681-Shen-Wang.md`. The file is the supplied seventeen turns, with the wording left as it was given.
  - Did not push `main`. This entry is on `cursor/shen-wang-transcript-4f5f`.
  - Opened https://github.com/null1024-ws/CS5351-Project/pull/5 from `cursor/shen-wang-transcript-4f5f` into `main`.

## 2026-11-19 21:17 CST

- **Who:** The teammate handling the coding side, passing on a request from the person writing the report. This prompt did not state a legal name.
- **Agent:** Cursor agent.
- **Prompt:** The bug diary has one entry. Bring it to 3–5 entries. Each entry must include the symptom, the reproduction, the classification, the root cause, the fix, and the invariant gap it exposed. Do not invent a defect. Do not push main.
- **Work:**
  - Read `docs/bug-diary.md`, `docs/architecture/invariants.md`, `docs/ai-use-log.yaml`, and the course diffs in `2a69dfc`, `7a1e38c`, and `f9f4670` (pull request #2, merge `83804a3`). The single existing entry, BudgetedLLM not being a Runnable, was left as it was.
  - Appended four entries for defects that were in the 2026-11-18 implementation and fixed on 2026-11-19: partial token usage labeled measured, nearest-rank p95 using `round`, `paired_comparison` accepting unmatched samples, and empty debate sections counting as structured. Reproductions were checked against the pre-fix function bodies. None of INV-001, INV-002, or INV-003 failed in these four. No live 20%, 25%, 90%, or 4.0/5 result is claimed. No new test was added. Product code, prompts, and `docs/ai-use-log.yaml` are unchanged.
  - `Report.md` still says the build has one defect. That file was not in the requested edit, so it was left unchanged.
  - Did not push `main`. This entry is on `cursor/bug-diary-entries-4a84`.
  - Opened https://github.com/null1024-ws/CS5351-Project/pull/7 from `cursor/bug-diary-entries-4a84` into `main`.

## 2026-11-19 21:21 CST

- **Who:** The teammate handling the coding side. This prompt did not state a legal name.
- **Agent:** Cursor agent.
- **Prompt:** Delete the OpenCode folder. It was added so the tree matched the project introduction. The team uses Cursor and does not run OpenCode. Do not push main.
- **Work:**
  - Removed `.opencode/permissions.jsonc` and `.opencode/rules.md`. Wrote `docs/architecture/adr/003-remove-opencode.md` because `.opencode/rules.md` was frozen without an ADR and a human approval, and the course gate treats that allow-list as a safety path. The rating parser, the `BUDGET_EXHAUSTED` stop, the absence of a live broker, and the upstream pin are unchanged.
  - Pointed the current docs at `docs/architecture/permission-model.md` and `.agent/rules.md`: `AGENTS.md`, `README.md`, `architecture-blueprint.md`, the permission model, the MCP manifest, the debt register, the change rule, `.agent/rules.md`, `development-plan.md`, and `.github/check_course_gates.py`. Historical entries in this log and the student transcript were left as they were.
  - Product code, prompts, and `docs/ai-use-log.yaml` are unchanged. Did not push `main`. This entry is on `cursor/remove-opencode-4a84`.
  - Opened https://github.com/null1024-ws/CS5351-Project/pull/8 from `cursor/remove-opencode-4a84` into `main`.

## 2026-11-19 22:46 CST

- **Who:** Current requesting user; submitted through GitHub account `cosyf`.
- **Agent:** Codex desktop, using the signed-in browser for repository access.
- **Prompt:** Translate and polish `CS5351-Codex-transcript-2026-11-19.md` in the style of `60216681-Shen-Wang.md`; then refine the English User messages and provide a local draft for review before submitting. After receiving the draft, the user explicitly requested submission to `main/transcripts`.
- **Work:**
  - Read the reference transcript and recovered the target text from the commit before its deletion. Prepared an edited English edition with 101 chronological entries, their timestamps, and the historical qualifications and corrections.
  - In the final dialogue-polishing pass, revised 24 of the 29 User entries. All 72 Assistant entries remained identical to the preceding English draft. Checked the entry count, ordering, and scope of this final pass locally.
  - Restored the approved file at `transcripts/CS5351-Codex-transcript-2026-11-19.md` on `main` in commit `204aa261cb1a5cd2cc95559b044f53e046556de5`. The file identifies itself as an edited English edition, rather than a verbatim raw export.
  - This session changes transcript documentation and this log only. No product code, runtime prompts, or tests were changed, and no product tests or live model experiments were run. No student name or student ID was assigned to the transcript.

## 2026-11-20 20:31 CST

- **Who:** Heqing LIANG (Student ID 60731980).
- **Agent:** OpenCode 1.18.29, agent `build`, provider `custom-foundry`, model `CS5351/DeepSeek-V4-Flash`. Read-only audit session; no source file was edited and no product code or prompt was changed.
- **Prompt:** Perform a read-only cross-document and safety-path audit of the CS5351 project. Read AGENTS.md, Prompt.md, architecture-blueprint.md, docs/req/requirements.yaml, docs/req/req-schema.json, docs/ai-use-log.yaml, docs/architecture/trace-matrix.md, and .opencode/permissions.jsonc, cross-checked against the permission model, rules, registry validator, schemas, and the live test file. Check spec alignment, requirement traceability, permission/model mismatch, and governance gaps. Do not edit any file. Do not claim measured 20%, 25%, 90%, or 4.0/5 results.
- **Work:**
  - Completed a read-only audit of the requirement registry, trace matrix, AI-use log, permission model, and the three safety paths (`agents/rating.py`, `graph/invocation_budget.py`, and the budget branch in `graph/trading_graph.py`). No files were committed or pushed in this session.
  - Recorded findings by severity: two blockers (P1 — the permission allow/deny list does not deny the three safety-critical paths that the permission model and rules require ADR plus human approval for; G1 — a pre-move "1426 passed" figure in the AI-use log was stale), one major (G2 — `approved` status wording needed to state the proposal is approved but thresholds are unmeasured), and minor wording, single-source-of-truth, and trace gaps.
  - Confirmed the safety behavior: an unreadable rating falls back to REVIEW rather than a fabricated Hold; budget exhaustion emits BUDGET_EXHAUSTED, stays out of the memory log, and is kept distinct from REVIEW; saved settings use an allow-list with no endpoint, key, or path; no broker or order placement path exists.
  - Filed the session transcript as `transcripts/opencode-60731980-Heqing-LIANG-20261120.md` (raw archive `opencode-60731980-Heqing-LIANG-20261120-raw.json`). No live paired runs were executed; paired-run and blind-review items remain pending.

## 2026-11-21 14:21 CST

- **Who:** The teammate handling the coding side. This prompt did not state a legal name.
- **Agent:** Cursor agent.
- **Prompt:** Pull request 8 is dirty against main `bd7ce868fda75ed6830c0647ae88a7de491f72ad`. The only overlapping file is `AGENT_LOG.md`. Merge `origin/main` into `cursor/remove-opencode-4a84`, keep both log histories, do not drop the OpenCode deletion or ADR 003, push that branch only, and do not merge the pull request.
- **Work:**
  - Merged `origin/main` into `cursor/remove-opencode-4a84`. The only conflict was `AGENT_LOG.md`. Kept the 2026-11-19 21:21 deletion entry and the later entries already on main.
  - `.opencode/` stays deleted. `docs/architecture/adr/003-remove-opencode.md` stays. Did not merge the pull request. Did not push `main`.

## 2026-11-21 14:23 CST

- **Who:** The teammate handling the coding side. This prompt did not state a legal name.
- **Agent:** Cursor agent.
- **Prompt:** Pull request 7 is dirty because main moved when pull request 8 merged (`ca2a7e602a6cf0b968beeb72b883239fff183d5f`). Merge `origin/main` into `cursor/bug-diary-entries-4a84`, keep both `AGENT_LOG.md` histories and the bug-diary entries, push only that branch, and do not merge the pull request.
- **Work:**
  - Merged `origin/main` into `cursor/bug-diary-entries-4a84`. The only conflict was `AGENT_LOG.md`. Kept the 2026-11-19 21:17 diary entry and the 2026-11-19 21:21 deletion entry, plus the later entries already on main.
  - `docs/bug-diary.md` still has the original BudgetedLLM entry and the four added entries. Did not merge the pull request. Did not push `main`.

## 2026-11-21 14:37 CST

- **Who:** Shen Wang.
- **Agent:** Cursor agent.
- **Prompt:** Delete the Shen Wang confirmation paragraph from the README, and make the repository layout a file tree matching the teacher slides rather than a list. Delete that paragraph exactly and leave no stub. The layout must match the project-directory organization figure in `reference/project-intro.pdf`. Keep names that exist on main. Do not invent folders the slides do not show and the repo does not have. If the slide tree and the repo differ, follow the slide's tree shape and note only real paths that exist. Do not rewrite the run guide or other sections. Two README changes only, plus this log entry. Work on a new branch off `origin/main`. Do not push `main`. Open a pull request.
- **Work:**
  - Branched `cursor/readme-layout-tree-e8f1` from `origin/main` at `fa4ed37`. Did not push `main`.
  - Deleted the opening paragraph that said Shen Wang had confirmed an analysis run on their machine, and that pointed at the run guide and the unexecuted ten paired AAPL runs. No stub was left. The run guide and the other sections were left as they were.
  - Replaced the repository-layout table with a file tree in the shape of page 5 of `reference/project-intro.pdf`. Names in the tree are paths on main: the real ADR files, `src/TradingAgents/`, the offline and live test files, and the transcript files that are actually in `transcripts/`. `.opencode/` is not drawn, because it is not in the repository; the note points at `docs/architecture/adr/003-remove-opencode.md` and `.agent/rules.md`. Paths the slide does not draw, and that do exist, are listed under the tree: `AGENT_LOG.md`, `development-plan.md`, `reference/`, `docs/baseline/`, the extra `docs/req/` files, `.github/check_course_gates.py`, `run_evidence/`, and the upstream pin workflow at `src/TradingAgents/.github/workflows/ci.yml`.
  - This session changes `README.md` and `AGENT_LOG.md` only. `src/`, `prompts/`, and `test/` are unchanged, so `docs/ai-use-log.yaml` is unchanged.
  - Opened https://github.com/null1024-ws/CS5351-Project/pull/17 from `cursor/readme-layout-tree-e8f1` into `main`.

## 2026-11-21 14:44 CST

- **Who:** The person who reviewed the README. This prompt did not state a legal name.
- **Agent:** Cursor agent.
- **Prompt:** The file list added to the README is missing the edit log. Do not delete the original layout table. Add the file tree on top of that table.
- **Work:**
  - On `cursor/readme-layout-tree-e8f1`, put `AGENT_LOG.md` at the end of the file tree and marked it as the edit log.
  - Restored the original repository-layout table under the tree, with the same rows as on `main` at `fa4ed37`, including the `AGENT_LOG.md` row. The run guide and the deleted confirmation paragraph were left as they were.
  - Did not push `main`. This update stays on https://github.com/null1024-ws/CS5351-Project/pull/17.

## 2026-11-21 14:47 CST

- **Who:** The person who reviewed the README. This prompt did not state a legal name.
- **Agent:** Cursor agent.
- **Prompt:** Delete the two notes under the file tree: the paragraph that says the slide draws `.opencode/` and `src/`, and the paragraph that lists other paths on main that the slide does not draw.
- **Work:**
  - Removed those two paragraphs from `README.md`. The file tree and the original layout table stay. The run guide is unchanged.
  - Did not push `main`. This update stays on https://github.com/null1024-ws/CS5351-Project/pull/17.
