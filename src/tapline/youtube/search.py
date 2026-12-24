from __future__ import annotations

from typing import TypeAlias

from .._models import BaseModel
from .._pagination import CursorPagination
from .response_enums import LiveStatusValue, SearchResultTypeValue
from .thumbnail import ThumbnailItem

__all__ = ["SearchResponse", "SearchResultItem", "YoutubeSearchResponse"]


class SearchResultItem(BaseModel):
    """One search hit.

    ``result_type`` decides which of the remaining fields carry anything: a
    channel hit has no duration or view count, a playlist hit has no live
    status, and so on.
    """

    result_type: SearchResultTypeValue

    id: str | None
    """Video, channel or playlist ID, according to ``result_type``."""

    title: str | None

    url: str | None

    duration: int | None
    """Seconds."""

    view_count: int | None

    published_time_text: str | None
    """When the video was published, as search labels it, such as ``"3 years
    ago"``. ``None`` on channels and playlists."""

    channel: str | None

    channel_id: str | None

    channel_handle: str | None
    """The channel's handle, such as ``"@CodeWithHarry"``. ``None`` when the
    result does not show it."""

    channel_url: str | None

    thumbnail: str | None
    """URL of the preferred thumbnail, the first entry of ``thumbnails``."""

    thumbnails: list[ThumbnailItem] | None

    channel_thumbnail: str | None
    """URL of the channel's profile picture. ``None`` when the result does not
    show it."""

    description: str | None

    live_status: LiveStatusValue | None

    channel_is_verified: bool | None


class YoutubeSearchResponse(BaseModel):
    """Response of ``youtube.search``."""

    query: str
    """The query as searched, after stripping."""

    returned_count: int

    results: list[SearchResultItem]

    pagination: CursorPagination


SearchResponse: TypeAlias = YoutubeSearchResponse
"""Deprecated: use ``YoutubeSearchResponse``."""
