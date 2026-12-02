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

from typing import Literal, overload, TYPE_CHECKING
from ..utils import parse_datetime

if TYPE_CHECKING:
    from datetime import datetime
    from ..types.api.clips import (
        ClipDict,
        ClipDownloadDict,
        ClipDownloadKey,
        ClipKey,
        CreatedClipDict,
        CreatedClipKey,
    )

__all__ = (
    'Clip',
    'ClipDownload',
    'CreatedClip',
)


class Clip:
    """
    Video clip captured from a Twitch stream or VOD.

    Methods
    -------
    id
        ID that uniquely identifies the clip.
    url
        URL to the clip.
    embed_url
        URL for embedding the clip in an iframe.
    broadcaster_id
        ID of the broadcaster the video was clipped from.
    broadcaster_name
        Broadcaster's display name.
    creator_id
        ID of the user who created the clip.
    creator_name
        Creator's display name.
    video_id
        ID of the VOD the clip came from, or an empty string if unavailable.
    game_id
        ID of the game being played when the clip was created.
    language
        ISO 639-1 two-letter language code that the broadcaster broadcasts in.
    title
        Title of the clip.
    view_count
        Number of times the clip has been viewed.
    created_at
        Timestamp when the clip was created.
    thumbnail_url
        URL to a thumbnail image of the clip.
    duration
        Length of the clip in seconds.
    vod_offset
        Zero-based offset in seconds to where the clip starts in the VOD.
    is_featured
        Whether the clip is featured.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ClipDict) -> None:
        self._data: ClipDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['url']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['embed_url']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['creator_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['creator_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['video_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['game_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['language']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['title']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['view_count']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['created_at']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['thumbnail_url']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['duration']) -> float: ...

    @overload
    def __getitem__(self, key: Literal['vod_offset']) -> int | None: ...

    @overload
    def __getitem__(self, key: Literal['is_featured']) -> bool: ...

    def __getitem__(self, key: ClipKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"Clip(id={self.id!r}, "
            f"url={self.url!r}, "
            f"embed_url={self.embed_url!r}, "
            f"broadcaster_id={self.broadcaster_id!r}, "
            f"broadcaster_name={self.broadcaster_name!r}, "
            f"creator_id={self.creator_id!r}, "
            f"creator_name={self.creator_name!r}, "
            f"video_id={self.video_id!r}, "
            f"game_id={self.game_id!r}, "
            f"language={self.language!r}, "
            f"title={self.title!r}, "
            f"view_count={self.view_count!r}, "
            f"created_at={self.created_at!r}, "
            f"thumbnail_url={self.thumbnail_url!r}, "
            f"duration={self.duration!r}, "
            f"vod_offset={self.vod_offset!r}, "
            f"is_featured={self.is_featured!r})"
        )

    @property
    def id(self) -> str:
        """
        ID that uniquely identifies the clip.

        Returns
        -------
        str
            Clip ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Clip):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def url(self) -> str:
        """
        URL to the clip.

        Returns
        -------
        str
            Clip URL.
        """
        return self._data['url']

    @property
    def embed_url(self) -> str:
        """
        URL that can be used in an iframe to embed the clip.

        Returns
        -------
        str
            Clip embed URL.
        """
        return self._data['embed_url']

    @property
    def broadcaster_id(self) -> str:
        """
        ID of the broadcaster that the video was clipped from.

        Returns
        -------
        str
            Broadcaster user ID.
        """
        return self._data['broadcaster_id']

    @property
    def broadcaster_name(self) -> str:
        """
        Broadcaster's display name.

        Returns
        -------
        str
            Broadcaster display name.
        """
        return self._data['broadcaster_name']

    @property
    def creator_id(self) -> str:
        """
        ID of the user that created the clip.

        Returns
        -------
        str
            Creator user ID.
        """
        return self._data['creator_id']

    @property
    def creator_name(self) -> str:
        """
        Creator's display name.

        Returns
        -------
        str
            Creator display name.
        """
        return self._data['creator_name']

    @property
    def video_id(self) -> str:
        """
        ID of the video that the clip came from.

        Returns
        -------
        str
            VOD ID, or an empty string if the video is not available.
        """
        return self._data['video_id']

    @property
    def game_id(self) -> str:
        """
        ID of the game that was being played when the clip was created.

        Returns
        -------
        str
            Game ID.
        """
        return self._data['game_id']

    @property
    def language(self) -> str:
        """
        Language code that the broadcaster broadcasts in.

        Returns
        -------
        str
            ISO 639-1 two-letter language code (such as ``'en'``), or
            ``'other'`` if not supported by Twitch.
        """
        return self._data['language']

    @property
    def title(self) -> str:
        """
        Title of the clip.

        Returns
        -------
        str
            Clip title.
        """
        return self._data['title']

    @property
    def view_count(self) -> int:
        """
        Number of times the clip has been viewed.

        Returns
        -------
        int
            View count.
        """
        return self._data['view_count']

    @property
    def created_at(self) -> datetime:
        """
        Timestamp when the clip was created.

        Returns
        -------
        datetime.datetime
            UTC-aware creation timestamp.
        """
        return parse_datetime(self._data['created_at'])

    @property
    def thumbnail_url(self) -> str:
        """
        URL to a thumbnail image of the clip.

        Returns
        -------
        str
            Thumbnail image URL.
        """
        return self._data['thumbnail_url']

    @property
    def duration(self) -> float:
        """
        Length of the clip in seconds.

        Returns
        -------
        float
            Clip duration with 0.1-second precision.
        """
        return self._data['duration']

    @property
    def vod_offset(self) -> int | None:
        """
        Zero-based offset in seconds to where the clip starts in the VOD.

        Returns
        -------
        int | None
            Offset in seconds, or ``None`` if the VOD is unavailable or has
            not yet been created from a live stream.
        """
        return self._data['vod_offset']

    @property
    def is_featured(self) -> bool:
        """
        Whether the clip is featured.

        Returns
        -------
        bool
            ``True`` if the clip is featured.
        """
        return self._data['is_featured']

    def to_dict(self) -> ClipDict:
        """
        Return a shallow copy of the underlying clip dictionary.

        Returns
        -------
        ClipDict
            Copy of the clip data.
        """
        return self._data.copy()


class CreatedClip:
    """
    Newly created Twitch clip with its editing URL.

    Methods
    -------
    id
        ID that uniquely identifies the clip.
    edit_url
        Temporary URL used to edit and publish the clip.
    """

    __slots__ = ('_data',)

    def __init__(self, data: CreatedClipDict) -> None:
        self._data: CreatedClipDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['edit_url']) -> str: ...

    def __getitem__(self, key: CreatedClipKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return f"CreatedClip(id={self.id!r}, edit_url={self.edit_url!r})"

    @property
    def id(self) -> str:
        """
        ID that uniquely identifies the clip.

        Returns
        -------
        str
            Clip ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, CreatedClip):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def edit_url(self) -> str:
        """
        URL used to edit the clip's title, select its range, and publish it.

        Returns
        -------
        str
            Clip edit URL, valid for up to 24 hours or until published.
        """
        return self._data['edit_url']

    def to_dict(self) -> CreatedClipDict:
        """
        Return a shallow copy of the underlying created clip dictionary.

        Returns
        -------
        CreatedClipDict
            Copy of the created clip data.
        """
        return self._data.copy()


class ClipDownload:
    """
    Download URLs for a Twitch clip's video files.

    Methods
    -------
    clip_id
        ID that uniquely identifies the clip.
    landscape_download_url
        Landscape URL to download the clip, if available.
    portrait_download_url
        Portrait URL to download the clip, if available.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ClipDownloadDict) -> None:
        self._data: ClipDownloadDict = data

    @overload
    def __getitem__(self, key: Literal['clip_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['landscape_download_url']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['portrait_download_url']) -> str | None: ...

    def __getitem__(self, key: ClipDownloadKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ClipDownload(clip_id={self.clip_id!r}, "
            f"landscape_download_url={self.landscape_download_url!r}, "
            f"portrait_download_url={self.portrait_download_url!r})"
        )

    @property
    def clip_id(self) -> str:
        """
        ID that uniquely identifies the clip.

        Returns
        -------
        str
            Clip ID.
        """
        return self._data['clip_id']

    @property
    def landscape_download_url(self) -> str | None:
        """
        Landscape URL to download the clip.

        Returns
        -------
        str | None
            Temporary download URL, or ``None`` if unavailable.
        """
        return self._data['landscape_download_url']

    @property
    def portrait_download_url(self) -> str | None:
        """
        Portrait URL to download the clip.

        Returns
        -------
        str | None
            Temporary download URL, or ``None`` if unavailable.
        """
        return self._data['portrait_download_url']

    def to_dict(self) -> ClipDownloadDict:
        """
        Return a shallow copy of the underlying clip download dictionary.

        Returns
        -------
        ClipDownloadDict
            Copy of the clip download data.
        """
        return self._data.copy()
