from __future__ import annotations

from .._models import BaseModel
from .json3 import Json3Transcript
from .response_enums import SubtitleFormatValue
from .thumbnail import ThumbnailItem
from .video import ChapterItem

__all__ = [
    "SubtitleLanguages",
    "SubtitleMetadata",
    "SubtitleResponse",
    "SubtitleTrackItem",
    "SubtitleTracksResponse",
]


class SubtitleTrackItem(BaseModel):
    """One language a video has captions in."""

    id: str
    """This exact track, to pass as ``language`` to ``youtube.subtitles`` when a
    video has more than one track in a language."""

    language: str
    """BCP-47 tag to pass as ``language`` to ``youtube.subtitles``."""

    language_name: str | None
    """YouTube's own label, such as ``"English (auto-generated)"``."""

    formats: list[SubtitleFormatValue]
    """Formats this track can be served in, to pass as ``subtitle_format`` to
    ``youtube.subtitles``. Always includes ``srt`` and ``txt``, which Tapline
    derives from whatever YouTube publishes."""


class SubtitleTracksResponse(BaseModel):
    """Response of ``youtube.subtitle_tracks``."""

    video_id: str

    manual_count: int

    auto_count: int

    manual: list[SubtitleTrackItem]
    """Human-authored tracks."""

    auto: list[SubtitleTrackItem]
    """Machine-generated tracks."""


class SubtitleMetadata(BaseModel):
    """The bit of video metadata that comes back alongside a transcript."""

    video_id: str

    title: str | None

    description: str | None
    """The video's full description text."""

    view_count: int | None

    tags: list[str] | None
    """Keywords the uploader set on the video. ``None`` when it has none."""

    channel: str | None

    channel_id: str | None

    duration: int | None
    """Seconds."""

    chapters: list[ChapterItem] | None
    """Chapters the uploader listed in the description. ``None`` when it lists
    none."""

    thumbnail: str | None
    """URL of the video's thumbnail, largest size."""

    thumbnails: list[ThumbnailItem] | None
    """The video's thumbnail in each size."""


class SubtitleLanguages(BaseModel):
    """Every subtitle language a video has, by track kind."""

    manual: list[str]
    """Language codes of the uploader's tracks."""

    auto: list[str]
    """Language codes of YouTube's auto-generated tracks."""


class SubtitleResponse(BaseModel):
    """Response of ``youtube.subtitles``."""

    transcript: str | Json3Transcript
    """The captions, in the ``subtitle_format`` that was requested.

    A :class:`~tapline.youtube.Json3Transcript` when the request asked for
    :attr:`~tapline.youtube.SubtitleFormat.JSON3`, and a ``str`` for every other
    format — ``srt``, ``vtt``, ``ttml`` and ``txt``. Branch on
    ``isinstance(transcript, str)`` to narrow it.
    """

    language: str
    """Language of the served track, which differs from the requested one when a
    ``fallback_languages`` entry was used."""

    track_id: str
    """The :attr:`SubtitleTrackItem.id` of the served track."""

    is_auto_generated: bool
    """Whether the served track was machine-generated."""

    metadata: SubtitleMetadata

    available_languages: SubtitleLanguages
