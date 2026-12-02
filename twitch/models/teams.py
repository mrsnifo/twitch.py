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

    from ..types.api.teams import (
        ChannelTeamDict,
        ChannelTeamKey,
        TeamDict,
        TeamKey,
        TeamMemberDict,
    )

__all__ = (
    'ChannelTeam',
    'Team',
)


class Team:
    """
    Twitch team details and member list.

    Methods
    -------
    users
        Members belonging to the team.
    background_image_url
        URL to the team's background image, if set.
    banner
        URL to the team's banner image, if set.
    created_at
        UTC date and time when the team was created, if available.
    updated_at
        UTC date and time when the team was last updated, if available.
    info
        Team description text.
    thumbnail_url
        URL to a thumbnail image of the team's logo, if set.
    team_name
        Team's name.
    team_display_name
        Team's display name.
    id
        ID that identifies the team.
    """

    __slots__ = ('_data',)

    def __init__(self, data: TeamDict) -> None:
        self._data: TeamDict = data

    @overload
    def __getitem__(self, key: Literal['users']) -> List[TeamMemberDict]: ...

    @overload
    def __getitem__(self, key: Literal['background_image_url']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['banner']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['created_at']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['updated_at']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['info']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['thumbnail_url']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['team_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['team_display_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    def __getitem__(self, key: TeamKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"Team(users={self.users!r}, "
            f"background_image_url={self.background_image_url!r}, "
            f"banner={self.banner!r}, "
            f"created_at={self.created_at!r}, "
            f"updated_at={self.updated_at!r}, "
            f"info={self.info!r}, "
            f"thumbnail_url={self.thumbnail_url!r}, "
            f"team_name={self.team_name!r}, "
            f"team_display_name={self.team_display_name!r}, "
            f"id={self.id!r})"
        )

    @property
    def users(self) -> List[User]:
        """
        List of team members.

        Returns
        -------
        List[User]
            Team member user identities, or an empty list if the team has no
            members.
        """
        return [
            User(
                {
                    'id': user['user_id'],
                    'login': user['user_login'],
                    'name': user['user_name'],
                }
            )
            for user in self._data.get('users', ())
        ]

    @property
    def background_image_url(self) -> str | None:
        """
        URL to the team's background image.

        Returns
        -------
        str | None
            Background image URL, or ``None`` if not set.
        """
        return self._data['background_image_url']

    @property
    def banner(self) -> str | None:
        """
        URL to the team's banner.

        Returns
        -------
        str | None
            Banner image URL, or ``None`` if not set.
        """
        return self._data['banner']

    @property
    def created_at(self) -> datetime | None:
        """
        UTC date and time when the team was created.

        Returns
        -------
        datetime | None
            Timezone-aware UTC creation timestamp, or ``None`` if unavailable.
        """
        created_at = self._data['created_at']
        return parse_datetime(created_at) if created_at else None

    @property
    def updated_at(self) -> datetime | None:
        """
        UTC date and time of the last time the team was updated.

        Returns
        -------
        datetime | None
            Timezone-aware UTC update timestamp, or ``None`` if unavailable.
        """
        updated_at = self._data['updated_at']
        return parse_datetime(updated_at) if updated_at else None

    @property
    def info(self) -> str:
        """
        Team's description.

        Returns
        -------
        str
            Description text, which may contain Markdown, HTML, or newlines.
        """
        return self._data['info']

    @property
    def thumbnail_url(self) -> str | None:
        """
        URL to a thumbnail image of the team's logo.

        Returns
        -------
        str | None
            Thumbnail URL, or ``None`` if no logo is set.
        """
        return self._data['thumbnail_url']

    @property
    def team_name(self) -> str:
        """
        Team's name.

        Returns
        -------
        str
            Team name slug.
        """
        return self._data['team_name']

    @property
    def team_display_name(self) -> str:
        """
        Team's display name.

        Returns
        -------
        str
            Formatted team display name.
        """
        return self._data['team_display_name']

    @property
    def id(self) -> str:
        """
        ID that identifies the team.

        Returns
        -------
        str
            Team ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Team):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    def to_dict(self) -> TeamDict:
        """
        Return a shallow copy of the underlying team dictionary.

        Returns
        -------
        TeamDict
            Copy of the team data.
        """
        return self._data.copy()


class ChannelTeam:
    """
    Twitch team that a broadcaster is a member of.

    Methods
    -------
    broadcaster
        Broadcaster that is a member of the team.
    background_image_url
        URL to the team's background image, if set.
    banner
        URL to the team's banner image, if set.
    created_at
        UTC date and time when the team was created, if available.
    updated_at
        UTC date and time when the team was last updated, if available.
    info
        Team description text.
    thumbnail_url
        URL to a thumbnail image of the team's logo, if set.
    team_name
        Team's name.
    team_display_name
        Team's display name.
    id
        ID that identifies the team.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelTeamDict) -> None:
        self._data: ChannelTeamDict = data

    @overload
    def __getitem__(self, key: Literal['broadcaster_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['background_image_url']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['banner']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['created_at']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['updated_at']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['info']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['thumbnail_url']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['team_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['team_display_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    def __getitem__(self, key: ChannelTeamKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelTeam(broadcaster={self.broadcaster!r}, "
            f"background_image_url={self.background_image_url!r}, "
            f"banner={self.banner!r}, "
            f"created_at={self.created_at!r}, "
            f"updated_at={self.updated_at!r}, "
            f"info={self.info!r}, "
            f"thumbnail_url={self.thumbnail_url!r}, "
            f"team_name={self.team_name!r}, "
            f"team_display_name={self.team_display_name!r}, "
            f"id={self.id!r})"
        )

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster that is a member of the team.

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
    def background_image_url(self) -> str | None:
        """
        URL to the team's background image.

        Returns
        -------
        str | None
            Background image URL, or ``None`` if not set.
        """
        return self._data['background_image_url']

    @property
    def banner(self) -> str | None:
        """
        URL to the team's banner.

        Returns
        -------
        str | None
            Banner image URL, or ``None`` if not set.
        """
        return self._data['banner']

    @property
    def created_at(self) -> datetime | None:
        """
        UTC date and time when the team was created.

        Returns
        -------
        datetime | None
            Timezone-aware UTC creation timestamp, or ``None`` if unavailable.
        """
        created_at = self._data['created_at']
        return parse_datetime(created_at) if created_at else None

    @property
    def updated_at(self) -> datetime | None:
        """
        UTC date and time of the last time the team was updated.

        Returns
        -------
        datetime | None
            Timezone-aware UTC update timestamp, or ``None`` if unavailable.
        """
        updated_at = self._data['updated_at']
        return parse_datetime(updated_at) if updated_at else None

    @property
    def info(self) -> str:
        """
        Team's description.

        Returns
        -------
        str
            Description text, which may contain Markdown, HTML, or newlines.
        """
        return self._data['info']

    @property
    def thumbnail_url(self) -> str | None:
        """
        URL to a thumbnail image of the team's logo.

        Returns
        -------
        str | None
            Thumbnail URL, or ``None`` if no logo is set.
        """
        return self._data['thumbnail_url']

    @property
    def team_name(self) -> str:
        """
        Team's name.

        Returns
        -------
        str
            Team name slug.
        """
        return self._data['team_name']

    @property
    def team_display_name(self) -> str:
        """
        Team's display name.

        Returns
        -------
        str
            Formatted team display name.
        """
        return self._data['team_display_name']

    @property
    def id(self) -> str:
        """
        ID that identifies the team.

        Returns
        -------
        str
            Team ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ChannelTeam):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    def to_dict(self) -> ChannelTeamDict:
        """
        Return a shallow copy of the underlying channel team dictionary.

        Returns
        -------
        ChannelTeamDict
            Copy of the channel team data.
        """
        return self._data.copy()
