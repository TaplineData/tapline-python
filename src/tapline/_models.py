"""Pydantic settings every Tapline response model is built on, whatever API it came from."""

from __future__ import annotations

from typing import Any, ClassVar, Generic, TypeVar, cast

import pydantic
from pydantic import ConfigDict, GetCoreSchemaHandler
from pydantic.fields import FieldInfo
from pydantic_core import CoreSchema, core_schema
from typing_extensions import override

__all__ = ["PREFER_ENUM", "BaseModel", "RootModel"]

_RootT = TypeVar("_RootT")


def build_as_sent_schema(schema: CoreSchema) -> CoreSchema:
    """``schema`` with every field of the model it describes serialized as sent.

    Each field validates against its declared type, then passes through an
    ``any`` step. Pydantic serializes a chain by its last step, so the field
    serializes by its runtime type, the way ``SerializeAsAny`` does: no
    warning for an undeclared type, and nested models still apply
    ``include``, ``exclude``, ``by_alias`` and ``exclude_unset`` at every level.
    """
    if schema["type"] == "definitions":
        return build_schema_with(schema, schema=build_as_sent_schema(schema["schema"]))
    if schema["type"] != "model":
        return schema
    return build_schema_with(schema, schema=build_as_sent_fields_schema(schema["schema"]))


def build_as_sent_fields_schema(schema: CoreSchema) -> CoreSchema:
    """A model's fields, or a root model's single value, serialized as sent."""
    if schema["type"] != "model-fields":
        return build_as_sent_value_schema(schema)
    fields: dict[str, core_schema.ModelField] = schema["fields"]
    return build_schema_with(
        schema, fields={name: build_as_sent_field(field) for name, field in fields.items()}
    )


def build_as_sent_field(field: core_schema.ModelField) -> core_schema.ModelField:
    as_sent = build_as_sent_value_schema(field["schema"])
    return cast(core_schema.ModelField, {**field, "schema": as_sent})


def build_as_sent_value_schema(schema: CoreSchema) -> CoreSchema:
    """``schema`` chained to ``any``, inside its default so the default still applies."""
    if schema["type"] == "default":
        return build_schema_with(schema, schema=build_as_sent_value_schema(schema["schema"]))
    return core_schema.chain_schema([schema, core_schema.any_schema()])


def build_schema_with(original: CoreSchema, /, **changes: object) -> CoreSchema:
    """A copy of ``original`` with ``changes`` applied, leaving ``original`` untouched."""
    return cast(CoreSchema, {**original, **changes})


def complete_model_class(model: type[pydantic.BaseModel]) -> None:
    """Build the serializer a forward reference left as a placeholder.

    Serializing a field by its runtime type uses the nested model's own
    serializer, which pydantic builds only once the model's forward references
    resolve. A model validated inside another one can still lack it.
    """
    if not model.__pydantic_complete__:
        model.model_rebuild()


class BaseModel(pydantic.BaseModel):
    """Base class for every Tapline response model.

    Fields the server sends but this client version does not declare are kept
    instead of dropped, so a Tapline release that adds a field cannot break an
    installed client. Read them through :attr:`model_extra`, or as plain
    attributes.

    The HTTP client constructs responses without validation. Missing required
    fields read as ``None``; unexpected values are preserved as sent, and
    ``model_dump`` and ``model_dump_json`` return them unchanged without a
    serializer warning. Explicit calls to ``model_validate`` still validate
    against the declared schema.

    :attr:`model_fields_set` names the fields the server actually sent. That is
    the reliable way to tell an omitted field from one the server sent as
    ``null`` — it matters for the ``fields`` projection on
    :class:`~tapline.youtube.VideoMetadataResponse`.
    """

    model_config: ClassVar[ConfigDict] = ConfigDict(extra="allow")

    @classmethod
    @override
    def __get_pydantic_core_schema__(
        cls, source: type[pydantic.BaseModel], handler: GetCoreSchemaHandler
    ) -> CoreSchema:
        return build_as_sent_schema(handler(source))

    @override
    def model_post_init(self, context: Any, /) -> None:
        complete_model_class(type(self))


class RootModel(pydantic.RootModel[_RootT], Generic[_RootT]):
    """Base class for every Tapline response type that is a single JSON value.

    Like :class:`BaseModel`, it dumps a value the server sent as sent, whatever
    type the schema declares for it.
    """

    @classmethod
    @override
    def __get_pydantic_core_schema__(
        cls, source: type[pydantic.BaseModel], handler: GetCoreSchemaHandler
    ) -> CoreSchema:
        return build_as_sent_schema(handler(source))

    @override
    def model_post_init(self, context: Any, /) -> None:
        complete_model_class(type(self))


PREFER_ENUM: FieldInfo = pydantic.Field(union_mode="left_to_right")
"""Pydantic's smart union would match ``str`` first and strip every enum member."""
