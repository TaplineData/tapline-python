"""Every endpoint's default capture, called once against the live API and checked for drift.

Marked ``live``: needs ``TAPLINE_API_KEY`` and spends one call's credits per
endpoint. ``scripts/check_live_drift.py`` runs it. Each response must survive
:func:`drift.exercise_response` without an exception or warning, and must
match the response type its method declares (:func:`schema_drift.find_schema_drift`).

With ``TAPLINE_DRIFT_REPORT`` set, every finding is also appended to that file
as one JSON object per line, for ``scripts/check_live_drift.py``.
"""

from __future__ import annotations

import json
import os
import typing
from collections.abc import Iterator
from pathlib import Path
from typing import Any

import httpx
import pytest

from captures import (
    build_arguments,
    find_method,
    list_capture_stems,
    read_request,
    read_wire_arguments,
)
from conftest import resolve_derived
from drift import exercise_response
from schema_drift import find_schema_drift
from tapline import APIConnectionError, APIStatusError, SyncTaplineClient

pytestmark = pytest.mark.live

REPORT = os.environ.get("TAPLINE_DRIFT_REPORT")


class LiveAPI:
    """One client for the run, which keeps each call's answer and the raw body behind it.

    A capture whose inputs come from another capture reuses that capture's
    answer, so each endpoint is called once.
    """

    def __init__(self) -> None:
        self.last_body: Any = None
        self.answers: dict[tuple[str, str], tuple[object, Any]] = {}
        self.client = SyncTaplineClient(
            http_client=httpx.Client(event_hooks={"response": [self.keep_body]})
        )

    def keep_body(self, response: httpx.Response) -> None:
        response.read()
        if response.is_success:
            self.last_body = response.json()

    def call(self, service: str, stem: str) -> tuple[object, Any]:
        """The parsed response to ``service/stem`` and the raw body it was built from."""
        if (service, stem) not in self.answers:
            method = find_method(getattr(self.client, service), stem)
            request = read_request(service, stem)
            wire = {
                **read_wire_arguments(request),
                **resolve_derived(request, lambda source: self.call(service, source)[0]),
            }
            response = method(**build_arguments(method, wire))
            self.answers[service, stem] = response, self.last_body
        return self.answers[service, stem]


@pytest.fixture(scope="session")
def live_api() -> Iterator[LiveAPI]:
    api = LiveAPI()
    yield api
    api.client.close()


def record_finding(service: str, stem: str, kind: str, lines: list[str]) -> None:
    if REPORT:
        with Path(REPORT).open("a") as report:
            finding = {"service": service, "capture": stem, "kind": kind, "lines": lines}
            report.write(json.dumps(finding) + "\n")


@pytest.mark.parametrize(
    ("service", "stem"),
    [
        pytest.param(service, stem, id=f"{service}/{stem}", marks=pytest.mark.xdist_group(service))
        for service, stem in list_capture_stems(negative=False, case="default")
    ],
)
def test_a_live_response_survives_drift_checks(live_api: LiveAPI, service: str, stem: str) -> None:
    try:
        response, body = live_api.call(service, stem)
    except (APIStatusError, APIConnectionError) as error:
        record_finding(service, stem, "call failed", [str(error)])
        pytest.skip(f"the call failed: {error}")
    except Exception as error:
        record_finding(service, stem, "client error", [repr(error)])
        raise

    try:
        exercise_response(response, body)
    except AssertionError as error:
        record_finding(service, stem, "client error", [str(error)])
        raise
    method = find_method(getattr(live_api.client, service), stem)
    drift = find_schema_drift(body, typing.get_type_hints(method)["return"])
    record_finding(service, stem, "checked", [])
    if drift:
        record_finding(service, stem, "schema drift", drift)
    assert drift == [], f"{service}/{stem} drifted from its response type"
