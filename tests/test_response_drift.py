"""Every captured payload of every service, drifted, through both clients end to end.

Cases come from the fixture directories, so a new service or a new capture is
covered without editing this file. Each payload is served as captured and after
every mutation in :mod:`drift`, through the blocking and the awaitable client.
The blocking client's response must survive :func:`drift.exercise_response`; the
awaitable client's must equal it and dump to the same payload. Both walk
``pages`` where the endpoint paginates. Any exception or warning fails the case
and names the service, capture, mutation, client and step.
"""

from __future__ import annotations

import inspect
import itertools
import json
import re
from collections.abc import Callable, Iterator
from contextlib import contextmanager
from pathlib import Path
from typing import Any

import httpx
import pytest

from conftest import TEST_API_KEY
from drift import MUTATIONS, dump_as_sent, exercise_response, list_drifted_payloads
from tapline import APIStatusError, SyncTaplineClient, TaplineClient

pytestmark = pytest.mark.filterwarnings("error")

FIXTURES = Path(__file__).resolve().parents[2] / "fixtures"
PAGES_WALKED = 2


def list_captures(negative: bool) -> list[Any]:
    """Every capture on disk, positive or negative, as a ``service/stem`` case."""
    captures = sorted(
        (path.parent.name, path.name[: -len(".request.json")])
        for path in FIXTURES.glob("*/*.request.json")
        if (".neg." in path.name) is negative
    )
    return [pytest.param(service, stem, id=f"{service}/{stem}") for service, stem in captures]


def find_method(resource: object, stem: str) -> Callable[..., Any]:
    """The client method a capture called; hand-written YouTube drops the ``get_`` prefix."""
    operation = stem.split(".", 1)[0]
    method = getattr(resource, operation, None) or getattr(resource, operation.removeprefix("get_"))
    called: Callable[..., Any] = method
    return called


def build_python_argument_name(wire: str, parameters: dict[str, inspect.Parameter]) -> str:
    snake = re.sub(r"(?<!^)(?=[A-Z])", "_", wire).lower()
    candidates = [wire, snake, f"{snake}_"]
    return next(name for name in candidates if name in parameters)


def build_arguments(method: Callable[..., Any], service: str, stem: str) -> dict[str, Any]:
    """The captured request's parameters and body, under the Python argument names."""
    request = json.loads((FIXTURES / service / f"{stem}.request.json").read_text())
    parameters = dict(inspect.signature(method).parameters)
    wire = {**(request.get("params") or {}), **(request.get("body") or {})}
    return {build_python_argument_name(name, parameters): value for name, value in wire.items()}


class ScriptedAPI:
    """Answers every request with the current status and body."""

    def __init__(self) -> None:
        self.status = 200
        self.body: Any = None

    def answer(self, request: httpx.Request) -> httpx.Response:
        return httpx.Response(self.status, json=self.body, request=request)


@contextmanager
def naming_failure(label: str) -> Iterator[None]:
    try:
        yield
    except Exception as error:
        raise AssertionError(f"{label}: {error!r}") from error


def walk_pages(method: Callable[..., Any], arguments: dict[str, Any], resource: Any) -> list[Any]:
    def fetch(cursor: str) -> Any:
        return method(**{**arguments, "cursor": cursor})

    return list(itertools.islice(resource.pages(fetch), PAGES_WALKED))


async def walk_pages_async(
    method: Callable[..., Any], arguments: dict[str, Any], resource: Any
) -> list[Any]:
    pages: list[Any] = []
    async for page in resource.pages(lambda cursor: method(**{**arguments, "cursor": cursor})):
        pages.append(page)
        if len(pages) == PAGES_WALKED:
            break
    return pages


def is_paginated(method: Callable[..., Any], response: object) -> bool:
    return "cursor" in inspect.signature(method).parameters and hasattr(response, "pagination")


@pytest.mark.parametrize(("service", "stem"), list_captures(negative=False))
async def test_a_drifted_response_parses_dumps_copies_and_pickles(service: str, stem: str) -> None:
    payload = json.loads((FIXTURES / service / f"{stem}.json").read_text())
    api = ScriptedAPI()
    transport = httpx.MockTransport(api.answer)
    with SyncTaplineClient(
        api_key=TEST_API_KEY, max_retries=0, http_client=httpx.Client(transport=transport)
    ) as blocking:
        async with TaplineClient(
            api_key=TEST_API_KEY, max_retries=0, http_client=httpx.AsyncClient(transport=transport)
        ) as awaitable:
            sync_method = find_method(getattr(blocking, service), stem)
            async_method = find_method(getattr(awaitable, service), stem)
            arguments = build_arguments(sync_method, service, stem)
            for mutation, drifted in list_drifted_payloads(payload):
                api.body = drifted
                label = f"{service}/{stem} drifted by {mutation}"
                with naming_failure(f"{label}, blocking client"):
                    response = sync_method(**arguments)
                    exercise_response(response, drifted)
                    if is_paginated(sync_method, response):
                        walk_pages(sync_method, arguments, getattr(blocking, service))
                with naming_failure(f"{label}, awaitable client"):
                    awaited = await async_method(**arguments)
                    assert awaited == response, "the awaitable client built another response"
                    assert dump_as_sent(awaited) == drifted, "the dump differs from the payload"
                    if is_paginated(async_method, awaited):
                        await walk_pages_async(async_method, arguments, getattr(awaitable, service))


@pytest.mark.parametrize(("service", "stem"), list_captures(negative=True))
async def test_a_drifted_error_body_raises_the_status_error(service: str, stem: str) -> None:
    body = json.loads((FIXTURES / service / f"{stem}.json").read_text())
    request = json.loads((FIXTURES / service / f"{stem}.request.json").read_text())
    api = ScriptedAPI()
    api.status = request["expect"]["status"]
    transport = httpx.MockTransport(api.answer)
    with SyncTaplineClient(
        api_key=TEST_API_KEY, max_retries=0, http_client=httpx.Client(transport=transport)
    ) as blocking:
        async with TaplineClient(
            api_key=TEST_API_KEY, max_retries=0, http_client=httpx.AsyncClient(transport=transport)
        ) as awaitable:
            sync_method = find_method(getattr(blocking, service), stem)
            async_method = find_method(getattr(awaitable, service), stem)
            arguments = build_arguments(sync_method, service, stem)
            for mutation, drifted in list_drifted_payloads(body):
                api.body = drifted
                with pytest.raises(APIStatusError) as blocking_error:
                    sync_method(**arguments)
                with pytest.raises(APIStatusError) as awaitable_error:
                    await async_method(**arguments)

                assert blocking_error.value.status_code == api.status, mutation
                assert blocking_error.value.body == drifted, mutation
                assert awaitable_error.value.body == drifted, mutation


def test_every_mutation_changes_a_captured_payload() -> None:
    payload = {"name": "x", "count": 1, "nested": {"items": [{"id": "a"}]}}

    drifted = dict(list_drifted_payloads(payload))

    assert set(drifted) == {"as_captured", *MUTATIONS}
    assert all(drifted[name] != payload for name in MUTATIONS)


def test_every_fixture_directory_is_a_client_service() -> None:
    client = SyncTaplineClient(api_key=TEST_API_KEY)
    services = {path.name for path in FIXTURES.iterdir() if path.is_dir()}

    assert [name for name in sorted(services) if not hasattr(client, name)] == []
