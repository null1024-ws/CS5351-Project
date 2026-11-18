#!/usr/bin/env python3
"""Validate docs/req/requirements.yaml against docs/req/req-schema.json.

Status values that start with ``proposed`` or equal ``proposed_by_agent`` are
not team approval. This script does not change the registry and does not
freeze it.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
REGISTRY = ROOT / "docs" / "req" / "requirements.yaml"
SCHEMA = ROOT / "docs" / "req" / "req-schema.json"

NOT_APPROVED = {
    "proposed",
    "proposed_threshold",
    "proposed_from_course_examples",
    "proposed_by_agent",
    "baseline_plus_proposed_metrics",
}

QUALITY_TYPES = {"performance", "cost", "quality_attribute"}


def _load():
    registry = yaml.safe_load(REGISTRY.read_text())
    schema = json.loads(SCHEMA.read_text())
    return registry, schema


def _schema_errors(registry: dict, schema: dict) -> list[str]:
    try:
        import jsonschema
    except ImportError:
        return ["jsonschema is not installed; structural checks below still run"]
    validator = jsonschema.Draft202012Validator(schema)
    return [
        f"{'/'.join(str(part) for part in error.absolute_path) or '<root>'}: {error.message}"
        for error in sorted(validator.iter_errors(registry), key=lambda item: list(item.absolute_path))
    ]


def _structural_errors(registry: dict) -> list[str]:
    errors: list[str] = []
    if not isinstance(registry, dict):
        return ["registry root must be a mapping"]
    if not registry.get("schema_version"):
        errors.append("schema_version is required")
    prd = registry.get("prd")
    if not isinstance(prd, dict):
        return errors + ["prd is required"]

    sources = prd.get("sources") or []
    source_ids = [item.get("id") for item in sources if isinstance(item, dict)]
    if len(source_ids) != len(set(source_ids)):
        errors.append("source ids must be unique")
    known_sources = set(source_ids)

    question_ids = [
        item.get("id")
        for item in prd.get("assumptions_and_open_questions") or []
        if isinstance(item, dict)
    ]
    if len(question_ids) != len(set(question_ids)):
        errors.append("open-question ids must be unique")

    requirements = prd.get("requirements") or []
    ids = [item.get("id") for item in requirements if isinstance(item, dict)]
    if len(ids) != len(set(ids)):
        errors.append("requirement ids must be unique")

    for item in requirements:
        if not isinstance(item, dict):
            errors.append("each requirement must be a mapping")
            continue
        requirement_id = item.get("id", "<missing id>")
        refs = item.get("source_refs") or []
        if not refs:
            errors.append(f"{requirement_id}: source_refs must name at least one source")
        unknown = [ref for ref in refs if ref not in known_sources]
        if unknown:
            errors.append(f"{requirement_id}: unknown source_refs {unknown}")
        if item.get("type") in QUALITY_TYPES:
            for field in ("metric", "threshold", "verification"):
                if not item.get(field):
                    errors.append(f"{requirement_id}: {field} is required for {item.get('type')}")
        if item.get("type") == "invariant":
            fit = item.get("fit_criterion") or ""
            if "0" not in fit:
                errors.append(f"{requirement_id}: invariant fit_criterion must be zero-tolerance")
            if item.get("status") != "zero_tolerance":
                errors.append(f"{requirement_id}: invariant status must be zero_tolerance")
    return errors


def main() -> int:
    registry, schema = _load()
    errors = [item for item in _schema_errors(registry, schema) if not item.startswith("jsonschema is not installed")]
    errors.extend(_structural_errors(registry))
    requirements = registry["prd"]["requirements"]
    proposals = [item["id"] for item in requirements if item.get("status") in NOT_APPROVED]
    print(f"requirements: {len(requirements)}")
    print("not team-approved: " + ", ".join(proposals))
    if errors:
        print("FAILED")
        for error in errors:
            print(f"- {error}")
        return 1
    print("PASSED")
    print("proposed_by_agent is not team approval; this run does not freeze the registry.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
