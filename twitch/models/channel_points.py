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
from .users import User
from ..utils import parse_datetime

if TYPE_CHECKING:
    from datetime import datetime
    from ..types.api.channel_points import (
        CustomRewardDict,
        CustomRewardKey,
        CustomRewardRedemptionDict,
        CustomRewardRedemptionKey,
        RedeemedRewardDict,
        RedeemedRewardKey,
        RewardGlobalCooldownSettingDict,
        RewardGlobalCooldownSettingKey,
        RewardImageDict,
        RewardImageKey,
        RewardMaxPerStreamSettingDict,
        RewardMaxPerStreamSettingKey,
        RewardMaxPerUserPerStreamSettingDict,
        RewardMaxPerUserPerStreamSettingKey,
    )

__all__ = (
    'CustomReward',
    'CustomRewardRedemption',
    'RedeemedReward',
    'RewardGlobalCooldownSetting',
    'RewardImage',
    'RewardMaxPerStreamSetting',
    'RewardMaxPerUserPerStreamSetting',
)


class RewardImage:
    """
    Image URLs at multiple resolutions for a custom Channel Points reward.

    Methods
    -------
    url_1x
        URL to a small version of the image.
    url_2x
        URL to a medium version of the image.
    url_4x
        URL to a large version of the image.
    """

    __slots__ = ('_data',)

    def __init__(self, data: RewardImageDict) -> None:
        self._data: RewardImageDict = data

    @overload
    def __getitem__(self, key: Literal['url_1x']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['url_2x']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['url_4x']) -> str: ...

    def __getitem__(self, key: RewardImageKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"RewardImage(url_1x={self.url_1x!r}, "
            f"url_2x={self.url_2x!r}, "
            f"url_4x={self.url_4x!r})"
        )

    @property
    def url_1x(self) -> str:
        """
        URL to a small version of the image.

        Returns
        -------
        str
            1x image URL.
        """
        return self._data['url_1x']

    @property
    def url_2x(self) -> str:
        """
        URL to a medium version of the image.

        Returns
        -------
        str
            2x image URL.
        """
        return self._data['url_2x']

    @property
    def url_4x(self) -> str:
        """
        URL to a large version of the image.

        Returns
        -------
        str
            4x image URL.
        """
        return self._data['url_4x']

    def to_dict(self) -> RewardImageDict:
        """
        Return a shallow copy of the underlying reward image dictionary.

        Returns
        -------
        RewardImageDict
            Copy of the reward image data.
        """
        return self._data.copy()


class RewardMaxPerStreamSetting:
    """
    Per-stream redemption limit settings for a custom Channel Points reward.

    Methods
    -------
    is_enabled
        Whether a per-stream redemption limit is applied.
    max_per_stream
        Maximum number of redemptions allowed per live stream.
    """

    __slots__ = ('_data',)

    def __init__(self, data: RewardMaxPerStreamSettingDict) -> None:
        self._data: RewardMaxPerStreamSettingDict = data

    @overload
    def __getitem__(self, key: Literal['is_enabled']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['max_per_stream']) -> int: ...

    def __getitem__(self, key: RewardMaxPerStreamSettingKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"RewardMaxPerStreamSetting(is_enabled={self.is_enabled!r}, "
            f"max_per_stream={self.max_per_stream!r})"
        )

    @property
    def is_enabled(self) -> bool:
        """
        Whether a per-stream redemption limit is applied.

        Returns
        -------
        bool
            ``True`` if the per-stream limit is enabled.
        """
        return self._data['is_enabled']

    @property
    def max_per_stream(self) -> int:
        """
        Maximum number of redemptions allowed per live stream.

        Returns
        -------
        int
            Maximum redemptions per stream.
        """
        return self._data['max_per_stream']

    def to_dict(self) -> RewardMaxPerStreamSettingDict:
        """
        Return a shallow copy of the underlying per-stream limit dictionary.

        Returns
        -------
        RewardMaxPerStreamSettingDict
            Copy of the per-stream limit settings.
        """
        return self._data.copy()


class RewardMaxPerUserPerStreamSetting:
    """
    Per-user per-stream redemption limit settings for a custom reward.

    Methods
    -------
    is_enabled
        Whether a per-user per-stream redemption limit is applied.
    max_per_user_per_stream
        Maximum number of redemptions allowed per user per live stream.
    """

    __slots__ = ('_data',)

    def __init__(self, data: RewardMaxPerUserPerStreamSettingDict) -> None:
        self._data: RewardMaxPerUserPerStreamSettingDict = data

    @overload
    def __getitem__(self, key: Literal['is_enabled']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['max_per_user_per_stream']) -> int: ...

    def __getitem__(self, key: RewardMaxPerUserPerStreamSettingKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"RewardMaxPerUserPerStreamSetting(is_enabled={self.is_enabled!r}, "
            f"max_per_user_per_stream={self.max_per_user_per_stream!r})"
        )

    @property
    def is_enabled(self) -> bool:
        """
        Whether a per-user per-stream redemption limit is applied.

        Returns
        -------
        bool
            ``True`` if the per-user per-stream limit is enabled.
        """
        return self._data['is_enabled']

    @property
    def max_per_user_per_stream(self) -> int:
        """
        Maximum number of redemptions allowed per user per live stream.

        Returns
        -------
        int
            Maximum redemptions per user per stream.
        """
        return self._data['max_per_user_per_stream']

    def to_dict(self) -> RewardMaxPerUserPerStreamSettingDict:
        """
        Return a shallow copy of the underlying per-user limit dictionary.

        Returns
        -------
        RewardMaxPerUserPerStreamSettingDict
            Copy of the per-user per-stream limit settings.
        """
        return self._data.copy()


class RewardGlobalCooldownSetting:
    """
    Global cooldown settings between redemptions of a custom reward.

    Methods
    -------
    is_enabled
        Whether a cooldown period is applied between redemptions.
    global_cooldown_seconds
        Cooldown period length in seconds.
    """

    __slots__ = ('_data',)

    def __init__(self, data: RewardGlobalCooldownSettingDict) -> None:
        self._data: RewardGlobalCooldownSettingDict = data

    @overload
    def __getitem__(self, key: Literal['is_enabled']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['global_cooldown_seconds']) -> int: ...

    def __getitem__(self, key: RewardGlobalCooldownSettingKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"RewardGlobalCooldownSetting(is_enabled={self.is_enabled!r}, "
            f"global_cooldown_seconds={self.global_cooldown_seconds!r})"
        )

    @property
    def is_enabled(self) -> bool:
        """
        Whether a cooldown period is applied between redemptions.

        Returns
        -------
        bool
            ``True`` if a global cooldown is enabled.
        """
        return self._data['is_enabled']

    @property
    def global_cooldown_seconds(self) -> int:
        """
        Cooldown period length.

        Returns
        -------
        int
            Cooldown duration in seconds.
        """
        return self._data['global_cooldown_seconds']

    def to_dict(self) -> RewardGlobalCooldownSettingDict:
        """
        Return a shallow copy of the underlying cooldown settings dictionary.

        Returns
        -------
        RewardGlobalCooldownSettingDict
            Copy of the global cooldown settings.
        """
        return self._data.copy()


class CustomReward:
    """
    Custom Channel Points reward created by a broadcaster.

    Methods
    -------
    broadcaster
        Broadcaster that owns the custom reward.
    id
        ID that uniquely identifies this custom reward.
    title
        Title of the reward.
    prompt
        Prompt shown to the viewer when redeeming if user input is required.
    cost
        Cost of the reward in Channel Points.
    image
        Custom images uploaded by the broadcaster, if any.
    default_image
        Default images for the custom reward.
    background_color
        Background color in hex format.
    is_enabled
        Whether the reward is enabled.
    is_user_input_required
        Whether the user must enter information when redeeming the reward.
    max_per_stream_setting
        Maximum redemptions allowed per live stream settings.
    max_per_user_per_stream_setting
        Maximum redemptions allowed per user per live stream settings.
    global_cooldown_setting
        Cooldown period settings between redemptions.
    is_paused
        Whether the reward is currently paused.
    is_in_stock
        Whether the reward is currently in stock.
    should_redemptions_skip_request_queue
        Whether redemptions are set to fulfilled status immediately.
    redemptions_redeemed_current_stream
        Number of redemptions redeemed during the current live stream.
    cooldown_expires_at
        Timestamp when the cooldown period expires.
    """

    __slots__ = ('_data',)

    def __init__(self, data: CustomRewardDict) -> None:
        self._data: CustomRewardDict = data

    @overload
    def __getitem__(self, key: Literal['broadcaster_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['title']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['prompt']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['cost']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['image']) -> RewardImageDict | None: ...

    @overload
    def __getitem__(self, key: Literal['default_image']) -> RewardImageDict: ...

    @overload
    def __getitem__(self, key: Literal['background_color']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['is_enabled']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['is_user_input_required']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['max_per_stream_setting']) -> RewardMaxPerStreamSettingDict: ...

    @overload
    def __getitem__(self, key: Literal['max_per_user_per_stream_setting']) -> RewardMaxPerUserPerStreamSettingDict: ...

    @overload
    def __getitem__(self, key: Literal['global_cooldown_setting']) -> RewardGlobalCooldownSettingDict: ...

    @overload
    def __getitem__(self, key: Literal['is_paused']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['is_in_stock']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['should_redemptions_skip_request_queue']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['redemptions_redeemed_current_stream']) -> int | None: ...

    @overload
    def __getitem__(self, key: Literal['cooldown_expires_at']) -> str | None: ...

    def __getitem__(self, key: CustomRewardKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"CustomReward(broadcaster={self.broadcaster!r}, "
            f"id={self.id!r}, "
            f"title={self.title!r}, "
            f"prompt={self.prompt!r}, "
            f"cost={self.cost!r}, "
            f"image={self.image!r}, "
            f"default_image={self.default_image!r}, "
            f"background_color={self.background_color!r}, "
            f"is_enabled={self.is_enabled!r}, "
            f"is_user_input_required={self.is_user_input_required!r}, "
            f"max_per_stream_setting={self.max_per_stream_setting!r}, "
            f"max_per_user_per_stream_setting={self.max_per_user_per_stream_setting!r}, "
            f"global_cooldown_setting={self.global_cooldown_setting!r}, "
            f"is_paused={self.is_paused!r}, "
            f"is_in_stock={self.is_in_stock!r}, "
            f"should_redemptions_skip_request_queue={self.should_redemptions_skip_request_queue!r}, "
            f"redemptions_redeemed_current_stream={self.redemptions_redeemed_current_stream!r}, "
            f"cooldown_expires_at={self.cooldown_expires_at!r})"
        )

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster that owns the custom reward.

        Returns
        -------
        User
            Broadcaster user identity.
        """
        return User(
            {
                'id': self._data['broadcaster_id'],
                'login': self._data['broadcaster_login'],
                'name': self._data['broadcaster_name'],
            }
        )

    @property
    def id(self) -> str:
        """
        ID that uniquely identifies this custom reward.

        Returns
        -------
        str
            Custom reward ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, CustomReward):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def title(self) -> str:
        """
        Title of the reward.

        Returns
        -------
        str
            Reward title.
        """
        return self._data['title']

    @property
    def prompt(self) -> str:
        """
        Prompt shown to the viewer when redeeming if user input is required.

        Returns
        -------
        str
            Redemption prompt text.
        """
        return self._data['prompt']

    @property
    def cost(self) -> int:
        """
        Cost of the reward in Channel Points.

        Returns
        -------
        int
            Channel Points cost.
        """
        return self._data['cost']

    @property
    def image(self) -> RewardImage | None:
        """
        Custom images for the reward.

        Returns
        -------
        RewardImage | None
            Custom image set, or ``None`` if the broadcaster did not upload
            custom images.
        """
        image = self._data['image']
        return RewardImage(image) if image is not None else None

    @property
    def default_image(self) -> RewardImage:
        """
        Default images for the reward.

        Returns
        -------
        RewardImage
            Default image set.
        """
        return RewardImage(self._data['default_image'])

    @property
    def background_color(self) -> str:
        """
        Background color to use for the reward.

        Returns
        -------
        str
            Hex color code (for example, ``'#00E5CB'``).
        """
        return self._data['background_color']

    @property
    def is_enabled(self) -> bool:
        """
        Whether the reward is enabled.

        Returns
        -------
        bool
            ``True`` if enabled; otherwise ``False``.
        """
        return self._data['is_enabled']

    @property
    def is_user_input_required(self) -> bool:
        """
        Whether the user must enter information when redeeming the reward.

        Returns
        -------
        bool
            ``True`` if the user is prompted for input.
        """
        return self._data['is_user_input_required']

    @property
    def max_per_stream_setting(self) -> RewardMaxPerStreamSetting:
        """
        Settings determining whether to limit redemptions per live stream.

        Returns
        -------
        RewardMaxPerStreamSetting
            Per-stream redemption limit settings.
        """
        return RewardMaxPerStreamSetting(self._data['max_per_stream_setting'])

    @property
    def max_per_user_per_stream_setting(self) -> RewardMaxPerUserPerStreamSetting:
        """
        Settings determining whether to limit redemptions per user per stream.

        Returns
        -------
        RewardMaxPerUserPerStreamSetting
            Per-user per-stream redemption limit settings.
        """
        return RewardMaxPerUserPerStreamSetting(self._data['max_per_user_per_stream_setting'])

    @property
    def global_cooldown_setting(self) -> RewardGlobalCooldownSetting:
        """
        Settings determining the cooldown period between redemptions.

        Returns
        -------
        RewardGlobalCooldownSetting
            Global cooldown settings.
        """
        return RewardGlobalCooldownSetting(self._data['global_cooldown_setting'])

    @property
    def is_paused(self) -> bool:
        """
        Whether the reward is currently paused.

        Returns
        -------
        bool
            ``True`` if paused.
        """
        return self._data['is_paused']

    @property
    def is_in_stock(self) -> bool:
        """
        Whether the reward is currently in stock.

        Returns
        -------
        bool
            ``True`` if in stock.
        """
        return self._data['is_in_stock']

    @property
    def should_redemptions_skip_request_queue(self) -> bool:
        """
        Whether redemptions should skip the request queue and fulfill immediately.

        Returns
        -------
        bool
            ``True`` if redemptions are set to ``FULFILLED`` immediately;
            ``False`` if queued as ``UNFULFILLED``.
        """
        return self._data['should_redemptions_skip_request_queue']

    @property
    def redemptions_redeemed_current_stream(self) -> int | None:
        """
        Number of redemptions redeemed during the current live stream.

        Returns
        -------
        int | None
            Redemption count against ``max_per_stream_setting``, or ``None``
            if the stream is offline or the per-stream limit is disabled.
        """
        return self._data['redemptions_redeemed_current_stream']

    @property
    def cooldown_expires_at(self) -> datetime | None:
        """
        Timestamp when the cooldown period expires.

        Returns
        -------
        datetime.datetime | None
            UTC-aware expiration timestamp, or ``None`` if not in a cooldown
            state.
        """
        expires_at = self._data['cooldown_expires_at']
        return parse_datetime(expires_at) if expires_at else None

    def to_dict(self) -> CustomRewardDict:
        """
        Return a shallow copy of the underlying custom reward dictionary.

        Returns
        -------
        CustomRewardDict
            Copy of the custom reward data.
        """
        return self._data.copy()


class RedeemedReward:
    """
    Summary of the custom Channel Points reward associated with a redemption.

    Methods
    -------
    id
        ID that uniquely identifies the redeemed reward.
    title
        Reward's title.
    prompt
        Prompt displayed to the viewer if user input is required.
    cost
        Reward's cost in Channel Points.
    """

    __slots__ = ('_data',)

    def __init__(self, data: RedeemedRewardDict) -> None:
        self._data: RedeemedRewardDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['title']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['prompt']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['cost']) -> int: ...

    def __getitem__(self, key: RedeemedRewardKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"RedeemedReward(id={self.id!r}, "
            f"title={self.title!r}, "
            f"prompt={self.prompt!r}, "
            f"cost={self.cost!r})"
        )

    @property
    def id(self) -> str:
        """
        ID that uniquely identifies the redeemed reward.

        Returns
        -------
        str
            Reward ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, RedeemedReward):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def title(self) -> str:
        """
        Reward's title.

        Returns
        -------
        str
            Reward title.
        """
        return self._data['title']

    @property
    def prompt(self) -> str:
        """
        Prompt displayed to the viewer if user input is required.

        Returns
        -------
        str
            Redemption prompt text.
        """
        return self._data['prompt']

    @property
    def cost(self) -> int:
        """
        Reward's cost in Channel Points.

        Returns
        -------
        int
            Channel Points cost.
        """
        return self._data['cost']

    def to_dict(self) -> RedeemedRewardDict:
        """
        Return a shallow copy of the underlying redeemed reward dictionary.

        Returns
        -------
        RedeemedRewardDict
            Copy of the redeemed reward data.
        """
        return self._data.copy()


class CustomRewardRedemption:
    """
    Redemption of a custom Channel Points reward by a viewer.

    Methods
    -------
    broadcaster
        Broadcaster that owns the redeemed reward.
    id
        ID that uniquely identifies this redemption.
    user
        User that redeemed the reward.
    user_input
        Text entered by the user at the prompt, or an empty string.
    status
        State of the redemption.
    redeemed_at
        Timestamp when the reward was redeemed.
    reward
        Reward that the user redeemed.
    """

    __slots__ = ('_data',)

    def __init__(self, data: CustomRewardRedemptionDict) -> None:
        self._data: CustomRewardRedemptionDict = data

    @overload
    def __getitem__(self, key: Literal['broadcaster_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_input']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['status']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['redeemed_at']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['reward']) -> RedeemedRewardDict: ...

    def __getitem__(self, key: CustomRewardRedemptionKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"CustomRewardRedemption(broadcaster={self.broadcaster!r}, "
            f"id={self.id!r}, "
            f"user={self.user!r}, "
            f"user_input={self.user_input!r}, "
            f"status={self.status!r}, "
            f"redeemed_at={self.redeemed_at!r}, "
            f"reward={self.reward!r})"
        )

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster that owns the redeemed reward.

        Returns
        -------
        User
            Broadcaster user identity.
        """
        return User(
            {
                'id': self._data['broadcaster_id'],
                'login': self._data['broadcaster_login'],
                'name': self._data['broadcaster_name'],
            }
        )

    @property
    def id(self) -> str:
        """
        ID that uniquely identifies this redemption.

        Returns
        -------
        str
            Redemption ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, CustomRewardRedemption):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def user(self) -> User:
        """
        User that redeemed the reward.

        Returns
        -------
        User
            Redeeming user identity.
        """
        return User(
            {
                'id': self._data['user_id'],
                'login': self._data['user_login'],
                'name': self._data['user_name'],
            }
        )

    @property
    def user_input(self) -> str:
        """
        Text the user entered at the prompt when redeeming the reward.

        Returns
        -------
        str
            User input text, or an empty string if user input was not required.
        """
        return self._data['user_input']

    @property
    def status(self) -> str:
        """
        State of the redemption.

        Returns
        -------
        str
            Redemption status (``'CANCELED'``, ``'FULFILLED'``, or
            ``'UNFULFILLED'``).
        """
        return self._data['status']

    @property
    def redeemed_at(self) -> datetime:
        """
        Timestamp when the reward was redeemed.

        Returns
        -------
        datetime.datetime
            UTC-aware redemption timestamp.
        """
        return parse_datetime(self._data['redeemed_at'])

    @property
    def reward(self) -> RedeemedReward:
        """
        Reward that the user redeemed.

        Returns
        -------
        RedeemedReward
            Summary of the redeemed custom reward.
        """
        return RedeemedReward(self._data['reward'])

    def to_dict(self) -> CustomRewardRedemptionDict:
        """
        Return a shallow copy of the underlying redemption dictionary.

        Returns
        -------
        CustomRewardRedemptionDict
            Copy of the custom reward redemption data.
        """
        return self._data.copy()
