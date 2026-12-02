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

    from ...types.eventsub.stream import (
        StreamOfflineDict,
        StreamOfflineKey,
        StreamOnlineDict,
        StreamOnlineKey,
    )

__all__ = (
    'StreamOffline',
    'StreamOnline',
)


class StreamOffline:
    """
    Event payload raised when a broadcaster stops a stream.

    Methods
    -------
    id
        ID of the stream.
    broadcaster
        Broadcaster whose stream went offline.
    """

    __slots__ = ('_data',)

    def __init__(self, data: StreamOfflineDict) -> None:
        self._data: StreamOfflineDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_name']) -> str: ...

    def __getitem__(self, key: StreamOfflineKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return f"StreamOffline(id={self.id!r}, broadcaster={self.broadcaster!r})"

    @property
    def id(self) -> str:
        """
        ID of the stream.

        Returns
        -------
        str
            Stream ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, StreamOffline):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster whose stream went offline.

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

    def to_dict(self) -> StreamOfflineDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        StreamOfflineDict
            Copy of the event data.
        """
        return self._data.copy()


class StreamOnline:
    """
    Event payload raised when a broadcaster starts a stream.

    Methods
    -------
    id
        ID of the stream.
    broadcaster
        Broadcaster whose stream went online.
    type
        Stream type (``'live'``, ``'playlist'``, ``'watch_party'``,
        ``'premiere'``, or ``'rerun'``).
    started_at
        UTC timestamp when the stream went online.
    """

    __slots__ = ('_data',)

    def __init__(self, data: StreamOnlineDict) -> None:
        self._data: StreamOnlineDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['type']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['started_at']) -> str: ...

    def __getitem__(self, key: StreamOnlineKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"StreamOnline(id={self.id!r}, "
            f"broadcaster={self.broadcaster!r}, "
            f"type={self.type!r}, "
            f"started_at={self.started_at!r})"
        )

    @property
    def id(self) -> str:
        """
        ID of the stream.

        Returns
        -------
        str
            Stream ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, StreamOnline):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster whose stream went online.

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
        Stream type.

        Returns
        -------
        str
            Stream type (``'live'``, ``'playlist'``, ``'watch_party'``,
            ``'premiere'``, or ``'rerun'``).
        """
        return self._data['type']

    @property
    def started_at(self) -> datetime:
        """
        Timestamp at which the stream went online.

        Returns
        -------
        datetime.datetime
            Timezone-aware UTC ``datetime``.
        """
        return parse_datetime(self._data['started_at'])

    def to_dict(self) -> StreamOnlineDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        StreamOnlineDict
            Copy of the event data.
        """
        return self._data.copy()
