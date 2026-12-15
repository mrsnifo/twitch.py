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

from typing import Literal, NotRequired, TypedDict

__all__ = (
    'BroadcasterSubscriptionDict',
    'BroadcasterSubscriptionKey',
    'UserSubscriptionDict',
    'UserSubscriptionKey',
)

BroadcasterSubscriptionKey = Literal[
    'broadcaster_id',
    'broadcaster_login',
    'broadcaster_name',
    'gifter_id',
    'gifter_login',
    'gifter_name',
    'is_free_trial',
    'is_gift',
    'plan_name',
    'tier',
    'user_id',
    'user_name',
    'user_login',
]


class BroadcasterSubscriptionDict(TypedDict):
    broadcaster_id: str
    broadcaster_login: str
    broadcaster_name: str
    gifter_id: str
    gifter_login: str
    gifter_name: str
    is_free_trial: bool
    is_gift: bool
    plan_name: str
    tier: str
    user_id: str
    user_name: str
    user_login: str


UserSubscriptionKey = Literal[
    'broadcaster_id',
    'broadcaster_login',
    'broadcaster_name',
    'gifter_id',
    'gifter_login',
    'gifter_name',
    'is_free_trial',
    'is_gift',
    'tier',
]


class UserSubscriptionDict(TypedDict):
    broadcaster_id: str
    broadcaster_login: str
    broadcaster_name: str
    gifter_id: NotRequired[str]
    gifter_login: NotRequired[str]
    gifter_name: NotRequired[str]
    is_free_trial: bool
    is_gift: bool
    tier: str
