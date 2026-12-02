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
    'AutomaticRewardDict',
    'AutomaticRewardEmoteDict',
    'AutomaticRewardEmoteKey',
    'AutomaticRewardFragmentDict',
    'AutomaticRewardFragmentEmoteDict',
    'AutomaticRewardFragmentEmoteKey',
    'AutomaticRewardFragmentKey',
    'AutomaticRewardKey',
    'AutomaticRewardMessageDict',
    'AutomaticRewardMessageEmoteDict',
    'AutomaticRewardMessageEmoteKey',
    'AutomaticRewardMessageKey',
    'AutomaticRewardMessageV2Dict',
    'AutomaticRewardMessageV2Key',
    'AutomaticRewardV2Dict',
    'AutomaticRewardV2Key',
    'ChannelPointsAutomaticRewardRedemptionAddDict',
    'ChannelPointsAutomaticRewardRedemptionAddKey',
    'ChannelPointsAutomaticRewardRedemptionAddV2Dict',
    'ChannelPointsAutomaticRewardRedemptionAddV2Key',
    'ChannelPointsCustomRewardAddDict',
    'ChannelPointsCustomRewardAddKey',
    'ChannelPointsCustomRewardRedemptionAddDict',
    'ChannelPointsCustomRewardRedemptionAddKey',
    'ChannelPointsCustomRewardRedemptionUpdateDict',
    'ChannelPointsCustomRewardRedemptionUpdateKey',
    'ChannelPointsCustomRewardRemoveDict',
    'ChannelPointsCustomRewardRemoveKey',
    'ChannelPointsCustomRewardUpdateDict',
    'ChannelPointsCustomRewardUpdateKey',
    'ChannelPointsGlobalCooldownDict',
    'ChannelPointsGlobalCooldownKey',
    'ChannelPointsRewardDict',
    'ChannelPointsRewardImageDict',
    'ChannelPointsRewardImageKey',
    'ChannelPointsRewardKey',
    'ChannelPointsStreamLimitDict',
    'ChannelPointsStreamLimitKey',
)

AutomaticRewardEmoteKey = Literal[
    'id',
    'name',
]


class AutomaticRewardEmoteDict(TypedDict):
    id: str
    name: str


AutomaticRewardKey = Literal[
    'type',
    'cost',
    'unlocked_emote',
]


class AutomaticRewardDict(TypedDict):
    type: str
    cost: int
    unlocked_emote: AutomaticRewardEmoteDict | None


AutomaticRewardMessageEmoteKey = Literal[
    'begin',
    'end',
    'id',
]


class AutomaticRewardMessageEmoteDict(TypedDict):
    begin: int
    end: int
    id: str


AutomaticRewardMessageKey = Literal[
    'text',
    'emotes',
]


class AutomaticRewardMessageDict(TypedDict):
    text: str
    emotes: List[AutomaticRewardMessageEmoteDict] | None


ChannelPointsAutomaticRewardRedemptionAddKey = Literal[
    'broadcaster_user_id',
    'broadcaster_user_login',
    'broadcaster_user_name',
    'user_id',
    'user_login',
    'user_name',
    'id',
    'reward',
    'message',
    'user_input',
    'redeemed_at',
]


class ChannelPointsAutomaticRewardRedemptionAddDict(TypedDict):
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    user_id: str
    user_login: str
    user_name: str
    id: str
    reward: AutomaticRewardDict
    message: AutomaticRewardMessageDict
    user_input: str | None
    redeemed_at: str


AutomaticRewardV2Key = Literal[
    'type',
    'channel_points',
    'emote',
]


class AutomaticRewardV2Dict(TypedDict):
    type: str
    channel_points: int
    emote: AutomaticRewardEmoteDict | None


AutomaticRewardFragmentEmoteKey = Literal['id']


class AutomaticRewardFragmentEmoteDict(TypedDict):
    id: str


AutomaticRewardFragmentKey = Literal[
    'text',
    'type',
    'emote',
]


class AutomaticRewardFragmentDict(TypedDict):
    text: str
    type: str
    emote: AutomaticRewardFragmentEmoteDict | None


AutomaticRewardMessageV2Key = Literal[
    'text',
    'fragments',
]


class AutomaticRewardMessageV2Dict(TypedDict):
    text: str
    fragments: List[AutomaticRewardFragmentDict]


ChannelPointsAutomaticRewardRedemptionAddV2Key = Literal[
    'broadcaster_user_id',
    'broadcaster_user_login',
    'broadcaster_user_name',
    'user_id',
    'user_login',
    'user_name',
    'id',
    'reward',
    'message',
    'redeemed_at',
]


class ChannelPointsAutomaticRewardRedemptionAddV2Dict(TypedDict):
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    user_id: str
    user_login: str
    user_name: str
    id: str
    reward: AutomaticRewardV2Dict
    message: AutomaticRewardMessageV2Dict | None
    redeemed_at: str


ChannelPointsRewardKey = Literal[
    'id',
    'title',
    'cost',
    'prompt',
]


class ChannelPointsRewardDict(TypedDict):
    id: str
    title: str
    cost: int
    prompt: str


ChannelPointsCustomRewardRedemptionAddKey = Literal[
    'id',
    'broadcaster_user_id',
    'broadcaster_user_login',
    'broadcaster_user_name',
    'user_id',
    'user_login',
    'user_name',
    'user_input',
    'status',
    'reward',
    'redeemed_at',
]


class ChannelPointsCustomRewardRedemptionAddDict(TypedDict):
    id: str
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    user_id: str
    user_login: str
    user_name: str
    user_input: str
    status: str
    reward: ChannelPointsRewardDict
    redeemed_at: str


ChannelPointsCustomRewardRedemptionUpdateKey = Literal[
    'id',
    'broadcaster_user_id',
    'broadcaster_user_login',
    'broadcaster_user_name',
    'user_id',
    'user_login',
    'user_name',
    'user_input',
    'status',
    'reward',
    'redeemed_at',
]


class ChannelPointsCustomRewardRedemptionUpdateDict(TypedDict):
    id: str
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    user_id: str
    user_login: str
    user_name: str
    user_input: str
    status: str
    reward: ChannelPointsRewardDict
    redeemed_at: str


ChannelPointsStreamLimitKey = Literal[
    'is_enabled',
    'value',
]


class ChannelPointsStreamLimitDict(TypedDict):
    is_enabled: bool
    value: int


ChannelPointsRewardImageKey = Literal[
    'url_1x',
    'url_2x',
    'url_4x',
]


class ChannelPointsRewardImageDict(TypedDict):
    url_1x: str
    url_2x: str
    url_4x: str


ChannelPointsGlobalCooldownKey = Literal[
    'is_enabled',
    'seconds',
]


class ChannelPointsGlobalCooldownDict(TypedDict):
    is_enabled: bool
    seconds: int


ChannelPointsCustomRewardAddKey = Literal[
    'id',
    'broadcaster_user_id',
    'broadcaster_user_login',
    'broadcaster_user_name',
    'is_enabled',
    'is_paused',
    'is_in_stock',
    'title',
    'cost',
    'prompt',
    'is_user_input_required',
    'should_redemptions_skip_request_queue',
    'max_per_stream',
    'max_per_user_per_stream',
    'background_color',
    'image',
    'default_image',
    'global_cooldown',
    'cooldown_expires_at',
    'redemptions_redeemed_current_stream',
]


class ChannelPointsCustomRewardAddDict(TypedDict):
    id: str
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    is_enabled: bool
    is_paused: bool
    is_in_stock: bool
    title: str
    cost: int
    prompt: str
    is_user_input_required: bool
    should_redemptions_skip_request_queue: bool
    max_per_stream: ChannelPointsStreamLimitDict
    max_per_user_per_stream: ChannelPointsStreamLimitDict
    background_color: str
    image: ChannelPointsRewardImageDict | None
    default_image: ChannelPointsRewardImageDict
    global_cooldown: ChannelPointsGlobalCooldownDict
    cooldown_expires_at: str | None
    redemptions_redeemed_current_stream: int | None


ChannelPointsCustomRewardRemoveKey = ChannelPointsCustomRewardAddKey
ChannelPointsCustomRewardRemoveDict = ChannelPointsCustomRewardAddDict

ChannelPointsCustomRewardUpdateKey = ChannelPointsCustomRewardAddKey
ChannelPointsCustomRewardUpdateDict = ChannelPointsCustomRewardAddDict
