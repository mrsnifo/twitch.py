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

from typing import Literal, overload, TYPE_CHECKING, List
from ..utils import parse_datetime
from .analytics import DateRange
from .users import User

if TYPE_CHECKING:
    from datetime import datetime
    from ..types.api.analytics import DateRangeDict
    from ..types.api.bits import (
        BitsLeaderboardDict,
        BitsLeaderboardEntryDict,
        BitsLeaderboardEntryKey,
        BitsLeaderboardKey,
        CheermoteDict,
        CheermoteImageSizesDict,
        CheermoteImageSizesKey,
        CheermoteImagesDict,
        CheermoteImagesKey,
        CheermoteKey,
        CheermoteThemeImagesDict,
        CheermoteThemeImagesKey,
        CheermoteTierDict,
        CheermoteTierKey,
        CustomPowerUpDict,
        CustomPowerUpKey,
        ExtensionProductCostDict,
        ExtensionProductCostKey,
        ExtensionProductDict,
        ExtensionProductKey,
        ExtensionTransactionDict,
        ExtensionTransactionKey,
        PowerUpGlobalCooldownSettingDict,
        PowerUpGlobalCooldownSettingKey,
        PowerUpImageDict,
        PowerUpImageKey,
        PowerUpMaxPerStreamSettingDict,
        PowerUpMaxPerStreamSettingKey,
        PowerUpMaxPerUserPerStreamSettingDict,
        PowerUpMaxPerUserPerStreamSettingKey,
    )

__all__ = (
    'BitsLeaderboard',
    'BitsLeaderboardEntry',
    'Cheermote',
    'CheermoteImageSizes',
    'CheermoteImages',
    'CheermoteThemeImages',
    'CheermoteTier',
    'CustomPowerUp',
    'ExtensionProduct',
    'ExtensionProductCost',
    'ExtensionTransaction',
    'PowerUpGlobalCooldownSetting',
    'PowerUpImage',
    'PowerUpMaxPerStreamSetting',
    'PowerUpMaxPerUserPerStreamSetting',
)


class CheermoteImageSizes:
    """
    Image URLs for a Cheermote format keyed by scale factor.

    Methods
    -------
    url_1x
        URL of the 1x image.
    url_1_5x
        URL of the 1.5x image.
    url_2x
        URL of the 2x image.
    url_3x
        URL of the 3x image.
    url_4x
        URL of the 4x image.
    """

    __slots__ = ('_data',)

    def __init__(self, data: CheermoteImageSizesDict) -> None:
        self._data: CheermoteImageSizesDict = data

    @overload
    def __getitem__(self, key: Literal['1']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['1.5']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['2']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['3']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['4']) -> str: ...

    def __getitem__(self, key: CheermoteImageSizesKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"CheermoteImageSizes(url_1x={self.url_1x!r}, "
            f"url_1_5x={self.url_1_5x!r}, "
            f"url_2x={self.url_2x!r}, "
            f"url_3x={self.url_3x!r}, "
            f"url_4x={self.url_4x!r})"
        )

    @property
    def url_1x(self) -> str:
        """
        URL of the 1x image.

        Returns
        -------
        str
            Image URL for 1x scale.
        """
        return self._data['1']

    @property
    def url_1_5x(self) -> str:
        """
        URL of the 1.5x image.

        Returns
        -------
        str
            Image URL for 1.5x scale.
        """
        return self._data['1.5']

    @property
    def url_2x(self) -> str:
        """
        URL of the 2x image.

        Returns
        -------
        str
            Image URL for 2x scale.
        """
        return self._data['2']

    @property
    def url_3x(self) -> str:
        """
        URL of the 3x image.

        Returns
        -------
        str
            Image URL for 3x scale.
        """
        return self._data['3']

    @property
    def url_4x(self) -> str:
        """
        URL of the 4x image.

        Returns
        -------
        str
            Image URL for 4x scale.
        """
        return self._data['4']

    def to_dict(self) -> CheermoteImageSizesDict:
        """
        Return a shallow copy of the underlying image sizes dictionary.

        Returns
        -------
        CheermoteImageSizesDict
            Copy of the image sizes data.
        """
        return self._data.copy()


class CheermoteThemeImages:
    """
    Animated and static image sets for a Cheermote background theme.

    Methods
    -------
    animated
        Animated GIF image URLs keyed by size.
    static
        Static PNG image URLs keyed by size.
    """

    __slots__ = ('_data',)

    def __init__(self, data: CheermoteThemeImagesDict) -> None:
        self._data: CheermoteThemeImagesDict = data

    @overload
    def __getitem__(self, key: Literal['animated']) -> CheermoteImageSizesDict: ...

    @overload
    def __getitem__(self, key: Literal['static']) -> CheermoteImageSizesDict: ...

    def __getitem__(self, key: CheermoteThemeImagesKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return f"CheermoteThemeImages(animated={self.animated!r}, static={self.static!r})"

    @property
    def animated(self) -> CheermoteImageSizes:
        """
        Animated GIF image set for this theme.

        Returns
        -------
        CheermoteImageSizes
            Animated image URLs across available sizes.
        """
        return CheermoteImageSizes(self._data['animated'])

    @property
    def static(self) -> CheermoteImageSizes:
        """
        Static PNG image set for this theme.

        Returns
        -------
        CheermoteImageSizes
            Static image URLs across available sizes.
        """
        return CheermoteImageSizes(self._data['static'])

    def to_dict(self) -> CheermoteThemeImagesDict:
        """
        Return a shallow copy of the underlying theme images dictionary.

        Returns
        -------
        CheermoteThemeImagesDict
            Copy of the theme images data.
        """
        return self._data.copy()


class CheermoteImages:
    """
    Image sets for a Cheermote tier across dark and light backgrounds.

    Methods
    -------
    dark
        Image sets for dark backgrounds.
    light
        Image sets for light backgrounds.
    """

    __slots__ = ('_data',)

    def __init__(self, data: CheermoteImagesDict) -> None:
        self._data: CheermoteImagesDict = data

    @overload
    def __getitem__(self, key: Literal['dark']) -> CheermoteThemeImagesDict: ...

    @overload
    def __getitem__(self, key: Literal['light']) -> CheermoteThemeImagesDict: ...

    def __getitem__(self, key: CheermoteImagesKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return f"CheermoteImages(dark={self.dark!r}, light={self.light!r})"

    @property
    def dark(self) -> CheermoteThemeImages:
        """
        Image sets to use on a dark background.

        Returns
        -------
        CheermoteThemeImages
            Dark-background animated and static image sets.
        """
        return CheermoteThemeImages(self._data['dark'])

    @property
    def light(self) -> CheermoteThemeImages:
        """
        Image sets to use on a light background.

        Returns
        -------
        CheermoteThemeImages
            Light-background animated and static image sets.
        """
        return CheermoteThemeImages(self._data['light'])

    def to_dict(self) -> CheermoteImagesDict:
        """
        Return a shallow copy of the underlying Cheermote images dictionary.

        Returns
        -------
        CheermoteImagesDict
            Copy of the Cheermote images data.
        """
        return self._data.copy()


class CheermoteTier:
    """
    Single Bit tier level supported by a Cheermote.

    Methods
    -------
    min_bits
        Minimum number of Bits required to cheer at this tier level.
    id
        Identifier of the tier level.
    color
        Hex color code associated with this tier level.
    images
        Animated and static image sets for this tier level.
    can_cheer
        Whether users can cheer at this tier level.
    show_in_bits_card
        Whether this tier level is shown in the Bits card.
    """

    __slots__ = ('_data',)

    def __init__(self, data: CheermoteTierDict) -> None:
        self._data: CheermoteTierDict = data

    @overload
    def __getitem__(self, key: Literal['min_bits']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['color']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['images']) -> CheermoteImagesDict: ...

    @overload
    def __getitem__(self, key: Literal['can_cheer']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['show_in_bits_card']) -> bool: ...

    def __getitem__(self, key: CheermoteTierKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"CheermoteTier(min_bits={self.min_bits!r}, "
            f"id={self.id!r}, "
            f"color={self.color!r}, "
            f"images={self.images!r}, "
            f"can_cheer={self.can_cheer!r}, "
            f"show_in_bits_card={self.show_in_bits_card!r})"
        )

    @property
    def min_bits(self) -> int:
        """
        Minimum number of Bits required to cheer at this tier level.

        Returns
        -------
        int
            Minimum Bit threshold for this tier.
        """
        return self._data['min_bits']

    @property
    def id(self) -> str:
        """
        Identifier of the tier level.

        Returns
        -------
        str
            Tier level identifier (such as ``'1'``, ``'100'``, or ``'10000'``).
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, CheermoteTier):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def color(self) -> str:
        """
        Hex color code associated with this tier level.

        Returns
        -------
        str
            Hex color string (for example, ``'#979797'``).
        """
        return self._data['color']

    @property
    def images(self) -> CheermoteImages:
        """
        Animated and static image sets for this tier level.

        Returns
        -------
        CheermoteImages
            Theme-grouped Cheermote image sets.
        """
        return CheermoteImages(self._data['images'])

    @property
    def can_cheer(self) -> bool:
        """
        Whether users can cheer at this tier level.

        Returns
        -------
        bool
            ``True`` if cheering at this tier is permitted.
        """
        return self._data['can_cheer']

    @property
    def show_in_bits_card(self) -> bool:
        """
        Whether this tier level is shown in the Bits card.

        Returns
        -------
        bool
            ``True`` if displayed in the Bits card.
        """
        return self._data['show_in_bits_card']

    def to_dict(self) -> CheermoteTierDict:
        """
        Return a shallow copy of the underlying Cheermote tier dictionary.

        Returns
        -------
        CheermoteTierDict
            Copy of the Cheermote tier data.
        """
        return self._data.copy()


class Cheermote:
    """
    Animated emote that viewers can assign Bits to in a channel's chat room.

    Methods
    -------
    prefix
        Name portion of the Cheermote string used in chat.
    tiers
        Tier levels supported by the Cheermote.
    type
        Category type of the Cheermote.
    order
        Display order of the Cheermote in the Bits card.
    last_updated
        Timestamp when this Cheermote was last updated.
    is_charitable
        Whether this Cheermote provides a charitable contribution match.
    """

    __slots__ = ('_data',)

    def __init__(self, data: CheermoteDict) -> None:
        self._data: CheermoteDict = data

    @overload
    def __getitem__(self, key: Literal['prefix']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['tiers']) -> List[CheermoteTierDict]: ...

    @overload
    def __getitem__(self, key: Literal['type']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['order']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['last_updated']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['is_charitable']) -> bool: ...

    def __getitem__(self, key: CheermoteKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"Cheermote(prefix={self.prefix!r}, "
            f"tiers={self.tiers!r}, "
            f"type={self.type!r}, "
            f"order={self.order!r}, "
            f"last_updated={self.last_updated!r}, "
            f"is_charitable={self.is_charitable!r})"
        )

    @property
    def prefix(self) -> str:
        """
        Name portion of the Cheermote string used in chat.

        Returns
        -------
        str
            Cheermote prefix (for example, ``'Cheer'``).
        """
        return self._data['prefix']

    @property
    def tiers(self) -> List[CheermoteTier]:
        """
        Tier levels supported by the Cheermote.

        Returns
        -------
        List[CheermoteTier]
            List of Cheermote tier definitions.
        """
        return [CheermoteTier(tier) for tier in self._data['tiers']]

    @property
    def type(self) -> str:
        """
        Category type of the Cheermote.

        Returns
        -------
        str
            Cheermote type such as ``'global_first_party'``,
            ``'global_third_party'``, ``'channel_custom'``,
            ``'display_only'``, or ``'sponsored'``.
        """
        return self._data['type']

    @property
    def order(self) -> int:
        """
        Display order of the Cheermote in the Bits card.

        Returns
        -------
        int
            Order position within the Cheermote's type.
        """
        return self._data['order']

    @property
    def last_updated(self) -> datetime:
        """
        Timestamp when this Cheermote was last updated.

        Returns
        -------
        datetime.datetime
            UTC-aware timestamp of the last update.
        """
        return parse_datetime(self._data['last_updated'])

    @property
    def is_charitable(self) -> bool:
        """
        Whether this Cheermote provides a charitable contribution match.

        Returns
        -------
        bool
            ``True`` if it contributes to a charity match during campaigns.
        """
        return self._data['is_charitable']

    def to_dict(self) -> CheermoteDict:
        """
        Return a shallow copy of the underlying Cheermote dictionary.

        Returns
        -------
        CheermoteDict
            Copy of the Cheermote data.
        """
        return self._data.copy()


class PowerUpImage:
    """
    Image URLs at multiple resolutions for a custom Power-up.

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

    def __init__(self, data: PowerUpImageDict) -> None:
        self._data: PowerUpImageDict = data

    @overload
    def __getitem__(self, key: Literal['url_1x']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['url_2x']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['url_4x']) -> str: ...

    def __getitem__(self, key: PowerUpImageKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"PowerUpImage(url_1x={self.url_1x!r}, "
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

    def to_dict(self) -> PowerUpImageDict:
        """
        Return a shallow copy of the underlying Power-up image dictionary.

        Returns
        -------
        PowerUpImageDict
            Copy of the Power-up image data.
        """
        return self._data.copy()


class PowerUpMaxPerStreamSetting:
    """
    Per-stream redemption limit settings for a custom Power-up.

    Methods
    -------
    is_enabled
        Whether a per-stream redemption limit is applied.
    max_per_stream
        Maximum number of redemptions allowed per live stream.
    """

    __slots__ = ('_data',)

    def __init__(self, data: PowerUpMaxPerStreamSettingDict) -> None:
        self._data: PowerUpMaxPerStreamSettingDict = data

    @overload
    def __getitem__(self, key: Literal['is_enabled']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['max_per_stream']) -> int: ...

    def __getitem__(self, key: PowerUpMaxPerStreamSettingKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"PowerUpMaxPerStreamSetting(is_enabled={self.is_enabled!r}, "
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

    def to_dict(self) -> PowerUpMaxPerStreamSettingDict:
        """
        Return a shallow copy of the underlying per-stream limit dictionary.

        Returns
        -------
        PowerUpMaxPerStreamSettingDict
            Copy of the per-stream limit settings.
        """
        return self._data.copy()


class PowerUpMaxPerUserPerStreamSetting:
    """
    Per-user per-stream redemption limit settings for a custom Power-up.

    Methods
    -------
    is_enabled
        Whether a per-user per-stream redemption limit is applied.
    max_per_user_per_stream
        Maximum number of redemptions allowed per user per live stream.
    """

    __slots__ = ('_data',)

    def __init__(self, data: PowerUpMaxPerUserPerStreamSettingDict) -> None:
        self._data: PowerUpMaxPerUserPerStreamSettingDict = data

    @overload
    def __getitem__(self, key: Literal['is_enabled']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['max_per_user_per_stream']) -> int: ...

    def __getitem__(self, key: PowerUpMaxPerUserPerStreamSettingKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"PowerUpMaxPerUserPerStreamSetting(is_enabled={self.is_enabled!r}, "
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

    def to_dict(self) -> PowerUpMaxPerUserPerStreamSettingDict:
        """
        Return a shallow copy of the underlying per-user limit dictionary.

        Returns
        -------
        PowerUpMaxPerUserPerStreamSettingDict
            Copy of the per-user per-stream limit settings.
        """
        return self._data.copy()


class PowerUpGlobalCooldownSetting:
    """
    Global cooldown settings between redemptions of a custom Power-up.

    Methods
    -------
    is_enabled
        Whether a cooldown period is applied between redemptions.
    global_cooldown_seconds
        Cooldown period length in seconds.
    """

    __slots__ = ('_data',)

    def __init__(self, data: PowerUpGlobalCooldownSettingDict) -> None:
        self._data: PowerUpGlobalCooldownSettingDict = data

    @overload
    def __getitem__(self, key: Literal['is_enabled']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['global_cooldown_seconds']) -> int: ...

    def __getitem__(self, key: PowerUpGlobalCooldownSettingKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"PowerUpGlobalCooldownSetting(is_enabled={self.is_enabled!r}, "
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

    def to_dict(self) -> PowerUpGlobalCooldownSettingDict:
        """
        Return a shallow copy of the underlying cooldown settings dictionary.

        Returns
        -------
        PowerUpGlobalCooldownSettingDict
            Copy of the global cooldown settings.
        """
        return self._data.copy()


class CustomPowerUp:
    """
    Custom Bits Power-up created by a broadcaster.

    Methods
    -------
    broadcaster
        Broadcaster that owns the custom Power-up.
    id
        ID that uniquely identifies this custom Power-up.
    title
        Title of the custom Power-up.
    prompt
        Prompt shown to the viewer when redeeming if user input is required.
    bits
        Amount of Bits for the custom Power-up.
    image
        Custom images uploaded by the broadcaster, if any.
    default_image
        Default images for the custom Power-up.
    background_color
        Background color in hex format.
    is_enabled
        Whether the custom Power-up is enabled.
    is_user_input_required
        Whether the user must enter information when redeeming.
    max_per_stream_setting
        Maximum redemptions allowed per live stream settings.
    max_per_user_per_stream_setting
        Maximum redemptions allowed per user per live stream settings.
    global_cooldown_setting
        Cooldown period settings between redemptions.
    is_paused
        Whether the custom Power-up is currently paused.
    is_in_stock
        Whether the custom Power-up is currently in stock.
    redemptions_redeemed_current_stream
        Number of redemptions redeemed during the current live stream.
    cooldown_expires_at
        Timestamp when the cooldown period expires.
    """

    __slots__ = ('_data',)

    def __init__(self, data: CustomPowerUpDict) -> None:
        self._data: CustomPowerUpDict = data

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
    def __getitem__(self, key: Literal['bits']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['image']) -> PowerUpImageDict | None: ...

    @overload
    def __getitem__(self, key: Literal['default_image']) -> PowerUpImageDict: ...

    @overload
    def __getitem__(self, key: Literal['background_color']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['is_enabled']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['is_user_input_required']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['max_per_stream_setting']) -> PowerUpMaxPerStreamSettingDict: ...

    @overload
    def __getitem__(self, key: Literal['max_per_user_per_stream_setting']) -> PowerUpMaxPerUserPerStreamSettingDict: ...

    @overload
    def __getitem__(self, key: Literal['global_cooldown_setting']) -> PowerUpGlobalCooldownSettingDict: ...

    @overload
    def __getitem__(self, key: Literal['is_paused']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['is_in_stock']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['redemptions_redeemed_current_stream']) -> int | None: ...

    @overload
    def __getitem__(self, key: Literal['cooldown_expires_at']) -> str | None: ...

    def __getitem__(self, key: CustomPowerUpKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"CustomPowerUp(broadcaster={self.broadcaster!r}, "
            f"id={self.id!r}, "
            f"title={self.title!r}, "
            f"prompt={self.prompt!r}, "
            f"bits={self.bits!r}, "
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
            f"redemptions_redeemed_current_stream={self.redemptions_redeemed_current_stream!r}, "
            f"cooldown_expires_at={self.cooldown_expires_at!r})"
        )

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster that owns the custom Power-up.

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
        ID that uniquely identifies this custom Power-up.

        Returns
        -------
        str
            Custom Power-up ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, CustomPowerUp):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def title(self) -> str:
        """
        Title of the custom Power-up.

        Returns
        -------
        str
            Custom Power-up title.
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
    def bits(self) -> int:
        """
        Amount of Bits for the custom Power-up.

        Returns
        -------
        int
            Cost in Bits.
        """
        return self._data['bits']

    @property
    def image(self) -> PowerUpImage | None:
        """
        Custom images for the custom Power-up.

        Returns
        -------
        PowerUpImage | None
            Custom image set, or ``None`` if the broadcaster did not upload
            custom images.
        """
        image = self._data['image']
        return PowerUpImage(image) if image is not None else None

    @property
    def default_image(self) -> PowerUpImage:
        """
        Default images for the custom Power-up.

        Returns
        -------
        PowerUpImage
            Default image set.
        """
        return PowerUpImage(self._data['default_image'])

    @property
    def background_color(self) -> str:
        """
        Background color to use for the custom Power-up.

        Returns
        -------
        str
            Hex color code (for example, ``'#00E5CB'``).
        """
        return self._data['background_color']

    @property
    def is_enabled(self) -> bool:
        """
        Whether the custom Power-up is enabled.

        Returns
        -------
        bool
            ``True`` if enabled; otherwise ``False``.
        """
        return self._data['is_enabled']

    @property
    def is_user_input_required(self) -> bool:
        """
        Whether the user must enter information when redeeming.

        Returns
        -------
        bool
            ``True`` if the user is prompted for input.
        """
        return self._data['is_user_input_required']

    @property
    def max_per_stream_setting(self) -> PowerUpMaxPerStreamSetting:
        """
        Settings determining whether to limit redemptions per live stream.

        Returns
        -------
        PowerUpMaxPerStreamSetting
            Per-stream redemption limit settings.
        """
        return PowerUpMaxPerStreamSetting(self._data['max_per_stream_setting'])

    @property
    def max_per_user_per_stream_setting(self) -> PowerUpMaxPerUserPerStreamSetting:
        """
        Settings determining whether to limit redemptions per user per stream.

        Returns
        -------
        PowerUpMaxPerUserPerStreamSetting
            Per-user per-stream redemption limit settings.
        """
        return PowerUpMaxPerUserPerStreamSetting(self._data['max_per_user_per_stream_setting'])

    @property
    def global_cooldown_setting(self) -> PowerUpGlobalCooldownSetting:
        """
        Settings determining the cooldown period between redemptions.

        Returns
        -------
        PowerUpGlobalCooldownSetting
            Global cooldown settings.
        """
        return PowerUpGlobalCooldownSetting(self._data['global_cooldown_setting'])

    @property
    def is_paused(self) -> bool:
        """
        Whether the custom Power-up is currently paused.

        Returns
        -------
        bool
            ``True`` if paused.
        """
        return self._data['is_paused']

    @property
    def is_in_stock(self) -> bool:
        """
        Whether the custom Power-up is currently in stock.

        Returns
        -------
        bool
            ``True`` if in stock.
        """
        return self._data['is_in_stock']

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

    def to_dict(self) -> CustomPowerUpDict:
        """
        Return a shallow copy of the underlying custom Power-up dictionary.

        Returns
        -------
        CustomPowerUpDict
            Copy of the custom Power-up data.
        """
        return self._data.copy()


class BitsLeaderboardEntry:
    """
    Single user's entry on a channel's Bits leaderboard.

    Methods
    -------
    user
        User on the leaderboard.
    rank
        User's position on the leaderboard.
    score
        Number of Bits the user has cheered.
    """

    __slots__ = ('_data',)

    def __init__(self, data: BitsLeaderboardEntryDict) -> None:
        self._data: BitsLeaderboardEntryDict = data

    @overload
    def __getitem__(self, key: Literal['user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['rank']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['score']) -> int: ...

    def __getitem__(self, key: BitsLeaderboardEntryKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"BitsLeaderboardEntry(user={self.user!r}, "
            f"rank={self.rank!r}, "
            f"score={self.score!r})"
        )

    @property
    def user(self) -> User:
        """
        User on the leaderboard.

        Returns
        -------
        User
            Leaderboard user identity.
        """
        return User(
            {
                'id': self._data['user_id'],
                'login': self._data['user_login'],
                'name': self._data['user_name'],
            }
        )

    @property
    def rank(self) -> int:
        """
        User's position on the leaderboard.

        Returns
        -------
        int
            Rank position.
        """
        return self._data['rank']

    @property
    def score(self) -> int:
        """
        Number of Bits the user has cheered.

        Returns
        -------
        int
            Total Bits cheered for the reporting period.
        """
        return self._data['score']

    def to_dict(self) -> BitsLeaderboardEntryDict:
        """
        Return a shallow copy of the underlying leaderboard entry dictionary.

        Returns
        -------
        BitsLeaderboardEntryDict
            Copy of the leaderboard entry data.
        """
        return self._data.copy()


class BitsLeaderboard:
    """
    Channel Bits leaderboard with ranked entries and reporting window details.

    Methods
    -------
    entries
        Ranked list of leaderboard entries.
    date_range
        Reporting window start and end dates, if a start date was specified.
    total
        Number of ranked users on the leaderboard result.
    """

    __slots__ = ('_data',)

    def __init__(self, data: BitsLeaderboardDict) -> None:
        self._data: BitsLeaderboardDict = data

    @overload
    def __getitem__(self, key: Literal['data']) -> List[BitsLeaderboardEntryDict]: ...

    @overload
    def __getitem__(self, key: Literal['date_range']) -> DateRangeDict: ...

    @overload
    def __getitem__(self, key: Literal['total']) -> int: ...

    def __getitem__(self, key: BitsLeaderboardKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"BitsLeaderboard(entries={self.entries!r}, "
            f"date_range={self.date_range!r}, "
            f"total={self.total!r})"
        )

    @property
    def entries(self) -> List[BitsLeaderboardEntry]:
        """
        Ranked list of leaderboard entries.

        Returns
        -------
        List[BitsLeaderboardEntry]
            Leaderboard leaders in rank order.
        """
        return [BitsLeaderboardEntry(entry) for entry in self._data['data']]

    @property
    def date_range(self) -> DateRange | None:
        """
        Reporting window start and end dates.

        Returns
        -------
        DateRange | None
            Reporting window dates, or ``None`` if no start date was used and
            the date fields are empty strings.
        """
        date_range = self._data['date_range']
        if not date_range['started_at'] or not date_range['ended_at']:
            return None
        return DateRange(date_range)

    @property
    def total(self) -> int:
        """
        Number of ranked users in the leaderboard result.

        Returns
        -------
        int
            Total count of ranked entries returned.
        """
        return self._data['total']

    def to_dict(self) -> BitsLeaderboardDict:
        """
        Return a shallow copy of the underlying Bits leaderboard dictionary.

        Returns
        -------
        BitsLeaderboardDict
            Copy of the Bits leaderboard data.
        """
        return self._data.copy()


class ExtensionProductCost:
    """
    Currency and amount exchanged for an Extension digital product.

    Methods
    -------
    amount
        Amount exchanged for the digital product.
    type
        Type of currency exchanged.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ExtensionProductCostDict) -> None:
        self._data: ExtensionProductCostDict = data

    @overload
    def __getitem__(self, key: Literal['amount']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['type']) -> str: ...

    def __getitem__(self, key: ExtensionProductCostKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return f"ExtensionProductCost(amount={self.amount!r}, type={self.type!r})"

    @property
    def amount(self) -> int:
        """
        Amount exchanged for the digital product.

        Returns
        -------
        int
            Currency amount.
        """
        return self._data['amount']

    @property
    def type(self) -> str:
        """
        Type of currency exchanged.

        Returns
        -------
        str
            Currency type (such as ``'bits'``).
        """
        return self._data['type']

    def to_dict(self) -> ExtensionProductCostDict:
        """
        Return a shallow copy of the underlying product cost dictionary.

        Returns
        -------
        ExtensionProductCostDict
            Copy of the product cost data.
        """
        return self._data.copy()


class ExtensionProduct:
    """
    Digital product details associated with an Extension transaction.

    Methods
    -------
    sku
        ID that identifies the digital product.
    domain
        Extension domain in the form ``twitch.ext.<extension_id>``.
    cost
        Currency and amount exchanged for the digital product.
    in_development
        Whether the digital product is in development and cannot be exchanged.
    display_name
        Name of the digital product.
    expiration
        Expiration string for the digital product.
    broadcast
        Whether the transaction data was broadcast to all extension instances.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ExtensionProductDict) -> None:
        self._data: ExtensionProductDict = data

    @overload
    def __getitem__(self, key: Literal['sku']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['domain']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['cost']) -> ExtensionProductCostDict: ...

    @overload
    def __getitem__(self, key: Literal['inDevelopment']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['displayName']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['expiration']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcast']) -> bool: ...

    def __getitem__(self, key: ExtensionProductKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ExtensionProduct(sku={self.sku!r}, "
            f"domain={self.domain!r}, "
            f"cost={self.cost!r}, "
            f"in_development={self.in_development!r}, "
            f"display_name={self.display_name!r}, "
            f"expiration={self.expiration!r}, "
            f"broadcast={self.broadcast!r})"
        )

    @property
    def sku(self) -> str:
        """
        ID that identifies the digital product.

        Returns
        -------
        str
            Product SKU.
        """
        return self._data['sku']

    @property
    def domain(self) -> str:
        """
        Extension domain for the digital product.

        Returns
        -------
        str
            Domain set to ``twitch.ext.`` followed by the extension's ID.
        """
        return self._data['domain']

    @property
    def cost(self) -> ExtensionProductCost:
        """
        Cost details for the digital product.

        Returns
        -------
        ExtensionProductCost
            Currency amount and type.
        """
        return ExtensionProductCost(self._data['cost'])

    @property
    def in_development(self) -> bool:
        """
        Whether the digital product is in development.

        Returns
        -------
        bool
            ``True`` if the product is in development and cannot be exchanged.
        """
        return self._data['inDevelopment']

    @property
    def display_name(self) -> str:
        """
        Display name of the digital product.

        Returns
        -------
        str
            Product display name.
        """
        return self._data['displayName']

    @property
    def expiration(self) -> str:
        """
        Expiration string for the digital product.

        Returns
        -------
        str
            Always empty since only unexpired products can be purchased.
        """
        return self._data['expiration']

    @property
    def broadcast(self) -> bool:
        """
        Whether the data was broadcast to all instances of the extension.

        Returns
        -------
        bool
            ``True`` if broadcast to all instances.
        """
        return self._data['broadcast']

    def to_dict(self) -> ExtensionProductDict:
        """
        Return a shallow copy of the underlying Extension product dictionary.

        Returns
        -------
        ExtensionProductDict
            Copy of the Extension product data.
        """
        return self._data.copy()


class ExtensionTransaction:
    """
    Extension transaction recording the exchange of currency for a digital product.

    Methods
    -------
    id
        ID that identifies the transaction.
    timestamp
        UTC timestamp of the transaction.
    broadcaster
        Broadcaster that owns the channel where the transaction occurred.
    user
        User that purchased the digital product.
    product_type
        Type of transaction.
    product_data
        Details about the digital product.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ExtensionTransactionDict) -> None:
        self._data: ExtensionTransactionDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['timestamp']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['product_type']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['product_data']) -> ExtensionProductDict: ...

    def __getitem__(self, key: ExtensionTransactionKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ExtensionTransaction(id={self.id!r}, "
            f"timestamp={self.timestamp!r}, "
            f"broadcaster={self.broadcaster!r}, "
            f"user={self.user!r}, "
            f"product_type={self.product_type!r}, "
            f"product_data={self.product_data!r})"
        )

    @property
    def id(self) -> str:
        """
        ID that identifies the transaction.

        Returns
        -------
        str
            Transaction ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ExtensionTransaction):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def timestamp(self) -> datetime:
        """
        UTC timestamp of the transaction.

        Returns
        -------
        datetime.datetime
            UTC-aware transaction timestamp.
        """
        return parse_datetime(self._data['timestamp'])

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster that owns the channel where the transaction occurred.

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
    def user(self) -> User:
        """
        User that purchased the digital product.

        Returns
        -------
        User
            Purchasing user identity.
        """
        return User(
            {
                'id': self._data['user_id'],
                'login': self._data['user_login'],
                'name': self._data['user_name'],
            }
        )

    @property
    def product_type(self) -> str:
        """
        Type of transaction.

        Returns
        -------
        str
            Transaction product type (such as ``'BITS_IN_EXTENSION'``).
        """
        return self._data['product_type']

    @property
    def product_data(self) -> ExtensionProduct:
        """
        Details about the digital product.

        Returns
        -------
        ExtensionProduct
            Extension product details.
        """
        return ExtensionProduct(self._data['product_data'])

    def to_dict(self) -> ExtensionTransactionDict:
        """
        Return a shallow copy of the underlying Extension transaction dictionary.

        Returns
        -------
        ExtensionTransactionDict
            Copy of the Extension transaction data.
        """
        return self._data.copy()
