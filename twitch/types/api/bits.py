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

from .analytics import DateRangeDict

__all__ = (
    'BitsLeaderboardDict',
    'BitsLeaderboardEntryDict',
    'BitsLeaderboardEntryKey',
    'BitsLeaderboardKey',
    'CheermoteDict',
    'CheermoteImageSizesDict',
    'CheermoteImageSizesKey',
    'CheermoteImagesDict',
    'CheermoteImagesKey',
    'CheermoteKey',
    'CheermoteThemeImagesDict',
    'CheermoteThemeImagesKey',
    'CheermoteTierDict',
    'CheermoteTierKey',
    'CustomPowerUpDict',
    'CustomPowerUpKey',
    'ExtensionProductCostDict',
    'ExtensionProductCostKey',
    'ExtensionProductDict',
    'ExtensionProductKey',
    'ExtensionTransactionDict',
    'ExtensionTransactionKey',
    'PowerUpGlobalCooldownSettingDict',
    'PowerUpGlobalCooldownSettingKey',
    'PowerUpImageDict',
    'PowerUpImageKey',
    'PowerUpMaxPerStreamSettingDict',
    'PowerUpMaxPerStreamSettingKey',
    'PowerUpMaxPerUserPerStreamSettingDict',
    'PowerUpMaxPerUserPerStreamSettingKey',
)

CheermoteImageSizesKey = Literal[
    '1',
    '1.5',
    '2',
    '3',
    '4',
]

CheermoteImageSizesDict = TypedDict(
    'CheermoteImageSizesDict',
    {
        '1': str,
        '1.5': str,
        '2': str,
        '3': str,
        '4': str,
    },
)

CheermoteThemeImagesKey = Literal[
    'animated',
    'static',
]


class CheermoteThemeImagesDict(TypedDict):
    animated: CheermoteImageSizesDict
    static: CheermoteImageSizesDict


CheermoteImagesKey = Literal[
    'dark',
    'light',
]


class CheermoteImagesDict(TypedDict):
    dark: CheermoteThemeImagesDict
    light: CheermoteThemeImagesDict


CheermoteTierKey = Literal[
    'min_bits',
    'id',
    'color',
    'images',
    'can_cheer',
    'show_in_bits_card',
]


class CheermoteTierDict(TypedDict):
    min_bits: int
    id: str
    color: str
    images: CheermoteImagesDict
    can_cheer: bool
    show_in_bits_card: bool


CheermoteKey = Literal[
    'prefix',
    'tiers',
    'type',
    'order',
    'last_updated',
    'is_charitable',
]


class CheermoteDict(TypedDict):
    prefix: str
    tiers: List[CheermoteTierDict]
    type: str
    order: int
    last_updated: str
    is_charitable: bool


PowerUpImageKey = Literal[
    'url_1x',
    'url_2x',
    'url_4x',
]


class PowerUpImageDict(TypedDict):
    url_1x: str
    url_2x: str
    url_4x: str


PowerUpMaxPerStreamSettingKey = Literal[
    'is_enabled',
    'max_per_stream',
]


class PowerUpMaxPerStreamSettingDict(TypedDict):
    is_enabled: bool
    max_per_stream: int


PowerUpMaxPerUserPerStreamSettingKey = Literal[
    'is_enabled',
    'max_per_user_per_stream',
]


class PowerUpMaxPerUserPerStreamSettingDict(TypedDict):
    is_enabled: bool
    max_per_user_per_stream: int


PowerUpGlobalCooldownSettingKey = Literal[
    'is_enabled',
    'global_cooldown_seconds',
]


class PowerUpGlobalCooldownSettingDict(TypedDict):
    is_enabled: bool
    global_cooldown_seconds: int


CustomPowerUpKey = Literal[
    'broadcaster_id',
    'broadcaster_login',
    'broadcaster_name',
    'id',
    'title',
    'prompt',
    'bits',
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
    'redemptions_redeemed_current_stream',
    'cooldown_expires_at',
]


class CustomPowerUpDict(TypedDict):
    broadcaster_id: str
    broadcaster_login: str
    broadcaster_name: str
    id: str
    title: str
    prompt: str
    bits: int
    image: PowerUpImageDict | None
    default_image: PowerUpImageDict
    background_color: str
    is_enabled: bool
    is_user_input_required: bool
    max_per_stream_setting: PowerUpMaxPerStreamSettingDict
    max_per_user_per_stream_setting: PowerUpMaxPerUserPerStreamSettingDict
    global_cooldown_setting: PowerUpGlobalCooldownSettingDict
    is_paused: bool
    is_in_stock: bool
    redemptions_redeemed_current_stream: int | None
    cooldown_expires_at: str | None


BitsLeaderboardEntryKey = Literal[
    'user_id',
    'user_login',
    'user_name',
    'rank',
    'score',
]


class BitsLeaderboardEntryDict(TypedDict):
    user_id: str
    user_login: str
    user_name: str
    rank: int
    score: int


BitsLeaderboardKey = Literal[
    'data',
    'date_range',
    'total',
]


class BitsLeaderboardDict(TypedDict):
    data: List[BitsLeaderboardEntryDict]
    date_range: DateRangeDict
    total: int


ExtensionProductCostKey = Literal[
    'amount',
    'type',
]


class ExtensionProductCostDict(TypedDict):
    amount: int
    type: str


ExtensionProductKey = Literal[
    'sku',
    'domain',
    'cost',
    'inDevelopment',
    'displayName',
    'expiration',
    'broadcast',
]


class ExtensionProductDict(TypedDict):
    sku: str
    domain: str
    cost: ExtensionProductCostDict
    inDevelopment: bool
    displayName: str
    expiration: str
    broadcast: bool


ExtensionTransactionKey = Literal[
    'id',
    'timestamp',
    'broadcaster_id',
    'broadcaster_login',
    'broadcaster_name',
    'user_id',
    'user_login',
    'user_name',
    'product_type',
    'product_data',
]


class ExtensionTransactionDict(TypedDict):
    id: str
    timestamp: str
    broadcaster_id: str
    broadcaster_login: str
    broadcaster_name: str
    user_id: str
    user_login: str
    user_name: str
    product_type: str
    product_data: ExtensionProductDict
