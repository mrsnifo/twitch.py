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
    from ..types.api.conduits import (
        ConduitDict,
        ConduitKey,
        ConduitShardDict,
        ConduitShardErrorDict,
        ConduitShardErrorKey,
        ConduitShardKey,
        ConduitShardTransportDict,
        ConduitShardTransportKey,
        ConduitShardUpdateDict,
        ConduitShardUpdateKey,
    )

__all__ = (
    'Conduit',
    'ConduitShard',
    'ConduitShardError',
    'ConduitShardTransport',
    'ConduitShardUpdate',
)


class Conduit:
    """
    EventSub conduit managing shards for delivering event notifications.

    Methods
    -------
    id
        Conduit ID.
    shard_count
        Number of shards associated with this conduit.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ConduitDict) -> None:
        self._data: ConduitDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['shard_count']) -> int: ...

    def __getitem__(self, key: ConduitKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return f"Conduit(id={self.id!r}, shard_count={self.shard_count!r})"

    @property
    def id(self) -> str:
        """
        Conduit ID.

        Returns
        -------
        str
            Unique conduit identifier.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Conduit):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def shard_count(self) -> int:
        """
        Number of shards associated with this conduit.

        Returns
        -------
        int
            Total shard count.
        """
        return self._data['shard_count']

    def to_dict(self) -> ConduitDict:
        """
        Return a shallow copy of the underlying conduit dictionary.

        Returns
        -------
        ConduitDict
            Copy of the conduit data.
        """
        return self._data.copy()


class ConduitShardTransport:
    """
    Transport details used by a conduit shard to deliver EventSub notifications.

    Methods
    -------
    method
        Transport method (``'webhook'`` or ``'websocket'``).
    callback
        Callback URL where webhook notifications are sent, if applicable.
    session_id
        ID of the WebSocket session receiving notifications, if applicable.
    connected_at
        UTC timestamp when the WebSocket connection was established, if applicable.
    disconnected_at
        UTC timestamp when the WebSocket connection was lost, if applicable.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ConduitShardTransportDict) -> None:
        self._data: ConduitShardTransportDict = data

    @overload
    def __getitem__(self, key: Literal['method']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['callback']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['session_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['connected_at']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['disconnected_at']) -> str: ...

    def __getitem__(self, key: ConduitShardTransportKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ConduitShardTransport(method={self.method!r}, "
            f"callback={self.callback!r}, "
            f"session_id={self.session_id!r}, "
            f"connected_at={self.connected_at!r}, "
            f"disconnected_at={self.disconnected_at!r})"
        )

    @property
    def method(self) -> str:
        """
        Transport method for notifications.

        Returns
        -------
        str
            Transport method (``'webhook'`` or ``'websocket'``).
        """
        return self._data['method']

    @property
    def callback(self) -> str | None:
        """
        Callback URL where notifications are sent.

        Returns
        -------
        str | None
            Webhook callback URL when ``method`` is ``'webhook'``, otherwise
            ``None``.
        """
        return self._data.get('callback')

    @property
    def session_id(self) -> str | None:
        """
        ID that identifies the WebSocket session receiving notifications.

        Returns
        -------
        str | None
            WebSocket session ID when ``method`` is ``'websocket'``, otherwise
            ``None``.
        """
        return self._data.get('session_id')

    @property
    def connected_at(self) -> datetime | None:
        """
        UTC timestamp when the WebSocket connection was established.

        Returns
        -------
        datetime.datetime | None
            UTC-aware connection timestamp when ``method`` is ``'websocket'``,
            otherwise ``None``.
        """
        connected_at = self._data.get('connected_at')
        return parse_datetime(connected_at) if connected_at else None

    @property
    def disconnected_at(self) -> datetime | None:
        """
        UTC timestamp when the WebSocket connection was lost.

        Returns
        -------
        datetime.datetime | None
            UTC-aware disconnection timestamp if the WebSocket disconnected,
            otherwise ``None``.
        """
        disconnected_at = self._data.get('disconnected_at')
        return parse_datetime(disconnected_at) if disconnected_at else None

    def to_dict(self) -> ConduitShardTransportDict:
        """
        Return a shallow copy of the underlying shard transport dictionary.

        Returns
        -------
        ConduitShardTransportDict
            Copy of the shard transport data.
        """
        return self._data.copy()


class ConduitShard:
    """
    Individual shard belonging to an EventSub conduit.

    Methods
    -------
    id
        Shard ID.
    status
        Current shard status.
    transport
        Transport details used to send notifications.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ConduitShardDict) -> None:
        self._data: ConduitShardDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['status']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['transport']) -> ConduitShardTransportDict: ...

    def __getitem__(self, key: ConduitShardKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ConduitShard(id={self.id!r}, "
            f"status={self.status!r}, "
            f"transport={self.transport!r})"
        )

    @property
    def id(self) -> str:
        """
        Shard ID.

        Returns
        -------
        str
            Zero-based shard identifier string.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ConduitShard):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def status(self) -> str:
        """
        Current status of the shard.

        Returns
        -------
        str
            Shard status (such as ``'enabled'``,
            ``'webhook_callback_verification_pending'``, or
            ``'websocket_disconnected'``).
        """
        return self._data['status']

    @property
    def transport(self) -> ConduitShardTransport:
        """
        Transport details used to send notifications for this shard.

        Returns
        -------
        ConduitShardTransport
            Shard transport configuration and connection timestamps.
        """
        return ConduitShardTransport(self._data['transport'])

    def to_dict(self) -> ConduitShardDict:
        """
        Return a shallow copy of the underlying conduit shard dictionary.

        Returns
        -------
        ConduitShardDict
            Copy of the conduit shard data.
        """
        return self._data.copy()


class ConduitShardError:
    """
    Error reported for a shard that failed to update.

    Methods
    -------
    id
        Shard ID.
    message
        Description of the error that occurred while updating the shard.
    code
        Error code representing the failure condition.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ConduitShardErrorDict) -> None:
        self._data: ConduitShardErrorDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['message']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['code']) -> str: ...

    def __getitem__(self, key: ConduitShardErrorKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ConduitShardError(id={self.id!r}, "
            f"message={self.message!r}, "
            f"code={self.code!r})"
        )

    @property
    def id(self) -> str:
        """
        Shard ID.

        Returns
        -------
        str
            Shard identifier that failed to update.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ConduitShardError):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def message(self) -> str:
        """
        Description of the error that occurred while updating the shard.

        Returns
        -------
        str
            Error message.
        """
        return self._data['message']

    @property
    def code(self) -> str:
        """
        Error code representing the failure condition.

        Returns
        -------
        str
            Error code (``'invalid_parameter'`` or ``'internal_error'``).
        """
        return self._data['code']

    def to_dict(self) -> ConduitShardErrorDict:
        """
        Return a shallow copy of the underlying shard error dictionary.

        Returns
        -------
        ConduitShardErrorDict
            Copy of the shard error data.
        """
        return self._data.copy()


class ConduitShardUpdate:
    """
    Result of updating shards for a conduit, including successful updates and errors.

    Methods
    -------
    shards
        List of successfully updated shards.
    errors
        List of unsuccessful shard updates.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ConduitShardUpdateDict) -> None:
        self._data: ConduitShardUpdateDict = data

    @overload
    def __getitem__(self, key: Literal['data']) -> List[ConduitShardDict]: ...

    @overload
    def __getitem__(self, key: Literal['errors']) -> List[ConduitShardErrorDict]: ...

    def __getitem__(self, key: ConduitShardUpdateKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return f"ConduitShardUpdate(shards={self.shards!r}, errors={self.errors!r})"

    @property
    def shards(self) -> List[ConduitShard]:
        """
        List of successfully updated shards.

        Returns
        -------
        List[ConduitShard]
            Updated shards.
        """
        return [ConduitShard(shard) for shard in self._data['data']]

    @property
    def errors(self) -> List[ConduitShardError]:
        """
        List of unsuccessful shard updates.

        Returns
        -------
        List[ConduitShardError]
            Errors for shards that failed validation or update.
        """
        return [ConduitShardError(error) for error in self._data['errors']]

    def to_dict(self) -> ConduitShardUpdateDict:
        """
        Return a shallow copy of the underlying shard update result dictionary.

        Returns
        -------
        ConduitShardUpdateDict
            Copy of the shard update result data.
        """
        return self._data.copy()
