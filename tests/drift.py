"""The ways a scraped source drifts from its declared schema, and what drift must never break.

Each mutation rewrites a captured payload the way an upstream does without
notice. :func:`exercise_response` then does to the parsed response what user
code does with it. Under ``-W error`` none of it may raise or warn, and every
dump must return the payload exactly as the server sent it.
"""

from __future__ import annotations

import copy
import json
import pickle
from collections.abc import Callable, Iterator
from contextlib import contextmanager
from typing import Any

import pydantic

SHADOWING_KEYS = {
    "zz_undeclared": {"nested": [1, "x", None]},
    "json": "shadows a method",
    "copy": 1,
    "model_fields": "shadows a class attribute",
    "model_extra": [],
}
"""Keys an upstream could add, including names pydantic itself uses."""

LIST_ITEMS_MUTATED = 3
"""Only the first items of a list are rewritten; the rest stay as captured."""


def walk_objects(value: Any) -> Iterator[dict[str, Any]]:
    """Every JSON object in ``value``, outermost first."""
    if isinstance(value, dict):
        yield value
        for item in list(value.values()):
            yield from walk_objects(item)
    elif isinstance(value, list):
        for item in value[:LIST_ITEMS_MUTATED]:
            yield from walk_objects(item)


def add_undeclared_keys(payload: Any) -> None:
    for obj in list(walk_objects(payload)):
        obj.update(copy.deepcopy(SHADOWING_KEYS))


def mark_strings_unknown(payload: Any) -> None:
    """Every string becomes one no enum declares."""
    for obj in walk_objects(payload):
        for key, item in obj.items():
            if isinstance(item, str):
                obj[key] = f"{item}_UNKNOWN"


def drop_leading_keys(payload: Any) -> None:
    for obj in list(walk_objects(payload)):
        for key in list(obj)[:2]:
            del obj[key]


def null_containers(payload: Any) -> None:
    for obj in list(walk_objects(payload)):
        for key, item in obj.items():
            if isinstance(item, (dict, list)):
                obj[key] = None


def swap_types(payload: Any) -> None:
    """Numbers become strings, strings numbers, objects lists and lists objects."""
    for obj in list(walk_objects(payload)):
        for key, item in obj.items():
            if isinstance(item, bool) or item is None:
                continue
            if isinstance(item, (int, float)):
                obj[key] = str(item)
            elif isinstance(item, str):
                obj[key] = 123
            elif isinstance(item, dict):
                obj[key] = [item]
            elif isinstance(item, list):
                obj[key] = {"items": item}


MUTATIONS: dict[str, Callable[[Any], None]] = {
    "undeclared_keys": add_undeclared_keys,
    "unknown_strings": mark_strings_unknown,
    "missing_keys": drop_leading_keys,
    "null_containers": null_containers,
    "swapped_types": swap_types,
}


def list_drifted_payloads(payload: Any) -> Iterator[tuple[str, Any]]:
    """``payload`` as captured, then once per mutation."""
    yield "as_captured", payload
    for name, mutate in MUTATIONS.items():
        drifted = copy.deepcopy(payload)
        mutate(drifted)
        yield name, drifted


ANY_ADAPTER: pydantic.TypeAdapter[Any] = pydantic.TypeAdapter(Any)


def dump_as_sent(response: object) -> Any:
    """``response`` as the JSON the server sent: aliases restored, unsent fields left out."""
    return ANY_ADAPTER.dump_python(response, mode="json", by_alias=True, exclude_unset=True)


def read_every_attribute(value: object) -> None:
    """Read every declared field and every extra the way user code would."""
    if isinstance(value, pydantic.RootModel):
        read_every_attribute(value.root)
    elif isinstance(value, pydantic.BaseModel):
        declared = set(type(value).model_fields)
        extra = value.model_extra or {}
        assert value.model_fields_set <= declared | set(extra)
        for name in declared:
            read_every_attribute(getattr(value, name))
        for name, item in extra.items():
            if not hasattr(type(value), name):
                assert getattr(value, name) is item
            read_every_attribute(item)
    elif isinstance(value, list):
        for item in value:
            read_every_attribute(item)
    elif isinstance(value, dict):
        for item in value.values():
            read_every_attribute(item)


def dump_python_as_sent(response: object) -> Any:
    return ANY_ADAPTER.dump_python(response, by_alias=True, exclude_unset=True)


def dump_json_text_as_sent(response: object) -> Any:
    return json.loads(ANY_ADAPTER.dump_json(response, by_alias=True, exclude_unset=True))


def dump_model_as_sent(response: object) -> Any:
    assert isinstance(response, pydantic.BaseModel)
    response.model_dump()
    response.model_dump(mode="json")
    return json.loads(response.model_dump_json(by_alias=True, exclude_unset=True))


def copy_model(response: object) -> object:
    assert isinstance(response, pydantic.BaseModel)
    return response.model_copy(deep=True)


def round_trip_pickle(response: object) -> object:
    restored: object = pickle.loads(pickle.dumps(response))
    return restored


DUMPS: dict[str, Callable[[object], Any]] = {
    "dump to JSON-compatible Python": dump_as_sent,
    "dump to Python": dump_python_as_sent,
    "dump to JSON text": dump_json_text_as_sent,
}
"""Each must return the payload the server sent."""

COPIES: dict[str, Callable[[object], object]] = {
    "copy": copy.copy,
    "deepcopy": copy.deepcopy,
    "pickle": round_trip_pickle,
}
"""Each must return a response equal to the original."""

MODEL_DUMPS: dict[str, Callable[[object], Any]] = {"model_dump_json": dump_model_as_sent}
MODEL_COPIES: dict[str, Callable[[object], object]] = {"model_copy": copy_model}


def exercise_response(response: object, payload: Any) -> None:
    """Fail, naming the operation, unless every user operation on ``response`` works.

    A dump must return ``payload`` unchanged; a copy must equal the original.
    """
    is_model = isinstance(response, pydantic.BaseModel)
    dumps = {**DUMPS, **(MODEL_DUMPS if is_model else {})}
    copies = {**COPIES, **(MODEL_COPIES if is_model else {})}
    with naming_operation("attribute access"):
        read_every_attribute(response)
    with naming_operation("repr"):
        repr(response)
        str(response)
    for name, dump in dumps.items():
        with naming_operation(name):
            assert dump(response) == payload, "the dump differs from the payload sent"
    for name, duplicate in copies.items():
        with naming_operation(name):
            assert duplicate(response) == response, "the copy differs from the original"


@contextmanager
def naming_operation(name: str) -> Iterator[None]:
    try:
        yield
    except Exception as error:
        raise AssertionError(f"{name}: {error!r}") from error
