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
from .users import User
from ..utils import parse_datetime

if TYPE_CHECKING:
    from datetime import datetime
    from ..types.api.goals import CreatorGoalDict, CreatorGoalKey

__all__ = (
    'CreatorGoal',
)


class CreatorGoal:
    """
    Active creator goal tracking progress toward a broadcaster target.

    Methods
    -------
    id
        ID that identifies this goal.
    broadcaster
        Broadcaster that created the goal.
    type
        Type of goal.
    description
        Description of the goal, or an empty string if not specified.
    current_amount
        Goal's current value.
    target_amount
        Goal's target value.
    created_at
        UTC timestamp when the broadcaster created the goal.
    """

    __slots__ = ('_data',)

    def __init__(self, data: CreatorGoalDict) -> None:
        self._data: CreatorGoalDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['type']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['description']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['current_amount']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['target_amount']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['created_at']) -> str: ...

    def __getitem__(self, key: CreatorGoalKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"CreatorGoal(id={self.id!r}, "
            f"broadcaster={self.broadcaster!r}, "
            f"type={self.type!r}, "
            f"description={self.description!r}, "
            f"current_amount={self.current_amount!r}, "
            f"target_amount={self.target_amount!r}, "
            f"created_at={self.created_at!r})"
        )

    @property
    def id(self) -> str:
        """
        ID that identifies this goal.

        Returns
        -------
        str
            Goal ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, CreatorGoal):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster that created the goal.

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
    def type(self) -> str:
        """
        Type of goal.

        Returns
        -------
        str
            Goal type (``'follower'``, ``'subscription'``,
            ``'subscription_count'``, ``'new_subscription'``,
            ``'new_subscription_count'``, ``'new_bit'``, or ``'new_cheerer'``).
        """
        return self._data['type']

    @property
    def description(self) -> str:
        """
        Description of the goal.

        Returns
        -------
        str
            Goal description, or an empty string if not specified.
        """
        return self._data['description']

    @property
    def current_amount(self) -> int:
        """
        Goal's current value.

        Returns
        -------
        int
            Current progress amount according to ``type``.
        """
        return self._data['current_amount']

    @property
    def target_amount(self) -> int:
        """
        Goal's target value.

        Returns
        -------
        int
            Target amount to reach.
        """
        return self._data['target_amount']

    @property
    def created_at(self) -> datetime:
        """
        UTC timestamp when the broadcaster created the goal.

        Returns
        -------
        datetime.datetime
            UTC-aware goal creation timestamp.
        """
        return parse_datetime(self._data['created_at'])

    def is_completed(self) -> bool:
        """
        Check whether ``current_amount`` has reached ``target_amount``.

        Returns
        -------
        bool
            ``True`` if ``current_amount`` is greater than or equal to
            ``target_amount``, otherwise ``False``.
        """
        return self.current_amount >= self.target_amount

    def to_dict(self) -> CreatorGoalDict:
        """
        Return a shallow copy of the underlying creator goal dictionary.

        Returns
        -------
        CreatorGoalDict
            Copy of the creator goal data.
        """
        return self._data.copy()
