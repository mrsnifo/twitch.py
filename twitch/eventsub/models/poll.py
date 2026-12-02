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

from ...models.users import User
from ...utils import parse_datetime

if TYPE_CHECKING:
    from datetime import datetime

    from ...types.eventsub.poll import (
        ChannelPollBeginChoiceDict,
        ChannelPollBeginChoiceKey,
        ChannelPollBeginDict,
        ChannelPollBeginKey,
        ChannelPollChoiceDict,
        ChannelPollChoiceKey,
        ChannelPollEndDict,
        ChannelPollEndKey,
        ChannelPollProgressDict,
        ChannelPollProgressKey,
        ChannelPollVotingSettingsDict,
        ChannelPollVotingSettingsKey,
    )

__all__ = (
    'ChannelPollBegin',
    'ChannelPollBeginChoice',
    'ChannelPollChoice',
    'ChannelPollEnd',
    'ChannelPollProgress',
    'ChannelPollVotingSettings',
)


class ChannelPollBeginChoice:
    """
    Choice option within a ``channel.poll.begin`` event.

    Methods
    -------
    id
        ID for the choice.
    title
        Text displayed for the choice.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelPollBeginChoiceDict) -> None:
        self._data: ChannelPollBeginChoiceDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['title']) -> str: ...

    def __getitem__(self, key: ChannelPollBeginChoiceKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return f"ChannelPollBeginChoice(id={self.id!r}, title={self.title!r})"

    @property
    def id(self) -> str:
        """
        ID for the choice.

        Returns
        -------
        str
            Choice ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ChannelPollBeginChoice):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def title(self) -> str:
        """
        Text displayed for the choice.

        Returns
        -------
        str
            Choice title.
        """
        return self._data['title']

    def to_dict(self) -> ChannelPollBeginChoiceDict:
        """
        Return a shallow copy of the underlying choice dictionary.

        Returns
        -------
        ChannelPollBeginChoiceDict
            Copy of the choice data.
        """
        return self._data.copy()


class ChannelPollChoice:
    """
    Choice option with vote counts within a poll progress or end event.

    Methods
    -------
    id
        ID for the choice.
    title
        Text displayed for the choice.
    bits_votes
        Number of votes received via Bits (not used; set to ``0``).
    channel_points_votes
        Number of votes received via Channel Points.
    votes
        Total number of votes received for the choice across all methods.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelPollChoiceDict) -> None:
        self._data: ChannelPollChoiceDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['title']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['bits_votes']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['channel_points_votes']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['votes']) -> int: ...

    def __getitem__(self, key: ChannelPollChoiceKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelPollChoice(id={self.id!r}, "
            f"title={self.title!r}, "
            f"bits_votes={self.bits_votes!r}, "
            f"channel_points_votes={self.channel_points_votes!r}, "
            f"votes={self.votes!r})"
        )

    @property
    def id(self) -> str:
        """
        ID for the choice.

        Returns
        -------
        str
            Choice ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ChannelPollChoice):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def title(self) -> str:
        """
        Text displayed for the choice.

        Returns
        -------
        str
            Choice title.
        """
        return self._data['title']

    @property
    def bits_votes(self) -> int:
        """
        Number of votes received via Bits.

        Returns
        -------
        int
            Bits vote count (not used; ``0``).
        """
        return self._data['bits_votes']

    @property
    def channel_points_votes(self) -> int:
        """
        Number of votes received via Channel Points.

        Returns
        -------
        int
            Channel Points vote count.
        """
        return self._data['channel_points_votes']

    @property
    def votes(self) -> int:
        """
        Total number of votes received for the choice across all methods of voting.

        Returns
        -------
        int
            Total vote count.
        """
        return self._data['votes']

    def to_dict(self) -> ChannelPollChoiceDict:
        """
        Return a shallow copy of the underlying choice dictionary.

        Returns
        -------
        ChannelPollChoiceDict
            Copy of the choice data.
        """
        return self._data.copy()


class ChannelPollVotingSettings:
    """
    Voting configuration for a poll (Bits or Channel Points).

    Methods
    -------
    is_enabled
        Whether this voting method is enabled for the poll.
    amount_per_vote
        Amount required to vote once using this method.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelPollVotingSettingsDict) -> None:
        self._data: ChannelPollVotingSettingsDict = data

    @overload
    def __getitem__(self, key: Literal['is_enabled']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['amount_per_vote']) -> int: ...

    def __getitem__(self, key: ChannelPollVotingSettingsKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelPollVotingSettings(is_enabled={self.is_enabled!r}, "
            f"amount_per_vote={self.amount_per_vote!r})"
        )

    @property
    def is_enabled(self) -> bool:
        """
        Whether this voting method can be used for voting.

        Returns
        -------
        bool
            ``True`` if enabled; otherwise ``False``.
        """
        return self._data['is_enabled']

    @property
    def amount_per_vote(self) -> int:
        """
        Amount required to vote once with this voting method.

        Returns
        -------
        int
            Cost per vote.
        """
        return self._data['amount_per_vote']

    def to_dict(self) -> ChannelPollVotingSettingsDict:
        """
        Return a shallow copy of the underlying voting settings dictionary.

        Returns
        -------
        ChannelPollVotingSettingsDict
            Copy of the voting settings data.
        """
        return self._data.copy()


class ChannelPollBegin:
    """
    Event payload raised when a poll begins on a channel.

    Methods
    -------
    id
        ID of the poll.
    broadcaster
        Requested broadcaster.
    title
        Question displayed for the poll.
    choices
        Poll's choices.
    bits_voting
        Bits voting settings (not supported).
    channel_points_voting
        Channel Points voting settings for the poll.
    started_at
        UTC timestamp when the poll started.
    ends_at
        UTC timestamp when the poll will end.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelPollBeginDict) -> None:
        self._data: ChannelPollBeginDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['title']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['choices']) -> List[ChannelPollBeginChoiceDict]: ...

    @overload
    def __getitem__(self, key: Literal['bits_voting']) -> ChannelPollVotingSettingsDict: ...

    @overload
    def __getitem__(self, key: Literal['channel_points_voting']) -> ChannelPollVotingSettingsDict: ...

    @overload
    def __getitem__(self, key: Literal['started_at']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['ends_at']) -> str: ...

    def __getitem__(self, key: ChannelPollBeginKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelPollBegin(id={self.id!r}, "
            f"broadcaster={self.broadcaster!r}, "
            f"title={self.title!r}, "
            f"choices={self.choices!r}, "
            f"bits_voting={self.bits_voting!r}, "
            f"channel_points_voting={self.channel_points_voting!r}, "
            f"started_at={self.started_at!r}, "
            f"ends_at={self.ends_at!r})"
        )

    @property
    def id(self) -> str:
        """
        ID of the poll.

        Returns
        -------
        str
            Poll ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ChannelPollBegin):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def broadcaster(self) -> User:
        """
        Requested broadcaster.

        Returns
        -------
        User
            Broadcaster identity.
        """
        return User(
            {
                'id': self._data['broadcaster_user_id'],
                'login': self._data['broadcaster_user_login'],
                'name': self._data['broadcaster_user_name'],
            }
        )

    @property
    def title(self) -> str:
        """
        Question displayed for the poll.

        Returns
        -------
        str
            Poll question title.
        """
        return self._data['title']

    @property
    def choices(self) -> List[ChannelPollBeginChoice]:
        """
        Poll's choices.

        Returns
        -------
        List[ChannelPollBeginChoice]
            List of choices.
        """
        return [ChannelPollBeginChoice(c) for c in self._data['choices']]

    @property
    def bits_voting(self) -> ChannelPollVotingSettings:
        """
        Bits voting settings (not supported).

        Returns
        -------
        ChannelPollVotingSettings
            Bits voting settings.
        """
        return ChannelPollVotingSettings(self._data['bits_voting'])

    @property
    def channel_points_voting(self) -> ChannelPollVotingSettings:
        """
        Channel Points voting settings for the poll.

        Returns
        -------
        ChannelPollVotingSettings
            Channel Points voting settings.
        """
        return ChannelPollVotingSettings(self._data['channel_points_voting'])

    @property
    def started_at(self) -> datetime:
        """
        Time the poll started.

        Returns
        -------
        datetime.datetime
            Timezone-aware UTC ``datetime``.
        """
        return parse_datetime(self._data['started_at'])

    @property
    def ends_at(self) -> datetime:
        """
        Time the poll will end.

        Returns
        -------
        datetime.datetime
            Timezone-aware UTC ``datetime``.
        """
        return parse_datetime(self._data['ends_at'])

    def to_dict(self) -> ChannelPollBeginDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelPollBeginDict
            Copy of the event data.
        """
        return self._data.copy()


class ChannelPollEnd:
    """
    Event payload raised when a poll ends on a channel.

    Methods
    -------
    id
        ID of the poll.
    broadcaster
        Requested broadcaster.
    title
        Question displayed for the poll.
    choices
        Poll's choices with vote counts.
    bits_voting
        Bits voting settings (not supported).
    channel_points_voting
        Channel Points voting settings for the poll.
    status
        Status of the poll (``'completed'``, ``'terminated'``, or ``'archived'``).
    started_at
        UTC timestamp when the poll started.
    ended_at
        UTC timestamp when the poll ended.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelPollEndDict) -> None:
        self._data: ChannelPollEndDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['title']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['choices']) -> List[ChannelPollChoiceDict]: ...

    @overload
    def __getitem__(self, key: Literal['bits_voting']) -> ChannelPollVotingSettingsDict: ...

    @overload
    def __getitem__(self, key: Literal['channel_points_voting']) -> ChannelPollVotingSettingsDict: ...

    @overload
    def __getitem__(self, key: Literal['status']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['started_at']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['ended_at']) -> str: ...

    def __getitem__(self, key: ChannelPollEndKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelPollEnd(id={self.id!r}, "
            f"broadcaster={self.broadcaster!r}, "
            f"title={self.title!r}, "
            f"choices={self.choices!r}, "
            f"bits_voting={self.bits_voting!r}, "
            f"channel_points_voting={self.channel_points_voting!r}, "
            f"status={self.status!r}, "
            f"started_at={self.started_at!r}, "
            f"ended_at={self.ended_at!r})"
        )

    @property
    def id(self) -> str:
        """
        ID of the poll.

        Returns
        -------
        str
            Poll ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ChannelPollEnd):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def broadcaster(self) -> User:
        """
        Requested broadcaster.

        Returns
        -------
        User
            Broadcaster identity.
        """
        return User(
            {
                'id': self._data['broadcaster_user_id'],
                'login': self._data['broadcaster_user_login'],
                'name': self._data['broadcaster_user_name'],
            }
        )

    @property
    def title(self) -> str:
        """
        Question displayed for the poll.

        Returns
        -------
        str
            Poll question title.
        """
        return self._data['title']

    @property
    def choices(self) -> List[ChannelPollChoice]:
        """
        Choices for the poll, including vote counts.

        Returns
        -------
        List[ChannelPollChoice]
            List of choices.
        """
        return [ChannelPollChoice(c) for c in self._data['choices']]

    @property
    def bits_voting(self) -> ChannelPollVotingSettings:
        """
        Bits voting settings (not supported).

        Returns
        -------
        ChannelPollVotingSettings
            Bits voting settings.
        """
        return ChannelPollVotingSettings(self._data['bits_voting'])

    @property
    def channel_points_voting(self) -> ChannelPollVotingSettings:
        """
        Channel Points voting settings for the poll.

        Returns
        -------
        ChannelPollVotingSettings
            Channel Points voting settings.
        """
        return ChannelPollVotingSettings(self._data['channel_points_voting'])

    @property
    def status(self) -> str:
        """
        Status of the poll.

        Returns
        -------
        str
            Poll status (``'completed'``, ``'terminated'``, or ``'archived'``).
        """
        return self._data['status']

    @property
    def started_at(self) -> datetime:
        """
        Time the poll started.

        Returns
        -------
        datetime.datetime
            Timezone-aware UTC ``datetime``.
        """
        return parse_datetime(self._data['started_at'])

    @property
    def ended_at(self) -> datetime:
        """
        Time the poll ended.

        Returns
        -------
        datetime.datetime
            Timezone-aware UTC ``datetime``.
        """
        return parse_datetime(self._data['ended_at'])

    def to_dict(self) -> ChannelPollEndDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelPollEndDict
            Copy of the event data.
        """
        return self._data.copy()


class ChannelPollProgress:
    """
    Event payload raised when users respond to a poll on a channel.

    Methods
    -------
    id
        ID of the poll.
    broadcaster
        Requested broadcaster.
    title
        Question displayed for the poll.
    choices
        Poll's choices with vote counts.
    bits_voting
        Bits voting settings (not supported).
    channel_points_voting
        Channel Points voting settings for the poll.
    started_at
        UTC timestamp when the poll started.
    ends_at
        UTC timestamp when the poll will end.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelPollProgressDict) -> None:
        self._data: ChannelPollProgressDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['title']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['choices']) -> List[ChannelPollChoiceDict]: ...

    @overload
    def __getitem__(self, key: Literal['bits_voting']) -> ChannelPollVotingSettingsDict: ...

    @overload
    def __getitem__(self, key: Literal['channel_points_voting']) -> ChannelPollVotingSettingsDict: ...

    @overload
    def __getitem__(self, key: Literal['started_at']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['ends_at']) -> str: ...

    def __getitem__(self, key: ChannelPollProgressKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelPollProgress(id={self.id!r}, "
            f"broadcaster={self.broadcaster!r}, "
            f"title={self.title!r}, "
            f"choices={self.choices!r}, "
            f"bits_voting={self.bits_voting!r}, "
            f"channel_points_voting={self.channel_points_voting!r}, "
            f"started_at={self.started_at!r}, "
            f"ends_at={self.ends_at!r})"
        )

    @property
    def id(self) -> str:
        """
        ID of the poll.

        Returns
        -------
        str
            Poll ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ChannelPollProgress):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def broadcaster(self) -> User:
        """
        Requested broadcaster.

        Returns
        -------
        User
            Broadcaster identity.
        """
        return User(
            {
                'id': self._data['broadcaster_user_id'],
                'login': self._data['broadcaster_user_login'],
                'name': self._data['broadcaster_user_name'],
            }
        )

    @property
    def title(self) -> str:
        """
        Question displayed for the poll.

        Returns
        -------
        str
            Poll question title.
        """
        return self._data['title']

    @property
    def choices(self) -> List[ChannelPollChoice]:
        """
        Choices for the poll, including vote counts.

        Returns
        -------
        List[ChannelPollChoice]
            List of choices.
        """
        return [ChannelPollChoice(c) for c in self._data['choices']]

    @property
    def bits_voting(self) -> ChannelPollVotingSettings:
        """
        Bits voting settings (not supported).

        Returns
        -------
        ChannelPollVotingSettings
            Bits voting settings.
        """
        return ChannelPollVotingSettings(self._data['bits_voting'])

    @property
    def channel_points_voting(self) -> ChannelPollVotingSettings:
        """
        Channel Points voting settings for the poll.

        Returns
        -------
        ChannelPollVotingSettings
            Channel Points voting settings.
        """
        return ChannelPollVotingSettings(self._data['channel_points_voting'])

    @property
    def started_at(self) -> datetime:
        """
        Time the poll started.

        Returns
        -------
        datetime.datetime
            Timezone-aware UTC ``datetime``.
        """
        return parse_datetime(self._data['started_at'])

    @property
    def ends_at(self) -> datetime:
        """
        Time the poll will end.

        Returns
        -------
        datetime.datetime
            Timezone-aware UTC ``datetime``.
        """
        return parse_datetime(self._data['ends_at'])

    def to_dict(self) -> ChannelPollProgressDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelPollProgressDict
            Copy of the event data.
        """
        return self._data.copy()
