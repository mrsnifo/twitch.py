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
from ...models.users import User
from ...utils import parse_datetime

if TYPE_CHECKING:
    from datetime import datetime

    from ...types.eventsub.channel import (
        ChannelAdBreakBeginDict,
        ChannelAdBreakBeginKey,
        ChannelBitsUseCheermoteDict,
        ChannelBitsUseCheermoteKey,
        ChannelBitsUseCustomPowerUpDict,
        ChannelBitsUseCustomPowerUpKey,
        ChannelBitsUseDict,
        ChannelBitsUseEmoteDict,
        ChannelBitsUseEmoteKey,
        ChannelBitsUseFragmentDict,
        ChannelBitsUseFragmentKey,
        ChannelBitsUseKey,
        ChannelBitsUseMessageDict,
        ChannelBitsUseMessageKey,
        ChannelBitsUsePowerUpDict,
        ChannelBitsUsePowerUpEmoteDict,
        ChannelBitsUsePowerUpEmoteKey,
        ChannelBitsUsePowerUpKey,
        ChannelCheerDict,
        ChannelCheerKey,
        ChannelCustomPowerUpDict,
        ChannelCustomPowerUpKey,
        ChannelCustomPowerUpRedemptionAddDict,
        ChannelCustomPowerUpRedemptionAddKey,
        ChannelFollowDict,
        ChannelFollowKey,
        ChannelRaidDict,
        ChannelRaidKey,
        ChannelShoutoutCreateDict,
        ChannelShoutoutCreateKey,
        ChannelShoutoutReceiveDict,
        ChannelShoutoutReceiveKey,
        ChannelSubscribeDict,
        ChannelSubscribeKey,
        ChannelSubscriptionEndDict,
        ChannelSubscriptionEndKey,
        ChannelSubscriptionGiftDict,
        ChannelSubscriptionGiftKey,
        ChannelSubscriptionMessageContentDict,
        ChannelSubscriptionMessageContentKey,
        ChannelSubscriptionMessageDict,
        ChannelSubscriptionMessageEmoteDict,
        ChannelSubscriptionMessageEmoteKey,
        ChannelSubscriptionMessageKey,
        ChannelUpdateDict,
        ChannelUpdateKey,
        ChannelVIPAddDict,
        ChannelVIPAddKey,
        ChannelVIPRemoveDict,
        ChannelVIPRemoveKey,
    )

__all__ = (
    'ChannelAdBreakBegin',
    'ChannelBitsUse',
    'ChannelBitsUseCheermote',
    'ChannelBitsUseCustomPowerUp',
    'ChannelBitsUseEmote',
    'ChannelBitsUseFragment',
    'ChannelBitsUseMessage',
    'ChannelBitsUsePowerUp',
    'ChannelBitsUsePowerUpEmote',
    'ChannelCheer',
    'ChannelCustomPowerUp',
    'ChannelCustomPowerUpRedemptionAdd',
    'ChannelFollow',
    'ChannelRaid',
    'ChannelShoutoutCreate',
    'ChannelShoutoutReceive',
    'ChannelSubscribe',
    'ChannelSubscriptionEnd',
    'ChannelSubscriptionGift',
    'ChannelSubscriptionMessage',
    'ChannelSubscriptionMessageContent',
    'ChannelSubscriptionMessageEmote',
    'ChannelUpdate',
    'ChannelVIPAdd',
    'ChannelVIPRemove',
)


class ChannelAdBreakBegin:
    """
    Event payload raised when a midroll commercial break begins on a channel.

    Methods
    -------
    duration_seconds
        Length of the ad break in seconds.
    started_at
        UTC timestamp when the ad break began.
    is_automatic
        Whether the ad was automatically scheduled via Ads Manager.
    broadcaster
        Broadcaster whose channel is running the ad break.
    requester
        User or broadcaster that requested the ad break.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelAdBreakBeginDict) -> None:
        self._data: ChannelAdBreakBeginDict = data

    @overload
    def __getitem__(self, key: Literal['duration_seconds']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['started_at']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['is_automatic']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['requester_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['requester_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['requester_user_name']) -> str: ...

    def __getitem__(self, key: ChannelAdBreakBeginKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelAdBreakBegin(duration_seconds={self.duration_seconds!r}, "
            f"started_at={self.started_at!r}, "
            f"is_automatic={self.is_automatic!r}, "
            f"broadcaster={self.broadcaster!r}, "
            f"requester={self.requester!r})"
        )

    @property
    def duration_seconds(self) -> int:
        """
        Length of the ad break, in seconds.

        Returns
        -------
        int
            Ad break duration in seconds.
        """
        return self._data['duration_seconds']

    @property
    def started_at(self) -> datetime:
        """
        UTC timestamp when the ad break began.

        Returns
        -------
        datetime.datetime
            UTC-aware timestamp.
        """
        return parse_datetime(self._data['started_at'])

    @property
    def is_automatic(self) -> bool:
        """
        Whether the ad was automatically scheduled via Ads Manager.

        Returns
        -------
        bool
            ``True`` if automatically scheduled; otherwise ``False``.
        """
        return self._data['is_automatic']

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster for the channel the ad was run on.

        Returns
        -------
        User
            Broadcaster identity.
        """
        return User(
            {
                'id': self._data['broadcaster_user_id'],
                'login': self._data['broadcaster_user_login'],
                'name': self._data['broadcaster_user_name'],
            }
        )

    @property
    def requester(self) -> User:
        """
        User that requested the ad break.

        Returns
        -------
        User
            Requester identity.
        """
        return User(
            {
                'id': self._data['requester_user_id'],
                'login': self._data['requester_user_login'],
                'name': self._data['requester_user_name'],
            }
        )

    def to_dict(self) -> ChannelAdBreakBeginDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelAdBreakBeginDict
            Copy of the event data.
        """
        return self._data.copy()


class ChannelBitsUseEmote:
    """
    Emote metadata within a Bits usage message fragment.

    Methods
    -------
    id
        ID that uniquely identifies the emote.
    emote_set_id
        ID that identifies the emote set the emote belongs to.
    owner_id
        ID of the broadcaster who owns the emote.
    format
        Formats the emote is available in (``'static'`` and/or ``'animated'``).
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelBitsUseEmoteDict) -> None:
        self._data: ChannelBitsUseEmoteDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['emote_set_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['owner_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['format']) -> List[str]: ...

    def __getitem__(self, key: ChannelBitsUseEmoteKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelBitsUseEmote(id={self.id!r}, "
            f"emote_set_id={self.emote_set_id!r}, "
            f"owner_id={self.owner_id!r}, "
            f"format={self.format!r})"
        )

    @property
    def id(self) -> str:
        """
        ID that uniquely identifies this emote.

        Returns
        -------
        str
            Emote ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ChannelBitsUseEmote):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def emote_set_id(self) -> str:
        """
        ID that identifies the emote set that the emote belongs to.

        Returns
        -------
        str
            Emote set ID.
        """
        return self._data['emote_set_id']

    @property
    def owner_id(self) -> str:
        """
        ID of the broadcaster who owns the emote.

        Returns
        -------
        str
            Emote owner user ID.
        """
        return self._data['owner_id']

    @property
    def format(self) -> List[str]:
        """
        Formats that the emote is available in.

        Returns
        -------
        List[str]
            Available formats (such as ``'static'`` or ``'animated'``).
        """
        return self._data['format']

    def to_dict(self) -> ChannelBitsUseEmoteDict:
        """
        Return a shallow copy of the underlying emote dictionary.

        Returns
        -------
        ChannelBitsUseEmoteDict
            Copy of the emote data.
        """
        return self._data.copy()


class ChannelBitsUseCheermote:
    """
    Cheermote metadata within a Bits usage message fragment.

    Methods
    -------
    prefix
        Lowercase name portion of the Cheermote string.
    bits
        Amount of Bits cheered.
    tier
        Minimum number of Bits for the Cheermote tier reached.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelBitsUseCheermoteDict) -> None:
        self._data: ChannelBitsUseCheermoteDict = data

    @overload
    def __getitem__(self, key: Literal['prefix']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['bits']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['tier']) -> int: ...

    def __getitem__(self, key: ChannelBitsUseCheermoteKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelBitsUseCheermote(prefix={self.prefix!r}, "
            f"bits={self.bits!r}, "
            f"tier={self.tier!r})"
        )

    @property
    def prefix(self) -> str:
        """
        Lowercase name portion of the Cheermote string used to cheer Bits.

        Returns
        -------
        str
            Cheermote prefix.
        """
        return self._data['prefix']

    @property
    def bits(self) -> int:
        """
        Amount of Bits cheered.

        Returns
        -------
        int
            Bits amount.
        """
        return self._data['bits']

    @property
    def tier(self) -> int:
        """
        Minimum number of Bits for the Cheermote tier that the cheer reached.

        Returns
        -------
        int
            Cheermote tier threshold.
        """
        return self._data['tier']

    def to_dict(self) -> ChannelBitsUseCheermoteDict:
        """
        Return a shallow copy of the underlying cheermote dictionary.

        Returns
        -------
        ChannelBitsUseCheermoteDict
            Copy of the cheermote data.
        """
        return self._data.copy()


class ChannelBitsUseFragment:
    """
    Single fragment of a Bits usage chat message.

    Methods
    -------
    text
        Message text within the fragment.
    type
        Fragment type (``'text'``, ``'cheermote'``, or ``'emote'``).
    emote
        Emote metadata if the fragment is an emote.
    cheermote
        Cheermote metadata if the fragment is a Cheermote.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelBitsUseFragmentDict) -> None:
        self._data: ChannelBitsUseFragmentDict = data

    @overload
    def __getitem__(self, key: Literal['text']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['type']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['emote']) -> ChannelBitsUseEmoteDict | None: ...

    @overload
    def __getitem__(self, key: Literal['cheermote']) -> ChannelBitsUseCheermoteDict | None: ...

    def __getitem__(self, key: ChannelBitsUseFragmentKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelBitsUseFragment(text={self.text!r}, "
            f"type={self.type!r}, "
            f"emote={self.emote!r}, "
            f"cheermote={self.cheermote!r})"
        )

    @property
    def text(self) -> str:
        """
        Message text in the fragment.

        Returns
        -------
        str
            Fragment text.
        """
        return self._data['text']

    @property
    def type(self) -> str:
        """
        Type of message fragment.

        Returns
        -------
        str
            Fragment type (``'text'``, ``'cheermote'``, or ``'emote'``).
        """
        return self._data['type']

    @property
    def emote(self) -> ChannelBitsUseEmote | None:
        """
        Metadata pertaining to the emote, if applicable.

        Returns
        -------
        ChannelBitsUseEmote | None
            Emote metadata, or ``None`` if the fragment is not an emote.
        """
        emote = self._data['emote']
        return ChannelBitsUseEmote(emote) if emote is not None else None

    @property
    def cheermote(self) -> ChannelBitsUseCheermote | None:
        """
        Metadata pertaining to the Cheermote, if applicable.

        Returns
        -------
        ChannelBitsUseCheermote | None
            Cheermote metadata, or ``None`` if the fragment is not a Cheermote.
        """
        cheermote = self._data['cheermote']
        return ChannelBitsUseCheermote(cheermote) if cheermote is not None else None

    def to_dict(self) -> ChannelBitsUseFragmentDict:
        """
        Return a shallow copy of the underlying fragment dictionary.

        Returns
        -------
        ChannelBitsUseFragmentDict
            Copy of the fragment data.
        """
        return self._data.copy()


class ChannelBitsUseMessage:
    """
    Message and fragment data associated with a Bits usage event.

    Methods
    -------
    text
        Chat message in plain text, or an empty string if omitted.
    fragments
        Ordered list of chat message fragments.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelBitsUseMessageDict) -> None:
        self._data: ChannelBitsUseMessageDict = data

    @overload
    def __getitem__(self, key: Literal['text']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['fragments']) -> List[ChannelBitsUseFragmentDict]: ...

    def __getitem__(self, key: ChannelBitsUseMessageKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return f"ChannelBitsUseMessage(text={self.text!r}, fragments={self.fragments!r})"

    @property
    def text(self) -> str:
        """
        Chat message in plain text.

        Returns
        -------
        str
            Message text, or an empty string if no message was included.
        """
        return self._data['text']

    @property
    def fragments(self) -> List[ChannelBitsUseFragment]:
        """
        Ordered list of chat message fragments.

        Returns
        -------
        List[ChannelBitsUseFragment]
            Message fragments.
        """
        return [ChannelBitsUseFragment(f) for f in self._data['fragments']]

    def to_dict(self) -> ChannelBitsUseMessageDict:
        """
        Return a shallow copy of the underlying message dictionary.

        Returns
        -------
        ChannelBitsUseMessageDict
            Copy of the message data.
        """
        return self._data.copy()


class ChannelBitsUsePowerUpEmote:
    """
    Emote associated with a built-in Power-up reward.

    Methods
    -------
    id
        ID that uniquely identifies the emote.
    name
        Human-readable emote token.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelBitsUsePowerUpEmoteDict) -> None:
        self._data: ChannelBitsUsePowerUpEmoteDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['name']) -> str: ...

    def __getitem__(self, key: ChannelBitsUsePowerUpEmoteKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return f"ChannelBitsUsePowerUpEmote(id={self.id!r}, name={self.name!r})"

    @property
    def id(self) -> str:
        """
        ID that uniquely identifies this emote.

        Returns
        -------
        str
            Emote ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ChannelBitsUsePowerUpEmote):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def name(self) -> str:
        """
        Human-readable emote token.

        Returns
        -------
        str
            Emote name.
        """
        return self._data['name']

    def to_dict(self) -> ChannelBitsUsePowerUpEmoteDict:
        """
        Return a shallow copy of the underlying Power-up emote dictionary.

        Returns
        -------
        ChannelBitsUsePowerUpEmoteDict
            Copy of the Power-up emote data.
        """
        return self._data.copy()


class ChannelBitsUsePowerUp:
    """
    Details about a built-in Power-up used with Bits.

    Methods
    -------
    type
        Power-up type (``'message_effect'``, ``'celebration'``, or
        ``'gigantify_an_emote'``).
    emote
        Emote associated with the Power-up, if applicable.
    message_effect_id
        ID of the message effect, if applicable.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelBitsUsePowerUpDict) -> None:
        self._data: ChannelBitsUsePowerUpDict = data

    @overload
    def __getitem__(self, key: Literal['type']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['emote']) -> ChannelBitsUsePowerUpEmoteDict | None: ...

    @overload
    def __getitem__(self, key: Literal['message_effect_id']) -> str | None: ...

    def __getitem__(self, key: ChannelBitsUsePowerUpKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelBitsUsePowerUp(type={self.type!r}, "
            f"emote={self.emote!r}, "
            f"message_effect_id={self.message_effect_id!r})"
        )

    @property
    def type(self) -> str:
        """
        Power-up type.

        Returns
        -------
        str
            Power-up type (``'message_effect'``, ``'celebration'``, or
            ``'gigantify_an_emote'``).
        """
        return self._data['type']

    @property
    def emote(self) -> ChannelBitsUsePowerUpEmote | None:
        """
        Emote associated with the reward, if any.

        Returns
        -------
        ChannelBitsUsePowerUpEmote | None
            Power-up emote metadata, or ``None`` if not applicable.
        """
        emote = self._data['emote']
        return ChannelBitsUsePowerUpEmote(emote) if emote is not None else None

    @property
    def message_effect_id(self) -> str | None:
        """
        ID of the message effect, if any.

        Returns
        -------
        str | None
            Message effect ID, or ``None`` if not applicable.
        """
        return self._data['message_effect_id']

    def to_dict(self) -> ChannelBitsUsePowerUpDict:
        """
        Return a shallow copy of the underlying Power-up dictionary.

        Returns
        -------
        ChannelBitsUsePowerUpDict
            Copy of the Power-up data.
        """
        return self._data.copy()


class ChannelBitsUseCustomPowerUp:
    """
    Details about a Custom Power-up used with Bits.

    Methods
    -------
    title
        Title of the Custom Power-up.
    reward_id
        ID of the Custom Power-up.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelBitsUseCustomPowerUpDict) -> None:
        self._data: ChannelBitsUseCustomPowerUpDict = data

    @overload
    def __getitem__(self, key: Literal['title']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['reward_id']) -> str: ...

    def __getitem__(self, key: ChannelBitsUseCustomPowerUpKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return f"ChannelBitsUseCustomPowerUp(title={self.title!r}, reward_id={self.reward_id!r})"

    @property
    def title(self) -> str:
        """
        Title of the Custom Power-up.

        Returns
        -------
        str
            Custom Power-up title.
        """
        return self._data['title']

    @property
    def reward_id(self) -> str:
        """
        ID of the Custom Power-up.

        Returns
        -------
        str
            Custom Power-up reward ID.
        """
        return self._data['reward_id']

    def to_dict(self) -> ChannelBitsUseCustomPowerUpDict:
        """
        Return a shallow copy of the underlying Custom Power-up dictionary.

        Returns
        -------
        ChannelBitsUseCustomPowerUpDict
            Copy of the Custom Power-up data.
        """
        return self._data.copy()


class ChannelBitsUse:
    """
    Event payload raised whenever Bits are used on a channel.

    Methods
    -------
    broadcaster
        Broadcaster whose channel received the Bits usage.
    user
        User who redeemed the Bits.
    bits
        Number of Bits used.
    type
        Usage type (``'cheer'``, ``'power_up'``, or ``'custom_power_up'``).
    message
        User message and emote fragments.
    power_up
        Built-in Power-up details, if applicable.
    custom_power_up
        Custom Power-up details, if applicable.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelBitsUseDict) -> None:
        self._data: ChannelBitsUseDict = data

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['bits']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['type']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['message']) -> ChannelBitsUseMessageDict: ...

    @overload
    def __getitem__(self, key: Literal['power_up']) -> ChannelBitsUsePowerUpDict | None: ...

    @overload
    def __getitem__(self, key: Literal['custom_power_up']) -> ChannelBitsUseCustomPowerUpDict | None: ...

    def __getitem__(self, key: ChannelBitsUseKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelBitsUse(broadcaster={self.broadcaster!r}, "
            f"user={self.user!r}, "
            f"bits={self.bits!r}, "
            f"type={self.type!r}, "
            f"message={self.message!r}, "
            f"power_up={self.power_up!r}, "
            f"custom_power_up={self.custom_power_up!r})"
        )

    @property
    def broadcaster(self) -> User:
        """
        Channel where the Bits were used.

        Returns
        -------
        User
            Broadcaster identity.
        """
        return User(
            {
                'id': self._data['broadcaster_user_id'],
                'login': self._data['broadcaster_user_login'],
                'name': self._data['broadcaster_user_name'],
            }
        )

    @property
    def user(self) -> User:
        """
        User who redeemed the Bits.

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
    def bits(self) -> int:
        """
        Number of Bits used.

        Returns
        -------
        int
            Bits amount.
        """
        return self._data['bits']

    @property
    def type(self) -> str:
        """
        Type of Bits usage.

        Returns
        -------
        str
            Usage type (``'cheer'``, ``'power_up'``, or ``'custom_power_up'``).
        """
        return self._data['type']

    @property
    def message(self) -> ChannelBitsUseMessage:
        """
        User message and emote fragments for the Bits usage.

        Returns
        -------
        ChannelBitsUseMessage
            Message content and fragments.
        """
        return ChannelBitsUseMessage(self._data['message'])

    @property
    def power_up(self) -> ChannelBitsUsePowerUp | None:
        """
        Data about a built-in Power-up, if used.

        Returns
        -------
        ChannelBitsUsePowerUp | None
            Power-up details, or ``None`` if not a built-in Power-up.
        """
        power_up = self._data['power_up']
        return ChannelBitsUsePowerUp(power_up) if power_up is not None else None

    @property
    def custom_power_up(self) -> ChannelBitsUseCustomPowerUp | None:
        """
        Data about a Custom Power-up, if used.

        Returns
        -------
        ChannelBitsUseCustomPowerUp | None
            Custom Power-up details, or ``None`` if not a Custom Power-up.
        """
        custom_power_up = self._data['custom_power_up']
        return ChannelBitsUseCustomPowerUp(custom_power_up) if custom_power_up is not None else None

    def to_dict(self) -> ChannelBitsUseDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelBitsUseDict
            Copy of the event data.
        """
        return self._data.copy()


class ChannelCheer:
    """
    Event payload raised when a user cheers Bits on a channel.

    Methods
    -------
    is_anonymous
        Whether the user cheered anonymously.
    user
        User who cheered, or ``None`` when anonymous.
    broadcaster
        Broadcaster whose channel received the cheer.
    message
        Message sent with the cheer.
    bits
        Number of Bits cheered.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelCheerDict) -> None:
        self._data: ChannelCheerDict = data

    @overload
    def __getitem__(self, key: Literal['is_anonymous']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['user_id']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['user_login']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['user_name']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['message']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['bits']) -> int: ...

    def __getitem__(self, key: ChannelCheerKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelCheer(is_anonymous={self.is_anonymous!r}, "
            f"user={self.user!r}, "
            f"broadcaster={self.broadcaster!r}, "
            f"message={self.message!r}, "
            f"bits={self.bits!r})"
        )

    @property
    def is_anonymous(self) -> bool:
        """
        Whether the user cheered anonymously.

        Returns
        -------
        bool
            ``True`` if anonymous; otherwise ``False``.
        """
        return self._data['is_anonymous']

    @property
    def user(self) -> User:
        """
        User who cheered on the channel.

        Returns
        -------
        User
            Cheering user identity. Fields are empty strings when the cheer is
            anonymous (``is_anonymous`` is ``True``).
        """
        return User(
            {
                'id': self._data.get('user_id', '') or '',
                'login': self._data.get('user_login', '') or '',
                'name': self._data.get('user_name', '') or '',
            }
        )

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster whose channel received the cheer.

        Returns
        -------
        User
            Broadcaster identity.
        """
        return User(
            {
                'id': self._data['broadcaster_user_id'],
                'login': self._data['broadcaster_user_login'],
                'name': self._data['broadcaster_user_name'],
            }
        )

    @property
    def message(self) -> str:
        """
        Message sent with the cheer, including Cheermote text.

        Returns
        -------
        str
            Cheer message.
        """
        return self._data['message']

    @property
    def bits(self) -> int:
        """
        Number of Bits cheered.

        Returns
        -------
        int
            Bits amount.
        """
        return self._data['bits']

    def to_dict(self) -> ChannelCheerDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelCheerDict
            Copy of the event data.
        """
        return self._data.copy()


class ChannelCustomPowerUp:
    """
    Custom Power-up metadata at the time of redemption.

    Methods
    -------
    id
        Unique ID for the Custom Power-up.
    title
        User-viewable name of the Custom Power-up.
    bits
        Amount of Bits required for the Custom Power-up.
    prompt
        Creator-provided description for the Power-up.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelCustomPowerUpDict) -> None:
        self._data: ChannelCustomPowerUpDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['title']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['bits']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['prompt']) -> str: ...

    def __getitem__(self, key: ChannelCustomPowerUpKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelCustomPowerUp(id={self.id!r}, "
            f"title={self.title!r}, "
            f"bits={self.bits!r}, "
            f"prompt={self.prompt!r})"
        )

    @property
    def id(self) -> str:
        """
        Unique ID for this Custom Power-up.

        Returns
        -------
        str
            Custom Power-up ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ChannelCustomPowerUp):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def title(self) -> str:
        """
        User-viewable name of this Custom Power-up.

        Returns
        -------
        str
            Custom Power-up title.
        """
        return self._data['title']

    @property
    def bits(self) -> int:
        """
        Amount of Bits required for the Custom Power-up.

        Returns
        -------
        int
            Bits price.
        """
        return self._data['bits']

    @property
    def prompt(self) -> str:
        """
        Creator-provided description for this Power-up.

        Returns
        -------
        str
            Custom Power-up prompt.
        """
        return self._data['prompt']

    def to_dict(self) -> ChannelCustomPowerUpDict:
        """
        Return a shallow copy of the underlying Custom Power-up dictionary.

        Returns
        -------
        ChannelCustomPowerUpDict
            Copy of the Custom Power-up data.
        """
        return self._data.copy()


class ChannelCustomPowerUpRedemptionAdd:
    """
    Event payload raised when a Custom Power-up is redeemed on a channel.

    Methods
    -------
    id
        Redemption identifier.
    broadcaster
        Broadcaster whose channel received the redemption.
    user
        User who redeemed the Custom Power-up.
    user_input
        User input provided with the redemption.
    status
        Redemption status (``'fulfilled'``).
    custom_power_up
        Basic information about the redeemed Custom Power-up.
    redeemed_at
        UTC timestamp when the Custom Power-up was redeemed.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelCustomPowerUpRedemptionAddDict) -> None:
        self._data: ChannelCustomPowerUpRedemptionAddDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_input']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['status']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['custom_power_up']) -> ChannelCustomPowerUpDict: ...

    @overload
    def __getitem__(self, key: Literal['redeemed_at']) -> str: ...

    def __getitem__(self, key: ChannelCustomPowerUpRedemptionAddKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelCustomPowerUpRedemptionAdd(id={self.id!r}, "
            f"broadcaster={self.broadcaster!r}, "
            f"user={self.user!r}, "
            f"user_input={self.user_input!r}, "
            f"status={self.status!r}, "
            f"custom_power_up={self.custom_power_up!r}, "
            f"redeemed_at={self.redeemed_at!r})"
        )

    @property
    def id(self) -> str:
        """
        Redemption identifier.

        Returns
        -------
        str
            Redemption ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ChannelCustomPowerUpRedemptionAdd):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster whose channel received the redemption.

        Returns
        -------
        User
            Broadcaster identity.
        """
        return User(
            {
                'id': self._data['broadcaster_user_id'],
                'login': self._data['broadcaster_user_login'],
                'name': self._data['broadcaster_user_name'],
            }
        )

    @property
    def user(self) -> User:
        """
        User who redeemed the Custom Power-up.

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
        User input provided with the redemption, or an empty string.

        Returns
        -------
        str
            User input text.
        """
        return self._data['user_input']

    @property
    def status(self) -> str:
        """
        Redemption status.

        Returns
        -------
        str
            Status string (``'fulfilled'``).
        """
        return self._data['status']

    @property
    def custom_power_up(self) -> ChannelCustomPowerUp:
        """
        Basic information about the Custom Power-up that was redeemed.

        Returns
        -------
        ChannelCustomPowerUp
            Custom Power-up metadata.
        """
        return ChannelCustomPowerUp(self._data['custom_power_up'])

    @property
    def redeemed_at(self) -> datetime:
        """
        UTC timestamp when the Custom Power-up was redeemed.

        Returns
        -------
        datetime.datetime
            UTC-aware timestamp.
        """
        return parse_datetime(self._data['redeemed_at'])

    def to_dict(self) -> ChannelCustomPowerUpRedemptionAddDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelCustomPowerUpRedemptionAddDict
            Copy of the event data.
        """
        return self._data.copy()


class ChannelFollow:
    """
    Event payload raised when a channel receives a follow.

    Methods
    -------
    user
        User now following the channel.
    broadcaster
        Broadcaster whose channel was followed.
    followed_at
        UTC timestamp when the follow occurred.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelFollowDict) -> None:
        self._data: ChannelFollowDict = data

    @overload
    def __getitem__(self, key: Literal['user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['followed_at']) -> str: ...

    def __getitem__(self, key: ChannelFollowKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelFollow(user={self.user!r}, "
            f"broadcaster={self.broadcaster!r}, "
            f"followed_at={self.followed_at!r})"
        )

    @property
    def user(self) -> User:
        """
        User now following the specified channel.

        Returns
        -------
        User
            Follower identity.
        """
        return User(
            {
                'id': self._data['user_id'],
                'login': self._data['user_login'],
                'name': self._data['user_name'],
            }
        )

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster whose channel was followed.

        Returns
        -------
        User
            Broadcaster identity.
        """
        return User(
            {
                'id': self._data['broadcaster_user_id'],
                'login': self._data['broadcaster_user_login'],
                'name': self._data['broadcaster_user_name'],
            }
        )

    @property
    def followed_at(self) -> datetime:
        """
        UTC timestamp when the follow occurred.

        Returns
        -------
        datetime.datetime
            UTC-aware timestamp.
        """
        return parse_datetime(self._data['followed_at'])

    def to_dict(self) -> ChannelFollowDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelFollowDict
            Copy of the event data.
        """
        return self._data.copy()


class ChannelRaid:
    """
    Event payload raised when a broadcaster raids another broadcaster's channel.

    Methods
    -------
    from_broadcaster
        Broadcaster whose channel the raid came from.
    to_broadcaster
        Broadcaster that received the raid.
    viewers
        Number of viewers in the raid.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelRaidDict) -> None:
        self._data: ChannelRaidDict = data

    @overload
    def __getitem__(self, key: Literal['from_broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['from_broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['from_broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['to_broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['to_broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['to_broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['viewers']) -> int: ...

    def __getitem__(self, key: ChannelRaidKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelRaid(from_broadcaster={self.from_broadcaster!r}, "
            f"to_broadcaster={self.to_broadcaster!r}, "
            f"viewers={self.viewers!r})"
        )

    @property
    def from_broadcaster(self) -> User:
        """
        Broadcaster whose channel the raid came from.

        Returns
        -------
        User
            Raiding broadcaster identity.
        """
        return User(
            {
                'id': self._data['from_broadcaster_user_id'],
                'login': self._data['from_broadcaster_user_login'],
                'name': self._data['from_broadcaster_user_name'],
            }
        )

    @property
    def to_broadcaster(self) -> User:
        """
        Broadcaster that received the raid.

        Returns
        -------
        User
            Raided broadcaster identity.
        """
        return User(
            {
                'id': self._data['to_broadcaster_user_id'],
                'login': self._data['to_broadcaster_user_login'],
                'name': self._data['to_broadcaster_user_name'],
            }
        )

    @property
    def viewers(self) -> int:
        """
        Number of viewers in the raid.

        Returns
        -------
        int
            Viewer count.
        """
        return self._data['viewers']

    def to_dict(self) -> ChannelRaidDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelRaidDict
            Copy of the event data.
        """
        return self._data.copy()


class ChannelShoutoutCreate:
    """
    Event payload raised when a broadcaster sends a Shoutout.

    Methods
    -------
    broadcaster
        Broadcaster that sent the Shoutout.
    to_broadcaster
        Broadcaster that received the Shoutout.
    moderator
        Moderator or broadcaster that sent the Shoutout.
    viewer_count
        Number of viewers watching the broadcaster's stream at the time.
    started_at
        UTC timestamp when the Shoutout was sent.
    cooldown_ends_at
        UTC timestamp when the broadcaster may send another Shoutout.
    target_cooldown_ends_at
        UTC timestamp when the broadcaster may Shoutout the same target again.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelShoutoutCreateDict) -> None:
        self._data: ChannelShoutoutCreateDict = data

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['to_broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['to_broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['to_broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['moderator_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['moderator_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['moderator_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['viewer_count']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['started_at']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['cooldown_ends_at']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['target_cooldown_ends_at']) -> str: ...

    def __getitem__(self, key: ChannelShoutoutCreateKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelShoutoutCreate(broadcaster={self.broadcaster!r}, "
            f"to_broadcaster={self.to_broadcaster!r}, "
            f"moderator={self.moderator!r}, "
            f"viewer_count={self.viewer_count!r}, "
            f"started_at={self.started_at!r}, "
            f"cooldown_ends_at={self.cooldown_ends_at!r}, "
            f"target_cooldown_ends_at={self.target_cooldown_ends_at!r})"
        )

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster that sent the Shoutout.

        Returns
        -------
        User
            Sending broadcaster identity.
        """
        return User(
            {
                'id': self._data['broadcaster_user_id'],
                'login': self._data['broadcaster_user_login'],
                'name': self._data['broadcaster_user_name'],
            }
        )

    @property
    def to_broadcaster(self) -> User:
        """
        Broadcaster that received the Shoutout.

        Returns
        -------
        User
            Target broadcaster identity.
        """
        return User(
            {
                'id': self._data['to_broadcaster_user_id'],
                'login': self._data['to_broadcaster_user_login'],
                'name': self._data['to_broadcaster_user_name'],
            }
        )

    @property
    def moderator(self) -> User:
        """
        Moderator or broadcaster that sent the Shoutout.

        Returns
        -------
        User
            Moderator identity.
        """
        return User(
            {
                'id': self._data['moderator_user_id'],
                'login': self._data['moderator_user_login'],
                'name': self._data['moderator_user_name'],
            }
        )

    @property
    def viewer_count(self) -> int:
        """
        Number of users watching the broadcaster's stream at the time of the Shoutout.

        Returns
        -------
        int
            Viewer count.
        """
        return self._data['viewer_count']

    @property
    def started_at(self) -> datetime:
        """
        UTC timestamp when the moderator sent the Shoutout.

        Returns
        -------
        datetime.datetime
            UTC-aware timestamp.
        """
        return parse_datetime(self._data['started_at'])

    @property
    def cooldown_ends_at(self) -> datetime:
        """
        UTC timestamp when the broadcaster may send a Shoutout to a different broadcaster.

        Returns
        -------
        datetime.datetime
            UTC-aware cooldown end timestamp.
        """
        return parse_datetime(self._data['cooldown_ends_at'])

    @property
    def target_cooldown_ends_at(self) -> datetime:
        """
        UTC timestamp when the broadcaster may send another Shoutout to ``to_broadcaster``.

        Returns
        -------
        datetime.datetime
            UTC-aware target cooldown end timestamp.
        """
        return parse_datetime(self._data['target_cooldown_ends_at'])

    def to_dict(self) -> ChannelShoutoutCreateDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelShoutoutCreateDict
            Copy of the event data.
        """
        return self._data.copy()


class ChannelShoutoutReceive:
    """
    Event payload raised when a broadcaster receives a Shoutout.

    Methods
    -------
    broadcaster
        Broadcaster that received the Shoutout.
    from_broadcaster
        Broadcaster that sent the Shoutout.
    viewer_count
        Number of viewers watching ``from_broadcaster`` at the time.
    started_at
        UTC timestamp when the Shoutout was sent.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelShoutoutReceiveDict) -> None:
        self._data: ChannelShoutoutReceiveDict = data

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['from_broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['from_broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['from_broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['viewer_count']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['started_at']) -> str: ...

    def __getitem__(self, key: ChannelShoutoutReceiveKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelShoutoutReceive(broadcaster={self.broadcaster!r}, "
            f"from_broadcaster={self.from_broadcaster!r}, "
            f"viewer_count={self.viewer_count!r}, "
            f"started_at={self.started_at!r})"
        )

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster that received the Shoutout.

        Returns
        -------
        User
            Receiving broadcaster identity.
        """
        return User(
            {
                'id': self._data['broadcaster_user_id'],
                'login': self._data['broadcaster_user_login'],
                'name': self._data['broadcaster_user_name'],
            }
        )

    @property
    def from_broadcaster(self) -> User:
        """
        Broadcaster that sent the Shoutout.

        Returns
        -------
        User
            Sending broadcaster identity.
        """
        return User(
            {
                'id': self._data['from_broadcaster_user_id'],
                'login': self._data['from_broadcaster_user_login'],
                'name': self._data['from_broadcaster_user_name'],
            }
        )

    @property
    def viewer_count(self) -> int:
        """
        Number of users watching ``from_broadcaster``'s stream at the time of the Shoutout.

        Returns
        -------
        int
            Viewer count.
        """
        return self._data['viewer_count']

    @property
    def started_at(self) -> datetime:
        """
        UTC timestamp when the Shoutout was sent.

        Returns
        -------
        datetime.datetime
            UTC-aware timestamp.
        """
        return parse_datetime(self._data['started_at'])

    def to_dict(self) -> ChannelShoutoutReceiveDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelShoutoutReceiveDict
            Copy of the event data.
        """
        return self._data.copy()


class ChannelSubscribe:
    """
    Event payload raised when a user starts a new subscription to a channel.

    Methods
    -------
    user
        User who subscribed to the channel.
    broadcaster
        Broadcaster whose channel received the subscription.
    tier
        Subscription tier (``'1000'``, ``'2000'``, or ``'3000'``).
    is_gift
        Whether the subscription is a gift.
    is_free_trial
        Whether the notification is for the start of a free trial.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelSubscribeDict) -> None:
        self._data: ChannelSubscribeDict = data

    @overload
    def __getitem__(self, key: Literal['user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['tier']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['is_gift']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['is_free_trial']) -> bool: ...

    def __getitem__(self, key: ChannelSubscribeKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelSubscribe(user={self.user!r}, "
            f"broadcaster={self.broadcaster!r}, "
            f"tier={self.tier!r}, "
            f"is_gift={self.is_gift!r}, "
            f"is_free_trial={self.is_free_trial!r})"
        )

    @property
    def user(self) -> User:
        """
        User who subscribed to the specified channel.

        Returns
        -------
        User
            Subscriber identity.
        """
        return User(
            {
                'id': self._data['user_id'],
                'login': self._data['user_login'],
                'name': self._data['user_name'],
            }
        )

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster whose channel was subscribed to.

        Returns
        -------
        User
            Broadcaster identity.
        """
        return User(
            {
                'id': self._data['broadcaster_user_id'],
                'login': self._data['broadcaster_user_login'],
                'name': self._data['broadcaster_user_name'],
            }
        )

    @property
    def tier(self) -> str:
        """
        Tier of the subscription.

        Returns
        -------
        str
            Subscription tier (``'1000'``, ``'2000'``, or ``'3000'``).
        """
        return self._data['tier']

    @property
    def is_gift(self) -> bool:
        """
        Whether the subscription is a gift.

        Returns
        -------
        bool
            ``True`` if gifted; otherwise ``False``.
        """
        return self._data['is_gift']

    @property
    def is_free_trial(self) -> bool:
        """
        Whether the notification is for the start of a free trial.

        Returns
        -------
        bool
            ``True`` if for the start of a free trial; otherwise ``False``.
        """
        return self._data['is_free_trial']

    def to_dict(self) -> ChannelSubscribeDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelSubscribeDict
            Copy of the event data.
        """
        return self._data.copy()


class ChannelSubscriptionEnd:
    """
    Event payload raised when a subscription to a channel ends.

    Methods
    -------
    user
        User whose subscription ended.
    broadcaster
        Broadcaster whose channel the subscription ended on.
    tier
        Tier of the subscription that ended (``'1000'``, ``'2000'``, or ``'3000'``).
    is_gift
        Whether the subscription was a gift.
    is_free_trial
        Whether the subscription that ended was an unpaid free trial.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelSubscriptionEndDict) -> None:
        self._data: ChannelSubscriptionEndDict = data

    @overload
    def __getitem__(self, key: Literal['user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['tier']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['is_gift']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['is_free_trial']) -> bool: ...

    def __getitem__(self, key: ChannelSubscriptionEndKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelSubscriptionEnd(user={self.user!r}, "
            f"broadcaster={self.broadcaster!r}, "
            f"tier={self.tier!r}, "
            f"is_gift={self.is_gift!r}, "
            f"is_free_trial={self.is_free_trial!r})"
        )

    @property
    def user(self) -> User:
        """
        User whose subscription ended.

        Returns
        -------
        User
            Subscriber identity.
        """
        return User(
            {
                'id': self._data['user_id'],
                'login': self._data['user_login'],
                'name': self._data['user_name'],
            }
        )

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster whose channel the subscription belonged to.

        Returns
        -------
        User
            Broadcaster identity.
        """
        return User(
            {
                'id': self._data['broadcaster_user_id'],
                'login': self._data['broadcaster_user_login'],
                'name': self._data['broadcaster_user_name'],
            }
        )

    @property
    def tier(self) -> str:
        """
        Tier of the subscription that ended.

        Returns
        -------
        str
            Subscription tier (``'1000'``, ``'2000'``, or ``'3000'``).
        """
        return self._data['tier']

    @property
    def is_gift(self) -> bool:
        """
        Whether the subscription was a gift.

        Returns
        -------
        bool
            ``True`` if gifted; otherwise ``False``.
        """
        return self._data['is_gift']

    @property
    def is_free_trial(self) -> bool:
        """
        Whether the subscription that ended was a free trial the user never paid for.

        Returns
        -------
        bool
            ``True`` if the ended subscription was an unpaid free trial; otherwise ``False``.
        """
        return self._data['is_free_trial']

    def to_dict(self) -> ChannelSubscriptionEndDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelSubscriptionEndDict
            Copy of the event data.
        """
        return self._data.copy()


class ChannelSubscriptionGift:
    """
    Event payload raised when a user gives one or more gifted subscriptions.

    Methods
    -------
    user
        User who sent the gift, or ``None`` if anonymous.
    broadcaster
        Broadcaster whose channel received the gifted subscriptions.
    total
        Number of subscriptions in the gift.
    tier
        Tier of the gifted subscriptions (``'1000'``, ``'2000'``, or ``'3000'``).
    cumulative_total
        Total number of subscriptions gifted by this user in the channel, if
        available.
    is_anonymous
        Whether the subscription gift was anonymous.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelSubscriptionGiftDict) -> None:
        self._data: ChannelSubscriptionGiftDict = data

    @overload
    def __getitem__(self, key: Literal['user_id']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['user_login']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['user_name']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['total']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['tier']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['cumulative_total']) -> int | None: ...

    @overload
    def __getitem__(self, key: Literal['is_anonymous']) -> bool: ...

    def __getitem__(self, key: ChannelSubscriptionGiftKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelSubscriptionGift(user={self.user!r}, "
            f"broadcaster={self.broadcaster!r}, "
            f"total={self.total!r}, "
            f"tier={self.tier!r}, "
            f"cumulative_total={self.cumulative_total!r}, "
            f"is_anonymous={self.is_anonymous!r})"
        )

    @property
    def user(self) -> User:
        """
        User who sent the subscription gift.

        Returns
        -------
        User
            Gifter identity. Fields are empty strings when the gift is
            anonymous (``is_anonymous`` is ``True``).
        """
        return User(
            {
                'id': self._data.get('user_id', '') or '',
                'login': self._data.get('user_login', '') or '',
                'name': self._data.get('user_name', '') or '',
            }
        )

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster whose channel received the gifted subscriptions.

        Returns
        -------
        User
            Broadcaster identity.
        """
        return User(
            {
                'id': self._data['broadcaster_user_id'],
                'login': self._data['broadcaster_user_login'],
                'name': self._data['broadcaster_user_name'],
            }
        )

    @property
    def total(self) -> int:
        """
        Number of subscriptions in the subscription gift.

        Returns
        -------
        int
            Gifted subscription count.
        """
        return self._data['total']

    @property
    def tier(self) -> str:
        """
        Tier of subscriptions in the subscription gift.

        Returns
        -------
        str
            Subscription tier (``'1000'``, ``'2000'``, or ``'3000'``).
        """
        return self._data['tier']

    @property
    def cumulative_total(self) -> int | None:
        """
        Total number of subscriptions this user has gifted in the channel.

        Returns
        -------
        int | None
            Cumulative gift count, or ``None`` for anonymous gifts, broadcaster
            gifts, or when the gifter opted out of sharing.
        """
        return self._data['cumulative_total']

    @property
    def is_anonymous(self) -> bool:
        """
        Whether the subscription gift was anonymous.

        Returns
        -------
        bool
            ``True`` if anonymous; otherwise ``False``.
        """
        return self._data['is_anonymous']

    def to_dict(self) -> ChannelSubscriptionGiftDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelSubscriptionGiftDict
            Copy of the event data.
        """
        return self._data.copy()


class ChannelSubscriptionMessageEmote:
    """
    Emote position metadata within a resubscription chat message.

    Methods
    -------
    begin
        Zero-based UTF-8 byte offset where the emote starts.
    end
        Zero-based inclusive UTF-8 byte offset of the emote's last byte.
    id
        Emote ID.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelSubscriptionMessageEmoteDict) -> None:
        self._data: ChannelSubscriptionMessageEmoteDict = data

    @overload
    def __getitem__(self, key: Literal['begin']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['end']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    def __getitem__(self, key: ChannelSubscriptionMessageEmoteKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelSubscriptionMessageEmote(begin={self.begin!r}, "
            f"end={self.end!r}, "
            f"id={self.id!r})"
        )

    @property
    def begin(self) -> int:
        """
        Zero-based byte offset in the UTF-8 encoded message where the emote starts.

        Returns
        -------
        int
            Starting byte offset.
        """
        return self._data['begin']

    @property
    def end(self) -> int:
        """
        Zero-based inclusive byte offset of the emote's last byte in UTF-8 text.

        Returns
        -------
        int
            Inclusive ending byte offset.
        """
        return self._data['end']

    @property
    def id(self) -> str:
        """
        Emote ID.

        Returns
        -------
        str
            Emote ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ChannelSubscriptionMessageEmote):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    def to_dict(self) -> ChannelSubscriptionMessageEmoteDict:
        """
        Return a shallow copy of the underlying emote dictionary.

        Returns
        -------
        ChannelSubscriptionMessageEmoteDict
            Copy of the emote data.
        """
        return self._data.copy()


class ChannelSubscriptionMessageContent:
    """
    Resubscription chat message text and emote positions.

    Methods
    -------
    text
        Text of the resubscription chat message.
    emotes
        Emote positions within ``text``, or ``None`` if no emotes are present.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelSubscriptionMessageContentDict) -> None:
        self._data: ChannelSubscriptionMessageContentDict = data

    @overload
    def __getitem__(self, key: Literal['text']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['emotes']) -> List[ChannelSubscriptionMessageEmoteDict] | None: ...

    def __getitem__(self, key: ChannelSubscriptionMessageContentKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return f"ChannelSubscriptionMessageContent(text={self.text!r}, emotes={self.emotes!r})"

    @property
    def text(self) -> str:
        """
        Text of the resubscription chat message.

        Returns
        -------
        str
            Message text, or an empty string if no message was included.
        """
        return self._data['text']

    @property
    def emotes(self) -> List[ChannelSubscriptionMessageEmote] | None:
        """
        Emote IDs and byte offsets for emotes appearing in ``text``.

        Returns
        -------
        List[ChannelSubscriptionMessageEmote] | None
            List of emote positions, or ``None`` if the message contains no
            emotes.
        """
        emotes = self._data['emotes']
        return [ChannelSubscriptionMessageEmote(e) for e in emotes] if emotes is not None else None

    def to_dict(self) -> ChannelSubscriptionMessageContentDict:
        """
        Return a shallow copy of the underlying message dictionary.

        Returns
        -------
        ChannelSubscriptionMessageContentDict
            Copy of the message data.
        """
        return self._data.copy()


class ChannelSubscriptionMessage:
    """
    Event payload raised when a user shares a resubscription message in chat.

    Methods
    -------
    user
        User who sent the resubscription chat message.
    broadcaster
        Broadcaster whose channel received the resubscription message.
    tier
        Tier of the user's subscription (``'1000'``, ``'2000'``, or ``'3000'``).
    message
        Resubscription message and emote metadata.
    cumulative_months
        Total number of months the user has been subscribed.
    streak_months
        Consecutive months the current subscription has been active, if shared.
    duration_months
        Month duration of the subscription.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelSubscriptionMessageDict) -> None:
        self._data: ChannelSubscriptionMessageDict = data

    @overload
    def __getitem__(self, key: Literal['user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['tier']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['message']) -> ChannelSubscriptionMessageContentDict: ...

    @overload
    def __getitem__(self, key: Literal['cumulative_months']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['streak_months']) -> int | None: ...

    @overload
    def __getitem__(self, key: Literal['duration_months']) -> int: ...

    def __getitem__(self, key: ChannelSubscriptionMessageKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelSubscriptionMessage(user={self.user!r}, "
            f"broadcaster={self.broadcaster!r}, "
            f"tier={self.tier!r}, "
            f"message={self.message!r}, "
            f"cumulative_months={self.cumulative_months!r}, "
            f"streak_months={self.streak_months!r}, "
            f"duration_months={self.duration_months!r})"
        )

    @property
    def user(self) -> User:
        """
        User who sent the resubscription chat message.

        Returns
        -------
        User
            Subscriber identity.
        """
        return User(
            {
                'id': self._data['user_id'],
                'login': self._data['user_login'],
                'name': self._data['user_name'],
            }
        )

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster whose channel received the resubscription message.

        Returns
        -------
        User
            Broadcaster identity.
        """
        return User(
            {
                'id': self._data['broadcaster_user_id'],
                'login': self._data['broadcaster_user_login'],
                'name': self._data['broadcaster_user_name'],
            }
        )

    @property
    def tier(self) -> str:
        """
        Tier of the user's subscription.

        Returns
        -------
        str
            Subscription tier (``'1000'``, ``'2000'``, or ``'3000'``).
        """
        return self._data['tier']

    @property
    def message(self) -> ChannelSubscriptionMessageContent:
        """
        Resubscription message and emote metadata.

        Returns
        -------
        ChannelSubscriptionMessageContent
            Message content and emotes.
        """
        return ChannelSubscriptionMessageContent(self._data['message'])

    @property
    def cumulative_months(self) -> int:
        """
        Total number of months the user has been subscribed to the channel.

        Returns
        -------
        int
            Cumulative subscribed months.
        """
        return self._data['cumulative_months']

    @property
    def streak_months(self) -> int | None:
        """
        Number of consecutive months the user's current subscription has been active.

        Returns
        -------
        int | None
            Consecutive streak months, or ``None`` if the user opted out of
            sharing this information.
        """
        return self._data['streak_months']

    @property
    def duration_months(self) -> int:
        """
        Month duration of the subscription.

        Returns
        -------
        int
            Subscription duration in months.
        """
        return self._data['duration_months']

    def to_dict(self) -> ChannelSubscriptionMessageDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelSubscriptionMessageDict
            Copy of the event data.
        """
        return self._data.copy()


class ChannelUpdate:
    """
    Event payload raised when a channel's metadata or labels are updated.

    Methods
    -------
    broadcaster
        Broadcaster whose channel was updated.
    title
        Channel's stream title.
    language
        Channel's broadcast language code.
    category_id
        ID of the channel's category.
    category_name
        Name of the channel's category.
    content_classification_labels
        Content classification label IDs applied to the channel.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelUpdateDict) -> None:
        self._data: ChannelUpdateDict = data

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['title']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['language']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['category_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['category_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['content_classification_labels']) -> List[str]: ...

    def __getitem__(self, key: ChannelUpdateKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelUpdate(broadcaster={self.broadcaster!r}, "
            f"title={self.title!r}, "
            f"language={self.language!r}, "
            f"category_id={self.category_id!r}, "
            f"category_name={self.category_name!r}, "
            f"content_classification_labels={self.content_classification_labels!r})"
        )

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster whose channel was updated.

        Returns
        -------
        User
            Broadcaster identity.
        """
        return User(
            {
                'id': self._data['broadcaster_user_id'],
                'login': self._data['broadcaster_user_login'],
                'name': self._data['broadcaster_user_name'],
            }
        )

    @property
    def title(self) -> str:
        """
        Channel's stream title, or an empty string if unset.

        Returns
        -------
        str
            Stream title.
        """
        return self._data['title']

    @property
    def language(self) -> str:
        """
        Channel's lowercase broadcast language code, or an empty string if unset.

        Returns
        -------
        str
            Broadcast language code (for example, ``'en'`` or ``'asl'``).
        """
        return self._data['language']

    @property
    def category_id(self) -> str:
        """
        ID of the channel's category, or an empty string if unset.

        Returns
        -------
        str
            Category ID.
        """
        return self._data['category_id']

    @property
    def category_name(self) -> str:
        """
        Name of the channel's category, or an empty string if unset.

        Returns
        -------
        str
            Category name.
        """
        return self._data['category_name']

    @property
    def content_classification_labels(self) -> List[str]:
        """
        Content classification label IDs currently applied on the channel.

        Returns
        -------
        List[str]
            Content classification label IDs.
        """
        return self._data['content_classification_labels']

    def to_dict(self) -> ChannelUpdateDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelUpdateDict
            Copy of the event data.
        """
        return self._data.copy()


class ChannelVIPAdd:
    """
    Event payload raised when a VIP is added to a channel.

    Methods
    -------
    user
        User who was added as a VIP.
    broadcaster
        Broadcaster whose channel gained the VIP.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelVIPAddDict) -> None:
        self._data: ChannelVIPAddDict = data

    @overload
    def __getitem__(self, key: Literal['user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_name']) -> str: ...

    def __getitem__(self, key: ChannelVIPAddKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return f"ChannelVIPAdd(user={self.user!r}, broadcaster={self.broadcaster!r})"

    @property
    def user(self) -> User:
        """
        User who was added as a VIP.

        Returns
        -------
        User
            VIP user identity.
        """
        return User(
            {
                'id': self._data['user_id'],
                'login': self._data['user_login'],
                'name': self._data['user_name'],
            }
        )

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster whose channel gained the VIP.

        Returns
        -------
        User
            Broadcaster identity.
        """
        return User(
            {
                'id': self._data['broadcaster_user_id'],
                'login': self._data['broadcaster_user_login'],
                'name': self._data['broadcaster_user_name'],
            }
        )

    def to_dict(self) -> ChannelVIPAddDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelVIPAddDict
            Copy of the event data.
        """
        return self._data.copy()


class ChannelVIPRemove:
    """
    Event payload raised when a VIP is removed from a channel.

    Methods
    -------
    user
        User who was removed as a VIP.
    broadcaster
        Broadcaster whose channel lost the VIP.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelVIPRemoveDict) -> None:
        self._data: ChannelVIPRemoveDict = data

    @overload
    def __getitem__(self, key: Literal['user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_name']) -> str: ...

    def __getitem__(self, key: ChannelVIPRemoveKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return f"ChannelVIPRemove(user={self.user!r}, broadcaster={self.broadcaster!r})"

    @property
    def user(self) -> User:
        """
        User who was removed as a VIP.

        Returns
        -------
        User
            Former VIP user identity.
        """
        return User(
            {
                'id': self._data['user_id'],
                'login': self._data['user_login'],
                'name': self._data['user_name'],
            }
        )

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster whose channel lost the VIP.

        Returns
        -------
        User
            Broadcaster identity.
        """
        return User(
            {
                'id': self._data['broadcaster_user_id'],
                'login': self._data['broadcaster_user_login'],
                'name': self._data['broadcaster_user_name'],
            }
        )

    def to_dict(self) -> ChannelVIPRemoveDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelVIPRemoveDict
            Copy of the event data.
        """
        return self._data.copy()
