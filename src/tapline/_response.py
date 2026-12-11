"""Build response objects without validating or coercing the API's values."""

from __future__ import annotations

from collections.abc import Callable
from enum import Enum
from types import UnionType
from typing import Annotated, TypeVar, Union, cast, get_args, get_origin

from pydantic import BaseModel

_ResponseT = TypeVar("_ResponseT")


def construct_response(value: object, response_type: type[_ResponseT]) -> _ResponseT:
    """Keep model attributes where the JSON shape permits, and raw values elsewhere."""
    return cast(_ResponseT, _construct_value(value, response_type))


_AnswerT = TypeVar("_AnswerT")


def _remember_by_identity(
    check: Callable[[object], _AnswerT],
) -> Callable[[object], _AnswerT]:
    """Cache ``check`` per annotation object; hashing a typing union costs more than the check."""
    answers: dict[int, tuple[object, _AnswerT]] = {}

    def remembered(annotation: object) -> _AnswerT:
        known = answers.get(id(annotation))
        if known is None:
            known = answers[id(annotation)] = (annotation, check(annotation))
        return known[1]

    return remembered


@_remember_by_identity
def _is_left_as_sent(annotation: object) -> bool:
    """Whether no value can become a model or an enum member under ``annotation``."""
    if isinstance(annotation, type):
        return not issubclass(annotation, (BaseModel, Enum))
    return all(_is_left_as_sent(arg) for arg in get_args(annotation))


@_remember_by_identity
def _is_scalar_left_as_sent(annotation: object) -> bool:
    """Whether a string, number, boolean or ``null`` stays as sent under ``annotation``.

    Only an enum or a root model can take a scalar; any other model needs an object.
    """
    origin = get_origin(annotation)
    args = get_args(annotation)
    if origin is Annotated:
        return _is_scalar_left_as_sent(args[0])
    if origin in (Union, UnionType):
        return all(_is_scalar_left_as_sent(arg) for arg in args)
    if _is_left_as_sent(annotation):
        return True
    return (
        isinstance(annotation, type)
        and issubclass(annotation, BaseModel)
        and not annotation.__pydantic_root_model__
    )


def _is_container_member(member: object, is_array: bool) -> bool | None:
    """Whether a JSON array (or object) can become ``member``; ``None`` if only scoring can tell."""
    bare: object = get_args(member)[0] if get_origin(member) is Annotated else member
    origin = get_origin(bare)
    if origin in (Union, UnionType):
        return None
    if isinstance(bare, type) and issubclass(bare, BaseModel):
        return None if bare.__pydantic_root_model__ else not is_array
    return origin is (list if is_array else dict)


@_remember_by_identity
def _find_container_members(union: object) -> tuple[object | None, object | None]:
    """The only member of ``union`` a JSON object, and a JSON array, can become.

    ``None`` where several can, or where a nested union or root model needs scoring.
    """

    members: tuple[object, ...] = get_args(union)

    def find_only(is_array: bool) -> object | None:
        fits = [_is_container_member(member, is_array) for member in members]
        if None in fits or fits.count(True) != 1:
            return None
        return members[fits.index(True)]

    return find_only(is_array=False), find_only(is_array=True)


def _is_json_container(value: object) -> bool:
    return isinstance(value, (dict, list))


def _is_json_array(value: object) -> bool:
    return isinstance(value, list)


def _construct_value(value: object, annotation: object) -> object:
    is_container = _is_json_container(value)
    if _is_left_as_sent(annotation) or (not is_container and _is_scalar_left_as_sent(annotation)):
        return value
    origin = get_origin(annotation)
    args = get_args(annotation)
    if origin is Annotated:
        return _construct_value(value, args[0])
    if origin in (Union, UnionType):
        if is_container:
            object_member, array_member = _find_container_members(annotation)
            only = array_member if _is_json_array(value) else object_member
            if only is not None:
                return _construct_value(value, only)
        member = max(args, key=lambda candidate: _shape_score(value, candidate))
        return _construct_value(value, member) if _shape_score(value, member)[0] else value
    if origin is list and isinstance(value, list):
        return [_construct_value(item, args[0]) for item in cast(list[object], value)]
    if origin is dict and isinstance(value, dict):
        return {
            key: _construct_value(item, args[1])
            for key, item in cast(dict[str, object], value).items()
        }
    if isinstance(annotation, type):
        if issubclass(annotation, BaseModel):
            annotation.model_rebuild()
            if annotation.__pydantic_root_model__:
                root = _construct_value(value, annotation.model_fields["root"].annotation)
                return annotation.model_construct(root=root)
            if isinstance(value, dict):
                data = cast(dict[str, object], value)
                values = dict(data)
                fields_set = set(data)
                for name, field in annotation.model_fields.items():
                    key = field.alias if field.alias in data else name
                    if key in data:
                        values[key] = _construct_value(data[key], field.annotation)
                        fields_set.discard(key)
                        fields_set.add(name)
                    elif field.is_required():
                        values[name] = None
                return annotation.model_construct(_fields_set=fields_set, **values)
        elif issubclass(annotation, Enum):
            return next(
                (
                    member
                    for member in annotation
                    if type(member.value) is type(value) and member.value == value
                ),
                value,
            )
    return value


def _shape_score(value: object, annotation: object) -> tuple[int, int]:
    """Choose a union wrapper by JSON kind and known keys, never by field validity.

    Full and trimmed responses share fields. Prefer the model naming more of
    the supplied keys, including nested keys, then fewer missing required keys.
    Ties retain the declared union order. No score can reject a response.
    """
    origin = get_origin(annotation)
    args = get_args(annotation)
    if origin is Annotated:
        return _shape_score(value, args[0])
    if origin in (Union, UnionType):
        return max(_shape_score(value, member) for member in args)
    if origin is list:
        if isinstance(value, list):
            scores = [_shape_score(item, args[0]) for item in cast(list[object], value)]
            return 1 + sum(score[0] for score in scores), sum(score[1] for score in scores)
        return 0, 0
    if origin is dict:
        return int(isinstance(value, dict)), 0
    if isinstance(annotation, type):
        if issubclass(annotation, BaseModel):
            annotation.model_rebuild()
            if annotation.__pydantic_root_model__:
                return _shape_score(value, annotation.model_fields["root"].annotation)
            if isinstance(value, dict):
                data = cast(dict[str, object], value)
                matched, missing = 1, 0
                for name, field in annotation.model_fields.items():
                    key = field.alias if field.alias in data else name
                    if key in data:
                        nested_matched, nested_missing = _shape_score(data[key], field.annotation)
                        matched += 1 + nested_matched
                        missing += nested_missing
                    elif field.is_required():
                        missing -= 1
                return matched, missing
        elif issubclass(annotation, Enum):
            matches = any(
                type(member.value) is type(value) and member.value == value for member in annotation
            )
            return (2 if matches else 0), 0
        else:
            return int(type(value) is annotation), 0
    return 0, 0
