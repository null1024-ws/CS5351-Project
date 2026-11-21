[Report.md](https://github.com/user-attachments/files/35204205/Report.md)
# Coding Review Checklist (aligned with the v11 report)

> Verified against the latest zip (repo-latest5). The report states only what is actually in the repository. Items are grouped by status:
> **✅ Confirmed in place**
>
> 
>
> **⬜ Not yet added**
>
>  (missing artifacts or gates), 
>
> **🔍 To verify**
>
>  (findings that need reproduction or confirmation), and 
>
> **🟡 Pending member input**
>
> .
> Priority: P0 = project-level loss risk; P1 = evidence / consistency; P2 = improvement only.

## ✅ Confirmed in place (no further action; the report records these as-is)



* **Review memo:** `docs/review-memo.md` is signed `APPROVED after non-coding review` by LIANG heqing (Student ID 60731980), 2026-11-20.

* **AI-use log:** the `implementation` and `directory` entries are signed by the same reviewer; the `metrics-validation` entry is kept at `pending_human_review` by decision. The YAML parses cleanly.

* **Transcripts:** three are filed (`60216681-Shen-Wang`, `61151880-liuwei-fu`, `opencode-60731980-Heqing-LIANG-20261120`, with raw JSON); `transcripts/README.md` states three are filed and two remain outstanding.

* **Test figures:** 1426 passed / 1 skipped / 1 deselected / 24 warnings / 100 subtests / 24.45s; Ruff All checks passed; offline 3 passed; live 1 skipped; registry validator PASSED with 18 entries (the 18 are the `prd.requirements` list; sources and open questions are not counted in this number).

* **Degraded wording:** consistently recorded as "mechanism implemented, not passed live, fallback visible"; the report does not imply structured-output success.

* **Evidence archived:** `run_evidence/` is present at the repository root, holding five root-level screenshots plus `cli_completion.png`, and both demo folders with `complete_report.md/.html`, `run_metrics.json`, and the five section directories (36 files total). A secret scan found no real API key, endpoint, or personal home path.

## ⬜ Not yet added (missing artifacts, gates, or sessions — report cannot supply these)

### P0 — Repository settings and CI gates (the examiner checks the repo and Actions)



1. **Branch protection is not enabled (P0).**

* Status: no protection rule exists in repository settings; the report records this as "Not enabled (confirmed by owner)".

* To add: enable branch protection on `main` requiring CI to pass, and human review plus an ADR for safety-critical changes.

2. **CODEOWNERS and pull-request template are missing (P0).**

* Status: no `.github/CODEOWNERS`, no PR template.

* To add: a `.github/CODEOWNERS` file naming reviewers for `src/TradingAgents/`, `docs/`, and `.opencode/`; a `.github/PULL_REQUEST_TEMPLATE.md` covering scope, requirement IDs, whether safety paths changed, and whether the AI-use log was updated in the same diff.

1. **Test-approval gate is not enforced (P0).**

* Status: CI does not record or check that tests were approved before implementation.

* To add: a test-approval label or check that blocks merge until approval is present; at minimum, fix this step in the PR template.

3. **Static analysis is Ruff only; no type check (P1).**

* Status: no mypy/pyright; no dependency, contract, API-surface, or permission safety-path check.

* To add: a mypy or pyright job (strict on `src/TradingAgents/tradingagents/` is acceptable); a contract/permission diff check for safety-path PRs.

4. **No fixed evaluation set behind the semantic gate (P1, large effort).**

* Status: the 90% compliance rate and 4.0/5 score are not CI failure conditions because no live evaluation set exists.

* To add (later): keep this as future work for now (the report marks it unimplemented); connect a fixed evaluation set to CI so prompt/model changes replay the thresholds and block on failure.

### P1 — Architecture and test coverage


1. **No application-architecture ADR (P1).**

* Status: ADR 001/002 both cover source layout; D2.2 requires a chosen architecture, alternatives considered, consequences, and reopen conditions.

* To add: ADR-003 (application-architecture choice), or assemble one explicit decision record from the blueprint, `evaluation-table.md`, and the layered context in ADR 002.

2. **No end-to-end test for&#x20;**`build_run_metrics`**&#x20;(P2, future work).**

* Status: only the helpers (`token_report`, `paired_comparison`, `UsageCallback`) are covered; the graph-level metrics test is missing. The report marks this N/A plus future work.

* To add: one graph-level metrics end-to-end test.

3. **OpenCode has only a read-only audit, not a coding session (P1).**

* Status: S3 is a read-only audit that produced no code; the course introduction names OpenCode as the coding agent, and an audit cannot show that it wrote code.

* To add: one real code change through OpenCode with its transcript filed (candidate: fix the Windows encoding bug in `validate_registry.py`, or add an end-to-end metrics test). Without this, the D5/D3 agent role is open to challenge.

## 🔍 To verify (findings that need reproduction or confirmation before they are recorded as defects)

### P1 — Evidence and archive (D5: core evidence must exist for real in the repo/zip)



1. **Three bug-diary findings awaiting confirmation (P1, pending coding reply).**

* Status: `docs/bug-diary.md` holds one confirmed defect (BudgetedLLM Runnable); the report records "1 confirmed defect + 2 review findings pending reproduction + 1 live limitation".

* To verify with coding:


  * A. **P95 nearest-rank:** `round()` may select the wrong rank; fixed on the branch — did local/CI reproduction pass? It enters the diary only after passing.

  * B. **Partial token:** a single observation was labelled `measured`; changed to partial — same question: did reproduction pass?

  * C. **Live degraded:** both demo bull/bear turns were marked `Structured output: degraded`. Is this a JSON/schema parsing issue, or a prompt that does not force JSON? Fix it once and record the result if possible; otherwise keep it as a known limitation (may move to the debt register or logbook).

* Draft entries are in `diary-log-draft.md`; they enter the repo only after verification, and the report and files then agree.

2. **FR-004 live degraded investigation (P1, same item as 9-C).**

* To verify: capture one degraded raw provider response to locate the parsing failure; fix it, or confirm it is a provider-side limitation.

* If it cannot be fixed: keep the report wording "mechanism implemented, not passed live, fallback visible".

## 🟡 Pending member input (not a coding-repository action; the report leaves red placeholders)



1. The five members' names, student IDs, roles, and actual hours/story points; contribution factors must be recomputed as `Individual ÷ Team Average` (the current 1.00 figures are equal-share placeholders).

2. Five 300–500 word self-reflections, each written by that member (not ghost-written), in the Bio + Self-Reflection format.

3. The two remaining members' annotated transcripts (five total, filed as `<student-id>-<name>.md`).

4. Pre-zip self-check: no API key, endpoint, or personal path; the demonstration video is submitted separately and is not inside the zip.

5. Confirm the demo duration with member 4 / the instructor (course introduction says 10 minutes; the division draft says 15 minutes).

6. Re-check the merged SHA against the `main` tip before submission (currently recorded as `5931fa8aebbc8ccb11fcd34273178a456fb90342`, PR #10).

## ⚠️ Pre-packing self-check (evidence is already archived; only these final checks remain)

* Confirm the six images under `run_evidence/` open in the final zip and their filenames match the relative paths in the report; the root `Report.md` has replaced the old placeholder note.

* Re-scan before final packing: no real API key, endpoint, or personal home-directory path; submit the demonstration video separately, outside the zip.
# Process report

This file is the course report location. 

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
