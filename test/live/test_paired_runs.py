"""Credentialed paired runs. Skipped unless a person opts in.

The protocol is docs/baseline/evaluation-protocol.md. This file does not
call a model provider and does not invent a latency or token result.
"""

from __future__ import annotations

import os
from pathlib import Path

import pytest

pytestmark = pytest.mark.skipif(
    os.environ.get("TRADINGAGENTS_LIVE") != "1",
    reason="Set TRADINGAGENTS_LIVE=1 only when recording a paired run by hand",
)


def test_live_pair_is_recorded_by_a_person():
    protocol = (
        Path(__file__).resolve().parents[2]
        / "docs"
        / "baseline"
        / "evaluation-protocol.md"
    )
    assert protocol.is_file()
    pytest.skip(
        "AAPL 2024-03-28 pairs are run and written up by a person. "
        "This test does not call a provider."
    )
