"""Every type the YouTube endpoints send and accept.

::

    from tapline import SyncTaplineClient
    from tapline.youtube import SearchSort, YoutubeSearchResponse

    with SyncTaplineClient() as tapline:
        results: YoutubeSearchResponse = tapline.youtube.search(
            query="game of thrones", sort=SearchSort.VIEW_COUNT
        )

One module per API keeps names such as :class:`SearchResponse` and
:class:`SearchSort` free for the next API to use as well. The names shared by
every API — the clients, the exception hierarchy, :class:`~tapline.BaseModel`
and :class:`~tapline.CursorPagination` — stay at the root, in :mod:`tapline`.

``tapline.youtube`` the module is where the types live; ``tapline.youtube`` the
attribute on a client is where the eleven methods live.
"""

from __future__ import annotations

from .channel import ChannelLink, ChannelResponse, ChannelVideoItem, ChannelVideosResponse
from .comment import CommentItem, CommentsResponse, CommentThread, RepliesResponse
from .format import FormatItem, FormatsResponse
from .heatmap import HeatmapItem, HeatmapResponse
from .json3 import Json3Event, Json3Segment, Json3Transcript
from .playlist import PlaylistResponse
from .request_enums import (
    ChannelContentType,
    ChannelContentTypeParam,
    ChannelVideoSort,
    ChannelVideoSortParam,
    CommentSortOrder,
    CommentSortOrderParam,
    Feature,
    FeatureParam,
    SearchSort,
    SearchSortParam,
    SearchType,
    SearchTypeParam,
    SubtitleFormat,
    SubtitleFormatParam,
    SubtitleSource,
    SubtitleSourceParam,
    UploadDate,
    UploadDateParam,
    VideoDuration,
    VideoDurationParam,
)
from .response_enums import (
    AudioExt,
    AudioExtValue,
    Availability,
    AvailabilityValue,
    ChannelContentTypeValue,
    Container,
    ContainerValue,
    DynamicRange,
    DynamicRangeValue,
    Ext,
    ExtValue,
    LiveStatus,
    LiveStatusValue,
    MediaType,
    MediaTypeValue,
    Protocol,
    ProtocolValue,
    SearchResultType,
    SearchResultTypeValue,
    SubtitleFormatValue,
    VideoExt,
    VideoExtValue,
)
from .search import SearchResponse, SearchResultItem, YoutubeSearchResponse
from .subtitle import (
    AvailableSubtitleTrack,
    SubtitleLanguages,
    SubtitleMetadata,
    SubtitleResponse,
    SubtitleTrackItem,
    SubtitleTracksResponse,
)
from .thumbnail import ThumbnailItem
from .video import ChapterItem, VideoListItem, VideoMetadataResponse

__all__ = [
    "AudioExt",
    "AudioExtValue",
    "Availability",
    "AvailabilityValue",
    "AvailableSubtitleTrack",
    "ChannelContentType",
    "ChannelContentTypeParam",
    "ChannelContentTypeValue",
    "ChannelLink",
    "ChannelResponse",
    "ChannelVideoItem",
    "ChannelVideoSort",
    "ChannelVideoSortParam",
    "ChannelVideosResponse",
    "ChapterItem",
    "CommentItem",
    "CommentSortOrder",
    "CommentSortOrderParam",
    "CommentThread",
    "CommentsResponse",
    "Container",
    "ContainerValue",
    "DynamicRange",
    "DynamicRangeValue",
    "Ext",
    "ExtValue",
    "Feature",
    "FeatureParam",
    "FormatItem",
    "FormatsResponse",
    "HeatmapItem",
    "HeatmapResponse",
    "Json3Event",
    "Json3Segment",
    "Json3Transcript",
    "LiveStatus",
    "LiveStatusValue",
    "MediaType",
    "MediaTypeValue",
    "PlaylistResponse",
    "Protocol",
    "ProtocolValue",
    "RepliesResponse",
    "SearchResponse",
    "SearchResultItem",
    "SearchResultType",
    "SearchResultTypeValue",
    "SearchSort",
    "SearchSortParam",
    "SearchType",
    "SearchTypeParam",
    "SubtitleFormat",
    "SubtitleFormatParam",
    "SubtitleFormatValue",
    "SubtitleLanguages",
    "SubtitleMetadata",
    "SubtitleResponse",
    "SubtitleSource",
    "SubtitleSourceParam",
    "SubtitleTrackItem",
    "SubtitleTracksResponse",
    "ThumbnailItem",
    "UploadDate",
    "UploadDateParam",
    "VideoDuration",
    "VideoDurationParam",
    "VideoExt",
    "VideoExtValue",
    "VideoListItem",
    "VideoMetadataResponse",
    "YoutubeSearchResponse",
]
