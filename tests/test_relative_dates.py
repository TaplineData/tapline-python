"""The live tests count a date kept relative to the capture day again from the day they run."""

from __future__ import annotations

from datetime import date

import pytest

import conftest

FROZEN_TODAY = date(2026, 11, 4)


def refuse_to_produce(stem: str) -> object:
    raise AssertionError(f"no case should be called, got {stem}")


def test_a_relative_date_is_counted_from_today_and_beats_the_captured_one(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(conftest, "find_utc_today", lambda: FROZEN_TODAY)
    request = {
        "params": {"origin": "JFK", "departure_date": "2025-01-01"},
        "relative": {"departure_date": 45, "return_date": 52},
    }

    resolved = conftest.resolve_derived(request, refuse_to_produce)

    assert resolved == {"departure_date": "2026-12-19", "return_date": "2026-12-26"}
