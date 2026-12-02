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
from ..utils import parse_datetime

if TYPE_CHECKING:
    from datetime import datetime
    from ..types.api.search import (
        SearchCategoryDict,
        SearchCategoryKey,
        SearchChannelDict,
        SearchChannelKey,
    )

__all__ = (
    'SearchCategory',
    'SearchChannel',
)


class SearchCategory:
    """
    Game or streaming category returned by a category search.

    Methods
    -------
    id
        ID that uniquely identifies the game or category.
    name
        Name of the game or category.
    box_art_url
        URL to an image of the game's box art or streaming category.
    """

    __slots__ = ('_data',)

    def __init__(self, data: SearchCategoryDict) -> None:
        self._data: SearchCategoryDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['box_art_url']) -> str: ...

    def __getitem__(self, key: SearchCategoryKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"SearchCategory(id={self.id!r}, "
            f"name={self.name!r}, "
            f"box_art_url={self.box_art_url!r})"
        )

    @property
    def id(self) -> str:
        """
        ID that uniquely identifies the game or category.

        Returns
        -------
        str
            Category or game ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, SearchCategory):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def name(self) -> str:
        """
        Name of the game or category.

        Returns
        -------
        str
            Category or game name.
        """
        return self._data['name']

    @property
    def box_art_url(self) -> str:
        """
        URL to an image of the game's box art or streaming category.

        Returns
        -------
        str
            Box art image URL.
        """
        return self._data['box_art_url']

    def to_dict(self) -> SearchCategoryDict:
        """
        Return a shallow copy of the underlying search category dictionary.

        Returns
        -------
        SearchCategoryDict
            Copy of the search category data.
        """
        return self._data.copy()


class SearchChannel:
    """
    Channel summary returned by a channel search.

    Methods
    -------
    broadcaster_language
        ISO 639-1 two-letter language code used by the broadcaster.
    broadcaster_login
        Broadcaster's login name.
    display_name
        Broadcaster's display name.
    game_id
        ID of the game the broadcaster is playing or last played.
    game_name
        Name of the game the broadcaster is playing or last played.
    id
        Broadcaster ID that uniquely identifies the channel.
    is_live
        Whether the broadcaster is currently streaming live.
    tag_ids
        Deprecated tag IDs list (returns an empty list).
    tags
        Tags applied to the channel.
    thumbnail_url
        URL to a thumbnail of the broadcaster's profile image.
    title
        Stream's title, or an empty string if unset.
    started_at
        UTC timestamp when the broadcaster started streaming, if live.
    """

    __slots__ = ('_data',)

    def __init__(self, data: SearchChannelDict) -> None:
        self._data: SearchChannelDict = data

    @overload
    def __getitem__(self, key: Literal['broadcaster_language']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['display_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['game_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['game_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['is_live']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['tag_ids']) -> List[str]: ...

    @overload
    def __getitem__(self, key: Literal['tags']) -> List[str]: ...

    @overload
    def __getitem__(self, key: Literal['thumbnail_url']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['title']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['started_at']) -> str: ...

    def __getitem__(self, key: SearchChannelKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"SearchChannel(broadcaster_language={self.broadcaster_language!r}, "
            f"broadcaster_login={self.broadcaster_login!r}, "
            f"display_name={self.display_name!r}, "
            f"game_id={self.game_id!r}, "
            f"game_name={self.game_name!r}, "
            f"id={self.id!r}, "
            f"is_live={self.is_live!r}, "
            f"tag_ids={self.tag_ids!r}, "
            f"tags={self.tags!r}, "
            f"thumbnail_url={self.thumbnail_url!r}, "
            f"title={self.title!r}, "
            f"started_at={self.started_at!r})"
        )

    @property
    def broadcaster_language(self) -> str:
        """
        ISO 639-1 two-letter language code of the language used by the broadcaster.

        Returns
        -------
        str
            Two-letter language code (such as ``'en'``), or ``'other'`` if
            unsupported.
        """
        return self._data['broadcaster_language']

    @property
    def broadcaster_login(self) -> str:
        """
        Broadcaster's login name.

        Returns
        -------
        str
            Broadcaster login name.
        """
        return self._data['broadcaster_login']

    @property
    def display_name(self) -> str:
        """
        Broadcaster's display name.

        Returns
        -------
        str
            Broadcaster display name.
        """
        return self._data['display_name']

    @property
    def game_id(self) -> str:
        """
        ID of the game that the broadcaster is playing or last played.

        Returns
        -------
        str
            Game ID.
        """
        return self._data['game_id']

    @property
    def game_name(self) -> str:
        """
        Name of the game that the broadcaster is playing or last played.

        Returns
        -------
        str
            Game name.
        """
        return self._data['game_name']

    @property
    def id(self) -> str:
        """
        ID that uniquely identifies the channel (the broadcaster's ID).

        Returns
        -------
        str
            Broadcaster user ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, SearchChannel):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def is_live(self) -> bool:
        """
        Whether the broadcaster is currently streaming live.

        Returns
        -------
        bool
            ``True`` if streaming live; otherwise ``False``.
        """
        return self._data['is_live']

    @property
    def tag_ids(self) -> List[str]:
        """
        Deprecated stream tag IDs.

        Returns
        -------
        List[str]
            Empty list (deprecated; use ``tags`` instead).
        """
        return self._data['tag_ids']

    @property
    def tags(self) -> List[str]:
        """
        Tags applied to the channel.

        Returns
        -------
        List[str]
            List of channel tag strings.
        """
        return self._data['tags']

    @property
    def thumbnail_url(self) -> str:
        """
        URL to a thumbnail of the broadcaster's profile image.

        Returns
        -------
        str
            Profile thumbnail URL.
        """
        return self._data['thumbnail_url']

    @property
    def title(self) -> str:
        """
        Stream's title.

        Returns
        -------
        str
            Stream title, or an empty string if unset.
        """
        return self._data['title']

    @property
    def started_at(self) -> datetime | None:
        """
        UTC timestamp when the broadcaster started streaming.

        Returns
        -------
        datetime.datetime | None
            UTC-aware stream start timestamp, or ``None`` if the broadcaster
            is not streaming live.
        """
        started_at = self._data['started_at']
        return parse_datetime(started_at) if started_at else None

    def to_dict(self) -> SearchChannelDict:
        """
        Return a shallow copy of the underlying search channel dictionary.

        Returns
        -------
        SearchChannelDict
            Copy of the search channel data.
        """
        return self._data.copy()
