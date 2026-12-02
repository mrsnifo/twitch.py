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

from typing import Literal, TypedDict, List

__all__ = (
    'AutoModSettingsDict',
    'AutoModSettingsKey',
    'AutoModStatusDict',
    'AutoModStatusKey',
    'BannedUserDict',
    'BannedUserKey',
    'BlockedTermDict',
    'BlockedTermKey',
    'ChannelModeratorDict',
    'ChannelModeratorKey',
    'ChannelVIPDict',
    'ChannelVIPKey',
    'ChatUserWarningDict',
    'ChatUserWarningKey',
    'ModeratedChannelDict',
    'ModeratedChannelKey',
    'ShieldModeStatusDict',
    'ShieldModeStatusKey',
    'SuspiciousChatUserDict',
    'SuspiciousChatUserKey',
    'UnbanRequestDict',
    'UnbanRequestKey',
    'UserBanDict',
    'UserBanKey',
)

ChannelVIPKey = Literal[
    'user_id',
    'user_name',
    'user_login',
]


class ChannelVIPDict(TypedDict):
    user_id: str
    user_name: str
    user_login: str


AutoModSettingsKey = Literal[
    'broadcaster_id',
    'moderator_id',
    'overall_level',
    'disability',
    'aggression',
    'sexuality_sex_or_gender',
    'misogyny',
    'bullying',
    'swearing',
    'race_ethnicity_or_religion',
    'sex_based_terms',
]


class AutoModSettingsDict(TypedDict):
    broadcaster_id: str
    moderator_id: str
    overall_level: int | None
    disability: int
    aggression: int
    sexuality_sex_or_gender: int
    misogyny: int
    bullying: int
    swearing: int
    race_ethnicity_or_religion: int
    sex_based_terms: int


BannedUserKey = Literal[
    'user_id',
    'user_login',
    'user_name',
    'expires_at',
    'created_at',
    'reason',
    'moderator_id',
    'moderator_login',
    'moderator_name',
]


class BannedUserDict(TypedDict):
    user_id: str
    user_login: str
    user_name: str
    expires_at: str
    created_at: str
    reason: str
    moderator_id: str
    moderator_login: str
    moderator_name: str


UserBanKey = Literal[
    'broadcaster_id',
    'moderator_id',
    'user_id',
    'created_at',
    'end_time',
]


class UserBanDict(TypedDict):
    broadcaster_id: str
    moderator_id: str
    user_id: str
    created_at: str
    end_time: str | None


BlockedTermKey = Literal[
    'broadcaster_id',
    'moderator_id',
    'id',
    'text',
    'created_at',
    'updated_at',
    'expires_at',
]


class BlockedTermDict(TypedDict):
    broadcaster_id: str
    moderator_id: str
    id: str
    text: str
    created_at: str
    updated_at: str
    expires_at: str | None


ModeratedChannelKey = Literal[
    'broadcaster_id',
    'broadcaster_login',
    'broadcaster_name',
]


class ModeratedChannelDict(TypedDict):
    broadcaster_id: str
    broadcaster_login: str
    broadcaster_name: str


AutoModStatusKey = Literal[
    'msg_id',
    'is_permitted',
]


class AutoModStatusDict(TypedDict):
    msg_id: str
    is_permitted: bool


ChannelModeratorKey = Literal[
    'user_id',
    'user_login',
    'user_name',
]


class ChannelModeratorDict(TypedDict):
    user_id: str
    user_login: str
    user_name: str


ShieldModeStatusKey = Literal[
    'is_active',
    'moderator_id',
    'moderator_login',
    'moderator_name',
    'last_activated_at',
]


class ShieldModeStatusDict(TypedDict):
    is_active: bool
    moderator_id: str
    moderator_login: str
    moderator_name: str
    last_activated_at: str


SuspiciousChatUserKey = Literal[
    'user_id',
    'broadcaster_id',
    'moderator_id',
    'updated_at',
    'status',
    'types',
]


class SuspiciousChatUserDict(TypedDict):
    user_id: str
    broadcaster_id: str
    moderator_id: str
    updated_at: str
    status: str
    types: List[str]


UnbanRequestKey = Literal[
    'id',
    'broadcaster_id',
    'broadcaster_login',
    'broadcaster_name',
    'moderator_id',
    'moderator_login',
    'moderator_name',
    'user_id',
    'user_login',
    'user_name',
    'text',
    'status',
    'created_at',
    'resolved_at',
    'resolution_text',
]


class UnbanRequestDict(TypedDict):
    id: str
    broadcaster_id: str
    broadcaster_login: str
    broadcaster_name: str
    moderator_id: str | None
    moderator_login: str | None
    moderator_name: str | None
    user_id: str
    user_login: str
    user_name: str
    text: str
    status: str
    created_at: str
    resolved_at: str | None
    resolution_text: str | None


ChatUserWarningKey = Literal[
    'broadcaster_id',
    'user_id',
    'moderator_id',
    'reason',
]


class ChatUserWarningDict(TypedDict):
    broadcaster_id: str
    user_id: str
    moderator_id: str
    reason: str
