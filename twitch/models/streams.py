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

    from ..types.api.streams import (
        StreamDict,
        StreamKey as _StreamKey,
        StreamKeyDict,
        StreamKeyKey,
        StreamMarkerDict,
        StreamMarkerKey,
        StreamMarkersDict,
        StreamMarkersKey,
        StreamMarkerVideoDict,
        StreamMarkerVideoKey,
    )

__all__ = (
    'Stream',
    'StreamKey',
    'StreamMarker',
    'StreamMarkers',
    'StreamMarkerVideo',
)


class Stream:
    """
    Active Twitch broadcast stream.

    Methods
    -------
    id
        ID that identifies the stream.
    user
        User who is streaming.
    game_id
        ID of the category or game being played.
    game_name
        Name of the category or game being played.
    type
        Type of stream.
    title
        Stream's title.
    tags
        Tags applied to the stream.
    viewer_count
        Number of users watching the stream.
    started_at
        UTC date and time when the stream started.
    language
        Language that the stream uses.
    thumbnail_url
        Templated URL to an image of a frame from the last 5 minutes of the stream.
    tag_ids
        Deprecated list of tag IDs.
    is_mature
        Whether the stream is meant for mature audiences.
    """

    __slots__ = ('_data',)

    def __init__(self, data: StreamDict) -> None:
        self._data: StreamDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['game_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['game_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['type']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['title']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['tags']) -> List[str] | None: ...

    @overload
    def __getitem__(self, key: Literal['viewer_count']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['started_at']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['language']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['thumbnail_url']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['tag_ids']) -> List[str]: ...

    @overload
    def __getitem__(self, key: Literal['is_mature']) -> bool: ...

    def __getitem__(self, key: _StreamKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"Stream(id={self.id!r}, "
            f"user={self.user!r}, "
            f"game_id={self.game_id!r}, "
            f"game_name={self.game_name!r}, "
            f"type={self.type!r}, "
            f"title={self.title!r}, "
            f"tags={self.tags!r}, "
            f"viewer_count={self.viewer_count!r}, "
            f"started_at={self.started_at!r}, "
            f"language={self.language!r}, "
            f"thumbnail_url={self.thumbnail_url!r}, "
            f"tag_ids={self.tag_ids!r}, "
            f"is_mature={self.is_mature!r})"
        )

    @property
    def id(self) -> str:
        """
        ID that identifies the stream.

        Returns
        -------
        str
            Stream ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Stream):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def user(self) -> User:
        """
        User who is streaming.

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
    def game_id(self) -> str:
        """
        ID of the category or game being played.

        Returns
        -------
        str
            Category or game ID.
        """
        return self._data['game_id']

    @property
    def game_name(self) -> str:
        """
        Name of the category or game being played.

        Returns
        -------
        str
            Category or game name.
        """
        return self._data['game_name']

    @property
    def type(self) -> str:
        """
        Type of stream.

        Returns
        -------
        str
            ``'live'`` when live, or an empty string in case of error.
        """
        return self._data['type']

    @property
    def title(self) -> str:
        """
        Stream's title.

        Returns
        -------
        str
            Stream title, or an empty string if not set.
        """
        return self._data['title']

    @property
    def tags(self) -> List[str] | None:
        """
        Tags applied to the stream.

        Returns
        -------
        List[str] | None
            Stream tags, or ``None`` if unavailable.
        """
        return self._data['tags']

    @property
    def viewer_count(self) -> int:
        """
        Number of users watching the stream.

        Returns
        -------
        int
            Current viewer count.
        """
        return self._data['viewer_count']

    @property
    def started_at(self) -> datetime:
        """
        UTC date and time when the stream started.

        Returns
        -------
        datetime
            Timezone-aware UTC timestamp of when the stream began.
        """
        return parse_datetime(self._data['started_at'])

    @property
    def language(self) -> str:
        """
        Language that the stream uses.

        Returns
        -------
        str
            ISO 639-1 two-letter language code, or ``'other'``.
        """
        return self._data['language']

    @property
    def thumbnail_url(self) -> str:
        """
        URL template to an image of a frame from the last 5 minutes of the stream.

        Returns
        -------
        str
            Thumbnail URL containing ``'{width}'`` and ``'{height}'`` placeholders.
        """
        return self._data['thumbnail_url']

    @property
    def tag_ids(self) -> List[str]:
        """
        Deprecated list of tag IDs.

        Returns
        -------
        List[str]
            Empty list returned for backwards compatibility.
        """
        return self._data['tag_ids']

    @property
    def is_mature(self) -> bool:
        """
        Whether the broadcaster has specified the channel contains mature content.

        Returns
        -------
        bool
            ``True`` if flagged for mature audiences, otherwise ``False``.
        """
        return self._data.get('is_mature', False)

    def format_thumbnail_url(self, width: int, height: int) -> str:
        """
        Return the thumbnail URL with ``{width}`` and ``{height}`` populated.

        Parameters
        ----------
        width: int
            Desired image width in pixels.
        height: int
            Desired image height in pixels.

        Returns
        -------
        str
            Formatted stream thumbnail image URL.
        """
        return self._data['thumbnail_url'].replace('{width}', str(width)).replace('{height}', str(height))

    def to_dict(self) -> StreamDict:
        """
        Return a shallow copy of the underlying stream dictionary.

        Returns
        -------
        StreamDict
            Copy of the stream data.
        """
        return self._data.copy()


class StreamKey:
    """
    Channel's stream key used for broadcasting.

    Methods
    -------
    stream_key
        Channel's stream key.
    """

    __slots__ = ('_data',)

    def __init__(self, data: StreamKeyDict) -> None:
        self._data: StreamKeyDict = data

    def __getitem__(self, key: StreamKeyKey) -> str:
        return self._data[key]

    def __repr__(self) -> str:
        return f"StreamKey(stream_key={self.stream_key!r})"

    @property
    def stream_key(self) -> str:
        """
        Channel's stream key.

        Returns
        -------
        str
            Secret stream key for the channel.
        """
        return self._data['stream_key']

    def to_dict(self) -> StreamKeyDict:
        """
        Return a shallow copy of the underlying stream key dictionary.

        Returns
        -------
        StreamKeyDict
            Copy of the stream key data.
        """
        return self._data.copy()


class StreamMarker:
    """
    Marker placed at a specific offset within a live stream.

    Methods
    -------
    id
        ID that identifies this marker.
    created_at
        UTC date and time when the marker was created.
    description
        Description of the marker.
    position_seconds
        Relative offset in seconds from the beginning of the stream.
    url
        URL that opens the video in Twitch Highlighter, if available.
    """

    __slots__ = ('_data',)

    def __init__(self, data: StreamMarkerDict) -> None:
        self._data: StreamMarkerDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['created_at']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['description']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['position_seconds']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['URL']) -> str: ...

    def __getitem__(self, key: StreamMarkerKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"StreamMarker(id={self.id!r}, "
            f"created_at={self.created_at!r}, "
            f"description={self.description!r}, "
            f"position_seconds={self.position_seconds!r}, "
            f"url={self.url!r})"
        )

    @property
    def id(self) -> str:
        """
        ID that identifies this marker.

        Returns
        -------
        str
            Stream marker ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, StreamMarker):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def created_at(self) -> datetime:
        """
        UTC date and time when the user created the marker.

        Returns
        -------
        datetime
            Timezone-aware UTC timestamp of marker creation.
        """
        return parse_datetime(self._data['created_at'])

    @property
    def description(self) -> str:
        """
        Description that gave the user a reason to mark the stream.

        Returns
        -------
        str
            Marker description, or an empty string if omitted.
        """
        return self._data['description']

    @property
    def position_seconds(self) -> int:
        """
        Relative offset from the beginning of the stream to the marked point.

        Returns
        -------
        int
            Offset in seconds from the start of the stream.
        """
        return self._data['position_seconds']

    @property
    def url(self) -> str | None:
        """
        URL that opens the video in Twitch Highlighter.

        Returns
        -------
        str | None
            Highlighter URL, or ``None`` when not included in the response.
        """
        return self._data.get('URL')

    def to_dict(self) -> StreamMarkerDict:
        """
        Return a shallow copy of the underlying stream marker dictionary.

        Returns
        -------
        StreamMarkerDict
            Copy of the stream marker data.
        """
        return self._data.copy()


class StreamMarkerVideo:
    """
    Video entry containing stream markers.

    Methods
    -------
    video_id
        ID that identifies this video.
    markers
        Stream markers created during this video.
    """

    __slots__ = ('_data',)

    def __init__(self, data: StreamMarkerVideoDict) -> None:
        self._data: StreamMarkerVideoDict = data

    @overload
    def __getitem__(self, key: Literal['video_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['markers']) -> List[StreamMarkerDict]: ...

    def __getitem__(self, key: StreamMarkerVideoKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"StreamMarkerVideo(video_id={self.video_id!r}, "
            f"markers={self.markers!r})"
        )

    @property
    def video_id(self) -> str:
        """
        ID that identifies this video.

        Returns
        -------
        str
            Video ID.
        """
        return self._data['video_id']

    @property
    def markers(self) -> List[StreamMarker]:
        """
        List of markers in the video.

        Returns
        -------
        List[StreamMarker]
            Markers ordered by descending ``created_at`` timestamp.
        """
        return [StreamMarker(marker) for marker in self._data['markers']]

    def to_dict(self) -> StreamMarkerVideoDict:
        """
        Return a shallow copy of the underlying stream marker video dictionary.

        Returns
        -------
        StreamMarkerVideoDict
            Copy of the video markers data.
        """
        return self._data.copy()


class StreamMarkers:
    """
    Stream markers grouped by user and video.

    Methods
    -------
    user
        User whose markers are returned.
    videos
        Videos containing stream markers.
    """

    __slots__ = ('_data',)

    def __init__(self, data: StreamMarkersDict) -> None:
        self._data: StreamMarkersDict = data

    @overload
    def __getitem__(self, key: Literal['user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['videos']) -> List[StreamMarkerVideoDict]: ...

    def __getitem__(self, key: StreamMarkersKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"StreamMarkers(user={self.user!r}, "
            f"videos={self.videos!r})"
        )

    @property
    def user(self) -> User:
        """
        User whose markers are returned.

        Returns
        -------
        User
            Stream owner user identity.
        """
        return User(
            {
                'id': self._data['user_id'],
                'login': self._data['user_login'],
                'name': self._data['user_name'],
            }
        )

    @property
    def videos(self) -> List[StreamMarkerVideo]:
        """
        List of videos with markers.

        Returns
        -------
        List[StreamMarkerVideo]
            Video entries containing markers.
        """
        return [StreamMarkerVideo(video) for video in self._data['videos']]

    def to_dict(self) -> StreamMarkersDict:
        """
        Return a shallow copy of the underlying stream markers dictionary.

        Returns
        -------
        StreamMarkersDict
            Copy of the stream markers data.
        """
        return self._data.copy()
