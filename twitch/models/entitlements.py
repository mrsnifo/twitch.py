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
    from ..types.api.entitlements import (
        DropsEntitlementDict,
        DropsEntitlementKey,
        DropsEntitlementUpdateDict,
        DropsEntitlementUpdateKey,
    )

__all__ = (
    'DropsEntitlement',
    'DropsEntitlementUpdate',
)


class DropsEntitlement:
    """
    Twitch Drops entitlement granted to a user for a game benefit.

    Methods
    -------
    id
        ID that identifies the entitlement.
    benefit_id
        ID that identifies the benefit (reward).
    timestamp
        UTC timestamp when the entitlement was granted.
    user_id
        ID of the user who was granted the entitlement.
    game_id
        ID of the game the user was playing when the reward was entitled.
    fulfillment_status
        Entitlement's fulfillment status.
    last_updated
        UTC timestamp when the entitlement was last updated.
    """

    __slots__ = ('_data',)

    def __init__(self, data: DropsEntitlementDict) -> None:
        self._data: DropsEntitlementDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['benefit_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['timestamp']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['game_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['fulfillment_status']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['last_updated']) -> str: ...

    def __getitem__(self, key: DropsEntitlementKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"DropsEntitlement(id={self.id!r}, "
            f"benefit_id={self.benefit_id!r}, "
            f"timestamp={self.timestamp!r}, "
            f"user_id={self.user_id!r}, "
            f"game_id={self.game_id!r}, "
            f"fulfillment_status={self.fulfillment_status!r}, "
            f"last_updated={self.last_updated!r})"
        )

    @property
    def id(self) -> str:
        """
        ID that identifies the entitlement.

        Returns
        -------
        str
            Entitlement ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, DropsEntitlement):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def benefit_id(self) -> str:
        """
        ID that identifies the benefit (reward).

        Returns
        -------
        str
            Benefit ID.
        """
        return self._data['benefit_id']

    @property
    def timestamp(self) -> datetime:
        """
        UTC timestamp when the entitlement was granted.

        Returns
        -------
        datetime.datetime
            UTC-aware grant timestamp.
        """
        return parse_datetime(self._data['timestamp'])

    @property
    def user_id(self) -> str:
        """
        ID that identifies the user who was granted the entitlement.

        Returns
        -------
        str
            Entitled user ID.
        """
        return self._data['user_id']

    @property
    def game_id(self) -> str:
        """
        ID that identifies the game the user was playing when entitled.

        Returns
        -------
        str
            Game ID.
        """
        return self._data['game_id']

    @property
    def fulfillment_status(self) -> str:
        """
        Entitlement's fulfillment status.

        Returns
        -------
        str
            Fulfillment status (``'CLAIMED'`` or ``'FULFILLED'``).
        """
        return self._data['fulfillment_status']

    @property
    def last_updated(self) -> datetime:
        """
        UTC timestamp when the entitlement was last updated.

        Returns
        -------
        datetime.datetime
            UTC-aware last update timestamp.
        """
        return parse_datetime(self._data['last_updated'])

    def to_dict(self) -> DropsEntitlementDict:
        """
        Return a shallow copy of the underlying Drops entitlement dictionary.

        Returns
        -------
        DropsEntitlementDict
            Copy of the Drops entitlement data.
        """
        return self._data.copy()


class DropsEntitlementUpdate:
    """
    Status group describing the outcome of updating Drops entitlements.

    Methods
    -------
    status
        Update outcome status for the listed entitlement IDs.
    ids
        Entitlement IDs that the update status applies to.
    """

    __slots__ = ('_data',)

    def __init__(self, data: DropsEntitlementUpdateDict) -> None:
        self._data: DropsEntitlementUpdateDict = data

    @overload
    def __getitem__(self, key: Literal['status']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['ids']) -> List[str]: ...

    def __getitem__(self, key: DropsEntitlementUpdateKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return f"DropsEntitlementUpdate(status={self.status!r}, ids={self.ids!r})"

    @property
    def status(self) -> str:
        """
        Status indicating whether the entitlements in ``ids`` were updated.

        Returns
        -------
        str
            Update status (such as ``'SUCCESS'``, ``'INVALID_ID'``,
            ``'NOT_FOUND'``, ``'UNAUTHORIZED'``, or ``'UPDATE_FAILED'``).
        """
        return self._data['status']

    @property
    def ids(self) -> List[str]:
        """
        List of entitlement IDs that ``status`` applies to.

        Returns
        -------
        List[str]
            Entitlement IDs.
        """
        return self._data['ids']

    def to_dict(self) -> DropsEntitlementUpdateDict:
        """
        Return a shallow copy of the underlying entitlement update dictionary.

        Returns
        -------
        DropsEntitlementUpdateDict
            Copy of the entitlement update data.
        """
        return self._data.copy()
