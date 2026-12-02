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

from typing import Literal, TypedDict

__all__ = (
    'CustomRewardDict',
    'CustomRewardKey',
    'CustomRewardRedemptionDict',
    'CustomRewardRedemptionKey',
    'RedeemedRewardDict',
    'RedeemedRewardKey',
    'RewardGlobalCooldownSettingDict',
    'RewardGlobalCooldownSettingKey',
    'RewardImageDict',
    'RewardImageKey',
    'RewardMaxPerStreamSettingDict',
    'RewardMaxPerStreamSettingKey',
    'RewardMaxPerUserPerStreamSettingDict',
    'RewardMaxPerUserPerStreamSettingKey',
)

RewardImageKey = Literal[
    'url_1x',
    'url_2x',
    'url_4x',
]


class RewardImageDict(TypedDict):
    url_1x: str
    url_2x: str
    url_4x: str


RewardMaxPerStreamSettingKey = Literal[
    'is_enabled',
    'max_per_stream',
]


class RewardMaxPerStreamSettingDict(TypedDict):
    is_enabled: bool
    max_per_stream: int


RewardMaxPerUserPerStreamSettingKey = Literal[
    'is_enabled',
    'max_per_user_per_stream',
]


class RewardMaxPerUserPerStreamSettingDict(TypedDict):
    is_enabled: bool
    max_per_user_per_stream: int


RewardGlobalCooldownSettingKey = Literal[
    'is_enabled',
    'global_cooldown_seconds',
]


class RewardGlobalCooldownSettingDict(TypedDict):
    is_enabled: bool
    global_cooldown_seconds: int


CustomRewardKey = Literal[
    'broadcaster_id',
    'broadcaster_login',
    'broadcaster_name',
    'id',
    'title',
    'prompt',
    'cost',
    'image',
    'default_image',
    'background_color',
    'is_enabled',
    'is_user_input_required',
    'max_per_stream_setting',
    'max_per_user_per_stream_setting',
    'global_cooldown_setting',
    'is_paused',
    'is_in_stock',
    'should_redemptions_skip_request_queue',
    'redemptions_redeemed_current_stream',
    'cooldown_expires_at',
]


class CustomRewardDict(TypedDict):
    broadcaster_id: str
    broadcaster_login: str
    broadcaster_name: str
    id: str
    title: str
    prompt: str
    cost: int
    image: RewardImageDict | None
    default_image: RewardImageDict
    background_color: str
    is_enabled: bool
    is_user_input_required: bool
    max_per_stream_setting: RewardMaxPerStreamSettingDict
    max_per_user_per_stream_setting: RewardMaxPerUserPerStreamSettingDict
    global_cooldown_setting: RewardGlobalCooldownSettingDict
    is_paused: bool
    is_in_stock: bool
    should_redemptions_skip_request_queue: bool
    redemptions_redeemed_current_stream: int | None
    cooldown_expires_at: str | None


RedeemedRewardKey = Literal[
    'id',
    'title',
    'prompt',
    'cost',
]


class RedeemedRewardDict(TypedDict):
    id: str
    title: str
    prompt: str
    cost: int


CustomRewardRedemptionKey = Literal[
    'broadcaster_id',
    'broadcaster_login',
    'broadcaster_name',
    'id',
    'user_login',
    'user_id',
    'user_name',
    'user_input',
    'status',
    'redeemed_at',
    'reward',
]


class CustomRewardRedemptionDict(TypedDict):
    broadcaster_id: str
    broadcaster_login: str
    broadcaster_name: str
    id: str
    user_login: str
    user_id: str
    user_name: str
    user_input: str
    status: str
    redeemed_at: str
    reward: RedeemedRewardDict
