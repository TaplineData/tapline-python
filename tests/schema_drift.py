"""Where a payload departs from the response type that declares it, one line per path.

The client keeps whatever the API sends, so drift never fails a call. These
reports are how the fixture, live and nightly checks name it instead: the
service and capture, then each path with an undeclared key, a value the type
rejects, or a value validation would change.
"""

from __future__ import annotations

from typing import Any

import pydantic
import pytest

from drift import dump_as_sent
from tapline._response import construct_response


def format_path(location: tuple[int | str, ...]) -> str:
    """``("data", "items", 0, "price")`` as ``data.items[0].price``."""
    path = ""
    for step in location:
        path += f"[{step}]" if isinstance(step, int) else f".{step}"
    return path.lstrip(".") or "<root>"


def list_undeclared_keys(value: object, location: tuple[int | str, ...] = ()) -> list[str]:
    """Every key a parsed response carries that no model declares."""
    if isinstance(value, pydantic.RootModel):
        return list_undeclared_keys(value.root, location)
    if isinstance(value, pydantic.BaseModel):
        found = [
            f"{format_path((*location, key))}: undeclared key" for key in value.model_extra or {}
        ]
        for name in type(value).model_fields:
            found += list_undeclared_keys(getattr(value, name), (*location, name))
        return found
    if isinstance(value, list):
        return [
            line
            for index, item in enumerate(value)
            for line in list_undeclared_keys(item, (*location, index))
        ]
    if isinstance(value, dict):
        return [
            line
            for key, item in value.items()
            for line in list_undeclared_keys(item, (*location, key))
        ]
    return []


def list_changed_values(
    sent: object, parsed: object, location: tuple[int | str, ...] = ()
) -> list[str]:
    """Every path where validating the payload changed or dropped what was sent."""
    if isinstance(sent, dict) and isinstance(parsed, dict):
        return [
            line
            for key in sent.keys() | parsed.keys()
            for line in list_changed_values(sent.get(key), parsed.get(key), (*location, key))
        ]
    if isinstance(sent, list) and isinstance(parsed, list) and len(sent) == len(parsed):
        return [
            line
            for index, (item, kept) in enumerate(zip(sent, parsed, strict=True))
            for line in list_changed_values(item, kept, (*location, index))
        ]
    if sent == parsed:
        return []
    return [f"{format_path(location)}: validation changed {sent!r:.80} to {parsed!r:.80}"]


def find_schema_drift(payload: object, response_type: Any) -> list[str]:
    """Each way ``payload`` departs from ``response_type``; empty when the type describes it."""
    adapter: pydantic.TypeAdapter[Any] = pydantic.TypeAdapter(response_type)
    undeclared = list_undeclared_keys(construct_response(payload, response_type))
    try:
        parsed = adapter.validate_python(payload)
    except pydantic.ValidationError as error:
        rejected = [
            f"{format_path(detail['loc'])}: {detail['msg']} (sent {detail['input']!r:.80})"
            for detail in error.errors(include_url=False)
        ]
        return rejected + undeclared
    return undeclared + list_changed_values(payload, dump_as_sent(parsed))


def assert_matches_schema(label: str, response_type: Any, payload: object) -> None:
    """Fail with every path where ``payload`` departs from ``response_type``."""
    drift = find_schema_drift(payload, response_type)
    if drift:
        name = getattr(response_type, "__name__", repr(response_type))
        lines = "\n".join(f"  {line}" for line in drift)
        pytest.fail(f"{label} does not match {name}:\n{lines}", pytrace=False)
