# ADR 003: Remove the OpenCode configuration directory

## Status

Accepted on 2026-11-19, when the teammate directing the coding work asked to delete the OpenCode folder. The team uses Cursor. It does not run OpenCode.

## Context

The project introduction names OpenCode as the course coding agent. The initial tree added `.opencode/permissions.jsonc` and `.opencode/rules.md` so the repository matched that page. Those two files are configuration for OpenCode. Cursor does not load them.

The allow-list and the human gates already live in `docs/architecture/permission-model.md`, `AGENTS.md`, `Prompt.md`, and `.agent/rules.md`. Keeping a second copy that no session reads made the tree look as if OpenCode were in use.

`.opencode/rules.md` was frozen without an ADR and a human approval. This ADR is that record. The request to delete the directory is the approval. The rating parser, the `BUDGET_EXHAUSTED` stop, the absence of a live broker, and the upstream pin are unchanged.

## Alternatives

1. Leave `.opencode/` in place and document that Cursor ignores it. Rejected: the directing teammate asked for the folder to be removed, and an unused config still reads as the agent's control file.
2. Rename the directory for Cursor. Rejected: Cursor is not configured from this tree, and a renamed copy would still be a second permission list.
3. Delete `.opencode/` and keep one permission model in `docs/architecture/permission-model.md`. Chosen.

## Decision

Remove `.opencode/`. The course gate no longer treats `.opencode/permissions.jsonc` as a safety path, because that file is gone. A change to the rating parser, the call ceiling, or `docs/architecture/invariants.md` still needs an ADR and a human review.

The introduction's name for the course agent stays recorded in `AGENTS.md` and in the agent log. This decision does not rewrite those history entries, and it does not edit a student transcript.

## What would reopen this

The team starts OpenCode and wants a machine-readable allow-list again. That needs a new ADR. Do not restore the directory as an unreviewed copy of the permission model.
