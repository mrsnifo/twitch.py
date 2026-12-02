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
from ..utils import parse_datetime

if TYPE_CHECKING:
    from datetime import datetime
    from ..types.api.raids import RaidDict, RaidKey

__all__ = (
    'Raid',
)


class Raid:
    """
    Pending channel raid started by a broadcaster.

    Methods
    -------
    created_at
        UTC timestamp when the raid was requested.
    is_mature
        Deprecated flag indicating whether the raided channel has mature content.
    """

    __slots__ = ('_data',)

    def __init__(self, data: RaidDict) -> None:
        self._data: RaidDict = data

    @overload
    def __getitem__(self, key: Literal['created_at']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['is_mature']) -> bool: ...

    def __getitem__(self, key: RaidKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return f"Raid(created_at={self.created_at!r}, is_mature={self.is_mature!r})"

    @property
    def created_at(self) -> datetime:
        """
        UTC timestamp when the raid was requested.

        Returns
        -------
        datetime.datetime
            UTC-aware request timestamp.
        """
        return parse_datetime(self._data['created_at'])

    @property
    def is_mature(self) -> bool:
        """
        Whether the channel being raided contains mature content.

        Returns
        -------
        bool
            Deprecated field that returns only ``False``.
        """
        return self._data['is_mature']

    def to_dict(self) -> RaidDict:
        """
        Return a shallow copy of the underlying raid dictionary.

        Returns
        -------
        RaidDict
            Copy of the raid data.
        """
        return self._data.copy()
