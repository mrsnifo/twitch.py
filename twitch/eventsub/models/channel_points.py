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

    from ...types.eventsub.channel_points import (
        AutomaticRewardDict,
        AutomaticRewardEmoteDict,
        AutomaticRewardEmoteKey,
        AutomaticRewardFragmentDict,
        AutomaticRewardFragmentEmoteDict,
        AutomaticRewardFragmentEmoteKey,
        AutomaticRewardFragmentKey,
        AutomaticRewardKey,
        AutomaticRewardMessageDict,
        AutomaticRewardMessageEmoteDict,
        AutomaticRewardMessageEmoteKey,
        AutomaticRewardMessageKey,
        AutomaticRewardMessageV2Dict,
        AutomaticRewardMessageV2Key,
        AutomaticRewardV2Dict,
        AutomaticRewardV2Key,
        ChannelPointsAutomaticRewardRedemptionAddDict,
        ChannelPointsAutomaticRewardRedemptionAddKey,
        ChannelPointsAutomaticRewardRedemptionAddV2Dict,
        ChannelPointsAutomaticRewardRedemptionAddV2Key,
        ChannelPointsCustomRewardAddDict,
        ChannelPointsCustomRewardAddKey,
        ChannelPointsCustomRewardRedemptionAddDict,
        ChannelPointsCustomRewardRedemptionAddKey,
        ChannelPointsCustomRewardRedemptionUpdateDict,
        ChannelPointsCustomRewardRedemptionUpdateKey,
        ChannelPointsCustomRewardRemoveDict,
        ChannelPointsCustomRewardRemoveKey,
        ChannelPointsCustomRewardUpdateDict,
        ChannelPointsCustomRewardUpdateKey,
        ChannelPointsGlobalCooldownDict,
        ChannelPointsGlobalCooldownKey,
        ChannelPointsRewardDict,
        ChannelPointsRewardImageDict,
        ChannelPointsRewardImageKey,
        ChannelPointsRewardKey,
        ChannelPointsStreamLimitDict,
        ChannelPointsStreamLimitKey,
    )

__all__ = (
    'AutomaticReward',
    'AutomaticRewardEmote',
    'AutomaticRewardFragment',
    'AutomaticRewardFragmentEmote',
    'AutomaticRewardMessage',
    'AutomaticRewardMessageEmote',
    'AutomaticRewardMessageV2',
    'AutomaticRewardV2',
    'ChannelPointsAutomaticRewardRedemptionAdd',
    'ChannelPointsAutomaticRewardRedemptionAddV2',
    'ChannelPointsCustomRewardAdd',
    'ChannelPointsCustomRewardRedemptionAdd',
    'ChannelPointsCustomRewardRedemptionUpdate',
    'ChannelPointsCustomRewardRemove',
    'ChannelPointsCustomRewardUpdate',
    'ChannelPointsGlobalCooldown',
    'ChannelPointsReward',
    'ChannelPointsRewardImage',
    'ChannelPointsStreamLimit',
)


class AutomaticRewardEmote:
    """
    Emote associated with an automatic Channel Points reward.

    Methods
    -------
    id
        Emote ID.
    name
        Human-readable emote token.
    """

    __slots__ = ('_data',)

    def __init__(self, data: AutomaticRewardEmoteDict) -> None:
        self._data: AutomaticRewardEmoteDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['name']) -> str: ...

    def __getitem__(self, key: AutomaticRewardEmoteKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return f"AutomaticRewardEmote(id={self.id!r}, name={self.name!r})"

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
        if not isinstance(other, AutomaticRewardEmote):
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

    def to_dict(self) -> AutomaticRewardEmoteDict:
        """
        Return a shallow copy of the underlying emote dictionary.

        Returns
        -------
        AutomaticRewardEmoteDict
            Copy of the emote data.
        """
        return self._data.copy()


class AutomaticReward:
    """
    Automatic Channel Points reward details (v1).

    Methods
    -------
    type
        Type of automatic reward or built-in Power-up.
    cost
        Reward's cost in Channel Points (``0`` for Bits Power-ups).
    unlocked_emote
        Emote unlocked for ``'random_sub_emote_unlock'``, if applicable.
    """

    __slots__ = ('_data',)

    def __init__(self, data: AutomaticRewardDict) -> None:
        self._data: AutomaticRewardDict = data

    @overload
    def __getitem__(self, key: Literal['type']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['cost']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['unlocked_emote']) -> AutomaticRewardEmoteDict | None: ...

    def __getitem__(self, key: AutomaticRewardKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"AutomaticReward(type={self.type!r}, "
            f"cost={self.cost!r}, "
            f"unlocked_emote={self.unlocked_emote!r})"
        )

    @property
    def type(self) -> str:
        """
        Type of automatic reward.

        Returns
        -------
        str
            Reward type.
        """
        return self._data['type']

    @property
    def cost(self) -> int:
        """
        Reward's cost in Channel Points.

        Returns
        -------
        int
            Channel Points cost (``0`` for Power-ups redeemed with Bits).
        """
        return self._data['cost']

    @property
    def unlocked_emote(self) -> AutomaticRewardEmote | None:
        """
        Emote unlocked by the viewer, if applicable.

        Returns
        -------
        AutomaticRewardEmote | None
            Unlocked emote for ``'random_sub_emote_unlock'``, or ``None``.
        """
        emote = self._data['unlocked_emote']
        return AutomaticRewardEmote(emote) if emote is not None else None

    def to_dict(self) -> AutomaticRewardDict:
        """
        Return a shallow copy of the underlying automatic reward dictionary.

        Returns
        -------
        AutomaticRewardDict
            Copy of the reward data.
        """
        return self._data.copy()


class AutomaticRewardMessageEmote:
    """
    Emote position metadata within an automatic reward message (v1).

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

    def __init__(self, data: AutomaticRewardMessageEmoteDict) -> None:
        self._data: AutomaticRewardMessageEmoteDict = data

    @overload
    def __getitem__(self, key: Literal['begin']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['end']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    def __getitem__(self, key: AutomaticRewardMessageEmoteKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"AutomaticRewardMessageEmote(begin={self.begin!r}, "
            f"end={self.end!r}, "
            f"id={self.id!r})"
        )

    @property
    def begin(self) -> int:
        """
        Zero-based UTF-8 byte offset where the emote starts.

        Returns
        -------
        int
            Starting byte offset.
        """
        return self._data['begin']

    @property
    def end(self) -> int:
        """
        Zero-based inclusive UTF-8 byte offset of the emote's last byte.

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
        if not isinstance(other, AutomaticRewardMessageEmote):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    def to_dict(self) -> AutomaticRewardMessageEmoteDict:
        """
        Return a shallow copy of the underlying emote dictionary.

        Returns
        -------
        AutomaticRewardMessageEmoteDict
            Copy of the emote data.
        """
        return self._data.copy()


class AutomaticRewardMessage:
    """
    User message and emote metadata for an automatic reward redemption (v1).

    Methods
    -------
    text
        Text of the chat message posted by the redemption.
    emotes
        Emote positions within ``text``, or ``None`` if no emotes are present.
    """

    __slots__ = ('_data',)

    def __init__(self, data: AutomaticRewardMessageDict) -> None:
        self._data: AutomaticRewardMessageDict = data

    @overload
    def __getitem__(self, key: Literal['text']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['emotes']) -> List[AutomaticRewardMessageEmoteDict] | None: ...

    def __getitem__(self, key: AutomaticRewardMessageKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return f"AutomaticRewardMessage(text={self.text!r}, emotes={self.emotes!r})"

    @property
    def text(self) -> str:
        """
        Text of the chat message that the redemption posted.

        Returns
        -------
        str
            Message text, or an empty string if no message was posted.
        """
        return self._data['text']

    @property
    def emotes(self) -> List[AutomaticRewardMessageEmote] | None:
        """
        Emote IDs and byte offsets for emotes appearing in ``text``.

        Returns
        -------
        List[AutomaticRewardMessageEmote] | None
            Emote positions, or ``None`` if no emotes or message were posted.
        """
        emotes = self._data['emotes']
        return [AutomaticRewardMessageEmote(e) for e in emotes] if emotes is not None else None

    def to_dict(self) -> AutomaticRewardMessageDict:
        """
        Return a shallow copy of the underlying message dictionary.

        Returns
        -------
        AutomaticRewardMessageDict
            Copy of the message data.
        """
        return self._data.copy()


class ChannelPointsAutomaticRewardRedemptionAdd:
    """
    Event payload raised when a viewer redeems an automatic reward (v1).

    Methods
    -------
    broadcaster
        Broadcaster whose channel received the redemption.
    user
        Redeeming user.
    id
        ID of the redemption.
    reward
        Automatic reward details.
    message
        Posted chat message and emote positions.
    user_input
        Message entered by the viewer, if any.
    redeemed_at
        UTC timestamp when the reward was redeemed.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelPointsAutomaticRewardRedemptionAddDict) -> None:
        self._data: ChannelPointsAutomaticRewardRedemptionAddDict = data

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
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['reward']) -> AutomaticRewardDict: ...

    @overload
    def __getitem__(self, key: Literal['message']) -> AutomaticRewardMessageDict: ...

    @overload
    def __getitem__(self, key: Literal['user_input']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['redeemed_at']) -> str: ...

    def __getitem__(self, key: ChannelPointsAutomaticRewardRedemptionAddKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelPointsAutomaticRewardRedemptionAdd(broadcaster={self.broadcaster!r}, "
            f"user={self.user!r}, "
            f"id={self.id!r}, "
            f"reward={self.reward!r}, "
            f"message={self.message!r}, "
            f"user_input={self.user_input!r}, "
            f"redeemed_at={self.redeemed_at!r})"
        )

    @property
    def broadcaster(self) -> User:
        """
        Channel where the reward was redeemed.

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
        Redeeming user.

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
    def id(self) -> str:
        """
        ID of the redemption.

        Returns
        -------
        str
            Redemption ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ChannelPointsAutomaticRewardRedemptionAdd):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def reward(self) -> AutomaticReward:
        """
        Automatic reward details.

        Returns
        -------
        AutomaticReward
            Reward information.
        """
        return AutomaticReward(self._data['reward'])

    @property
    def message(self) -> AutomaticRewardMessage:
        """
        User message and emote metadata for the redemption.

        Returns
        -------
        AutomaticRewardMessage
            Message content and emotes.
        """
        return AutomaticRewardMessage(self._data['message'])

    @property
    def user_input(self) -> str | None:
        """
        Message that the viewer entered when redeeming the reward, if any.

        Returns
        -------
        str | None
            Viewer input, or ``None`` if no message was entered.
        """
        return self._data['user_input']

    @property
    def redeemed_at(self) -> datetime:
        """
        UTC timestamp when the reward was redeemed.

        Returns
        -------
        datetime.datetime
            UTC-aware timestamp.
        """
        return parse_datetime(self._data['redeemed_at'])

    def to_dict(self) -> ChannelPointsAutomaticRewardRedemptionAddDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelPointsAutomaticRewardRedemptionAddDict
            Copy of the event data.
        """
        return self._data.copy()


class AutomaticRewardV2:
    """
    Automatic Channel Points reward details (v2).

    Methods
    -------
    type
        Type of automatic reward.
    channel_points
        Reward's cost in Channel Points.
    emote
        Emote associated with the reward, if applicable.
    """

    __slots__ = ('_data',)

    def __init__(self, data: AutomaticRewardV2Dict) -> None:
        self._data: AutomaticRewardV2Dict = data

    @overload
    def __getitem__(self, key: Literal['type']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['channel_points']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['emote']) -> AutomaticRewardEmoteDict | None: ...

    def __getitem__(self, key: AutomaticRewardV2Key) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"AutomaticRewardV2(type={self.type!r}, "
            f"channel_points={self.channel_points!r}, "
            f"emote={self.emote!r})"
        )

    @property
    def type(self) -> str:
        """
        Type of automatic reward.

        Returns
        -------
        str
            Reward type.
        """
        return self._data['type']

    @property
    def channel_points(self) -> int:
        """
        Reward's cost in Channel Points.

        Returns
        -------
        int
            Channel Points cost.
        """
        return self._data['channel_points']

    @property
    def emote(self) -> AutomaticRewardEmote | None:
        """
        Emote associated with the reward, if any.

        Returns
        -------
        AutomaticRewardEmote | None
            Emote metadata, or ``None``.
        """
        emote = self._data['emote']
        return AutomaticRewardEmote(emote) if emote is not None else None

    def to_dict(self) -> AutomaticRewardV2Dict:
        """
        Return a shallow copy of the underlying automatic reward dictionary.

        Returns
        -------
        AutomaticRewardV2Dict
            Copy of the reward data.
        """
        return self._data.copy()


class AutomaticRewardFragmentEmote:
    """
    Emote metadata within an automatic reward message fragment (v2).

    Methods
    -------
    id
        ID that uniquely identifies this emote.
    """

    __slots__ = ('_data',)

    def __init__(self, data: AutomaticRewardFragmentEmoteDict) -> None:
        self._data: AutomaticRewardFragmentEmoteDict = data

    def __getitem__(self, key: AutomaticRewardFragmentEmoteKey) -> str:
        return self._data[key]

    def __repr__(self) -> str:
        return f"AutomaticRewardFragmentEmote(id={self.id!r})"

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
        if not isinstance(other, AutomaticRewardFragmentEmote):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    def to_dict(self) -> AutomaticRewardFragmentEmoteDict:
        """
        Return a shallow copy of the underlying emote dictionary.

        Returns
        -------
        AutomaticRewardFragmentEmoteDict
            Copy of the emote data.
        """
        return self._data.copy()


class AutomaticRewardFragment:
    """
    Single fragment of an automatic reward message (v2).

    Methods
    -------
    text
        Message text in the fragment.
    type
        Fragment type (``'text'`` or ``'emote'``).
    emote
        Emote metadata if the fragment is an emote.
    """

    __slots__ = ('_data',)

    def __init__(self, data: AutomaticRewardFragmentDict) -> None:
        self._data: AutomaticRewardFragmentDict = data

    @overload
    def __getitem__(self, key: Literal['text']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['type']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['emote']) -> AutomaticRewardFragmentEmoteDict | None: ...

    def __getitem__(self, key: AutomaticRewardFragmentKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"AutomaticRewardFragment(text={self.text!r}, "
            f"type={self.type!r}, "
            f"emote={self.emote!r})"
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
            Fragment type (``'text'`` or ``'emote'``).
        """
        return self._data['type']

    @property
    def emote(self) -> AutomaticRewardFragmentEmote | None:
        """
        Metadata pertaining to the emote, if applicable.

        Returns
        -------
        AutomaticRewardFragmentEmote | None
            Emote metadata, or ``None`` if the fragment is not an emote.
        """
        emote = self._data['emote']
        return AutomaticRewardFragmentEmote(emote) if emote is not None else None

    def to_dict(self) -> AutomaticRewardFragmentDict:
        """
        Return a shallow copy of the underlying fragment dictionary.

        Returns
        -------
        AutomaticRewardFragmentDict
            Copy of the fragment data.
        """
        return self._data.copy()


class AutomaticRewardMessageV2:
    """
    User message and fragment data for an automatic reward redemption (v2).

    Methods
    -------
    text
        Chat message in plain text.
    fragments
        Ordered list of chat message fragments.
    """

    __slots__ = ('_data',)

    def __init__(self, data: AutomaticRewardMessageV2Dict) -> None:
        self._data: AutomaticRewardMessageV2Dict = data

    @overload
    def __getitem__(self, key: Literal['text']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['fragments']) -> List[AutomaticRewardFragmentDict]: ...

    def __getitem__(self, key: AutomaticRewardMessageV2Key) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return f"AutomaticRewardMessageV2(text={self.text!r}, fragments={self.fragments!r})"

    @property
    def text(self) -> str:
        """
        Chat message in plain text.

        Returns
        -------
        str
            Plain-text message.
        """
        return self._data['text']

    @property
    def fragments(self) -> List[AutomaticRewardFragment]:
        """
        Ordered list of chat message fragments.

        Returns
        -------
        List[AutomaticRewardFragment]
            Message fragments.
        """
        return [AutomaticRewardFragment(f) for f in self._data['fragments']]

    def to_dict(self) -> AutomaticRewardMessageV2Dict:
        """
        Return a shallow copy of the underlying message dictionary.

        Returns
        -------
        AutomaticRewardMessageV2Dict
            Copy of the message data.
        """
        return self._data.copy()


class ChannelPointsAutomaticRewardRedemptionAddV2:
    """
    Event payload raised when a viewer redeems an automatic reward (v2).

    Methods
    -------
    broadcaster
        Broadcaster whose channel received the redemption.
    user
        Redeeming user.
    id
        ID of the redemption.
    reward
        Automatic reward details.
    message
        User message and fragments, or ``None`` for emote unlocks or AutoMod holds.
    redeemed_at
        UTC timestamp when the reward was redeemed.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelPointsAutomaticRewardRedemptionAddV2Dict) -> None:
        self._data: ChannelPointsAutomaticRewardRedemptionAddV2Dict = data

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
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['reward']) -> AutomaticRewardV2Dict: ...

    @overload
    def __getitem__(self, key: Literal['message']) -> AutomaticRewardMessageV2Dict | None: ...

    @overload
    def __getitem__(self, key: Literal['redeemed_at']) -> str: ...

    def __getitem__(self, key: ChannelPointsAutomaticRewardRedemptionAddV2Key) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelPointsAutomaticRewardRedemptionAddV2(broadcaster={self.broadcaster!r}, "
            f"user={self.user!r}, "
            f"id={self.id!r}, "
            f"reward={self.reward!r}, "
            f"message={self.message!r}, "
            f"redeemed_at={self.redeemed_at!r})"
        )

    @property
    def broadcaster(self) -> User:
        """
        Channel where the reward was redeemed.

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
        Redeeming user.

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
    def id(self) -> str:
        """
        ID of the redemption.

        Returns
        -------
        str
            Redemption ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ChannelPointsAutomaticRewardRedemptionAddV2):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def reward(self) -> AutomaticRewardV2:
        """
        Automatic reward details.

        Returns
        -------
        AutomaticRewardV2
            Reward information.
        """
        return AutomaticRewardV2(self._data['reward'])

    @property
    def message(self) -> AutomaticRewardMessageV2 | None:
        """
        User message and fragments for the redemption, if any.

        Returns
        -------
        AutomaticRewardMessageV2 | None
            Message content, or ``None`` for emote unlock rewards or when held
            by AutoMod.
        """
        message = self._data['message']
        return AutomaticRewardMessageV2(message) if message is not None else None

    @property
    def redeemed_at(self) -> datetime:
        """
        UTC timestamp when the reward was redeemed.

        Returns
        -------
        datetime.datetime
            UTC-aware timestamp.
        """
        return parse_datetime(self._data['redeemed_at'])

    def to_dict(self) -> ChannelPointsAutomaticRewardRedemptionAddV2Dict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelPointsAutomaticRewardRedemptionAddV2Dict
            Copy of the event data.
        """
        return self._data.copy()


class ChannelPointsReward:
    """
    Basic information about a custom Channel Points reward at redemption time.

    Methods
    -------
    id
        Reward identifier.
    title
        Reward name.
    cost
        Reward cost in Channel Points.
    prompt
        Reward description.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelPointsRewardDict) -> None:
        self._data: ChannelPointsRewardDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['title']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['cost']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['prompt']) -> str: ...

    def __getitem__(self, key: ChannelPointsRewardKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelPointsReward(id={self.id!r}, "
            f"title={self.title!r}, "
            f"cost={self.cost!r}, "
            f"prompt={self.prompt!r})"
        )

    @property
    def id(self) -> str:
        """
        Reward identifier.

        Returns
        -------
        str
            Reward ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ChannelPointsReward):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def title(self) -> str:
        """
        Reward name.

        Returns
        -------
        str
            Reward title.
        """
        return self._data['title']

    @property
    def cost(self) -> int:
        """
        Reward cost.

        Returns
        -------
        int
            Channel Points cost.
        """
        return self._data['cost']

    @property
    def prompt(self) -> str:
        """
        Reward description.

        Returns
        -------
        str
            Reward prompt.
        """
        return self._data['prompt']

    def to_dict(self) -> ChannelPointsRewardDict:
        """
        Return a shallow copy of the underlying reward dictionary.

        Returns
        -------
        ChannelPointsRewardDict
            Copy of the reward data.
        """
        return self._data.copy()


class ChannelPointsCustomRewardRedemptionAdd:
    """
    Event payload raised when a user redeems a custom Channel Points reward.

    Methods
    -------
    id
        Redemption identifier.
    broadcaster
        Broadcaster whose channel received the redemption.
    user
        User who redeemed the reward.
    user_input
        User input provided, or an empty string.
    status
        Redemption status (``'unknown'``, ``'unfulfilled'``, ``'fulfilled'``,
        or ``'canceled'``).
    reward
        Basic information about the redeemed reward.
    redeemed_at
        UTC timestamp when the reward was redeemed.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelPointsCustomRewardRedemptionAddDict) -> None:
        self._data: ChannelPointsCustomRewardRedemptionAddDict = data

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
    def __getitem__(self, key: Literal['reward']) -> ChannelPointsRewardDict: ...

    @overload
    def __getitem__(self, key: Literal['redeemed_at']) -> str: ...

    def __getitem__(self, key: ChannelPointsCustomRewardRedemptionAddKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelPointsCustomRewardRedemptionAdd(id={self.id!r}, "
            f"broadcaster={self.broadcaster!r}, "
            f"user={self.user!r}, "
            f"user_input={self.user_input!r}, "
            f"status={self.status!r}, "
            f"reward={self.reward!r}, "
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
        if not isinstance(other, ChannelPointsCustomRewardRedemptionAdd):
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
        User input provided, or an empty string if not provided.

        Returns
        -------
        str
            User input text.
        """
        return self._data['user_input']

    @property
    def status(self) -> str:
        """
        Redemption's status.

        Returns
        -------
        str
            Status string (``'unknown'``, ``'unfulfilled'``, ``'fulfilled'``,
            or ``'canceled'``).
        """
        return self._data['status']

    @property
    def reward(self) -> ChannelPointsReward:
        """
        Basic information about the reward that was redeemed.

        Returns
        -------
        ChannelPointsReward
            Reward details.
        """
        return ChannelPointsReward(self._data['reward'])

    @property
    def redeemed_at(self) -> datetime:
        """
        UTC timestamp when the reward was redeemed.

        Returns
        -------
        datetime.datetime
            UTC-aware timestamp.
        """
        return parse_datetime(self._data['redeemed_at'])

    def to_dict(self) -> ChannelPointsCustomRewardRedemptionAddDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelPointsCustomRewardRedemptionAddDict
            Copy of the event data.
        """
        return self._data.copy()


class ChannelPointsCustomRewardRedemptionUpdate:
    """
    Event payload raised when a custom reward redemption's status changes.

    Methods
    -------
    id
        Redemption identifier.
    broadcaster
        Broadcaster whose channel received the redemption update.
    user
        User who redeemed the reward.
    user_input
        User input provided, or an empty string.
    status
        Updated redemption status (``'fulfilled'`` or ``'canceled'``).
    reward
        Basic information about the redeemed reward.
    redeemed_at
        UTC timestamp when the reward was redeemed.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelPointsCustomRewardRedemptionUpdateDict) -> None:
        self._data: ChannelPointsCustomRewardRedemptionUpdateDict = data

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
    def __getitem__(self, key: Literal['reward']) -> ChannelPointsRewardDict: ...

    @overload
    def __getitem__(self, key: Literal['redeemed_at']) -> str: ...

    def __getitem__(self, key: ChannelPointsCustomRewardRedemptionUpdateKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelPointsCustomRewardRedemptionUpdate(id={self.id!r}, "
            f"broadcaster={self.broadcaster!r}, "
            f"user={self.user!r}, "
            f"user_input={self.user_input!r}, "
            f"status={self.status!r}, "
            f"reward={self.reward!r}, "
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
        if not isinstance(other, ChannelPointsCustomRewardRedemptionUpdate):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster whose channel received the redemption update.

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
        User input provided, or an empty string if not provided.

        Returns
        -------
        str
            User input text.
        """
        return self._data['user_input']

    @property
    def status(self) -> str:
        """
        Updated redemption status.

        Returns
        -------
        str
            Status string (``'fulfilled'`` or ``'canceled'``).
        """
        return self._data['status']

    @property
    def reward(self) -> ChannelPointsReward:
        """
        Basic information about the reward that was redeemed.

        Returns
        -------
        ChannelPointsReward
            Reward details.
        """
        return ChannelPointsReward(self._data['reward'])

    @property
    def redeemed_at(self) -> datetime:
        """
        UTC timestamp when the reward was redeemed.

        Returns
        -------
        datetime.datetime
            UTC-aware timestamp.
        """
        return parse_datetime(self._data['redeemed_at'])

    def to_dict(self) -> ChannelPointsCustomRewardRedemptionUpdateDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelPointsCustomRewardRedemptionUpdateDict
            Copy of the event data.
        """
        return self._data.copy()


class ChannelPointsStreamLimit:
    """
    Per-stream or per-user-per-stream limit setting for a custom reward.

    Methods
    -------
    is_enabled
        Whether the limit is enabled.
    value
        Maximum redemptions allowed.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelPointsStreamLimitDict) -> None:
        self._data: ChannelPointsStreamLimitDict = data

    @overload
    def __getitem__(self, key: Literal['is_enabled']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['value']) -> int: ...

    def __getitem__(self, key: ChannelPointsStreamLimitKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return f"ChannelPointsStreamLimit(is_enabled={self.is_enabled!r}, value={self.value!r})"

    @property
    def is_enabled(self) -> bool:
        """
        Whether the limit setting is enabled.

        Returns
        -------
        bool
            ``True`` if enabled; otherwise ``False``.
        """
        return self._data['is_enabled']

    @property
    def value(self) -> int:
        """
        Maximum number of redemptions allowed.

        Returns
        -------
        int
            Maximum redemption limit.
        """
        return self._data['value']

    def to_dict(self) -> ChannelPointsStreamLimitDict:
        """
        Return a shallow copy of the underlying stream limit dictionary.

        Returns
        -------
        ChannelPointsStreamLimitDict
            Copy of the stream limit data.
        """
        return self._data.copy()


class ChannelPointsRewardImage:
    """
    Set of 1x, 2x, and 4x image URLs for a custom Channel Points reward.

    Methods
    -------
    url_1x
        URL for the image at 1x size.
    url_2x
        URL for the image at 2x size.
    url_4x
        URL for the image at 4x size.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelPointsRewardImageDict) -> None:
        self._data: ChannelPointsRewardImageDict = data

    @overload
    def __getitem__(self, key: Literal['url_1x']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['url_2x']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['url_4x']) -> str: ...

    def __getitem__(self, key: ChannelPointsRewardImageKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelPointsRewardImage(url_1x={self.url_1x!r}, "
            f"url_2x={self.url_2x!r}, "
            f"url_4x={self.url_4x!r})"
        )

    @property
    def url_1x(self) -> str:
        """
        URL for the image at 1x size.

        Returns
        -------
        str
            1x image URL.
        """
        return self._data['url_1x']

    @property
    def url_2x(self) -> str:
        """
        URL for the image at 2x size.

        Returns
        -------
        str
            2x image URL.
        """
        return self._data['url_2x']

    @property
    def url_4x(self) -> str:
        """
        URL for the image at 4x size.

        Returns
        -------
        str
            4x image URL.
        """
        return self._data['url_4x']

    def to_dict(self) -> ChannelPointsRewardImageDict:
        """
        Return a shallow copy of the underlying image dictionary.

        Returns
        -------
        ChannelPointsRewardImageDict
            Copy of the image data.
        """
        return self._data.copy()


class ChannelPointsGlobalCooldown:
    """
    Global cooldown setting for a custom Channel Points reward.

    Methods
    -------
    is_enabled
        Whether the global cooldown is enabled.
    seconds
        Cooldown duration in seconds.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelPointsGlobalCooldownDict) -> None:
        self._data: ChannelPointsGlobalCooldownDict = data

    @overload
    def __getitem__(self, key: Literal['is_enabled']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['seconds']) -> int: ...

    def __getitem__(self, key: ChannelPointsGlobalCooldownKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return f"ChannelPointsGlobalCooldown(is_enabled={self.is_enabled!r}, seconds={self.seconds!r})"

    @property
    def is_enabled(self) -> bool:
        """
        Whether the global cooldown setting is enabled.

        Returns
        -------
        bool
            ``True`` if enabled; otherwise ``False``.
        """
        return self._data['is_enabled']

    @property
    def seconds(self) -> int:
        """
        Cooldown duration in seconds.

        Returns
        -------
        int
            Cooldown in seconds.
        """
        return self._data['seconds']

    def to_dict(self) -> ChannelPointsGlobalCooldownDict:
        """
        Return a shallow copy of the underlying global cooldown dictionary.

        Returns
        -------
        ChannelPointsGlobalCooldownDict
            Copy of the global cooldown data.
        """
        return self._data.copy()


class ChannelPointsCustomRewardAdd:
    """
    Event payload raised when a custom Channel Points reward is created.

    Methods
    -------
    id
        Reward identifier.
    broadcaster
        Broadcaster who owns the reward.
    is_enabled
        Whether the reward is currently enabled.
    is_paused
        Whether the reward is currently paused.
    is_in_stock
        Whether the reward is currently in stock.
    title
        Reward title.
    cost
        Reward cost in Channel Points.
    prompt
        Reward description.
    is_user_input_required
        Whether viewers must enter text when redeeming.
    should_redemptions_skip_request_queue
        Whether redemptions skip the request queue and are immediately fulfilled.
    max_per_stream
        Maximum redemptions per stream setting.
    max_per_user_per_stream
        Maximum redemptions per user per stream setting.
    background_color
        Custom background hex color, or an empty string.
    image
        Custom reward image URLs, if uploaded.
    default_image
        Default reward image URLs.
    global_cooldown
        Global cooldown setting.
    cooldown_expires_at
        UTC timestamp when the cooldown expires, if on cooldown.
    redemptions_redeemed_current_stream
        Number of redemptions in the current live stream, if applicable.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelPointsCustomRewardAddDict) -> None:
        self._data: ChannelPointsCustomRewardAddDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['is_enabled']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['is_paused']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['is_in_stock']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['title']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['cost']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['prompt']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['is_user_input_required']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['should_redemptions_skip_request_queue']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['max_per_stream']) -> ChannelPointsStreamLimitDict: ...

    @overload
    def __getitem__(self, key: Literal['max_per_user_per_stream']) -> ChannelPointsStreamLimitDict: ...

    @overload
    def __getitem__(self, key: Literal['background_color']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['image']) -> ChannelPointsRewardImageDict | None: ...

    @overload
    def __getitem__(self, key: Literal['default_image']) -> ChannelPointsRewardImageDict: ...

    @overload
    def __getitem__(self, key: Literal['global_cooldown']) -> ChannelPointsGlobalCooldownDict: ...

    @overload
    def __getitem__(self, key: Literal['cooldown_expires_at']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['redemptions_redeemed_current_stream']) -> int | None: ...

    def __getitem__(self, key: ChannelPointsCustomRewardAddKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelPointsCustomRewardAdd(id={self.id!r}, "
            f"broadcaster={self.broadcaster!r}, "
            f"is_enabled={self.is_enabled!r}, "
            f"is_paused={self.is_paused!r}, "
            f"is_in_stock={self.is_in_stock!r}, "
            f"title={self.title!r}, "
            f"cost={self.cost!r}, "
            f"prompt={self.prompt!r}, "
            f"is_user_input_required={self.is_user_input_required!r}, "
            f"should_redemptions_skip_request_queue={self.should_redemptions_skip_request_queue!r}, "
            f"max_per_stream={self.max_per_stream!r}, "
            f"max_per_user_per_stream={self.max_per_user_per_stream!r}, "
            f"background_color={self.background_color!r}, "
            f"image={self.image!r}, "
            f"default_image={self.default_image!r}, "
            f"global_cooldown={self.global_cooldown!r}, "
            f"cooldown_expires_at={self.cooldown_expires_at!r}, "
            f"redemptions_redeemed_current_stream={self.redemptions_redeemed_current_stream!r})"
        )

    @property
    def id(self) -> str:
        """
        Reward identifier.

        Returns
        -------
        str
            Reward ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ChannelPointsCustomRewardAdd):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster who owns the reward.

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
    def is_enabled(self) -> bool:
        """
        Whether the reward is currently enabled.

        Returns
        -------
        bool
            ``True`` if enabled; ``False`` if hidden from viewers.
        """
        return self._data['is_enabled']

    @property
    def is_paused(self) -> bool:
        """
        Whether the reward is currently paused.

        Returns
        -------
        bool
            ``True`` if paused; otherwise ``False``.
        """
        return self._data['is_paused']

    @property
    def is_in_stock(self) -> bool:
        """
        Whether the reward is currently in stock.

        Returns
        -------
        bool
            ``True`` if in stock; otherwise ``False``.
        """
        return self._data['is_in_stock']

    @property
    def title(self) -> str:
        """
        Reward title.

        Returns
        -------
        str
            Reward title.
        """
        return self._data['title']

    @property
    def cost(self) -> int:
        """
        Reward cost.

        Returns
        -------
        int
            Channel Points cost.
        """
        return self._data['cost']

    @property
    def prompt(self) -> str:
        """
        Reward description.

        Returns
        -------
        str
            Reward prompt.
        """
        return self._data['prompt']

    @property
    def is_user_input_required(self) -> bool:
        """
        Whether the viewer needs to enter information when redeeming.

        Returns
        -------
        bool
            ``True`` if user input is required; otherwise ``False``.
        """
        return self._data['is_user_input_required']

    @property
    def should_redemptions_skip_request_queue(self) -> bool:
        """
        Whether redemptions are immediately set to ``'fulfilled'``.

        Returns
        -------
        bool
            ``True`` if redemptions skip the request queue; otherwise ``False``.
        """
        return self._data['should_redemptions_skip_request_queue']

    @property
    def max_per_stream(self) -> ChannelPointsStreamLimit:
        """
        Whether a maximum per stream is enabled and what the maximum is.

        Returns
        -------
        ChannelPointsStreamLimit
            Per-stream redemption limit.
        """
        return ChannelPointsStreamLimit(self._data['max_per_stream'])

    @property
    def max_per_user_per_stream(self) -> ChannelPointsStreamLimit:
        """
        Whether a maximum per user per stream is enabled and what the maximum is.

        Returns
        -------
        ChannelPointsStreamLimit
            Per-user-per-stream redemption limit.
        """
        return ChannelPointsStreamLimit(self._data['max_per_user_per_stream'])

    @property
    def background_color(self) -> str:
        """
        Custom background hex color for the reward, or an empty string.

        Returns
        -------
        str
            Hex color string (for example, ``'#FA1ED2'``), or ``''``.
        """
        return self._data['background_color']

    @property
    def image(self) -> ChannelPointsRewardImage | None:
        """
        Set of custom 1x, 2x, and 4x images for the reward, if uploaded.

        Returns
        -------
        ChannelPointsRewardImage | None
            Custom image URLs, or ``None``.
        """
        image = self._data['image']
        return ChannelPointsRewardImage(image) if image is not None else None

    @property
    def default_image(self) -> ChannelPointsRewardImage:
        """
        Set of default 1x, 2x, and 4x images for the reward.

        Returns
        -------
        ChannelPointsRewardImage
            Default image URLs.
        """
        return ChannelPointsRewardImage(self._data['default_image'])

    @property
    def global_cooldown(self) -> ChannelPointsGlobalCooldown:
        """
        Whether a global cooldown is enabled and its duration in seconds.

        Returns
        -------
        ChannelPointsGlobalCooldown
            Global cooldown configuration.
        """
        return ChannelPointsGlobalCooldown(self._data['global_cooldown'])

    @property
    def cooldown_expires_at(self) -> datetime | None:
        """
        UTC timestamp of the cooldown expiration, or ``None`` if not on cooldown.

        Returns
        -------
        datetime.datetime | None
            UTC-aware expiration timestamp, or ``None``.
        """
        expires_at = self._data['cooldown_expires_at']
        return parse_datetime(expires_at) if expires_at is not None else None

    @property
    def redemptions_redeemed_current_stream(self) -> int | None:
        """
        Number of redemptions redeemed during the current live stream.

        Returns
        -------
        int | None
            Current stream redemption count, or ``None`` if the stream is
            offline or ``max_per_stream`` is disabled.
        """
        return self._data['redemptions_redeemed_current_stream']

    def to_dict(self) -> ChannelPointsCustomRewardAddDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelPointsCustomRewardAddDict
            Copy of the event data.
        """
        return self._data.copy()


class ChannelPointsCustomRewardRemove:
    """
    Event payload raised when a custom Channel Points reward is removed.

    Methods
    -------
    id
        Reward identifier.
    broadcaster
        Broadcaster who owns the reward.
    is_enabled
        Whether the reward is currently enabled.
    is_paused
        Whether the reward is currently paused.
    is_in_stock
        Whether the reward is currently in stock.
    title
        Reward title.
    cost
        Reward cost in Channel Points.
    prompt
        Reward description.
    is_user_input_required
        Whether viewers must enter text when redeeming.
    should_redemptions_skip_request_queue
        Whether redemptions skip the request queue and are immediately fulfilled.
    max_per_stream
        Maximum redemptions per stream setting.
    max_per_user_per_stream
        Maximum redemptions per user per stream setting.
    background_color
        Custom background hex color, or an empty string.
    image
        Custom reward image URLs, if uploaded.
    default_image
        Default reward image URLs.
    global_cooldown
        Global cooldown setting.
    cooldown_expires_at
        UTC timestamp when the cooldown expires, if on cooldown.
    redemptions_redeemed_current_stream
        Number of redemptions in the current live stream, if applicable.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelPointsCustomRewardRemoveDict) -> None:
        self._data: ChannelPointsCustomRewardRemoveDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['is_enabled']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['is_paused']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['is_in_stock']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['title']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['cost']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['prompt']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['is_user_input_required']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['should_redemptions_skip_request_queue']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['max_per_stream']) -> ChannelPointsStreamLimitDict: ...

    @overload
    def __getitem__(self, key: Literal['max_per_user_per_stream']) -> ChannelPointsStreamLimitDict: ...

    @overload
    def __getitem__(self, key: Literal['background_color']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['image']) -> ChannelPointsRewardImageDict | None: ...

    @overload
    def __getitem__(self, key: Literal['default_image']) -> ChannelPointsRewardImageDict: ...

    @overload
    def __getitem__(self, key: Literal['global_cooldown']) -> ChannelPointsGlobalCooldownDict: ...

    @overload
    def __getitem__(self, key: Literal['cooldown_expires_at']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['redemptions_redeemed_current_stream']) -> int | None: ...

    def __getitem__(self, key: ChannelPointsCustomRewardRemoveKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelPointsCustomRewardRemove(id={self.id!r}, "
            f"broadcaster={self.broadcaster!r}, "
            f"is_enabled={self.is_enabled!r}, "
            f"is_paused={self.is_paused!r}, "
            f"is_in_stock={self.is_in_stock!r}, "
            f"title={self.title!r}, "
            f"cost={self.cost!r}, "
            f"prompt={self.prompt!r}, "
            f"is_user_input_required={self.is_user_input_required!r}, "
            f"should_redemptions_skip_request_queue={self.should_redemptions_skip_request_queue!r}, "
            f"max_per_stream={self.max_per_stream!r}, "
            f"max_per_user_per_stream={self.max_per_user_per_stream!r}, "
            f"background_color={self.background_color!r}, "
            f"image={self.image!r}, "
            f"default_image={self.default_image!r}, "
            f"global_cooldown={self.global_cooldown!r}, "
            f"cooldown_expires_at={self.cooldown_expires_at!r}, "
            f"redemptions_redeemed_current_stream={self.redemptions_redeemed_current_stream!r})"
        )

    @property
    def id(self) -> str:
        """
        Reward identifier.

        Returns
        -------
        str
            Reward ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ChannelPointsCustomRewardRemove):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster who owns the reward.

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
    def is_enabled(self) -> bool:
        """
        Whether the reward is currently enabled.

        Returns
        -------
        bool
            ``True`` if enabled; ``False`` if hidden from viewers.
        """
        return self._data['is_enabled']

    @property
    def is_paused(self) -> bool:
        """
        Whether the reward is currently paused.

        Returns
        -------
        bool
            ``True`` if paused; otherwise ``False``.
        """
        return self._data['is_paused']

    @property
    def is_in_stock(self) -> bool:
        """
        Whether the reward is currently in stock.

        Returns
        -------
        bool
            ``True`` if in stock; otherwise ``False``.
        """
        return self._data['is_in_stock']

    @property
    def title(self) -> str:
        """
        Reward title.

        Returns
        -------
        str
            Reward title.
        """
        return self._data['title']

    @property
    def cost(self) -> int:
        """
        Reward cost.

        Returns
        -------
        int
            Channel Points cost.
        """
        return self._data['cost']

    @property
    def prompt(self) -> str:
        """
        Reward description.

        Returns
        -------
        str
            Reward prompt.
        """
        return self._data['prompt']

    @property
    def is_user_input_required(self) -> bool:
        """
        Whether the viewer needs to enter information when redeeming.

        Returns
        -------
        bool
            ``True`` if user input is required; otherwise ``False``.
        """
        return self._data['is_user_input_required']

    @property
    def should_redemptions_skip_request_queue(self) -> bool:
        """
        Whether redemptions are immediately set to ``'fulfilled'``.

        Returns
        -------
        bool
            ``True`` if redemptions skip the request queue; otherwise ``False``.
        """
        return self._data['should_redemptions_skip_request_queue']

    @property
    def max_per_stream(self) -> ChannelPointsStreamLimit:
        """
        Whether a maximum per stream is enabled and what the maximum is.

        Returns
        -------
        ChannelPointsStreamLimit
            Per-stream redemption limit.
        """
        return ChannelPointsStreamLimit(self._data['max_per_stream'])

    @property
    def max_per_user_per_stream(self) -> ChannelPointsStreamLimit:
        """
        Whether a maximum per user per stream is enabled and what the maximum is.

        Returns
        -------
        ChannelPointsStreamLimit
            Per-user-per-stream redemption limit.
        """
        return ChannelPointsStreamLimit(self._data['max_per_user_per_stream'])

    @property
    def background_color(self) -> str:
        """
        Custom background hex color for the reward, or an empty string.

        Returns
        -------
        str
            Hex color string (for example, ``'#FA1ED2'``), or ``''``.
        """
        return self._data['background_color']

    @property
    def image(self) -> ChannelPointsRewardImage | None:
        """
        Set of custom 1x, 2x, and 4x images for the reward, if uploaded.

        Returns
        -------
        ChannelPointsRewardImage | None
            Custom image URLs, or ``None``.
        """
        image = self._data['image']
        return ChannelPointsRewardImage(image) if image is not None else None

    @property
    def default_image(self) -> ChannelPointsRewardImage:
        """
        Set of default 1x, 2x, and 4x images for the reward.

        Returns
        -------
        ChannelPointsRewardImage
            Default image URLs.
        """
        return ChannelPointsRewardImage(self._data['default_image'])

    @property
    def global_cooldown(self) -> ChannelPointsGlobalCooldown:
        """
        Whether a global cooldown is enabled and its duration in seconds.

        Returns
        -------
        ChannelPointsGlobalCooldown
            Global cooldown configuration.
        """
        return ChannelPointsGlobalCooldown(self._data['global_cooldown'])

    @property
    def cooldown_expires_at(self) -> datetime | None:
        """
        UTC timestamp of the cooldown expiration, or ``None`` if not on cooldown.

        Returns
        -------
        datetime.datetime | None
            UTC-aware expiration timestamp, or ``None``.
        """
        expires_at = self._data['cooldown_expires_at']
        return parse_datetime(expires_at) if expires_at is not None else None

    @property
    def redemptions_redeemed_current_stream(self) -> int | None:
        """
        Number of redemptions redeemed during the current live stream.

        Returns
        -------
        int | None
            Current stream redemption count, or ``None`` if the stream is
            offline or ``max_per_stream`` is disabled.
        """
        return self._data['redemptions_redeemed_current_stream']

    def to_dict(self) -> ChannelPointsCustomRewardRemoveDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelPointsCustomRewardRemoveDict
            Copy of the event data.
        """
        return self._data.copy()


class ChannelPointsCustomRewardUpdate:
    """
    Event payload raised when a custom Channel Points reward is updated.

    Methods
    -------
    id
        Reward identifier.
    broadcaster
        Broadcaster who owns the reward.
    is_enabled
        Whether the reward is currently enabled.
    is_paused
        Whether the reward is currently paused.
    is_in_stock
        Whether the reward is currently in stock.
    title
        Reward title.
    cost
        Reward cost in Channel Points.
    prompt
        Reward description.
    is_user_input_required
        Whether viewers must enter text when redeeming.
    should_redemptions_skip_request_queue
        Whether redemptions skip the request queue and are immediately fulfilled.
    max_per_stream
        Maximum redemptions per stream setting.
    max_per_user_per_stream
        Maximum redemptions per user per stream setting.
    background_color
        Custom background hex color, or an empty string.
    image
        Custom reward image URLs, if uploaded.
    default_image
        Default reward image URLs.
    global_cooldown
        Global cooldown setting.
    cooldown_expires_at
        UTC timestamp when the cooldown expires, if on cooldown.
    redemptions_redeemed_current_stream
        Number of redemptions in the current live stream, if applicable.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelPointsCustomRewardUpdateDict) -> None:
        self._data: ChannelPointsCustomRewardUpdateDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['is_enabled']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['is_paused']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['is_in_stock']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['title']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['cost']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['prompt']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['is_user_input_required']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['should_redemptions_skip_request_queue']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['max_per_stream']) -> ChannelPointsStreamLimitDict: ...

    @overload
    def __getitem__(self, key: Literal['max_per_user_per_stream']) -> ChannelPointsStreamLimitDict: ...

    @overload
    def __getitem__(self, key: Literal['background_color']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['image']) -> ChannelPointsRewardImageDict | None: ...

    @overload
    def __getitem__(self, key: Literal['default_image']) -> ChannelPointsRewardImageDict: ...

    @overload
    def __getitem__(self, key: Literal['global_cooldown']) -> ChannelPointsGlobalCooldownDict: ...

    @overload
    def __getitem__(self, key: Literal['cooldown_expires_at']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['redemptions_redeemed_current_stream']) -> int | None: ...

    def __getitem__(self, key: ChannelPointsCustomRewardUpdateKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelPointsCustomRewardUpdate(id={self.id!r}, "
            f"broadcaster={self.broadcaster!r}, "
            f"is_enabled={self.is_enabled!r}, "
            f"is_paused={self.is_paused!r}, "
            f"is_in_stock={self.is_in_stock!r}, "
            f"title={self.title!r}, "
            f"cost={self.cost!r}, "
            f"prompt={self.prompt!r}, "
            f"is_user_input_required={self.is_user_input_required!r}, "
            f"should_redemptions_skip_request_queue={self.should_redemptions_skip_request_queue!r}, "
            f"max_per_stream={self.max_per_stream!r}, "
            f"max_per_user_per_stream={self.max_per_user_per_stream!r}, "
            f"background_color={self.background_color!r}, "
            f"image={self.image!r}, "
            f"default_image={self.default_image!r}, "
            f"global_cooldown={self.global_cooldown!r}, "
            f"cooldown_expires_at={self.cooldown_expires_at!r}, "
            f"redemptions_redeemed_current_stream={self.redemptions_redeemed_current_stream!r})"
        )

    @property
    def id(self) -> str:
        """
        Reward identifier.

        Returns
        -------
        str
            Reward ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ChannelPointsCustomRewardUpdate):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster who owns the reward.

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
    def is_enabled(self) -> bool:
        """
        Whether the reward is currently enabled.

        Returns
        -------
        bool
            ``True`` if enabled; ``False`` if hidden from viewers.
        """
        return self._data['is_enabled']

    @property
    def is_paused(self) -> bool:
        """
        Whether the reward is currently paused.

        Returns
        -------
        bool
            ``True`` if paused; otherwise ``False``.
        """
        return self._data['is_paused']

    @property
    def is_in_stock(self) -> bool:
        """
        Whether the reward is currently in stock.

        Returns
        -------
        bool
            ``True`` if in stock; otherwise ``False``.
        """
        return self._data['is_in_stock']

    @property
    def title(self) -> str:
        """
        Reward title.

        Returns
        -------
        str
            Reward title.
        """
        return self._data['title']

    @property
    def cost(self) -> int:
        """
        Reward cost.

        Returns
        -------
        int
            Channel Points cost.
        """
        return self._data['cost']

    @property
    def prompt(self) -> str:
        """
        Reward description.

        Returns
        -------
        str
            Reward prompt.
        """
        return self._data['prompt']

    @property
    def is_user_input_required(self) -> bool:
        """
        Whether the viewer needs to enter information when redeeming.

        Returns
        -------
        bool
            ``True`` if user input is required; otherwise ``False``.
        """
        return self._data['is_user_input_required']

    @property
    def should_redemptions_skip_request_queue(self) -> bool:
        """
        Whether redemptions are immediately set to ``'fulfilled'``.

        Returns
        -------
        bool
            ``True`` if redemptions skip the request queue; otherwise ``False``.
        """
        return self._data['should_redemptions_skip_request_queue']

    @property
    def max_per_stream(self) -> ChannelPointsStreamLimit:
        """
        Whether a maximum per stream is enabled and what the maximum is.

        Returns
        -------
        ChannelPointsStreamLimit
            Per-stream redemption limit.
        """
        return ChannelPointsStreamLimit(self._data['max_per_stream'])

    @property
    def max_per_user_per_stream(self) -> ChannelPointsStreamLimit:
        """
        Whether a maximum per user per stream is enabled and what the maximum is.

        Returns
        -------
        ChannelPointsStreamLimit
            Per-user-per-stream redemption limit.
        """
        return ChannelPointsStreamLimit(self._data['max_per_user_per_stream'])

    @property
    def background_color(self) -> str:
        """
        Custom background hex color for the reward, or an empty string.

        Returns
        -------
        str
            Hex color string (for example, ``'#FA1ED2'``), or ``''``.
        """
        return self._data['background_color']

    @property
    def image(self) -> ChannelPointsRewardImage | None:
        """
        Set of custom 1x, 2x, and 4x images for the reward, if uploaded.

        Returns
        -------
        ChannelPointsRewardImage | None
            Custom image URLs, or ``None``.
        """
        image = self._data['image']
        return ChannelPointsRewardImage(image) if image is not None else None

    @property
    def default_image(self) -> ChannelPointsRewardImage:
        """
        Set of default 1x, 2x, and 4x images for the reward.

        Returns
        -------
        ChannelPointsRewardImage
            Default image URLs.
        """
        return ChannelPointsRewardImage(self._data['default_image'])

    @property
    def global_cooldown(self) -> ChannelPointsGlobalCooldown:
        """
        Whether a global cooldown is enabled and its duration in seconds.

        Returns
        -------
        ChannelPointsGlobalCooldown
            Global cooldown configuration.
        """
        return ChannelPointsGlobalCooldown(self._data['global_cooldown'])

    @property
    def cooldown_expires_at(self) -> datetime | None:
        """
        UTC timestamp of the cooldown expiration, or ``None`` if not on cooldown.

        Returns
        -------
        datetime.datetime | None
            UTC-aware expiration timestamp, or ``None``.
        """
        expires_at = self._data['cooldown_expires_at']
        return parse_datetime(expires_at) if expires_at is not None else None

    @property
    def redemptions_redeemed_current_stream(self) -> int | None:
        """
        Number of redemptions redeemed during the current live stream.

        Returns
        -------
        int | None
            Current stream redemption count, or ``None`` if the stream is
            offline or ``max_per_stream`` is disabled.
        """
        return self._data['redemptions_redeemed_current_stream']

    def to_dict(self) -> ChannelPointsCustomRewardUpdateDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelPointsCustomRewardUpdateDict
            Copy of the event data.
        """
        return self._data.copy()
