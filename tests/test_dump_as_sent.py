"""Response models dump what the server sent, quietly, without loosening anything else.

Pydantic's serializer compares each value with its declared type and warns on a
mismatch. A constructed response holds values as sent, so for Tapline models
that comparison would only report the server, never the program. The models
serialize each field by its runtime type instead; validation still uses the
declared types, and models outside Tapline keep pydantic's checks.
"""

from __future__ import annotations

import json
from enum import Enum
from typing import Annotated

import pydantic
import pytest
from pydantic import Field

from tapline._models import BaseModel, RootModel
from tapline._resource import SyncAPIResource
from tapline._response import construct_response
from tapline.birdeye import BirdeyeNewListing
from tapline.chatgpt import ChatGPTAnswerChart
from tapline.youtube import CommentsResponse

pytestmark = pytest.mark.filterwarnings("error")


class Colour(str, Enum):
    RED = "red"


class Swatch(BaseModel):
    count: int
    colour: Colour
    note: str | None = None


class Palette(BaseModel):
    name: str
    swatches: list[Swatch]
    primary: Swatch | None = None
    hex_code: Annotated[str | None, Field(alias="$hex")] = None


class Label(RootModel[str]):
    pass


class LabelSet(BaseModel):
    labels: list[Label]


class OwnModel(pydantic.BaseModel):
    count: int


def test_a_drifted_response_dumps_as_sent_without_a_warning() -> None:
    payload = {
        "name": 7,
        "swatches": [{"count": "three", "colour": "teal", "shade": "dark"}, "unexpected"],
        "primary": [1, 2],
        "$hex": False,
        "future": {"nested": [None]},
    }

    palette = construct_response(payload, Palette)

    assert palette.model_dump(mode="json", by_alias=True, exclude_unset=True) == payload
    assert json.loads(palette.model_dump_json(by_alias=True, exclude_unset=True)) == payload


def test_a_drifted_root_model_dumps_as_sent() -> None:
    labels = construct_response({"labels": ["new", 4, {"text": "x"}]}, LabelSet)

    assert labels.model_dump() == {"labels": ["new", 4, {"text": "x"}]}


def test_include_exclude_and_aliases_still_reach_nested_models() -> None:
    palette = construct_response(
        {"name": "warm", "swatches": [{"count": "1", "colour": "red"}], "$hex": "#f00"}, Palette
    )

    dumped = palette.model_dump(
        by_alias=True, exclude_unset=True, exclude={"swatches": {0: {"count"}}}
    )

    assert dumped == {"name": "warm", "swatches": [{"colour": Colour.RED}], "$hex": "#f00"}


def test_a_validated_response_dumps_as_before() -> None:
    palette = Palette.model_validate(
        {"name": "warm", "swatches": [{"count": "2", "colour": "red"}], "$hex": "#f00"}
    )

    assert palette.swatches[0].count == 2
    assert palette.model_dump() == {
        "name": "warm",
        "swatches": [{"count": 2, "colour": Colour.RED, "note": None}],
        "primary": None,
        "hex_code": "#f00",
    }
    assert palette.model_dump(mode="json", exclude_defaults=True, by_alias=True) == {
        "name": "warm",
        "swatches": [{"count": 2, "colour": "red"}],
        "$hex": "#f00",
    }


def test_validation_still_rejects_a_value_of_another_type() -> None:
    with pytest.raises(pydantic.ValidationError) as caught:
        Palette.model_validate({"name": "warm", "swatches": [{"count": "x", "colour": "red"}]})

    assert [error["loc"] for error in caught.value.errors()] == [("swatches", 0, "count")]


def test_a_model_outside_tapline_still_warns() -> None:
    own = OwnModel.model_construct(count="x")

    with pytest.warns(UserWarning, match="Expected `int`"):
        own.model_dump()


@pytest.mark.parametrize(
    ("model", "payload"),
    [
        pytest.param(BirdeyeNewListing, {"devWalletBalance": 0}, id="birdeye-new-listing"),
        pytest.param(
            ChatGPTAnswerChart, {"rows": [{"year": "2021", "coal": 898}]}, id="chatgpt-chart"
        ),
    ],
)
def test_an_integer_where_the_schema_says_number_or_string_dumps_quietly(
    model: type[BaseModel], payload: dict[str, object]
) -> None:
    response = construct_response(payload, model)

    assert response.model_dump(mode="json", exclude_unset=True) == payload


@pytest.mark.parametrize(
    "pagination",
    [None, [], "next", {"next_cursor": 5}, {"completion": "exhausted"}],
    ids=["null", "list", "string", "numeric-cursor", "no-cursor"],
)
def test_a_page_with_malformed_pagination_ends_the_walk(pagination: object) -> None:
    payload = {"video_id": "v", "returned_count": 0, "threads": [], "pagination": pagination}
    fetched: list[str] = []

    def fetch(cursor: str) -> CommentsResponse:
        fetched.append(cursor)
        return construct_response(payload, CommentsResponse)

    pages = list(SyncAPIResource.pages(fetch))

    assert fetched == [""]
    assert len(pages) == 1
