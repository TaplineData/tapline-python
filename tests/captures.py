"""The captures in ``fixtures/``, every service's, and the client call each one recorded."""

from __future__ import annotations

import inspect
import json
import re
from collections.abc import Callable
from pathlib import Path
from typing import Any

FIXTURES = Path(__file__).resolve().parents[2] / "fixtures"


def list_capture_stems(negative: bool, case: str = "*") -> list[tuple[str, str]]:
    """``(service, stem)`` of every capture on disk named ``<method>.<case>``, in a stable order."""
    return sorted(
        (path.parent.name, path.name[: -len(".request.json")])
        for path in FIXTURES.glob(f"*/*.{case}.request.json")
        if (".neg." in path.name) is negative
    )


def read_request(service: str, stem: str) -> dict[str, Any]:
    request: dict[str, Any] = json.loads((FIXTURES / service / f"{stem}.request.json").read_text())
    return request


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


def build_arguments(method: Callable[..., Any], wire: dict[str, Any]) -> dict[str, Any]:
    """API parameter and body values under the argument names ``method`` takes."""
    parameters = dict(inspect.signature(method).parameters)
    return {build_python_argument_name(name, parameters): value for name, value in wire.items()}


def read_wire_arguments(request: dict[str, Any]) -> dict[str, Any]:
    """A captured request's parameters and body, merged under the API's names."""
    return {**(request.get("params") or {}), **(request.get("body") or {})}


def build_captured_arguments(method: Callable[..., Any], service: str, stem: str) -> dict[str, Any]:
    """The arguments that make ``method`` send the request a capture recorded."""
    return build_arguments(method, read_wire_arguments(read_request(service, stem)))
