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

from typing import Any, Literal, NotRequired, TypeVar, TypedDict, List

from .api.helix import PaginationDict

T = TypeVar('T')

__all__ = (
    'EventSubTransportDict',
    'EventSubTransportKey',
    'EventSubTransportMethod',
    'EventSubTransportRequestDict',
    'EventSubTransportRequestKey',
    'EventSubSubscriptionDict',
    'EventSubSubscriptionKey',
    'EventSubSubscriptionRequestDict',
    'EventSubSubscriptionRequestKey',
    'EventSubSubscriptionStatus',
    'EventSubSubscriptionsDict',
    'EventSubSubscriptionsKey',
    'MetadataDict',
    'MetadataKey',
    'NotificationPayloadDict',
    'NotificationMessageDict',
    'NotificationMessageKey',
)

EventSubTransportMethod = Literal[
    'webhook',
    'websocket',
    'conduit',
]

EventSubSubscriptionStatus = Literal[
    'enabled',
    'webhook_callback_verification_pending',
    'webhook_callback_verification_failed',
    'notification_failures_exceeded',
    'authorization_revoked',
    'moderator_removed',
    'guest_star_moderator_removed',
    'user_removed',
    'chat_user_banned',
    'version_removed',
    'beta_maintenance',
    'websocket_disconnected',
    'websocket_failed_ping_pong',
    'websocket_received_inbound_traffic',
    'websocket_connection_unused',
    'websocket_internal_error',
    'websocket_network_timeout',
    'websocket_network_error',
    'websocket_failed_to_reconnect',
    'conduit_deleted',
]


class EventSubTransportRequestDict(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


EventSubTransportRequestKey = Literal[
    'method',
    'callback',
    'secret',
    'session_id',
    'conduit_id',
]


class EventSubSubscriptionRequestDict(TypedDict):
    type: str
    version: str
    condition: dict[str, Any]
    transport: EventSubTransportRequestDict
    is_batching_enabled: NotRequired[bool]


EventSubSubscriptionRequestKey = Literal[
    'type',
    'version',
    'condition',
    'transport',
    'is_batching_enabled',
]


class EventSubTransportDict(TypedDict):
    method: str
    callback: NotRequired[str]
    session_id: NotRequired[str]
    connected_at: NotRequired[str]
    disconnected_at: NotRequired[str]
    conduit_id: NotRequired[str]


EventSubTransportKey = Literal[
    'method',
    'callback',
    'session_id',
    'connected_at',
    'disconnected_at',
    'conduit_id',
]


class EventSubSubscriptionDict(TypedDict):
    id: str
    status: str
    type: str
    version: str
    condition: dict[str, Any]
    created_at: str
    transport: EventSubTransportDict
    cost: int
    is_batching_enabled: NotRequired[bool]


EventSubSubscriptionKey = Literal[
    'id',
    'status',
    'type',
    'version',
    'condition',
    'created_at',
    'transport',
    'cost',
    'is_batching_enabled',
]


class EventSubSubscriptionsDict(TypedDict):
    data: List[EventSubSubscriptionDict]
    total: int
    total_cost: int
    max_total_cost: int
    pagination: NotRequired[PaginationDict]


EventSubSubscriptionsKey = Literal[
    'data',
    'total',
    'total_cost',
    'max_total_cost',
    'pagination',
]


class MetadataDict(TypedDict):
    message_id: str
    message_type: str
    message_timestamp: str
    subscription_type: NotRequired[str]
    subscription_version: NotRequired[str]


MetadataKey = Literal[
    'message_id',
    'message_type',
    'message_timestamp',
    'subscription_type',
    'subscription_version',
]


class NotificationPayloadDict(TypedDict):
    subscription: EventSubSubscriptionDict
    event: Any


class NotificationMessageDict(TypedDict):
    metadata: MetadataDict
    payload: NotificationPayloadDict


NotificationMessageKey = Literal[
    'metadata',
    'payload',
]
