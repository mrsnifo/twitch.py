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

    from ...types.eventsub.drop import (
        DropEntitlementDict,
        DropEntitlementGrantDict,
        DropEntitlementGrantKey,
        DropEntitlementKey,
    )

__all__ = (
    'DropEntitlement',
    'DropEntitlementGrant',
)


class DropEntitlement:
    """
    Granted Drop entitlement details within a batched entitlement notification.

    Methods
    -------
    organization_id
        ID of the organization that owns the game that has Drops enabled.
    category_id
        ID of the category (game) that the Drop's benefit is for.
    category_name
        Category name.
    campaign_id
        Campaign this entitlement is associated with.
    user
        User who was granted the entitlement.
    entitlement_id
        Unique identifier of the entitlement.
    benefit_id
        Identifier of the benefit.
    created_at
        UTC timestamp when the user earned the Drop.
    """

    __slots__ = ('_data',)

    def __init__(self, data: DropEntitlementDict) -> None:
        self._data: DropEntitlementDict = data

    @overload
    def __getitem__(self, key: Literal['organization_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['category_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['category_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['campaign_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['entitlement_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['benefit_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['created_at']) -> str: ...

    def __getitem__(self, key: DropEntitlementKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"DropEntitlement(organization_id={self.organization_id!r}, "
            f"category_id={self.category_id!r}, "
            f"category_name={self.category_name!r}, "
            f"campaign_id={self.campaign_id!r}, "
            f"user={self.user!r}, "
            f"entitlement_id={self.entitlement_id!r}, "
            f"benefit_id={self.benefit_id!r}, "
            f"created_at={self.created_at!r})"
        )

    @property
    def organization_id(self) -> str:
        """
        ID of the organization that owns the game that has Drops enabled.

        Returns
        -------
        str
            Organization ID.
        """
        return self._data['organization_id']

    @property
    def category_id(self) -> str:
        """
        ID of the category (game) that the Drop's benefit is for.

        Returns
        -------
        str
            Category ID.
        """
        return self._data['category_id']

    @property
    def category_name(self) -> str:
        """
        Category name.

        Returns
        -------
        str
            Category display name.
        """
        return self._data['category_name']

    @property
    def campaign_id(self) -> str:
        """
        Campaign this entitlement is associated with.

        Returns
        -------
        str
            Campaign ID.
        """
        return self._data['campaign_id']

    @property
    def user(self) -> User:
        """
        User who was granted the entitlement.

        Returns
        -------
        User
            Entitled user identity.
        """
        return User(
            {
                'id': self._data['user_id'],
                'login': self._data['user_login'],
                'name': self._data['user_name'],
            }
        )

    @property
    def entitlement_id(self) -> str:
        """
        Unique identifier of the entitlement, used for de-duplication.

        Returns
        -------
        str
            Entitlement ID.
        """
        return self._data['entitlement_id']

    @property
    def benefit_id(self) -> str:
        """
        Identifier of the benefit.

        Returns
        -------
        str
            Benefit ID.
        """
        return self._data['benefit_id']

    @property
    def created_at(self) -> datetime:
        """
        UTC timestamp when the user earned the Drop.

        Returns
        -------
        datetime.datetime
            Timezone-aware UTC ``datetime``.
        """
        return parse_datetime(self._data['created_at'])

    def to_dict(self) -> DropEntitlementDict:
        """
        Return a shallow copy of the underlying entitlement dictionary.

        Returns
        -------
        DropEntitlementDict
            Copy of the entitlement data.
        """
        return self._data.copy()


class DropEntitlementGrant:
    """
    Individual event entry in a ``drop.entitlement.grant`` notification.

    Methods
    -------
    id
        Individual event ID, used for de-duplicating messages.
    data
        Granted entitlement details.
    """

    __slots__ = ('_data',)

    def __init__(self, data: DropEntitlementGrantDict) -> None:
        self._data: DropEntitlementGrantDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['data']) -> DropEntitlementDict: ...

    def __getitem__(self, key: DropEntitlementGrantKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return f"DropEntitlementGrant(id={self.id!r}, data={self.data!r})"

    @property
    def id(self) -> str:
        """
        Individual event ID, used for de-duplicating messages.

        Returns
        -------
        str
            Event ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, DropEntitlementGrant):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def data(self) -> DropEntitlement:
        """
        Granted entitlement details.

        Returns
        -------
        DropEntitlement
            Entitlement object.
        """
        return DropEntitlement(self._data['data'])

    def to_dict(self) -> DropEntitlementGrantDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        DropEntitlementGrantDict
            Copy of the event data.
        """
        return self._data.copy()
