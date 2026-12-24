"""What the response models accept, reject, and preserve.

The payloads below are hand-written to state one shape each — a nullable field
left null, an unknown enum value, a projected metadata record. Real captured
responses are replayed separately, in ``test_fixture_payloads``.
"""

from __future__ import annotations

from typing import Any

import pytest
from pydantic import BaseModel, ValidationError

from schema_drift import assert_matches_schema
from tapline import CursorCompletion, CursorPagination
from tapline.youtube import (
    ChannelContentType,
    ChannelResponse,
    ChannelVideoItem,
    ChannelVideosResponse,
    ChapterItem,
    CommentsResponse,
    Ext,
    FormatItem,
    FormatsResponse,
    HeatmapResponse,
    Json3Transcript,
    LiveStatus,
    PlaylistResponse,
    Protocol,
    RepliesResponse,
    SearchResultType,
    SubtitleFormat,
    SubtitleLanguages,
    SubtitleMetadata,
    SubtitleResponse,
    SubtitleTracksResponse,
    VideoListItem,
    VideoMetadataResponse,
    YoutubeSearchResponse,
)

VIDEO_ID = "dQw4w9WgXcQ"
CHANNEL_ID = "UCuAXFkgsw1L7xaCfnd5JJOw"
THUMBNAIL = {"url": f"https://i.ytimg.com/vi/{VIDEO_ID}/hqdefault.jpg", "width": 480, "height": 360}
CHANNEL_AVATAR = "https://yt3.ggpht.com/avatar=s88"

SEARCH_RESULT = {
    "result_type": "video",
    "id": VIDEO_ID,
    "title": "Rick Astley - Never Gonna Give You Up",
    "url": f"https://www.youtube.com/watch?v={VIDEO_ID}",
    "duration": 212,
    "view_count": 1_600_000_000,
    "published_time_text": "16 years ago",
    "channel": "Rick Astley",
    "channel_id": CHANNEL_ID,
    "channel_handle": "@RickAstleyYT",
    "channel_url": f"https://www.youtube.com/channel/{CHANNEL_ID}",
    "thumbnail": THUMBNAIL["url"],
    "thumbnails": [THUMBNAIL],
    "channel_thumbnail": CHANNEL_AVATAR,
    "description": None,
    "live_status": "not_live",
    "channel_is_verified": True,
}

SEARCH_CURSOR = "EpcDEgtyaWNrIGFzdGxleQ"

SEARCH = {
    "query": "rick astley",
    "returned_count": 1,
    "results": [SEARCH_RESULT],
    "pagination": {"next_cursor": SEARCH_CURSOR, "completion": None},
}

CHANNEL = {
    "channel_id": CHANNEL_ID,
    "channel": "Rick Astley",
    "channel_url": f"https://www.youtube.com/channel/{CHANNEL_ID}",
    "handle": "@RickAstleyYT",
    "handle_url": "https://www.youtube.com/@RickAstleyYT",
    "description": "Official YouTube channel.",
    "links": ["https://www.rickastley.co.uk/"],
    "titled_links": [{"title": "Website", "url": "https://www.rickastley.co.uk/"}],
    "facebook_profile_id": "RickAstley",
    "channel_follower_count": 4_600_000,
    "video_count": 340,
    "view_count": 3_900_000_000,
    "is_verified": True,
    "joined_date": "2006-10-24",
    "tags": ["music"],
    "country": "United Kingdom",
    "has_business_email": True,
    "thumbnail": THUMBNAIL["url"],
    "thumbnails": [THUMBNAIL],
    "banner": "https://yt3.googleusercontent.com/banner=w2560",
    "available_content_types": ["videos", "shorts"],
    "content_tab_count": 2,
    "playlist_count": 2,
}

CHANNEL_VIDEOS = {
    "channel_id": CHANNEL_ID,
    "channel_follower_count": 4_600_000,
    "returned_count": 1,
    "videos": [
        {
            "video_id": VIDEO_ID,
            "title": "A short",
            "url": f"https://www.youtube.com/shorts/{VIDEO_ID}",
            "view_count": 1000,
            "published_time_text": None,
            "channel": "Rick Astley",
            "channel_id": CHANNEL_ID,
            "channel_handle": "@RickAstleyYT",
            "channel_url": f"https://www.youtube.com/channel/{CHANNEL_ID}",
            "content_type": "shorts",
            "thumbnail": THUMBNAIL["url"],
            "thumbnails": [THUMBNAIL],
            "channel_thumbnail": THUMBNAIL["url"],
            "like_count": None,
            "live_status": None,
            "channel_is_verified": None,
        }
    ],
    "pagination": {"next_cursor": "4qmFsgKPARIY", "completion": None},
}

PLAYLIST = {
    "playlist_id": "PLbpi6ZahtOH6Blw3RGYpWkSByi_T7Rygb",
    "title": "Greatest Hits",
    "description": None,
    "channel": "Rick Astley",
    "channel_id": CHANNEL_ID,
    "channel_url": f"https://www.youtube.com/channel/{CHANNEL_ID}",
    "handle": "@RickAstleyYT",
    "handle_url": "https://www.youtube.com/@RickAstleyYT",
    "thumbnail": THUMBNAIL["url"],
    "thumbnails": [THUMBNAIL],
    "view_count": 99,
    "modified_date": "2024-11-02",
    "total_count": 40,
    "webpage_url": "https://www.youtube.com/playlist?list=PLbpi6ZahtOH6Blw3RGYpWkSByi_T7Rygb",
    "returned_count": 0,
    "entries": [],
    "pagination": {"next_cursor": None, "completion": None},
}

METADATA = {
    "video_id": VIDEO_ID,
    "title": "Rick Astley - Never Gonna Give You Up",
    "duration": 212,
    "duration_string": "3:32",
    "upload_date": "2009-10-25",
    "view_count": 1_600_000_000,
    "like_count": 18_000_000,
    "thumbnails": [THUMBNAIL],
    "tags": ["rick astley"],
    "live_status": "not_live",
    "availability": "public",
    "media_type": "video",
    "chapters": [{"start_time": 0.0, "end_time": 42.5, "title": "Intro"}],
    "heatmap": [{"start_time": 0.0, "end_time": 2.12, "value": 1.0}],
}

SUBTITLE_TRACKS = {
    "video_id": VIDEO_ID,
    "manual_count": 1,
    "auto_count": 1,
    "manual": [
        {
            "id": "en",
            "language": "en",
            "language_name": "English",
            "formats": ["srt", "vtt", "json3", "ttml", "txt"],
        }
    ],
    "auto": [
        {"id": "pt-BR", "language": "pt-BR", "language_name": None, "formats": ["srt", "txt"]}
    ],
}

SUBTITLE_METADATA = {
    "video_id": VIDEO_ID,
    "title": "Rick Astley - Never Gonna Give You Up",
    "description": "0:00 Intro\n0:42 Chorus",
    "view_count": 1_600_000_000,
    "tags": ["rick astley"],
    "channel": "Rick Astley",
    "channel_id": CHANNEL_ID,
    "duration": 212,
    "chapters": [{"start_time": 0.0, "end_time": 42.0, "title": "Intro"}],
}

SUBTITLE_LANGUAGES = {"manual": ["en"], "auto": ["en", "pt-BR"]}

SUBTITLE_AVAILABLE_TRACKS = [
    {"track_id": "en", "language": "en", "language_name": "English", "is_auto_generated": False}
]

SUBTITLES = {
    "transcript": "1\n00:00:01,040 --> 00:00:03,040\nWe're no strangers\n",
    "language": "en",
    "track_id": "en",
    "is_auto_generated": True,
    "is_fallback": False,
    "metadata": SUBTITLE_METADATA,
    "available_languages": SUBTITLE_LANGUAGES,
    "available_tracks": SUBTITLE_AVAILABLE_TRACKS,
}

JSON3_TRANSCRIPT = {
    "wireMagic": "pb3",
    "pens": [{"bO": 0}],
    "wsWinStyles": [{"mhModeHint": 2}],
    "wpWinPositions": [{"apPoint": 6}],
    "events": [
        {
            "tStartMs": 1040,
            "dDurationMs": 2000,
            "wWinId": 1,
            "segs": [{"utf8": "We're no strangers", "tOffsetMs": 0, "acAsrConf": 255}],
        }
    ],
}

COMMENTS = {
    "video_id": VIDEO_ID,
    "total_count": 5_100,
    "returned_count": 1,
    "threads": [
        {
            "comment": {
                "comment_id": "UgxKREWxIgDrw8w2e_Z4AaABAg",
                "text": "Never gonna give you up",
                "like_count": 4200,
                "dislike_count": None,
                "timestamp": 1_699_000_000,
                "published_at": "3 years ago",
                "published_time_text": "3 years ago",
                "reply_count": 0,
                "is_pinned": False,
                "is_favorited": True,
                "author": "@someone",
                "author_id": CHANNEL_ID,
                "author_thumbnail": THUMBNAIL["url"],
                "author_url": f"https://www.youtube.com/channel/{CHANNEL_ID}",
                "author_is_verified": False,
                "author_is_uploader": False,
                "html": "<b>Never</b> gonna give you up",
            },
            "replies_cursor": "Eg0SC2RRdzR3OVdnWGNR",
        }
    ],
    "pagination": {"next_cursor": None, "completion": "depth_limit"},
}

REPLIES = {
    "video_id": VIDEO_ID,
    "comment_id": "UgxKREWxIgDrw8w2e_Z4AaABAg",
    "returned_count": 0,
    "replies": [],
    "pagination": {"next_cursor": None, "completion": "exhausted"},
}

NULL_FORMAT: dict[str, Any] = {
    "format_id": None,
    "format_note": None,
    "ext": None,
    "protocol": None,
    "acodec": None,
    "vcodec": None,
    "url": None,
    "width": None,
    "height": None,
    "fps": None,
    "audio_ext": None,
    "video_ext": None,
    "vbr": None,
    "abr": None,
    "tbr": None,
    "resolution": None,
    "aspect_ratio": None,
    "filesize": None,
    "filesize_approx": None,
    "asr": None,
    "audio_channels": None,
    "quality": None,
    "has_drm": None,
    "language": None,
    "language_preference": None,
    "preference": None,
    "dynamic_range": None,
    "container": None,
    "source_preference": None,
    "format": None,
}
"""Every key ``FormatItem`` declares, all null, spelled out rather than derived
from the model — a field the model drops has to fail somewhere."""

FORMATS = {
    "video_id": VIDEO_ID,
    "format_count": 2,
    "formats": [
        {
            "format_id": "140",
            "format_note": "medium",
            "ext": "m4a",
            "protocol": "https",
            "acodec": "mp4a.40.2",
            "vcodec": "none",
            "url": "https://rr3---sn-example.googlevideo.com/videoplayback",
            "width": None,
            "height": None,
            "fps": None,
            "audio_ext": "m4a",
            "video_ext": "none",
            "vbr": None,
            "abr": 129.469,
            "tbr": 129.469,
            "resolution": "audio only",
            "aspect_ratio": None,
            "filesize": 3_432_338,
            "filesize_approx": None,
            "asr": 44100,
            "audio_channels": 2,
            "quality": 3,
            "has_drm": False,
            "language": "en",
            "language_preference": 10,
            "preference": None,
            "dynamic_range": None,
            "container": "m4a_dash",
            "source_preference": -1,
            "format": "140 - audio only (medium)",
        },
        NULL_FORMAT,
    ],
}

HEATMAP = {
    "video_id": VIDEO_ID,
    "heatmap": [
        {"start_time": 0.0, "end_time": 2.12, "value": 1.0},
        {"start_time": 2.12, "end_time": 4.24, "value": 0.42},
    ],
}

RESPONSES: dict[str, tuple[type[BaseModel], dict[str, Any]]] = {
    "search": (YoutubeSearchResponse, SEARCH),
    "channel": (ChannelResponse, CHANNEL),
    "channel_videos": (ChannelVideosResponse, CHANNEL_VIDEOS),
    "playlist": (PlaylistResponse, PLAYLIST),
    "metadata": (VideoMetadataResponse, METADATA),
    "subtitles": (SubtitleResponse, SUBTITLES),
    "subtitle_tracks": (SubtitleTracksResponse, SUBTITLE_TRACKS),
    "comments": (CommentsResponse, COMMENTS),
    "comment_replies": (RepliesResponse, REPLIES),
    "formats": (FormatsResponse, FORMATS),
    "heatmap": (HeatmapResponse, HEATMAP),
}


class TestEveryResponse:
    @pytest.mark.parametrize("endpoint", list(RESPONSES), ids=list(RESPONSES))
    def test_a_representative_payload_survives_a_round_trip(self, endpoint: str) -> None:
        model, payload = RESPONSES[endpoint]

        parsed = model.model_validate(payload)

        assert parsed.model_dump(mode="json", exclude_unset=True) == payload

    @pytest.mark.parametrize("endpoint", list(RESPONSES), ids=list(RESPONSES))
    def test_a_representative_payload_declares_every_field_it_carries(self, endpoint: str) -> None:
        model, payload = RESPONSES[endpoint]

        assert_matches_schema(f"youtube {endpoint}", model, payload)

    def test_search_results_arrive_typed(self) -> None:
        result = YoutubeSearchResponse.model_validate(SEARCH).results[0]

        assert result.result_type is SearchResultType.VIDEO
        assert result.live_status is LiveStatus.NOT_LIVE
        assert result.duration == 212
        assert result.thumbnails is not None
        assert result.thumbnails[0].width == 480

    def test_a_search_page_says_where_the_next_one_starts(self) -> None:
        pagination = YoutubeSearchResponse.model_validate(SEARCH).pagination

        assert pagination.next_cursor == SEARCH_CURSOR
        assert pagination.completion is None

    def test_channel_tabs_arrive_typed(self) -> None:
        channel = ChannelResponse.model_validate(CHANNEL)

        assert channel.available_content_types == [
            ChannelContentType.VIDEOS,
            ChannelContentType.SHORTS,
        ]
        assert channel.content_tab_count == 2

    def test_a_channel_lists_its_profile_counts_and_links(self) -> None:
        channel = ChannelResponse.model_validate(CHANNEL)

        assert channel.video_count == 340
        assert channel.view_count == 3_900_000_000
        assert channel.is_verified is True
        assert channel.joined_date == "2006-10-24"
        assert channel.country == "United Kingdom"
        assert channel.links == ["https://www.rickastley.co.uk/"]
        assert channel.facebook_profile_id == "RickAstley"
        assert channel.banner == "https://yt3.googleusercontent.com/banner=w2560"

    def test_a_channel_video_names_its_tab_and_channel_handle(self) -> None:
        video = ChannelVideosResponse.model_validate(CHANNEL_VIDEOS).videos[0]

        assert isinstance(video, ChannelVideoItem)
        assert isinstance(video, VideoListItem)
        assert video.content_type is ChannelContentType.SHORTS
        assert video.channel_handle == "@RickAstleyYT"
        assert video.channel_thumbnail == THUMBNAIL["url"]
        assert video.published_time_text is None

    def test_a_search_result_carries_its_published_time_label(self) -> None:
        result = YoutubeSearchResponse.model_validate(SEARCH).results[0]

        assert result.published_time_text == "16 years ago"

    def test_a_search_result_names_its_channel_handle_and_picture(self) -> None:
        result = YoutubeSearchResponse.model_validate(SEARCH).results[0]

        assert result.channel_handle == "@RickAstleyYT"
        assert result.channel_thumbnail == CHANNEL_AVATAR

    def test_a_channel_says_whether_it_lists_a_business_email(self) -> None:
        assert ChannelResponse.model_validate(CHANNEL).has_business_email is True
        hidden = ChannelResponse.model_validate({**CHANNEL, "has_business_email": None})

        assert hidden.has_business_email is None

    def test_a_channel_videos_page_carries_the_subscriber_count(self) -> None:
        page = ChannelVideosResponse.model_validate(CHANNEL_VIDEOS)

        assert page.channel_follower_count == 4_600_000

    def test_a_comments_page_carries_the_video_comment_total(self) -> None:
        comments = CommentsResponse.model_validate(COMMENTS)

        assert comments.total_count == 5_100
        assert comments.returned_count == 1

    def test_a_listing_entry_may_omit_its_duration(self) -> None:
        video = ChannelVideosResponse.model_validate(CHANNEL_VIDEOS).videos[0]

        assert video.duration is None
        assert "duration" not in video.model_fields_set

    def test_pagination_arrives_typed(self) -> None:
        comments = CommentsResponse.model_validate(COMMENTS)

        assert comments.pagination.next_cursor is None
        assert comments.pagination.completion is CursorCompletion.DEPTH_LIMIT
        assert comments.threads[0].replies_cursor == "Eg0SC2RRdzR3OVdnWGNR"

    def test_subtitle_track_formats_arrive_typed(self) -> None:
        tracks = SubtitleTracksResponse.model_validate(SUBTITLE_TRACKS)

        assert tracks.manual[0].formats == list(SubtitleFormat)
        assert tracks.auto[0].formats == [SubtitleFormat.SRT, SubtitleFormat.TXT]

    def test_a_track_carries_the_id_that_requests_it(self) -> None:
        tracks = SubtitleTracksResponse.model_validate(SUBTITLE_TRACKS)

        assert [track.id for track in tracks.manual + tracks.auto] == ["en", "pt-BR"]

    def test_a_thumbnail_without_a_url_does_not_reject_the_response(self) -> None:
        blank = {"url": None, "width": None, "height": None}

        parsed = ChannelResponse.model_validate({**CHANNEL, "thumbnails": [blank, THUMBNAIL]})

        assert parsed.thumbnails[0].url is None
        assert parsed.thumbnails[1].url == THUMBNAIL["url"]

    def test_a_heatmap_may_be_absent(self) -> None:
        empty = HeatmapResponse.model_validate({"video_id": VIDEO_ID, "heatmap": None})

        assert empty.heatmap is None

    def test_heatmap_slices_arrive_as_floats(self) -> None:
        heatmap = HeatmapResponse.model_validate(HEATMAP).heatmap

        assert heatmap is not None
        assert [slice_.value for slice_ in heatmap] == [1.0, 0.42]
        assert heatmap[1].start_time == heatmap[0].end_time

    def test_every_format_field_may_be_null(self) -> None:
        formats = FormatsResponse.model_validate(FORMATS)

        assert formats.formats[0].ext is Ext.M4A
        assert formats.formats[0].protocol is Protocol.HTTPS
        assert formats.formats[1].format_id is None
        assert formats.formats[1].model_dump() == NULL_FORMAT


class TestSubtitleTranscript:
    def test_an_srt_transcript_stays_a_string(self) -> None:
        response = SubtitleResponse.model_validate(SUBTITLES)

        assert isinstance(response.transcript, str)
        assert response.transcript.startswith("1\n")
        assert response.is_auto_generated is True
        assert response.metadata.duration == 212

    def test_a_transcript_lists_every_language_the_video_has(self) -> None:
        response = SubtitleResponse.model_validate(SUBTITLES)

        assert isinstance(response.available_languages, SubtitleLanguages)
        assert response.available_languages.manual == ["en"]
        assert response.available_languages.auto == ["en", "pt-BR"]

    def test_a_transcript_carries_the_video_details(self) -> None:
        metadata = SubtitleResponse.model_validate(SUBTITLES).metadata

        assert metadata.view_count == 1_600_000_000
        assert metadata.description == "0:00 Intro\n0:42 Chorus"
        assert metadata.tags == ["rick astley"]
        assert metadata.chapters is not None
        assert isinstance(metadata.chapters[0], ChapterItem)
        assert metadata.chapters[0].end_time == 42.0
        assert "thumbnail" not in SubtitleMetadata.model_fields
        assert "thumbnails" not in SubtitleMetadata.model_fields

    def test_a_transcript_of_an_untagged_unchaptered_video_has_null_details(self) -> None:
        bare = {**SUBTITLE_METADATA, "tags": None, "chapters": None}

        metadata = SubtitleResponse.model_validate({**SUBTITLES, "metadata": bare}).metadata

        assert metadata.tags is None
        assert metadata.chapters is None

    def test_a_transcript_names_the_track_it_was_served_from(self) -> None:
        response = SubtitleResponse.model_validate(
            {**SUBTITLES, "language": "en", "track_id": "en.uYU-mmqFLq8"}
        )

        assert response.language == "en"
        assert response.track_id == "en.uYU-mmqFLq8"

    def test_a_json3_transcript_becomes_an_object(self) -> None:
        response = SubtitleResponse.model_validate(
            {
                "transcript": JSON3_TRANSCRIPT,
                "language": "en",
                "track_id": "en",
                "is_auto_generated": True,
                "is_fallback": False,
                "metadata": SUBTITLE_METADATA,
                "available_languages": SUBTITLE_LANGUAGES,
                "available_tracks": SUBTITLE_AVAILABLE_TRACKS,
            }
        )

        assert isinstance(response.transcript, Json3Transcript)
        assert response.transcript.wireMagic == "pb3"
        assert response.transcript.events[0].tStartMs == 1040
        assert response.transcript.events[0].segs[0].utf8 == "We're no strangers"
        assert response.transcript.events[0].segs[0].acAsrConf == 255


class TestUpstreamChange:
    @pytest.mark.parametrize(
        ("field", "value"),
        [
            ("ext", "avi"),
            ("protocol", "https+https"),
            ("audio_ext", "opus"),
            ("video_ext", "av01"),
            ("dynamic_range", "HDR27"),
            ("container", "flv_dash"),
        ],
    )
    def test_an_unknown_format_enum_arrives_verbatim(self, field: str, value: str) -> None:
        parsed = FormatItem.model_validate({field: value})

        assert getattr(parsed, field) == value
        assert type(getattr(parsed, field)) is str

    @pytest.mark.parametrize(
        ("field", "value"),
        [("live_status", "is_premiering"), ("availability", "gifted"), ("media_type", "podcast")],
    )
    def test_an_unknown_video_enum_arrives_verbatim(self, field: str, value: str) -> None:
        parsed = VideoMetadataResponse.model_validate({"video_id": VIDEO_ID, field: value})

        assert getattr(parsed, field) == value
        assert type(getattr(parsed, field)) is str

    def test_a_known_value_still_arrives_as_an_enum_member(self) -> None:
        parsed = FormatItem.model_validate({"ext": "mp4", "protocol": "https"})

        assert parsed.ext is Ext.MP4
        assert parsed.protocol is Protocol.HTTPS

    def test_an_unknown_field_is_kept_rather_than_dropped(self) -> None:
        parsed = HeatmapResponse.model_validate({**HEATMAP, "sampling_rate": 100})

        assert parsed.model_extra == {"sampling_rate": 100}
        assert parsed.model_dump()["sampling_rate"] == 100

    def test_a_new_search_result_type_does_not_reject_the_search(self) -> None:
        payload = {**SEARCH, "results": [{**SEARCH_RESULT, "result_type": "podcast"}]}

        result = YoutubeSearchResponse.model_validate(payload).results[0]

        assert result.result_type == "podcast"
        assert type(result.result_type) is str

    def test_a_new_channel_tab_does_not_reject_the_channel(self) -> None:
        payload = {**CHANNEL, "available_content_types": ["videos", "podcasts"]}

        tabs = ChannelResponse.model_validate(payload).available_content_types

        assert tabs is not None
        assert tabs == [ChannelContentType.VIDEOS, "podcasts"]
        assert type(tabs[1]) is str

    def test_a_new_cursor_completion_does_not_reject_the_page(self) -> None:
        parsed = CursorPagination.model_validate({"next_cursor": None, "completion": "time_limit"})

        assert parsed.completion == "time_limit"
        assert type(parsed.completion) is str

    def test_a_newly_served_subtitle_format_does_not_reject_the_track_list(self) -> None:
        track = {"id": "en", "language": "en", "language_name": None, "formats": ["srt", "srv3"]}

        parsed = SubtitleTracksResponse.model_validate({**SUBTITLE_TRACKS, "auto": [track]})

        assert parsed.auto[0].formats == [SubtitleFormat.SRT, "srv3"]


class TestMetadataProjection:
    def test_a_projected_payload_parses(self) -> None:
        parsed = VideoMetadataResponse.model_validate({"video_id": VIDEO_ID, "title": "A title"})

        assert parsed.video_id == VIDEO_ID
        assert parsed.title == "A title"
        assert parsed.view_count is None
        assert parsed.thumbnails == []

    def test_an_omitted_field_is_distinguishable_from_a_null_one(self) -> None:
        parsed = VideoMetadataResponse.model_validate(
            {"video_id": VIDEO_ID, "title": None, "duration": 212}
        )

        assert parsed.model_fields_set == {"video_id", "title", "duration"}
        assert parsed.model_dump(exclude_unset=True) == {
            "video_id": VIDEO_ID,
            "title": None,
            "duration": 212,
        }

    def test_video_id_is_the_one_field_a_projection_cannot_drop(self) -> None:
        with pytest.raises(ValidationError):
            VideoMetadataResponse.model_validate({"title": "A title"})
