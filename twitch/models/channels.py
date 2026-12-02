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
    from ..types.api.channels import (
        ChannelEditorDict,
        ChannelEditorKey,
        ChannelFollowerDict,
        ChannelFollowerKey,
        ChannelInformationDict,
        ChannelInformationKey,
        FollowedChannelDict,
        FollowedChannelKey,
    )

__all__ = (
    'ChannelEditor',
    'ChannelFollower',
    'ChannelInformation',
    'FollowedChannel',
)


class ChannelInformation:
    """
    Metadata and settings for a Twitch channel.

    Methods
    -------
    broadcaster
        Broadcaster that owns the channel.
    broadcaster_language
        Broadcaster's preferred language code.
    game_name
        Name of the game the broadcaster is playing or last played.
    game_id
        ID of the game the broadcaster is playing or last played.
    title
        Title of the channel's current or last stream.
    delay
        Broadcaster's stream delay setting in seconds.
    tags
        Tags applied to the channel.
    content_classification_labels
        Content Classification Labels applied to the channel.
    is_branded_content
        Whether the channel has branded content.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelInformationDict) -> None:
        self._data: ChannelInformationDict = data

    @overload
    def __getitem__(self, key: Literal['broadcaster_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_language']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['game_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['game_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['title']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['delay']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['tags']) -> List[str]: ...

    @overload
    def __getitem__(self, key: Literal['content_classification_labels']) -> List[str]: ...

    @overload
    def __getitem__(self, key: Literal['is_branded_content']) -> bool: ...

    def __getitem__(self, key: ChannelInformationKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelInformation(broadcaster={self.broadcaster!r}, "
            f"broadcaster_language={self.broadcaster_language!r}, "
            f"game_name={self.game_name!r}, "
            f"game_id={self.game_id!r}, "
            f"title={self.title!r}, "
            f"delay={self.delay!r}, "
            f"tags={self.tags!r}, "
            f"content_classification_labels={self.content_classification_labels!r}, "
            f"is_branded_content={self.is_branded_content!r})"
        )

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster that owns the channel.

        Returns
        -------
        User
            Broadcaster user identity.
        """
        return User(
            {
                'id': self._data['broadcaster_id'],
                'login': self._data['broadcaster_login'],
                'name': self._data['broadcaster_name'],
            }
        )

    @property
    def broadcaster_language(self) -> str:
        """
        Broadcaster's preferred language.

        Returns
        -------
        str
            ISO 639-1 two-letter language code (such as ``'en'``), or
            ``'other'`` if not a Twitch-supported language.
        """
        return self._data['broadcaster_language']

    @property
    def game_name(self) -> str:
        """
        Name of the game the broadcaster is playing or last played.

        Returns
        -------
        str
            Game name, or an empty string if the broadcaster has never played
            a game.
        """
        return self._data['game_name']

    @property
    def game_id(self) -> str:
        """
        ID of the game the broadcaster is playing or last played.

        Returns
        -------
        str
            Game ID, or an empty string if the broadcaster has never played a
            game.
        """
        return self._data['game_id']

    @property
    def title(self) -> str:
        """
        Title of the stream that the broadcaster is currently streaming or last streamed.

        Returns
        -------
        str
            Stream title, or an empty string if the broadcaster has never
            streamed.
        """
        return self._data['title']

    @property
    def delay(self) -> int:
        """
        Broadcaster's stream delay setting.

        Returns
        -------
        int
            Stream delay in seconds, defaulting to ``0`` when unavailable or
            unset.
        """
        return self._data['delay']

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
    def content_classification_labels(self) -> List[str]:
        """
        Content Classification Labels (CCLs) applied to the channel.

        Returns
        -------
        List[str]
            List of CCL identifiers applied to the channel.
        """
        return self._data['content_classification_labels']

    @property
    def is_branded_content(self) -> bool:
        """
        Whether the channel has branded content.

        Returns
        -------
        bool
            ``True`` if the channel is marked as having branded content.
        """
        return self._data['is_branded_content']

    def to_dict(self) -> ChannelInformationDict:
        """
        Return a shallow copy of the underlying channel information dictionary.

        Returns
        -------
        ChannelInformationDict
            Copy of the channel information data.
        """
        return self._data.copy()


class ChannelEditor:
    """
    User with editor permissions for a broadcaster's channel.

    Methods
    -------
    user_id
        ID that uniquely identifies the editor.
    user_name
        Editor's display name.
    created_at
        Timestamp when the user became an editor for the channel.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelEditorDict) -> None:
        self._data: ChannelEditorDict = data

    @overload
    def __getitem__(self, key: Literal['user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['created_at']) -> str: ...

    def __getitem__(self, key: ChannelEditorKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelEditor(user_id={self.user_id!r}, "
            f"user_name={self.user_name!r}, "
            f"created_at={self.created_at!r})"
        )

    @property
    def user_id(self) -> str:
        """
        ID that uniquely identifies a user with editor permissions.

        Returns
        -------
        str
            Editor user ID.
        """
        return self._data['user_id']

    @property
    def user_name(self) -> str:
        """
        Editor's display name.

        Returns
        -------
        str
            User display name.
        """
        return self._data['user_name']

    @property
    def created_at(self) -> datetime:
        """
        Timestamp when the user became one of the broadcaster's editors.

        Returns
        -------
        datetime.datetime
            UTC-aware timestamp when editor permissions were granted.
        """
        return parse_datetime(self._data['created_at'])

    def to_dict(self) -> ChannelEditorDict:
        """
        Return a shallow copy of the underlying channel editor dictionary.

        Returns
        -------
        ChannelEditorDict
            Copy of the channel editor data.
        """
        return self._data.copy()


class FollowedChannel:
    """
    Broadcaster followed by a user.

    Methods
    -------
    broadcaster
        Followed broadcaster.
    followed_at
        UTC timestamp when the user started following the broadcaster.
    """

    __slots__ = ('_data',)

    def __init__(self, data: FollowedChannelDict) -> None:
        self._data: FollowedChannelDict = data

    @overload
    def __getitem__(self, key: Literal['broadcaster_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['followed_at']) -> str: ...

    def __getitem__(self, key: FollowedChannelKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"FollowedChannel(broadcaster={self.broadcaster!r}, "
            f"followed_at={self.followed_at!r})"
        )

    @property
    def broadcaster(self) -> User:
        """
        Followed broadcaster.

        Returns
        -------
        User
            Followed broadcaster user identity.
        """
        return User(
            {
                'id': self._data['broadcaster_id'],
                'login': self._data['broadcaster_login'],
                'name': self._data['broadcaster_name'],
            }
        )

    @property
    def followed_at(self) -> datetime:
        """
        UTC timestamp when the user started following the broadcaster.

        Returns
        -------
        datetime.datetime
            UTC-aware follow timestamp.
        """
        return parse_datetime(self._data['followed_at'])

    def to_dict(self) -> FollowedChannelDict:
        """
        Return a shallow copy of the underlying followed channel dictionary.

        Returns
        -------
        FollowedChannelDict
            Copy of the followed channel data.
        """
        return self._data.copy()


class ChannelFollower:
    """
    User following a broadcaster's channel.

    Methods
    -------
    user
        User following the broadcaster.
    followed_at
        UTC timestamp when the user started following the broadcaster.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelFollowerDict) -> None:
        self._data: ChannelFollowerDict = data

    @overload
    def __getitem__(self, key: Literal['user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['followed_at']) -> str: ...

    def __getitem__(self, key: ChannelFollowerKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelFollower(user={self.user!r}, "
            f"followed_at={self.followed_at!r})"
        )

    @property
    def user(self) -> User:
        """
        User following the broadcaster.

        Returns
        -------
        User
            Follower user identity.
        """
        return User(
            {
                'id': self._data['user_id'],
                'login': self._data['user_login'],
                'name': self._data['user_name'],
            }
        )

    @property
    def followed_at(self) -> datetime:
        """
        UTC timestamp when the user started following the broadcaster.

        Returns
        -------
        datetime.datetime
            UTC-aware follow timestamp.
        """
        return parse_datetime(self._data['followed_at'])

    def to_dict(self) -> ChannelFollowerDict:
        """
        Return a shallow copy of the underlying channel follower dictionary.

        Returns
        -------
        ChannelFollowerDict
            Copy of the channel follower data.
        """
        return self._data.copy()
