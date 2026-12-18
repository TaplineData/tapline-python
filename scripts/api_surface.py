"""Print the public API of the ``tapline`` package under ``ROOT`` as JSON.

One key per public module name, function signature, class method signature,
model field and enum member, with its printed form. A deprecated alias also
gets an ``<name> (alias)`` key naming the type it points at. ``make api-diff``
compares the published wheel with the source tree::

    uv run python scripts/api_surface.py src > surface.json
"""

from __future__ import annotations

import enum
import importlib
import inspect
import json
import pkgutil
import re
import sys
from types import ModuleType

from pydantic import BaseModel

DEPRECATED_ALIAS = re.compile(r'^(\w+): TypeAlias = (\w+)\n"""Deprecated: use ', re.MULTILINE)


def is_public(name: str) -> bool:
    return not name.startswith("_")


def list_public_names(module: ModuleType) -> list[str]:
    exported: list[str] | None = getattr(module, "__all__", None)
    if exported is not None:
        return list(exported)
    return [
        name
        for name, value in vars(module).items()
        if is_public(name) and getattr(value, "__module__", None) == module.__name__
    ]


def describe_signature(value: object) -> str:
    try:
        return str(inspect.signature(value))  # type: ignore[arg-type]
    except (TypeError, ValueError):
        return "callable"


def describe_class(key: str, cls: type, surface: dict[str, str]) -> None:
    surface[key] = "class " + ", ".join(base.__name__ for base in cls.__bases__)
    members = inspect.getmembers(cls)
    annotations = inspect.get_annotations(cls)
    if issubclass(cls, enum.Enum):
        for member in cls:
            surface[f"{key}.{member.name}"] = repr(member.value)
        return
    if issubclass(cls, BaseModel):
        for name, field in cls.model_fields.items():
            default = "required" if field.is_required() else f"default={field.get_default()!r}"
            surface[f"{key}.{name}"] = f"{field.annotation} ({default}, alias={field.alias})"
        return
    for name, member in members:
        if not is_public(name):
            continue
        if callable(member):
            surface[f"{key}.{name}()"] = describe_signature(member)
        else:
            surface[f"{key}.{name}"] = type(member).__name__
    for name, annotation in annotations.items():
        if is_public(name):
            surface[f"{key}.{name}: "] = str(annotation)


def list_deprecated_aliases(module: ModuleType) -> list[tuple[str, str]]:
    """``Old: TypeAlias = New`` lines marked deprecated in the module's own source."""
    try:
        source = inspect.getsource(module)
    except (OSError, TypeError):
        return []
    return DEPRECATED_ALIAS.findall(source)


def list_surface(root: str) -> dict[str, str]:
    sys.path.insert(0, root)
    package = importlib.import_module("tapline")
    surface: dict[str, str] = {}
    modules = [package] + [
        importlib.import_module(info.name)
        for info in pkgutil.walk_packages(package.__path__, "tapline.")
        if all(is_public(part) for part in info.name.split(".")[1:])
    ]
    for module in modules:
        for old, new in list_deprecated_aliases(module):
            surface[f"{module.__name__}.{old} (alias)"] = new
        for name in list_public_names(module):
            value = getattr(module, name)
            key = f"{module.__name__}.{name}"
            if isinstance(value, ModuleType):
                surface[key] = "module"
            elif inspect.isclass(value):
                describe_class(key, value, surface)
            elif callable(value):
                surface[key] = describe_signature(value)
            else:
                surface[key] = type(value).__name__
    return dict(sorted(surface.items()))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: api_surface.py ROOT")
    print(json.dumps(list_surface(sys.argv[1]), indent=1))
