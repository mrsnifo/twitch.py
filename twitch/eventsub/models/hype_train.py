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

from ...models.hype_train import HypeTrainContribution
from ...models.users import User
from ...utils import parse_datetime

if TYPE_CHECKING:
    from datetime import datetime

    from ...types.api.hype_train import HypeTrainContributionDict, HypeTrainParticipantDict
    from ...types.eventsub.hype_train import (
        ChannelHypeTrainBeginDict,
        ChannelHypeTrainBeginKey,
        ChannelHypeTrainEndDict,
        ChannelHypeTrainEndKey,
        ChannelHypeTrainProgressDict,
        ChannelHypeTrainProgressKey,
    )

__all__ = (
    'ChannelHypeTrainBegin',
    'ChannelHypeTrainEnd',
    'ChannelHypeTrainProgress',
)


class ChannelHypeTrainBegin:
    """
    Event payload raised when a Hype Train begins on a channel.

    Methods
    -------
    id
        Hype Train ID.
    broadcaster
        Requested broadcaster.
    total
        Total points contributed to the Hype Train.
    progress
        Number of points contributed at the current level.
    goal
        Number of points required to reach the next level.
    top_contributions
        Top contributor for each contribution type used to start the Hype Train.
    level
        Current level of the Hype Train.
    all_time_high_level
        Level of the highest-scoring earlier Hype Train, or ``1``.
    all_time_high_total
        Total points of the highest-scoring earlier Hype Train, or ``0``.
    shared_train_participants
        Participating broadcasters for a shared Hype Train, or ``None``.
    started_at
        UTC timestamp when the Hype Train started.
    expires_at
        UTC timestamp when the Hype Train expires.
    type
        Type of the Hype Train.
    is_shared_train
        Whether the Hype Train is shared.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelHypeTrainBeginDict) -> None:
        self._data: ChannelHypeTrainBeginDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['total']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['progress']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['goal']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['top_contributions']) -> List[HypeTrainContributionDict]: ...

    @overload
    def __getitem__(self, key: Literal['level']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['all_time_high_level']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['all_time_high_total']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['shared_train_participants']) -> List[HypeTrainParticipantDict] | None: ...

    @overload
    def __getitem__(self, key: Literal['started_at']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['expires_at']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['type']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['is_shared_train']) -> bool: ...

    def __getitem__(self, key: ChannelHypeTrainBeginKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelHypeTrainBegin(id={self.id!r}, "
            f"broadcaster={self.broadcaster!r}, "
            f"total={self.total!r}, "
            f"progress={self.progress!r}, "
            f"goal={self.goal!r}, "
            f"top_contributions={self.top_contributions!r}, "
            f"level={self.level!r}, "
            f"all_time_high_level={self.all_time_high_level!r}, "
            f"all_time_high_total={self.all_time_high_total!r}, "
            f"shared_train_participants={self.shared_train_participants!r}, "
            f"started_at={self.started_at!r}, "
            f"expires_at={self.expires_at!r}, "
            f"type={self.type!r}, "
            f"is_shared_train={self.is_shared_train!r})"
        )

    @property
    def id(self) -> str:
        """
        Hype Train ID.

        Returns
        -------
        str
            Hype Train identifier.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ChannelHypeTrainBegin):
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
    def total(self) -> int:
        """
        Total points contributed to the Hype Train.

        Returns
        -------
        int
            Total points.
        """
        return self._data['total']

    @property
    def progress(self) -> int:
        """
        Number of points contributed to the Hype Train at the current level.

        Returns
        -------
        int
            Progress points at the current level.
        """
        return self._data['progress']

    @property
    def goal(self) -> int:
        """
        Number of points required to reach the next level.

        Returns
        -------
        int
            Level goal in points.
        """
        return self._data['goal']

    @property
    def top_contributions(self) -> List[HypeTrainContribution]:
        """
        Top contributor for each contribution type used to start the Hype Train.

        Returns
        -------
        List[HypeTrainContribution]
            Top contributions list.
        """
        return [HypeTrainContribution(c) for c in self._data['top_contributions']]

    @property
    def level(self) -> int:
        """
        Current level of the Hype Train.

        Returns
        -------
        int
            Current Hype Train level.
        """
        return self._data['level']

    @property
    def all_time_high_level(self) -> int:
        """
        Level of the highest-scoring earlier Hype Train, based on total points
        and this Hype Train's level goals.

        Returns
        -------
        int
            All-time high level, or ``1`` if there is no earlier Hype Train.
        """
        return self._data['all_time_high_level']

    @property
    def all_time_high_total(self) -> int:
        """
        Total points of the highest-scoring earlier Hype Train.

        Returns
        -------
        int
            All-time high total points, or ``0`` if there is no earlier Hype Train.
        """
        return self._data['all_time_high_total']

    @property
    def shared_train_participants(self) -> List[User] | None:
        """
        Broadcasters whose channels have contributed to the shared Hype Train.

        Returns
        -------
        List[User] | None
            Participating broadcasters, or ``None`` if not a shared Hype Train.
        """
        participants = self._data['shared_train_participants']
        if participants is None:
            return None
        return [
            User(
                {
                    'id': p['broadcaster_user_id'],
                    'login': p['broadcaster_user_login'],
                    'name': p['broadcaster_user_name'],
                }
            )
            for p in participants
        ]

    @property
    def started_at(self) -> datetime:
        """
        Time when the Hype Train started.

        Returns
        -------
        datetime.datetime
            Timezone-aware UTC ``datetime``.
        """
        return parse_datetime(self._data['started_at'])

    @property
    def expires_at(self) -> datetime:
        """
        Time when the Hype Train expires.

        Returns
        -------
        datetime.datetime
            Timezone-aware UTC ``datetime``.
        """
        return parse_datetime(self._data['expires_at'])

    @property
    def type(self) -> str:
        """
        Type of the Hype Train.

        Returns
        -------
        str
            Hype Train type (``'treasure'``, ``'golden_kappa'``,
            ``'mythic'``, or ``'regular'``).
        """
        return self._data['type']

    @property
    def is_shared_train(self) -> bool:
        """
        Whether the Hype Train is shared.

        Returns
        -------
        bool
            ``True`` if shared; otherwise ``False``.
        """
        return self._data['is_shared_train']

    def to_dict(self) -> ChannelHypeTrainBeginDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelHypeTrainBeginDict
            Copy of the event data.
        """
        return self._data.copy()


class ChannelHypeTrainEnd:
    """
    Event payload raised when a Hype Train ends on a channel.

    Methods
    -------
    id
        Hype Train ID.
    broadcaster
        Requested broadcaster.
    total
        Total points contributed to the Hype Train.
    top_contributions
        Top contributor for each contribution type.
    level
        Final level reached by the Hype Train.
    shared_train_participants
        Participating broadcasters for a shared Hype Train, or ``None``.
    started_at
        UTC timestamp when the Hype Train started.
    cooldown_ends_at
        UTC timestamp when the Hype Train cooldown ends.
    ended_at
        UTC timestamp when the Hype Train ended.
    type
        Type of the Hype Train.
    is_shared_train
        Whether the Hype Train is shared.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelHypeTrainEndDict) -> None:
        self._data: ChannelHypeTrainEndDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['total']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['top_contributions']) -> List[HypeTrainContributionDict]: ...

    @overload
    def __getitem__(self, key: Literal['level']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['shared_train_participants']) -> List[HypeTrainParticipantDict] | None: ...

    @overload
    def __getitem__(self, key: Literal['started_at']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['cooldown_ends_at']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['ended_at']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['type']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['is_shared_train']) -> bool: ...

    def __getitem__(self, key: ChannelHypeTrainEndKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelHypeTrainEnd(id={self.id!r}, "
            f"broadcaster={self.broadcaster!r}, "
            f"total={self.total!r}, "
            f"top_contributions={self.top_contributions!r}, "
            f"level={self.level!r}, "
            f"shared_train_participants={self.shared_train_participants!r}, "
            f"started_at={self.started_at!r}, "
            f"cooldown_ends_at={self.cooldown_ends_at!r}, "
            f"ended_at={self.ended_at!r}, "
            f"type={self.type!r}, "
            f"is_shared_train={self.is_shared_train!r})"
        )

    @property
    def id(self) -> str:
        """
        Hype Train ID.

        Returns
        -------
        str
            Hype Train identifier.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ChannelHypeTrainEnd):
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
    def total(self) -> int:
        """
        Total points contributed to the Hype Train.

        Returns
        -------
        int
            Total points.
        """
        return self._data['total']

    @property
    def top_contributions(self) -> List[HypeTrainContribution]:
        """
        Top contributor for each contribution type.

        Returns
        -------
        List[HypeTrainContribution]
            Top contributions list.
        """
        return [HypeTrainContribution(c) for c in self._data['top_contributions']]

    @property
    def level(self) -> int:
        """
        Current level of the Hype Train when it ended.

        Returns
        -------
        int
            Hype Train level.
        """
        return self._data['level']

    @property
    def shared_train_participants(self) -> List[User] | None:
        """
        Broadcasters whose channels have contributed to the shared Hype Train.

        Returns
        -------
        List[User] | None
            Participating broadcasters, or ``None`` if not a shared Hype Train.
        """
        participants = self._data['shared_train_participants']
        if participants is None:
            return None
        return [
            User(
                {
                    'id': p['broadcaster_user_id'],
                    'login': p['broadcaster_user_login'],
                    'name': p['broadcaster_user_name'],
                }
            )
            for p in participants
        ]

    @property
    def started_at(self) -> datetime:
        """
        Time when the Hype Train started.

        Returns
        -------
        datetime.datetime
            Timezone-aware UTC ``datetime``.
        """
        return parse_datetime(self._data['started_at'])

    @property
    def cooldown_ends_at(self) -> datetime:
        """
        Time when the Hype Train cooldown ends so the next Hype Train can start.

        Returns
        -------
        datetime.datetime
            Timezone-aware UTC ``datetime``.
        """
        return parse_datetime(self._data['cooldown_ends_at'])

    @property
    def ended_at(self) -> datetime:
        """
        Time when the Hype Train ended.

        Returns
        -------
        datetime.datetime
            Timezone-aware UTC ``datetime``.
        """
        return parse_datetime(self._data['ended_at'])

    @property
    def type(self) -> str:
        """
        Type of the Hype Train.

        Returns
        -------
        str
            Hype Train type (``'treasure'``, ``'golden_kappa'``,
            ``'mythic'``, or ``'regular'``).
        """
        return self._data['type']

    @property
    def is_shared_train(self) -> bool:
        """
        Whether the Hype Train is shared.

        Returns
        -------
        bool
            ``True`` if shared; otherwise ``False``.
        """
        return self._data['is_shared_train']

    def to_dict(self) -> ChannelHypeTrainEndDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelHypeTrainEndDict
            Copy of the event data.
        """
        return self._data.copy()


class ChannelHypeTrainProgress:
    """
    Event payload raised when a Hype Train makes progress on a channel.

    Methods
    -------
    id
        Hype Train ID.
    broadcaster
        Requested broadcaster.
    total
        Total points contributed to the Hype Train.
    progress
        Number of points contributed at the current level.
    goal
        Number of points required to reach the next level.
    top_contributions
        Top contributor for each contribution type.
    level
        Current level of the Hype Train.
    shared_train_participants
        Participating broadcasters for a shared Hype Train, or ``None``.
    started_at
        UTC timestamp when the Hype Train started.
    expires_at
        UTC timestamp when the Hype Train expires.
    type
        Type of the Hype Train.
    is_shared_train
        Whether the Hype Train is shared.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelHypeTrainProgressDict) -> None:
        self._data: ChannelHypeTrainProgressDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['total']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['progress']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['goal']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['top_contributions']) -> List[HypeTrainContributionDict]: ...

    @overload
    def __getitem__(self, key: Literal['level']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['shared_train_participants']) -> List[HypeTrainParticipantDict] | None: ...

    @overload
    def __getitem__(self, key: Literal['started_at']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['expires_at']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['type']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['is_shared_train']) -> bool: ...

    def __getitem__(self, key: ChannelHypeTrainProgressKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelHypeTrainProgress(id={self.id!r}, "
            f"broadcaster={self.broadcaster!r}, "
            f"total={self.total!r}, "
            f"progress={self.progress!r}, "
            f"goal={self.goal!r}, "
            f"top_contributions={self.top_contributions!r}, "
            f"level={self.level!r}, "
            f"shared_train_participants={self.shared_train_participants!r}, "
            f"started_at={self.started_at!r}, "
            f"expires_at={self.expires_at!r}, "
            f"type={self.type!r}, "
            f"is_shared_train={self.is_shared_train!r})"
        )

    @property
    def id(self) -> str:
        """
        Hype Train ID.

        Returns
        -------
        str
            Hype Train identifier.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ChannelHypeTrainProgress):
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
    def total(self) -> int:
        """
        Total points contributed to the Hype Train.

        Returns
        -------
        int
            Total points.
        """
        return self._data['total']

    @property
    def progress(self) -> int:
        """
        Number of points contributed to the Hype Train at the current level.

        Returns
        -------
        int
            Progress points at the current level.
        """
        return self._data['progress']

    @property
    def goal(self) -> int:
        """
        Number of points required to reach the next level.

        Returns
        -------
        int
            Level goal in points.
        """
        return self._data['goal']

    @property
    def top_contributions(self) -> List[HypeTrainContribution]:
        """
        Top contributor for each contribution type.

        Returns
        -------
        List[HypeTrainContribution]
            Top contributions list.
        """
        return [HypeTrainContribution(c) for c in self._data['top_contributions']]

    @property
    def level(self) -> int:
        """
        Current level of the Hype Train.

        Returns
        -------
        int
            Current Hype Train level.
        """
        return self._data['level']

    @property
    def shared_train_participants(self) -> List[User] | None:
        """
        Broadcasters whose channels have contributed to the shared Hype Train.

        Returns
        -------
        List[User] | None
            Participating broadcasters, or ``None`` if not a shared Hype Train.
        """
        participants = self._data['shared_train_participants']
        if participants is None:
            return None
        return [
            User(
                {
                    'id': p['broadcaster_user_id'],
                    'login': p['broadcaster_user_login'],
                    'name': p['broadcaster_user_name'],
                }
            )
            for p in participants
        ]

    @property
    def started_at(self) -> datetime:
        """
        Time when the Hype Train started.

        Returns
        -------
        datetime.datetime
            Timezone-aware UTC ``datetime``.
        """
        return parse_datetime(self._data['started_at'])

    @property
    def expires_at(self) -> datetime:
        """
        Time when the Hype Train expires.

        Returns
        -------
        datetime.datetime
            Timezone-aware UTC ``datetime``.
        """
        return parse_datetime(self._data['expires_at'])

    @property
    def type(self) -> str:
        """
        Type of the Hype Train.

        Returns
        -------
        str
            Hype Train type (``'treasure'``, ``'golden_kappa'``,
            ``'mythic'``, or ``'regular'``).
        """
        return self._data['type']

    @property
    def is_shared_train(self) -> bool:
        """
        Whether the Hype Train is shared.

        Returns
        -------
        bool
            ``True`` if shared; otherwise ``False``.
        """
        return self._data['is_shared_train']

    def to_dict(self) -> ChannelHypeTrainProgressDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelHypeTrainProgressDict
            Copy of the event data.
        """
        return self._data.copy()
