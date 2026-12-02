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

if TYPE_CHECKING:
    from ...types.eventsub.extension import (
        ExtensionBitsProductDict,
        ExtensionBitsProductKey,
        ExtensionBitsTransactionCreateDict,
        ExtensionBitsTransactionCreateKey,
    )

__all__ = (
    'ExtensionBitsProduct',
    'ExtensionBitsTransactionCreate',
)


class ExtensionBitsProduct:
    """
    Extension product details involved in a Bits transaction.

    Methods
    -------
    name
        Product name.
    bits
        Bits involved in the transaction.
    sku
        Unique identifier for the product acquired.
    in_development
        Whether this was a test transaction in which no Bits were used.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ExtensionBitsProductDict) -> None:
        self._data: ExtensionBitsProductDict = data

    @overload
    def __getitem__(self, key: Literal['name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['bits']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['sku']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['in_development']) -> bool: ...

    def __getitem__(self, key: ExtensionBitsProductKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ExtensionBitsProduct(name={self.name!r}, "
            f"bits={self.bits!r}, "
            f"sku={self.sku!r}, "
            f"in_development={self.in_development!r})"
        )

    @property
    def name(self) -> str:
        """
        Product name.

        Returns
        -------
        str
            Product display name.
        """
        return self._data['name']

    @property
    def bits(self) -> int:
        """
        Bits involved in the transaction.

        Returns
        -------
        int
            Bits amount, or ``0`` when ``in_development`` is ``True``.
        """
        return self._data['bits']

    @property
    def sku(self) -> str:
        """
        Unique identifier for the product acquired.

        Returns
        -------
        str
            Product SKU.
        """
        return self._data['sku']

    @property
    def in_development(self) -> bool:
        """
        Whether this was a test transaction in which no Bits were used.

        Returns
        -------
        bool
            ``True`` if the product is in development or tested on the
            broadcaster's own channel; otherwise ``False``.
        """
        return self._data['in_development']

    def to_dict(self) -> ExtensionBitsProductDict:
        """
        Return a shallow copy of the underlying product dictionary.

        Returns
        -------
        ExtensionBitsProductDict
            Copy of the product data.
        """
        return self._data.copy()


class ExtensionBitsTransactionCreate:
    """
    Event payload raised when a new Bits transaction is created for an extension.

    Methods
    -------
    id
        Transaction ID.
    extension_client_id
        Client ID of the extension.
    broadcaster
        Transaction's broadcaster.
    user
        Transaction's user.
    product
        Additional extension product information.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ExtensionBitsTransactionCreateDict) -> None:
        self._data: ExtensionBitsTransactionCreateDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['extension_client_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['product']) -> ExtensionBitsProductDict: ...

    def __getitem__(self, key: ExtensionBitsTransactionCreateKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ExtensionBitsTransactionCreate(id={self.id!r}, "
            f"extension_client_id={self.extension_client_id!r}, "
            f"broadcaster={self.broadcaster!r}, "
            f"user={self.user!r}, "
            f"product={self.product!r})"
        )

    @property
    def id(self) -> str:
        """
        Transaction ID.

        Returns
        -------
        str
            Unique transaction identifier.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ExtensionBitsTransactionCreate):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def extension_client_id(self) -> str:
        """
        Client ID of the extension.

        Returns
        -------
        str
            Extension client ID.
        """
        return self._data['extension_client_id']

    @property
    def broadcaster(self) -> User:
        """
        Transaction's broadcaster.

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
    def user(self) -> User:
        """
        Transaction's user.

        Returns
        -------
        User
            Purchasing user identity.
        """
        return User(
            {
                'id': self._data['user_id'],
                'login': self._data['user_login'],
                'name': self._data['user_name'],
            }
        )

    @property
    def product(self) -> ExtensionBitsProduct:
        """
        Additional extension product information.

        Returns
        -------
        ExtensionBitsProduct
            Product metadata.
        """
        return ExtensionBitsProduct(self._data['product'])

    def to_dict(self) -> ExtensionBitsTransactionCreateDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ExtensionBitsTransactionCreateDict
            Copy of the event data.
        """
        return self._data.copy()
