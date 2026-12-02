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

from ...utils import parse_datetime

if TYPE_CHECKING:
    from datetime import datetime

    from ...types.eventsub.conduit import (
        ConduitShardDisabledDict,
        ConduitShardDisabledKey,
        ConduitShardDisabledTransportDict,
        ConduitShardDisabledTransportKey,
    )

__all__ = (
    'ConduitShardDisabled',
    'ConduitShardDisabledTransport',
)


class ConduitShardDisabledTransport:
    """
    Transport details for a disabled conduit shard.

    Methods
    -------
    method
        Transport method (``'websocket'`` or ``'webhook'``).
    callback
        Webhook callback URL, or ``None`` for WebSocket transports.
    session_id
        WebSocket session ID, or ``None`` for webhook transports.
    connected_at
        UTC timestamp when the WebSocket session connected, or ``None`` for webhook transports.
    disconnected_at
        UTC timestamp when the WebSocket session disconnected, or ``None`` for webhook transports.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ConduitShardDisabledTransportDict) -> None:
        self._data: ConduitShardDisabledTransportDict = data

    @overload
    def __getitem__(self, key: Literal['method']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['callback']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['session_id']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['connected_at']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['disconnected_at']) -> str | None: ...

    def __getitem__(self, key: ConduitShardDisabledTransportKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ConduitShardDisabledTransport(method={self.method!r}, "
            f"callback={self.callback!r}, "
            f"session_id={self.session_id!r}, "
            f"connected_at={self.connected_at!r}, "
            f"disconnected_at={self.disconnected_at!r})"
        )

    @property
    def method(self) -> str:
        """
        Transport method used by the shard.

        Returns
        -------
        str
            Transport method (``'websocket'`` or ``'webhook'``).
        """
        return self._data['method']

    @property
    def callback(self) -> str | None:
        """
        Webhook callback URL.

        Returns
        -------
        str | None
            Callback URL, or ``None`` if ``method`` is ``'websocket'``.
        """
        return self._data['callback']

    @property
    def session_id(self) -> str | None:
        """
        WebSocket session ID.

        Returns
        -------
        str | None
            Session ID, or ``None`` if ``method`` is ``'webhook'``.
        """
        return self._data['session_id']

    @property
    def connected_at(self) -> datetime | None:
        """
        Time that the WebSocket session connected.

        Returns
        -------
        datetime.datetime | None
            Timezone-aware UTC ``datetime``, or ``None`` if ``method`` is
            ``'webhook'``.
        """
        ts = self._data['connected_at']
        return parse_datetime(ts) if ts is not None else None

    @property
    def disconnected_at(self) -> datetime | None:
        """
        Time that the WebSocket session disconnected.

        Returns
        -------
        datetime.datetime | None
            Timezone-aware UTC ``datetime``, or ``None`` if ``method`` is
            ``'webhook'``.
        """
        ts = self._data['disconnected_at']
        return parse_datetime(ts) if ts is not None else None

    def to_dict(self) -> ConduitShardDisabledTransportDict:
        """
        Return a shallow copy of the underlying transport dictionary.

        Returns
        -------
        ConduitShardDisabledTransportDict
            Copy of the transport data.
        """
        return self._data.copy()


class ConduitShardDisabled:
    """
    Event payload raised when an enabled conduit shard changes to another status.

    Methods
    -------
    conduit_id
        ID of the conduit.
    shard_id
        ID of the disabled shard.
    status
        Shard's new status.
    transport
        Transport configuration associated with the shard.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ConduitShardDisabledDict) -> None:
        self._data: ConduitShardDisabledDict = data

    @overload
    def __getitem__(self, key: Literal['conduit_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['shard_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['status']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['transport']) -> ConduitShardDisabledTransportDict: ...

    def __getitem__(self, key: ConduitShardDisabledKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ConduitShardDisabled(conduit_id={self.conduit_id!r}, "
            f"shard_id={self.shard_id!r}, "
            f"status={self.status!r}, "
            f"transport={self.transport!r})"
        )

    @property
    def conduit_id(self) -> str:
        """
        ID of the conduit.

        Returns
        -------
        str
            Conduit ID.
        """
        return self._data['conduit_id']

    @property
    def shard_id(self) -> str:
        """
        ID of the disabled shard.

        Returns
        -------
        str
            Shard ID.
        """
        return self._data['shard_id']

    @property
    def status(self) -> str:
        """
        Shard's new status.

        Returns
        -------
        str
            Status string (such as ``'websocket_disconnected'`` or
            ``'webhook_callback_verification_failed'``).
        """
        return self._data['status']

    @property
    def transport(self) -> ConduitShardDisabledTransport:
        """
        Shard's transport configuration.

        Returns
        -------
        ConduitShardDisabledTransport
            Transport details for the shard.
        """
        return ConduitShardDisabledTransport(self._data['transport'])

    def to_dict(self) -> ConduitShardDisabledDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ConduitShardDisabledDict
            Copy of the event data.
        """
        return self._data.copy()
