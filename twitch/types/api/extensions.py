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

from .bits import ExtensionProductCostDict

__all__ = (
    'ExtensionBitsProductDict',
    'ExtensionBitsProductKey',
    'ExtensionComponentViewDict',
    'ExtensionComponentViewKey',
    'ExtensionConfigViewDict',
    'ExtensionConfigViewKey',
    'ExtensionConfigurationSegmentDict',
    'ExtensionConfigurationSegmentKey',
    'ExtensionDict',
    'ExtensionKey',
    'ExtensionLiveChannelDict',
    'ExtensionLiveChannelKey',
    'ExtensionMobileViewDict',
    'ExtensionMobileViewKey',
    'ExtensionPanelViewDict',
    'ExtensionPanelViewKey',
    'ExtensionSecretDict',
    'ExtensionSecretKey',
    'ExtensionSecretSetDict',
    'ExtensionSecretSetKey',
    'ExtensionVideoOverlayViewDict',
    'ExtensionVideoOverlayViewKey',
    'ExtensionViewsDict',
    'ExtensionViewsKey',
)

ExtensionBitsProductKey = Literal[
    'sku',
    'cost',
    'in_development',
    'display_name',
    'expiration',
    'is_broadcast',
]


class ExtensionBitsProductDict(TypedDict):
    sku: str
    cost: ExtensionProductCostDict | None
    in_development: bool
    display_name: str
    expiration: str | None
    is_broadcast: bool


ExtensionMobileViewKey = Literal[
    'viewer_url',
]


class ExtensionMobileViewDict(TypedDict):
    viewer_url: str


ExtensionPanelViewKey = Literal[
    'viewer_url',
    'height',
    'can_link_external_content',
]


class ExtensionPanelViewDict(TypedDict):
    viewer_url: str
    height: int
    can_link_external_content: bool


ExtensionVideoOverlayViewKey = Literal[
    'viewer_url',
    'can_link_external_content',
]


class ExtensionVideoOverlayViewDict(TypedDict):
    viewer_url: str
    can_link_external_content: bool


ExtensionComponentViewKey = Literal[
    'viewer_url',
    'aspect_width',
    'aspect_height',
    'aspect_ratio_x',
    'aspect_ratio_y',
    'autoscale',
    'scale_pixels',
    'target_height',
    'size',
    'zoom',
    'zoom_pixels',
    'can_link_external_content',
]


class ExtensionComponentViewDict(TypedDict):
    viewer_url: str
    aspect_width: int
    aspect_height: int
    aspect_ratio_x: int
    aspect_ratio_y: int
    autoscale: bool
    scale_pixels: int
    target_height: int
    size: float
    zoom: bool
    zoom_pixels: int
    can_link_external_content: bool


ExtensionConfigViewKey = Literal[
    'viewer_url',
    'can_link_external_content',
]


class ExtensionConfigViewDict(TypedDict):
    viewer_url: str
    can_link_external_content: bool


ExtensionViewsKey = Literal[
    'mobile',
    'panel',
    'video_overlay',
    'component',
    'config',
    'live_config',
]


class ExtensionViewsDict(TypedDict):
    mobile: NotRequired[ExtensionMobileViewDict]
    panel: NotRequired[ExtensionPanelViewDict]
    video_overlay: NotRequired[ExtensionVideoOverlayViewDict]
    component: NotRequired[ExtensionComponentViewDict]
    config: NotRequired[ExtensionConfigViewDict]
    live_config: NotRequired[ExtensionConfigViewDict]


ExtensionKey = Literal[
    'author_name',
    'bits_enabled',
    'can_install',
    'configuration_location',
    'description',
    'eula_tos_url',
    'has_chat_support',
    'icon_url',
    'icon_urls',
    'id',
    'name',
    'privacy_policy_url',
    'request_identity_link',
    'screenshot_urls',
    'state',
    'subscriptions_support_level',
    'summary',
    'support_email',
    'version',
    'viewer_summary',
    'views',
    'allowlisted_config_urls',
    'allowlisted_panel_urls',
]


class ExtensionDict(TypedDict):
    author_name: str
    bits_enabled: bool
    can_install: bool
    configuration_location: str
    description: str
    eula_tos_url: str
    has_chat_support: bool
    icon_url: str
    icon_urls: dict[str, str]
    id: str
    name: str
    privacy_policy_url: str
    request_identity_link: bool
    screenshot_urls: List[str]
    state: str
    subscriptions_support_level: str
    summary: str
    support_email: str
    version: str
    viewer_summary: str
    views: ExtensionViewsDict
    allowlisted_config_urls: List[str]
    allowlisted_panel_urls: List[str]


ExtensionConfigurationSegmentKey = Literal[
    'segment',
    'broadcaster_id',
    'content',
    'version',
]


class ExtensionConfigurationSegmentDict(TypedDict):
    segment: str
    broadcaster_id: str
    content: str
    version: str


ExtensionSecretKey = Literal[
    'content',
    'active_at',
    'expires_at',
]


class ExtensionSecretDict(TypedDict):
    content: str
    active_at: str
    expires_at: str


ExtensionSecretSetKey = Literal[
    'format_version',
    'secrets',
]


class ExtensionSecretSetDict(TypedDict):
    format_version: int
    secrets: List[ExtensionSecretDict]


ExtensionLiveChannelKey = Literal[
    'broadcaster_id',
    'broadcaster_name',
    'game_name',
    'game_id',
    'title',
]


class ExtensionLiveChannelDict(TypedDict):
    broadcaster_id: str
    broadcaster_name: str
    game_name: str
    game_id: str
    title: str
