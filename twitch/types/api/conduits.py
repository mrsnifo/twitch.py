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

from typing import Literal, NotRequired, TypedDict, List

__all__ = (
    'ConduitDict',
    'ConduitKey',
    'ConduitShardDict',
    'ConduitShardErrorDict',
    'ConduitShardErrorKey',
    'ConduitShardKey',
    'ConduitShardTransportDict',
    'ConduitShardTransportKey',
    'ConduitShardUpdateDict',
    'ConduitShardUpdateKey',
)

ConduitKey = Literal[
    'id',
    'shard_count',
]


class ConduitDict(TypedDict):
    id: str
    shard_count: int


ConduitShardTransportKey = Literal[
    'method',
    'callback',
    'session_id',
    'connected_at',
    'disconnected_at',
]


class ConduitShardTransportDict(TypedDict):
    method: str
    callback: NotRequired[str]
    session_id: NotRequired[str]
    connected_at: NotRequired[str]
    disconnected_at: NotRequired[str]


ConduitShardKey = Literal[
    'id',
    'status',
    'transport',
]


class ConduitShardDict(TypedDict):
    id: str
    status: str
    transport: ConduitShardTransportDict


ConduitShardErrorKey = Literal[
    'id',
    'message',
    'code',
]


class ConduitShardErrorDict(TypedDict):
    id: str
    message: str
    code: str


ConduitShardUpdateKey = Literal[
    'data',
    'errors',
]


class ConduitShardUpdateDict(TypedDict):
    data: List[ConduitShardDict]
    errors: List[ConduitShardErrorDict]
