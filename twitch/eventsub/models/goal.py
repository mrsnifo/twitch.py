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

from ...models.users import User
from ...utils import parse_datetime

if TYPE_CHECKING:
    from datetime import datetime

    from ...types.eventsub.goal import (
        ChannelGoalBeginDict,
        ChannelGoalBeginKey,
        ChannelGoalEndDict,
        ChannelGoalEndKey,
        ChannelGoalProgressDict,
        ChannelGoalProgressKey,
    )

__all__ = (
    'ChannelGoalBegin',
    'ChannelGoalEnd',
    'ChannelGoalProgress',
)


class ChannelGoalBegin:
    """
    Event payload raised when a creator goal begins on a channel.

    Methods
    -------
    id
        ID that identifies the goal.
    broadcaster
        Broadcaster running the goal.
    type
        Type of goal.
    description
        Description of the goal, or an empty string.
    current_amount
        Goal's starting value.
    target_amount
        Goal's target value.
    started_at
        UTC timestamp when the goal began.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelGoalBeginDict) -> None:
        self._data: ChannelGoalBeginDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['type']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['description']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['current_amount']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['target_amount']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['started_at']) -> str: ...

    def __getitem__(self, key: ChannelGoalBeginKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelGoalBegin(id={self.id!r}, "
            f"broadcaster={self.broadcaster!r}, "
            f"type={self.type!r}, "
            f"description={self.description!r}, "
            f"current_amount={self.current_amount!r}, "
            f"target_amount={self.target_amount!r}, "
            f"started_at={self.started_at!r})"
        )

    @property
    def id(self) -> str:
        """
        ID that identifies the goal.

        Returns
        -------
        str
            Goal ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ChannelGoalBegin):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster whose goal began.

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
    def type(self) -> str:
        """
        Type of goal.

        Returns
        -------
        str
            Goal type (``'follow'``, ``'subscription'``,
            ``'subscription_count'``, ``'new_subscription'``,
            ``'new_subscription_count'``, ``'new_bit'``, or
            ``'new_cheerer'``).
        """
        return self._data['type']

    @property
    def description(self) -> str:
        """
        Description of the goal.

        Returns
        -------
        str
            Goal description, or ``''`` if not specified.
        """
        return self._data['description']

    @property
    def current_amount(self) -> int:
        """
        Goal's current value.

        Returns
        -------
        int
            Current goal amount.
        """
        return self._data['current_amount']

    @property
    def target_amount(self) -> int:
        """
        Goal's target value.

        Returns
        -------
        int
            Target goal amount.
        """
        return self._data['target_amount']

    @property
    def started_at(self) -> datetime:
        """
        UTC timestamp when the goal began.

        Returns
        -------
        datetime.datetime
            Timezone-aware UTC ``datetime``.
        """
        return parse_datetime(self._data['started_at'])

    def to_dict(self) -> ChannelGoalBeginDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelGoalBeginDict
            Copy of the event data.
        """
        return self._data.copy()


class ChannelGoalProgress:
    """
    Event payload raised when a creator goal progresses or is updated.

    Methods
    -------
    id
        ID that identifies the goal.
    broadcaster
        Broadcaster running the goal.
    type
        Type of goal.
    description
        Description of the goal, or an empty string.
    current_amount
        Goal's current value.
    target_amount
        Goal's target value.
    started_at
        UTC timestamp when the broadcaster created the goal.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelGoalProgressDict) -> None:
        self._data: ChannelGoalProgressDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['type']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['description']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['current_amount']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['target_amount']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['started_at']) -> str: ...

    def __getitem__(self, key: ChannelGoalProgressKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelGoalProgress(id={self.id!r}, "
            f"broadcaster={self.broadcaster!r}, "
            f"type={self.type!r}, "
            f"description={self.description!r}, "
            f"current_amount={self.current_amount!r}, "
            f"target_amount={self.target_amount!r}, "
            f"started_at={self.started_at!r})"
        )

    @property
    def id(self) -> str:
        """
        ID that identifies the goal.

        Returns
        -------
        str
            Goal ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ChannelGoalProgress):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster whose goal progressed.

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
    def type(self) -> str:
        """
        Type of goal.

        Returns
        -------
        str
            Goal type (``'follow'``, ``'subscription'``,
            ``'subscription_count'``, ``'new_subscription'``,
            ``'new_subscription_count'``, ``'new_bit'``, or
            ``'new_cheerer'``).
        """
        return self._data['type']

    @property
    def description(self) -> str:
        """
        Description of the goal.

        Returns
        -------
        str
            Goal description, or ``''`` if not specified.
        """
        return self._data['description']

    @property
    def current_amount(self) -> int:
        """
        Goal's current value.

        Returns
        -------
        int
            Current goal amount.
        """
        return self._data['current_amount']

    @property
    def target_amount(self) -> int:
        """
        Goal's target value.

        Returns
        -------
        int
            Target goal amount.
        """
        return self._data['target_amount']

    @property
    def started_at(self) -> datetime:
        """
        UTC timestamp when the broadcaster created the goal.

        Returns
        -------
        datetime.datetime
            Timezone-aware UTC ``datetime``.
        """
        return parse_datetime(self._data['started_at'])

    def to_dict(self) -> ChannelGoalProgressDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelGoalProgressDict
            Copy of the event data.
        """
        return self._data.copy()


class ChannelGoalEnd:
    """
    Event payload raised when a creator goal ends on a channel.

    Methods
    -------
    id
        ID that identifies the goal.
    broadcaster
        Broadcaster whose goal ended.
    type
        Type of goal.
    description
        Description of the goal, or an empty string.
    is_achieved
        Whether the broadcaster achieved their goal.
    current_amount
        Goal's final value.
    target_amount
        Goal's target value.
    started_at
        UTC timestamp when the broadcaster created the goal.
    ended_at
        UTC timestamp when the broadcaster ended the goal.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelGoalEndDict) -> None:
        self._data: ChannelGoalEndDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['type']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['description']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['is_achieved']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['current_amount']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['target_amount']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['started_at']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['ended_at']) -> str: ...

    def __getitem__(self, key: ChannelGoalEndKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelGoalEnd(id={self.id!r}, "
            f"broadcaster={self.broadcaster!r}, "
            f"type={self.type!r}, "
            f"description={self.description!r}, "
            f"is_achieved={self.is_achieved!r}, "
            f"current_amount={self.current_amount!r}, "
            f"target_amount={self.target_amount!r}, "
            f"started_at={self.started_at!r}, "
            f"ended_at={self.ended_at!r})"
        )

    @property
    def id(self) -> str:
        """
        ID that identifies the goal.

        Returns
        -------
        str
            Goal ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ChannelGoalEnd):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster whose goal ended.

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
    def type(self) -> str:
        """
        Type of goal.

        Returns
        -------
        str
            Goal type (``'follow'``, ``'subscription'``,
            ``'subscription_count'``, ``'new_subscription'``,
            ``'new_subscription_count'``, ``'new_bit'``, or
            ``'new_cheerer'``).
        """
        return self._data['type']

    @property
    def description(self) -> str:
        """
        Description of the goal.

        Returns
        -------
        str
            Goal description, or ``''`` if not specified.
        """
        return self._data['description']

    @property
    def is_achieved(self) -> bool:
        """
        Whether the broadcaster achieved their goal.

        Returns
        -------
        bool
            ``True`` if ``current_amount`` was greater than or equal to
            ``target_amount`` when the goal ended; otherwise ``False``.
        """
        return self._data['is_achieved']

    @property
    def current_amount(self) -> int:
        """
        Goal's final value when it ended.

        Returns
        -------
        int
            Final goal amount.
        """
        return self._data['current_amount']

    @property
    def target_amount(self) -> int:
        """
        Goal's target value.

        Returns
        -------
        int
            Target goal amount.
        """
        return self._data['target_amount']

    @property
    def started_at(self) -> datetime:
        """
        UTC timestamp when the broadcaster created the goal.

        Returns
        -------
        datetime.datetime
            Timezone-aware UTC ``datetime``.
        """
        return parse_datetime(self._data['started_at'])

    @property
    def ended_at(self) -> datetime:
        """
        UTC timestamp when the broadcaster ended the goal.

        Returns
        -------
        datetime.datetime
            Timezone-aware UTC ``datetime``.
        """
        return parse_datetime(self._data['ended_at'])

    def to_dict(self) -> ChannelGoalEndDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelGoalEndDict
            Copy of the event data.
        """
        return self._data.copy()
