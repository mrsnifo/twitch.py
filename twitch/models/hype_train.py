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
    from ..types.api.hype_train import (
        HypeTrainContributionDict,
        HypeTrainContributionKey,
        HypeTrainDict,
        HypeTrainKey,
        HypeTrainParticipantDict,
        HypeTrainRecordDict,
        HypeTrainRecordKey,
        HypeTrainStatusDict,
        HypeTrainStatusKey,
    )

__all__ = (
    'HypeTrain',
    'HypeTrainContribution',
    'HypeTrainRecord',
    'HypeTrainStatus',
)


class HypeTrainContribution:
    """
    Top contributor entry for an ongoing Hype Train.

    Methods
    -------
    user
        User that made the contribution.
    type
        Contribution method used (``'bits'``, ``'subscription'``, or ``'other'``).
    total
        Total number of points contributed for this method.
    """

    __slots__ = ('_data',)

    def __init__(self, data: HypeTrainContributionDict) -> None:
        self._data: HypeTrainContributionDict = data

    @overload
    def __getitem__(self, key: Literal['user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['type']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['total']) -> int: ...

    def __getitem__(self, key: HypeTrainContributionKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"HypeTrainContribution(user={self.user!r}, "
            f"type={self.type!r}, "
            f"total={self.total!r})"
        )

    @property
    def user(self) -> User:
        """
        User that made the contribution.

        Returns
        -------
        User
            Contributing user identity.
        """
        return User(
            {
                'id': self._data['user_id'],
                'login': self._data['user_login'],
                'name': self._data['user_name'],
            }
        )

    @property
    def type(self) -> str:
        """
        Contribution method used.

        Returns
        -------
        str
            Contribution method (``'bits'``, ``'subscription'``, or
            ``'other'``).
        """
        return self._data['type']

    @property
    def total(self) -> int:
        """
        Total number of points contributed for ``type``.

        Returns
        -------
        int
            Contributed points total.
        """
        return self._data['total']

    def to_dict(self) -> HypeTrainContributionDict:
        """
        Return a shallow copy of the underlying contribution dictionary.

        Returns
        -------
        HypeTrainContributionDict
            Copy of the Hype Train contribution data.
        """
        return self._data.copy()


class HypeTrain:
    """
    Details of an active Hype Train on a broadcaster's channel.

    Methods
    -------
    id
        Hype Train ID.
    broadcaster
        Broadcaster on whose channel the Hype Train is running.
    level
        Current level of the Hype Train.
    total
        Total points contributed to the Hype Train.
    progress
        Points contributed to the Hype Train at the current level.
    goal
        Points required to reach the next level.
    top_contributions
        Contributors with the most points contributed.
    shared_train_participants
        Broadcasters participating in the shared Hype Train, if shared.
    started_at
        UTC timestamp when the Hype Train started.
    expires_at
        UTC timestamp when the Hype Train expires.
    type
        Type of Hype Train (``'treasure'``, ``'golden_kappa'``, or ``'regular'``).
    is_shared_train
        Whether the Hype Train is shared across channels.
    """

    __slots__ = ('_data',)

    def __init__(self, data: HypeTrainDict) -> None:
        self._data: HypeTrainDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['level']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['total']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['progress']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['goal']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['top_contributions']) -> List[HypeTrainContributionDict]: ...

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

    def __getitem__(self, key: HypeTrainKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"HypeTrain(id={self.id!r}, "
            f"broadcaster={self.broadcaster!r}, "
            f"level={self.level!r}, "
            f"total={self.total!r}, "
            f"progress={self.progress!r}, "
            f"goal={self.goal!r}, "
            f"top_contributions={self.top_contributions!r}, "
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
            Unique Hype Train identifier.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, HypeTrain):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster on whose channel the Hype Train is running.

        Returns
        -------
        User
            Broadcaster user identity.
        """
        return User(
            {
                'id': self._data['broadcaster_user_id'],
                'login': self._data['broadcaster_user_login'],
                'name': self._data['broadcaster_user_name'],
            }
        )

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
    def total(self) -> int:
        """
        Total points contributed to the Hype Train.

        Returns
        -------
        int
            Cumulative points total.
        """
        return self._data['total']

    @property
    def progress(self) -> int:
        """
        Number of points contributed at the current level.

        Returns
        -------
        int
            Current level progress points.
        """
        return self._data['progress']

    @property
    def goal(self) -> int:
        """
        Number of points required to reach the next level.

        Returns
        -------
        int
            Target points for the current level.
        """
        return self._data['goal']

    @property
    def top_contributions(self) -> List[HypeTrainContribution]:
        """
        Contributors with the most points contributed.

        Returns
        -------
        List[HypeTrainContribution]
            Top contribution entries.
        """
        return [HypeTrainContribution(item) for item in self._data['top_contributions']]

    @property
    def shared_train_participants(self) -> List[User] | None:
        """
        Broadcasters participating in the shared Hype Train.

        Returns
        -------
        List[User] | None
            Participating broadcaster user identities, or ``None`` if the
            Hype Train is not shared.
        """
        participants = self._data['shared_train_participants']
        if participants is None:
            return None
        return [
            User(
                {
                    'id': item['broadcaster_user_id'],
                    'login': item['broadcaster_user_login'],
                    'name': item['broadcaster_user_name'],
                }
            )
            for item in participants
        ]

    @property
    def started_at(self) -> datetime:
        """
        UTC timestamp when the Hype Train started.

        Returns
        -------
        datetime.datetime
            UTC-aware start timestamp.
        """
        return parse_datetime(self._data['started_at'])

    @property
    def expires_at(self) -> datetime:
        """
        UTC timestamp when the Hype Train expires.

        Returns
        -------
        datetime.datetime
            UTC-aware expiration timestamp (extended when reaching a new
            level).
        """
        return parse_datetime(self._data['expires_at'])

    @property
    def type(self) -> str:
        """
        Type of the Hype Train.

        Returns
        -------
        str
            Hype Train type (``'treasure'``, ``'golden_kappa'``, or
            ``'regular'``).
        """
        return self._data['type']

    @property
    def is_shared_train(self) -> bool:
        """
        Whether the Hype Train is shared across channels.

        Returns
        -------
        bool
            ``True`` if shared across participating broadcasters.
        """
        return self._data['is_shared_train']

    def to_dict(self) -> HypeTrainDict:
        """
        Return a shallow copy of the underlying Hype Train dictionary.

        Returns
        -------
        HypeTrainDict
            Copy of the Hype Train data.
        """
        return self._data.copy()


class HypeTrainRecord:
    """
    Channel Hype Train all-time high or shared all-time high record.

    Methods
    -------
    level
        Level of the record Hype Train.
    total
        Total points contributed to the record Hype Train.
    achieved_at
        UTC timestamp when the record was achieved.
    """

    __slots__ = ('_data',)

    def __init__(self, data: HypeTrainRecordDict) -> None:
        self._data: HypeTrainRecordDict = data

    @overload
    def __getitem__(self, key: Literal['level']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['total']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['achieved_at']) -> str: ...

    def __getitem__(self, key: HypeTrainRecordKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"HypeTrainRecord(level={self.level!r}, "
            f"total={self.total!r}, "
            f"achieved_at={self.achieved_at!r})"
        )

    @property
    def level(self) -> int:
        """
        Level of the record Hype Train.

        Returns
        -------
        int
            Record level reached.
        """
        return self._data['level']

    @property
    def total(self) -> int:
        """
        Total points contributed to the record Hype Train.

        Returns
        -------
        int
            Total points contributed.
        """
        return self._data['total']

    @property
    def achieved_at(self) -> datetime:
        """
        UTC timestamp when the record was achieved.

        Returns
        -------
        datetime.datetime
            UTC-aware achievement timestamp.
        """
        return parse_datetime(self._data['achieved_at'])

    def to_dict(self) -> HypeTrainRecordDict:
        """
        Return a shallow copy of the underlying Hype Train record dictionary.

        Returns
        -------
        HypeTrainRecordDict
            Copy of the Hype Train record data.
        """
        return self._data.copy()


class HypeTrainStatus:
    """
    Current Hype Train state and historical records for a broadcaster's channel.

    Methods
    -------
    current
        Active Hype Train details, or ``None`` if no Hype Train is active.
    all_time_high
        Channel's all-time Hype Train record, or ``None`` if none occurred.
    shared_all_time_high
        Channel's shared Hype Train record, or ``None`` if none occurred.
    """

    __slots__ = ('_data',)

    def __init__(self, data: HypeTrainStatusDict) -> None:
        self._data: HypeTrainStatusDict = data

    @overload
    def __getitem__(self, key: Literal['current']) -> HypeTrainDict | None: ...

    @overload
    def __getitem__(self, key: Literal['all_time_high']) -> HypeTrainRecordDict | None: ...

    @overload
    def __getitem__(self, key: Literal['shared_all_time_high']) -> HypeTrainRecordDict | None: ...

    def __getitem__(self, key: HypeTrainStatusKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"HypeTrainStatus(current={self.current!r}, "
            f"all_time_high={self.all_time_high!r}, "
            f"shared_all_time_high={self.shared_all_time_high!r})"
        )

    @property
    def current(self) -> HypeTrain | None:
        """
        Details describing the current Hype Train.

        Returns
        -------
        HypeTrain | None
            Active Hype Train, or ``None`` if a Hype Train is not active.
        """
        current = self._data['current']
        return HypeTrain(current) if current is not None else None

    @property
    def all_time_high(self) -> HypeTrainRecord | None:
        """
        Channel's all-time Hype Train record.

        Returns
        -------
        HypeTrainRecord | None
            All-time record details, or ``None`` if no Hype Train has
            occurred.
        """
        record = self._data['all_time_high']
        return HypeTrainRecord(record) if record is not None else None

    @property
    def shared_all_time_high(self) -> HypeTrainRecord | None:
        """
        Channel's shared Hype Train all-time record.

        Returns
        -------
        HypeTrainRecord | None
            Shared all-time record details, or ``None`` if the channel has not
            taken part in a shared Hype Train.
        """
        record = self._data['shared_all_time_high']
        return HypeTrainRecord(record) if record is not None else None

    def is_active(self) -> bool:
        """
        Check whether a Hype Train is currently active on the channel.

        Returns
        -------
        bool
            ``True`` if ``current`` is not ``None``, otherwise ``False``.
        """
        return self._data['current'] is not None

    def to_dict(self) -> HypeTrainStatusDict:
        """
        Return a shallow copy of the underlying Hype Train status dictionary.

        Returns
        -------
        HypeTrainStatusDict
            Copy of the Hype Train status data.
        """
        return self._data.copy()
