"""Blocking-gate checks that do not need the TradingAgents install.

Usage: python .github/check_course_gates.py origin/main

Compares HEAD with the merge base of the given ref. Fails when a code or
prompt change omits docs/ai-use-log.yaml, or when a safety path changes
without an ADR in the same diff. Does not treat an unmeasured 90% or 4.0/5
as a failure, and does not approve the change.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

CODE_PREFIXES = ("src/", "prompts/", "test/")
SAFETY_PARTS = (
    "tradingagents/agents/rating.py",
    "tradingagents/graph/invocation_budget.py",
    "tradingagents/graph/trading_graph.py",
    "docs/architecture/invariants.md",
    ".opencode/permissions.jsonc",
)
SEMANTIC_PARTS = (
    "prompts/",
    "agents/schemas.py",
    "agents/researchers/debate_turn.py",
)


def _diff_names(base: str) -> list[str]:
    merge_base = subprocess.run(
        ["git", "merge-base", base, "HEAD"],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
    ).stdout.strip()
    out = subprocess.run(
        ["git", "diff", "--name-only", f"{merge_base}...HEAD"],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
    )
    return [line for line in out.stdout.splitlines() if line]


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: check_course_gates.py <base-ref>", file=sys.stderr)
        return 2
    registry = subprocess.run(
        [sys.executable, str(ROOT / "docs" / "req" / "validate_registry.py")],
        cwd=ROOT,
        check=False,
    )
    if registry.returncode != 0:
        return registry.returncode
    names = _diff_names(sys.argv[1])
    errors: list[str] = []
    code_changed = any(name.startswith(CODE_PREFIXES) for name in names)
    if code_changed and "docs/ai-use-log.yaml" not in names:
        errors.append("src/, prompts/, or test/ changed without docs/ai-use-log.yaml")
    safety_changed = any(part in name for name in names for part in SAFETY_PARTS)
    adr_changed = any(name.startswith("docs/architecture/adr/") for name in names)
    if safety_changed and not adr_changed:
        errors.append("a safety path changed without an ADR in the same diff")
    if any(part in name for name in names for part in SEMANTIC_PARTS):
        print(
            "Semantic gate: prompt or debate schema changed. "
            "Offline structural tests cover the fields. "
            "Unmeasured 90% and 4.0/5 are not CI failures."
        )
    if errors:
        for item in errors:
            print(item, file=sys.stderr)
        return 1
    print("Course gate checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
