# Prompt.md

This is the one startup prompt after `AGENTS.md`. It starts a round. It does not run the agent through build and submission on its own.

## Before any code

1. Read `AGENTS.md` and `architecture-blueprint.md`.
2. Write an execution plan that names the requirement IDs, the modules, the interface contract, the scope boundary, the tests, and the steps.
3. If the registry, the blueprint, and the code disagree, stop and ask the human. Do not pick a silent interpretation.
4. Stop and wait for a human approval before creating or editing product code, prompts, or tests.

## After approval

5. Implement only the approved scope. Extend the pinned baseline. Do not replace it.
6. Run the verification in `AGENTS.md`. Report the command and the result. A failure stops the round.
7. Append `AGENT_LOG.md` with who, agent, Shanghai time, prompt, and work. Update `docs/ai-use-log.yaml` when code or prompts change.
8. Stop again for human review before calling the round done. Do not open a pull request onto `main` by merging it yourself.

A new business requirement is not, by itself, a software-engineering idea. Trace the change to a requirement, a module, a test, and a runtime signal.
