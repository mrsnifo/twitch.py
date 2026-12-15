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
    'ChannelAdBreakBeginDict',
    'ChannelAdBreakBeginKey',
    'ChannelBitsUseCheermoteDict',
    'ChannelBitsUseCheermoteKey',
    'ChannelBitsUseCustomPowerUpDict',
    'ChannelBitsUseCustomPowerUpKey',
    'ChannelBitsUseDict',
    'ChannelBitsUseEmoteDict',
    'ChannelBitsUseEmoteKey',
    'ChannelBitsUseFragmentDict',
    'ChannelBitsUseFragmentKey',
    'ChannelBitsUseKey',
    'ChannelBitsUseMessageDict',
    'ChannelBitsUseMessageKey',
    'ChannelBitsUsePowerUpDict',
    'ChannelBitsUsePowerUpEmoteDict',
    'ChannelBitsUsePowerUpEmoteKey',
    'ChannelBitsUsePowerUpKey',
    'ChannelCheerDict',
    'ChannelCheerKey',
    'ChannelCustomPowerUpDict',
    'ChannelCustomPowerUpKey',
    'ChannelCustomPowerUpRedemptionAddDict',
    'ChannelCustomPowerUpRedemptionAddKey',
    'ChannelFollowDict',
    'ChannelFollowKey',
    'ChannelRaidDict',
    'ChannelRaidKey',
    'ChannelShoutoutCreateDict',
    'ChannelShoutoutCreateKey',
    'ChannelShoutoutReceiveDict',
    'ChannelShoutoutReceiveKey',
    'ChannelSubscribeDict',
    'ChannelSubscribeKey',
    'ChannelSubscriptionEndDict',
    'ChannelSubscriptionEndKey',
    'ChannelSubscriptionGiftDict',
    'ChannelSubscriptionGiftKey',
    'ChannelSubscriptionMessageContentDict',
    'ChannelSubscriptionMessageContentKey',
    'ChannelSubscriptionMessageDict',
    'ChannelSubscriptionMessageEmoteDict',
    'ChannelSubscriptionMessageEmoteKey',
    'ChannelSubscriptionMessageKey',
    'ChannelUpdateDict',
    'ChannelUpdateKey',
    'ChannelVIPAddDict',
    'ChannelVIPAddKey',
    'ChannelVIPRemoveDict',
    'ChannelVIPRemoveKey',
)

ChannelAdBreakBeginKey = Literal[
    'duration_seconds',
    'started_at',
    'is_automatic',
    'broadcaster_user_id',
    'broadcaster_user_login',
    'broadcaster_user_name',
    'requester_user_id',
    'requester_user_login',
    'requester_user_name',
]


class ChannelAdBreakBeginDict(TypedDict):
    duration_seconds: int
    started_at: str
    is_automatic: bool
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    requester_user_id: str
    requester_user_login: str
    requester_user_name: str


ChannelBitsUseEmoteKey = Literal[
    'id',
    'emote_set_id',
    'owner_id',
    'format',
]


class ChannelBitsUseEmoteDict(TypedDict):
    id: str
    emote_set_id: str
    owner_id: str
    format: List[str]


ChannelBitsUseCheermoteKey = Literal[
    'prefix',
    'bits',
    'tier',
]


class ChannelBitsUseCheermoteDict(TypedDict):
    prefix: str
    bits: int
    tier: int


ChannelBitsUseFragmentKey = Literal[
    'text',
    'type',
    'emote',
    'cheermote',
]


class ChannelBitsUseFragmentDict(TypedDict):
    text: str
    type: str
    emote: ChannelBitsUseEmoteDict | None
    cheermote: ChannelBitsUseCheermoteDict | None


ChannelBitsUseMessageKey = Literal[
    'text',
    'fragments',
]


class ChannelBitsUseMessageDict(TypedDict):
    text: str
    fragments: List[ChannelBitsUseFragmentDict]


ChannelBitsUsePowerUpEmoteKey = Literal[
    'id',
    'name',
]


class ChannelBitsUsePowerUpEmoteDict(TypedDict):
    id: str
    name: str


ChannelBitsUsePowerUpKey = Literal[
    'type',
    'emote',
    'message_effect_id',
]


class ChannelBitsUsePowerUpDict(TypedDict):
    type: str
    emote: ChannelBitsUsePowerUpEmoteDict | None
    message_effect_id: str | None


ChannelBitsUseCustomPowerUpKey = Literal[
    'title',
    'reward_id',
]


class ChannelBitsUseCustomPowerUpDict(TypedDict):
    title: str
    reward_id: str


ChannelBitsUseKey = Literal[
    'broadcaster_user_id',
    'broadcaster_user_login',
    'broadcaster_user_name',
    'user_id',
    'user_login',
    'user_name',
    'bits',
    'type',
    'message',
    'power_up',
    'custom_power_up',
]


class ChannelBitsUseDict(TypedDict):
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    user_id: str
    user_login: str
    user_name: str
    bits: int
    type: str
    message: ChannelBitsUseMessageDict
    power_up: ChannelBitsUsePowerUpDict | None
    custom_power_up: ChannelBitsUseCustomPowerUpDict | None


ChannelCheerKey = Literal[
    'is_anonymous',
    'user_id',
    'user_login',
    'user_name',
    'broadcaster_user_id',
    'broadcaster_user_login',
    'broadcaster_user_name',
    'message',
    'bits',
]


class ChannelCheerDict(TypedDict):
    is_anonymous: bool
    user_id: str | None
    user_login: str | None
    user_name: str | None
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    message: str
    bits: int


ChannelCustomPowerUpKey = Literal[
    'id',
    'title',
    'bits',
    'prompt',
]


class ChannelCustomPowerUpDict(TypedDict):
    id: str
    title: str
    bits: int
    prompt: str


ChannelCustomPowerUpRedemptionAddKey = Literal[
    'id',
    'broadcaster_user_id',
    'broadcaster_user_login',
    'broadcaster_user_name',
    'user_id',
    'user_login',
    'user_name',
    'user_input',
    'status',
    'custom_power_up',
    'redeemed_at',
]


class ChannelCustomPowerUpRedemptionAddDict(TypedDict):
    id: str
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    user_id: str
    user_login: str
    user_name: str
    user_input: str
    status: str
    custom_power_up: ChannelCustomPowerUpDict
    redeemed_at: str


ChannelFollowKey = Literal[
    'user_id',
    'user_login',
    'user_name',
    'broadcaster_user_id',
    'broadcaster_user_login',
    'broadcaster_user_name',
    'followed_at',
]


class ChannelFollowDict(TypedDict):
    user_id: str
    user_login: str
    user_name: str
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    followed_at: str


ChannelRaidKey = Literal[
    'from_broadcaster_user_id',
    'from_broadcaster_user_login',
    'from_broadcaster_user_name',
    'to_broadcaster_user_id',
    'to_broadcaster_user_login',
    'to_broadcaster_user_name',
    'viewers',
]


class ChannelRaidDict(TypedDict):
    from_broadcaster_user_id: str
    from_broadcaster_user_login: str
    from_broadcaster_user_name: str
    to_broadcaster_user_id: str
    to_broadcaster_user_login: str
    to_broadcaster_user_name: str
    viewers: int


ChannelShoutoutCreateKey = Literal[
    'broadcaster_user_id',
    'broadcaster_user_login',
    'broadcaster_user_name',
    'to_broadcaster_user_id',
    'to_broadcaster_user_login',
    'to_broadcaster_user_name',
    'moderator_user_id',
    'moderator_user_login',
    'moderator_user_name',
    'viewer_count',
    'started_at',
    'cooldown_ends_at',
    'target_cooldown_ends_at',
]


class ChannelShoutoutCreateDict(TypedDict):
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    to_broadcaster_user_id: str
    to_broadcaster_user_login: str
    to_broadcaster_user_name: str
    moderator_user_id: str
    moderator_user_login: str
    moderator_user_name: str
    viewer_count: int
    started_at: str
    cooldown_ends_at: str
    target_cooldown_ends_at: str


ChannelShoutoutReceiveKey = Literal[
    'broadcaster_user_id',
    'broadcaster_user_login',
    'broadcaster_user_name',
    'from_broadcaster_user_id',
    'from_broadcaster_user_login',
    'from_broadcaster_user_name',
    'viewer_count',
    'started_at',
]


class ChannelShoutoutReceiveDict(TypedDict):
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    from_broadcaster_user_id: str
    from_broadcaster_user_login: str
    from_broadcaster_user_name: str
    viewer_count: int
    started_at: str


ChannelSubscribeKey = Literal[
    'user_id',
    'user_login',
    'user_name',
    'broadcaster_user_id',
    'broadcaster_user_login',
    'broadcaster_user_name',
    'tier',
    'is_gift',
    'is_free_trial',
]


class ChannelSubscribeDict(TypedDict):
    user_id: str
    user_login: str
    user_name: str
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    tier: str
    is_gift: bool
    is_free_trial: bool


ChannelSubscriptionEndKey = Literal[
    'user_id',
    'user_login',
    'user_name',
    'broadcaster_user_id',
    'broadcaster_user_login',
    'broadcaster_user_name',
    'tier',
    'is_gift',
    'is_free_trial',
]


class ChannelSubscriptionEndDict(TypedDict):
    user_id: str
    user_login: str
    user_name: str
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    tier: str
    is_gift: bool
    is_free_trial: bool


ChannelSubscriptionGiftKey = Literal[
    'user_id',
    'user_login',
    'user_name',
    'broadcaster_user_id',
    'broadcaster_user_login',
    'broadcaster_user_name',
    'total',
    'tier',
    'cumulative_total',
    'is_anonymous',
]


class ChannelSubscriptionGiftDict(TypedDict):
    user_id: str | None
    user_login: str | None
    user_name: str | None
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    total: int
    tier: str
    cumulative_total: int | None
    is_anonymous: bool


ChannelSubscriptionMessageEmoteKey = Literal[
    'begin',
    'end',
    'id',
]


class ChannelSubscriptionMessageEmoteDict(TypedDict):
    begin: int
    end: int
    id: str


ChannelSubscriptionMessageContentKey = Literal[
    'text',
    'emotes',
]


class ChannelSubscriptionMessageContentDict(TypedDict):
    text: str
    emotes: List[ChannelSubscriptionMessageEmoteDict] | None


ChannelSubscriptionMessageKey = Literal[
    'user_id',
    'user_login',
    'user_name',
    'broadcaster_user_id',
    'broadcaster_user_login',
    'broadcaster_user_name',
    'tier',
    'message',
    'cumulative_months',
    'streak_months',
    'duration_months',
]


class ChannelSubscriptionMessageDict(TypedDict):
    user_id: str
    user_login: str
    user_name: str
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    tier: str
    message: ChannelSubscriptionMessageContentDict
    cumulative_months: int
    streak_months: int | None
    duration_months: int


ChannelUpdateKey = Literal[
    'broadcaster_user_id',
    'broadcaster_user_login',
    'broadcaster_user_name',
    'title',
    'language',
    'category_id',
    'category_name',
    'content_classification_labels',
]


class ChannelUpdateDict(TypedDict):
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    title: str
    language: str
    category_id: str
    category_name: str
    content_classification_labels: List[str]


ChannelVIPAddKey = Literal[
    'user_id',
    'user_login',
    'user_name',
    'broadcaster_user_id',
    'broadcaster_user_login',
    'broadcaster_user_name',
]


class ChannelVIPAddDict(TypedDict):
    user_id: str
    user_login: str
    user_name: str
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str


ChannelVIPRemoveKey = Literal[
    'user_id',
    'user_login',
    'user_name',
    'broadcaster_user_id',
    'broadcaster_user_login',
    'broadcaster_user_name',
]


class ChannelVIPRemoveDict(TypedDict):
    user_id: str
    user_login: str
    user_name: str
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
