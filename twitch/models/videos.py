"""
The MIT License (MIT)

Copyright (c) 2026-present Snifo

Permission is hereby granted, free of charge, to any person obtaining a
copy of this software and associated documentation files (the "Software"),
to deal in the Software without restriction, including without limitation
the rights to use, copy, modify, merge, publish, distribute, sublicense,
and/or sell copies of the Software, and to permit persons to whom the
Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in
all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS
OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NON-INFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING
FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER
DEALINGS IN THE SOFTWARE.
"""

from __future__ import annotations

from typing import Literal, overload, TYPE_CHECKING, List

from .users import User
from ..utils import parse_datetime

if TYPE_CHECKING:
    from datetime import datetime

    from ..types.api.videos import (
        VideoDict,
        VideoKey,
        VideoMutedSegmentDict,
        VideoMutedSegmentKey,
    )

__all__ = (
    'Video',
    'VideoMutedSegment',
)


class VideoMutedSegment:
    """
    Audio segment muted by Twitch Audio Recognition within a video.

    Methods
    -------
    duration
        Duration of the muted segment, in seconds.
    offset
        Offset from the beginning of the video to where the muted segment starts.
    """

    __slots__ = ('_data',)

    def __init__(self, data: VideoMutedSegmentDict) -> None:
        self._data: VideoMutedSegmentDict = data

    @overload
    def __getitem__(self, key: Literal['duration']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['offset']) -> int: ...

    def __getitem__(self, key: VideoMutedSegmentKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"VideoMutedSegment(duration={self.duration!r}, "
            f"offset={self.offset!r})"
        )

    @property
    def duration(self) -> int:
        """
        Duration of the muted segment, in seconds.

        Returns
        -------
        int
            Muted segment duration in seconds.
        """
        return self._data['duration']

    @property
    def offset(self) -> int:
        """
        Offset from the beginning of the video where the muted segment begins.

        Returns
        -------
        int
            Start offset in seconds.
        """
        return self._data['offset']

    def to_dict(self) -> VideoMutedSegmentDict:
        """
        Return a shallow copy of the underlying muted segment dictionary.

        Returns
        -------
        VideoMutedSegmentDict
            Copy of the muted segment data.
        """
        return self._data.copy()


class Video:
    """
    Published Twitch video (VOD, highlight, upload, or premiere).

    Methods
    -------
    id
        ID that identifies the video.
    stream_id
        ID of the originating stream for archived broadcasts, if applicable.
    user
        Broadcaster that owns the video.
    title
        Video's title.
    description
        Video's description.
    created_at
        UTC date and time when the video was created.
    published_at
        UTC date and time when the video was published, if published.
    url
        Video's URL.
    thumbnail_url
        Templated URL to a thumbnail image of the video.
    viewable
        Video's viewable state.
    view_count
        Number of times users have watched the video.
    language
        Language that the video was broadcast in.
    type
        Video's type.
    duration
        Video's length formatted with hours, minutes, and seconds.
    muted_segments
        Audio segments muted by Twitch Audio Recognition, if available.
    """

    __slots__ = ('_data',)

    def __init__(self, data: VideoDict) -> None:
        self._data: VideoDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['stream_id']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['title']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['description']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['created_at']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['published_at']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['url']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['thumbnail_url']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['viewable']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['view_count']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['language']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['type']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['duration']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['muted_segments']) -> List[VideoMutedSegmentDict] | None: ...

    def __getitem__(self, key: VideoKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"Video(id={self.id!r}, "
            f"stream_id={self.stream_id!r}, "
            f"user={self.user!r}, "
            f"title={self.title!r}, "
            f"description={self.description!r}, "
            f"created_at={self.created_at!r}, "
            f"published_at={self.published_at!r}, "
            f"url={self.url!r}, "
            f"thumbnail_url={self.thumbnail_url!r}, "
            f"viewable={self.viewable!r}, "
            f"view_count={self.view_count!r}, "
            f"language={self.language!r}, "
            f"type={self.type!r}, "
            f"duration={self.duration!r}, "
            f"muted_segments={self.muted_segments!r})"
        )

    @property
    def id(self) -> str:
        """
        ID that identifies the video.

        Returns
        -------
        str
            Video ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Video):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def stream_id(self) -> str | None:
        """
        ID of the stream that the video originated from if its type is ``'archive'``.

        Returns
        -------
        str | None
            Stream ID for archived broadcasts, otherwise ``None``.
        """
        return self._data['stream_id']

    @property
    def user(self) -> User:
        """
        Broadcaster that owns the video.

        Returns
        -------
        User
            Broadcaster user identity.
        """
        return User(
            {
                'id': self._data['user_id'],
                'login': self._data['user_login'],
                'name': self._data['user_name'],
            }
        )

    @property
    def title(self) -> str:
        """
        Video's title.

        Returns
        -------
        str
            Video title.
        """
        return self._data['title']

    @property
    def description(self) -> str:
        """
        Video's description.

        Returns
        -------
        str
            Video description text.
        """
        return self._data['description']

    @property
    def created_at(self) -> datetime:
        """
        UTC date and time when the video was created.

        Returns
        -------
        datetime
            Timezone-aware UTC creation timestamp.
        """
        return parse_datetime(self._data['created_at'])

    @property
    def published_at(self) -> datetime | None:
        """
        UTC date and time when the video was published.

        Returns
        -------
        datetime | None
            Timezone-aware UTC publication timestamp, or ``None`` if unpublished.
        """
        published_at = self._data['published_at']
        return parse_datetime(published_at) if published_at else None

    @property
    def url(self) -> str:
        """
        Video's URL.

        Returns
        -------
        str
            Canonical Twitch video URL.
        """
        return self._data['url']

    @property
    def thumbnail_url(self) -> str:
        """
        URL template to a thumbnail image of the video.

        Returns
        -------
        str
            Thumbnail URL containing ``'%{width}'`` and ``'%{height}'`` placeholders.
        """
        return self._data['thumbnail_url']

    @property
    def viewable(self) -> str:
        """
        Video's viewable state.

        Returns
        -------
        str
            Visibility status (typically ``'public'``).
        """
        return self._data['viewable']

    @property
    def view_count(self) -> int:
        """
        Number of times that users have watched the video.

        Returns
        -------
        int
            Total view count.
        """
        return self._data['view_count']

    @property
    def language(self) -> str:
        """
        ISO 639-1 two-letter language code that the video was broadcast in.

        Returns
        -------
        str
            Two-letter language code, or ``'other'``.
        """
        return self._data['language']

    @property
    def type(self) -> str:
        """
        Video's type.

        Returns
        -------
        str
            One of ``'archive'``, ``'highlight'``, ``'upload'``,
            ``'past_premiere'``, or ``'premiere_upload'``.
        """
        return self._data['type']

    @property
    def duration(self) -> str:
        """
        Video's length formatted in hours, minutes, and seconds.

        Returns
        -------
        str
            Duration string with leading zero units omitted (e.g., ``'3m21s'``).
        """
        return self._data['duration']

    @property
    def muted_segments(self) -> List[VideoMutedSegment] | None:
        """
        Segments that Twitch Audio Recognition muted.

        Returns
        -------
        List[VideoMutedSegment] | None
            Muted audio segments, or ``None`` when unavailable.
        """
        segments = self._data['muted_segments']
        if segments is None:
            return None
        return [VideoMutedSegment(segment) for segment in segments]

    def format_thumbnail_url(self, width: int = 320, height: int = 180) -> str:
        """
        Return the thumbnail URL with ``%{width}`` and ``%{height}`` populated.

        Parameters
        ----------
        width: int
            Desired thumbnail width in pixels. Defaults to ``320``.
        height: int
            Desired thumbnail height in pixels. Defaults to ``180``.

        Returns
        -------
        str
            Formatted video thumbnail image URL.
        """
        return self._data['thumbnail_url'].replace('%{width}', str(width)).replace('%{height}', str(height))

    def to_dict(self) -> VideoDict:
        """
        Return a shallow copy of the underlying video dictionary.

        Returns
        -------
        VideoDict
            Copy of the video data.
        """
        return self._data.copy()
