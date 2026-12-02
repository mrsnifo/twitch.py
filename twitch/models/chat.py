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
from .users import User
from ..utils import parse_datetime

if TYPE_CHECKING:
    from datetime import datetime
    from ..types.api.chat import (
        ChatBadgeSetDict,
        ChatBadgeSetKey,
        ChatBadgeVersionDict,
        ChatBadgeVersionKey,
        ChatMessageDropReasonDict,
        ChatterDict,
        ChatterKey,
        ChatMessageDropReasonKey,
        ChatSettingsDict,
        ChatSettingsKey,
        EmoteDict,
        EmoteImagesDict,
        EmoteImagesKey,
        EmoteKey,
        PinnedChatMessageDict,
        PinnedChatMessageKey,
        PinnedMessageCheermoteDict,
        PinnedMessageCheermoteKey,
        PinnedMessageContentDict,
        PinnedMessageContentKey,
        PinnedMessageEmoteDict,
        PinnedMessageEmoteKey,
        PinnedMessageFragmentDict,
        PinnedMessageFragmentKey,
        PinnedMessageMentionDict,
        SentChatMessageDict,
        SentChatMessageKey,
        SharedChatParticipantDict,
        SharedChatParticipantKey,
        SharedChatSessionDict,
        SharedChatSessionKey,
        UserChatColorDict,
        UserChatColorKey,
    )

__all__ = (
    'ChatBadgeSet',
    'ChatBadgeVersion',
    'ChatMessageDropReason',
    'ChatSettings',
    'Chatter',
    'Emote',
    'EmoteImages',
    'PinnedChatMessage',
    'PinnedMessageCheermote',
    'PinnedMessageContent',
    'PinnedMessageEmote',
    'PinnedMessageFragment',
    'SentChatMessage',
    'SharedChatParticipant',
    'SharedChatSession',
    'UserChatColor',
)


class ChatBadgeVersion:
    """
    Single version of a Twitch chat badge within a badge set.

    Methods
    -------
    id
        ID that identifies this version of the badge.
    image_url_1x
        URL to the small version (18px x 18px) of the badge.
    image_url_2x
        URL to the medium version (36px x 36px) of the badge.
    image_url_4x
        URL to the large version (72px x 72px) of the badge.
    title
        Title of the badge.
    description
        Description of the badge.
    click_action
        Action to take when clicking on the badge.
    click_url
        URL to navigate to when clicking on the badge.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChatBadgeVersionDict) -> None:
        self._data: ChatBadgeVersionDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['image_url_1x']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['image_url_2x']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['image_url_4x']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['title']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['description']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['click_action']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['click_url']) -> str | None: ...

    def __getitem__(self, key: ChatBadgeVersionKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChatBadgeVersion(id={self.id!r}, "
            f"image_url_1x={self.image_url_1x!r}, "
            f"image_url_2x={self.image_url_2x!r}, "
            f"image_url_4x={self.image_url_4x!r}, "
            f"title={self.title!r}, "
            f"description={self.description!r}, "
            f"click_action={self.click_action!r}, "
            f"click_url={self.click_url!r})"
        )

    @property
    def id(self) -> str:
        """
        ID that identifies this version of the badge.

        Returns
        -------
        str
            Badge version identifier.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ChatBadgeVersion):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def image_url_1x(self) -> str:
        """
        URL to the small version (18px x 18px) of the badge.

        Returns
        -------
        str
            1x badge image URL.
        """
        return self._data['image_url_1x']

    @property
    def image_url_2x(self) -> str:
        """
        URL to the medium version (36px x 36px) of the badge.

        Returns
        -------
        str
            2x badge image URL.
        """
        return self._data['image_url_2x']

    @property
    def image_url_4x(self) -> str:
        """
        URL to the large version (72px x 72px) of the badge.

        Returns
        -------
        str
            4x badge image URL.
        """
        return self._data['image_url_4x']

    @property
    def title(self) -> str:
        """
        Title of the badge.

        Returns
        -------
        str
            Badge title.
        """
        return self._data['title']

    @property
    def description(self) -> str:
        """
        Description of the badge.

        Returns
        -------
        str
            Badge description.
        """
        return self._data['description']

    @property
    def click_action(self) -> str | None:
        """
        Action to take when clicking on the badge.

        Returns
        -------
        str | None
            Click action name, or ``None`` if no action is specified.
        """
        return self._data['click_action']

    @property
    def click_url(self) -> str | None:
        """
        URL to navigate to when clicking on the badge.

        Returns
        -------
        str | None
            Destination URL, or ``None`` if no URL is specified.
        """
        return self._data['click_url']

    def to_dict(self) -> ChatBadgeVersionDict:
        """
        Return a shallow copy of the underlying badge version dictionary.

        Returns
        -------
        ChatBadgeVersionDict
            Copy of the badge version data.
        """
        return self._data.copy()


class ChatBadgeSet:
    """
    Set of Twitch chat badges sharing a common category identifier.

    Methods
    -------
    set_id
        ID that identifies this set of chat badges.
    versions
        List of chat badge versions in this set.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChatBadgeSetDict) -> None:
        self._data: ChatBadgeSetDict = data

    @overload
    def __getitem__(self, key: Literal['set_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['versions']) -> List[ChatBadgeVersionDict]: ...

    def __getitem__(self, key: ChatBadgeSetKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return f"ChatBadgeSet(set_id={self.set_id!r}, versions={self.versions!r})"

    @property
    def set_id(self) -> str:
        """
        ID that identifies this set of chat badges.

        Returns
        -------
        str
            Badge set identifier (for example, ``'bits'`` or
            ``'subscriber'``).
        """
        return self._data['set_id']

    @property
    def versions(self) -> List[ChatBadgeVersion]:
        """
        List of chat badge versions in this set.

        Returns
        -------
        List[ChatBadgeVersion]
            Badge versions sorted by ID.
        """
        return [ChatBadgeVersion(version) for version in self._data['versions']]

    def to_dict(self) -> ChatBadgeSetDict:
        """
        Return a shallow copy of the underlying chat badge set dictionary.

        Returns
        -------
        ChatBadgeSetDict
            Copy of the chat badge set data.
        """
        return self._data.copy()


class UserChatColor:
    """
    Color used for a user's display name in Twitch chat.

    Methods
    -------
    user
        User whose chat color is described.
    color
        Hex color code used in chat for the user's name.
    """

    __slots__ = ('_data',)

    def __init__(self, data: UserChatColorDict) -> None:
        self._data: UserChatColorDict = data

    @overload
    def __getitem__(self, key: Literal['user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['color']) -> str: ...

    def __getitem__(self, key: UserChatColorKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"UserChatColor(user={self.user!r}, "
            f"color={self.color!r})"
        )

    @property
    def user(self) -> User:
        """
        User whose chat color is described.

        Returns
        -------
        User
            Chat user identity.
        """
        return User(
            {
                'id': self._data['user_id'],
                'login': self._data['user_login'],
                'name': self._data['user_name'],
            }
        )

    @property
    def color(self) -> str:
        """
        Hex color code that the user uses in chat for their name.

        Returns
        -------
        str
            Hex color string, or an empty string if the user has not
            specified a color in their settings.
        """
        return self._data['color']

    def to_dict(self) -> UserChatColorDict:
        """
        Return a shallow copy of the underlying user chat color dictionary.

        Returns
        -------
        UserChatColorDict
            Copy of the user chat color data.
        """
        return self._data.copy()


class Chatter:
    """
    User who is currently chatting in a broadcaster's channel.

    Methods
    -------
    user
        Chatter's user identity.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChatterDict) -> None:
        self._data: ChatterDict = data

    @overload
    def __getitem__(self, key: Literal['user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_name']) -> str: ...

    def __getitem__(self, key: ChatterKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return f"Chatter(user={self.user!r})"

    @property
    def user(self) -> User:
        """
        Chatter's user identity.

        Returns
        -------
        User
            User identity of the chatter.
        """
        return User(
            {
                'id': self._data['user_id'],
                'login': self._data['user_login'],
                'name': self._data['user_name'],
            }
        )

    def to_dict(self) -> ChatterDict:
        """
        Return a shallow copy of the underlying chatter dictionary.

        Returns
        -------
        ChatterDict
            Copy of the chatter data.
        """
        return self._data.copy()


class EmoteImages:
    """
    Static light-background image URLs at multiple resolutions for an emote.

    Methods
    -------
    url_1x
        URL to the small version (28px x 28px) of the emote.
    url_2x
        URL to the medium version (56px x 56px) of the emote.
    url_4x
        URL to the large version (112px x 112px) of the emote.
    """

    __slots__ = ('_data',)

    def __init__(self, data: EmoteImagesDict) -> None:
        self._data: EmoteImagesDict = data

    @overload
    def __getitem__(self, key: Literal['url_1x']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['url_2x']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['url_4x']) -> str: ...

    def __getitem__(self, key: EmoteImagesKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"EmoteImages(url_1x={self.url_1x!r}, "
            f"url_2x={self.url_2x!r}, "
            f"url_4x={self.url_4x!r})"
        )

    @property
    def url_1x(self) -> str:
        """
        URL to the small version (28px x 28px) of the emote.

        Returns
        -------
        str
            1x emote image URL.
        """
        return self._data['url_1x']

    @property
    def url_2x(self) -> str:
        """
        URL to the medium version (56px x 56px) of the emote.

        Returns
        -------
        str
            2x emote image URL.
        """
        return self._data['url_2x']

    @property
    def url_4x(self) -> str:
        """
        URL to the large version (112px x 112px) of the emote.

        Returns
        -------
        str
            4x emote image URL.
        """
        return self._data['url_4x']

    def to_dict(self) -> EmoteImagesDict:
        """
        Return a shallow copy of the underlying emote images dictionary.

        Returns
        -------
        EmoteImagesDict
            Copy of the emote images data.
        """
        return self._data.copy()


class Emote:
    """
    Twitch chat emote available globally, in a channel, in an emote set, or to a user.

    Methods
    -------
    id
        ID that identifies this emote.
    name
        Case-sensitive name typed in chat to render the emote.
    images
        Static light-background image URLs for the emote, when included.
    tier
        Subscriber tier at which the emote is unlocked, when included.
    emote_type
        Type of emote, when included.
    emote_set_id
        ID of the emote set that the emote belongs to, when included.
    owner_id
        ID of the broadcaster who owns the emote, when included.
    format
        Formats that the emote is available in.
    scale
        Sizes that the emote is available in.
    theme_mode
        Background themes that the emote is available in.
    """

    __slots__ = ('_data',)

    def __init__(self, data: EmoteDict) -> None:
        self._data: EmoteDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['images']) -> EmoteImagesDict: ...

    @overload
    def __getitem__(self, key: Literal['tier']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['emote_type']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['emote_set_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['owner_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['format']) -> List[str]: ...

    @overload
    def __getitem__(self, key: Literal['scale']) -> List[str]: ...

    @overload
    def __getitem__(self, key: Literal['theme_mode']) -> List[str]: ...

    def __getitem__(self, key: EmoteKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"Emote(id={self.id!r}, "
            f"name={self.name!r}, "
            f"images={self.images!r}, "
            f"tier={self.tier!r}, "
            f"emote_type={self.emote_type!r}, "
            f"emote_set_id={self.emote_set_id!r}, "
            f"owner_id={self.owner_id!r}, "
            f"format={self.format!r}, "
            f"scale={self.scale!r}, "
            f"theme_mode={self.theme_mode!r})"
        )

    @property
    def id(self) -> str:
        """
        ID that identifies this emote.

        Returns
        -------
        str
            Emote ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Emote):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def name(self) -> str:
        """
        Name of the emote typed in chat.

        Returns
        -------
        str
            Case-sensitive emote name.
        """
        return self._data['name']

    @property
    def images(self) -> EmoteImages | None:
        """
        Static light-background image URLs for the emote.

        Returns
        -------
        EmoteImages | None
            Emote image URLs, or ``None`` when omitted (such as for user
            emotes).
        """
        images = self._data.get('images')
        return EmoteImages(images) if images is not None else None

    @property
    def tier(self) -> str | None:
        """
        Subscriber tier at which the emote is unlocked.

        Returns
        -------
        str | None
            Subscription tier string (or ``''`` for non-subscription channel
            emotes), or ``None`` when omitted.
        """
        return self._data.get('tier')

    @property
    def emote_type(self) -> str | None:
        """
        Type of emote.

        Returns
        -------
        str | None
            Emote type (such as ``'subscriptions'``, ``'bitstier'``, or
            ``'follower'``), or ``None`` when omitted.
        """
        return self._data.get('emote_type')

    @property
    def emote_set_id(self) -> str | None:
        """
        ID that identifies the emote set that the emote belongs to.

        Returns
        -------
        str | None
            Emote set ID (or ``''`` if not in a set), or ``None`` when
            omitted.
        """
        return self._data.get('emote_set_id')

    @property
    def owner_id(self) -> str | None:
        """
        ID of the broadcaster who owns the emote.

        Returns
        -------
        str | None
            Owner broadcaster ID (or ``''`` if unowned), or ``None`` when
            omitted.
        """
        return self._data.get('owner_id')

    @property
    def format(self) -> List[str]:
        """
        Formats that the emote is available in.

        Returns
        -------
        List[str]
            Available formats (``'static'`` and/or ``'animated'``).
        """
        return self._data['format']

    @property
    def scale(self) -> List[str]:
        """
        Sizes that the emote is available in.

        Returns
        -------
        List[str]
            Available scales (such as ``'1.0'``, ``'2.0'``, and ``'3.0'``).
        """
        return self._data['scale']

    @property
    def theme_mode(self) -> List[str]:
        """
        Background themes that the emote is available in.

        Returns
        -------
        List[str]
            Available themes (``'dark'`` and/or ``'light'``).
        """
        return self._data['theme_mode']

    def to_dict(self) -> EmoteDict:
        """
        Return a shallow copy of the underlying emote dictionary.

        Returns
        -------
        EmoteDict
            Copy of the emote data.
        """
        return self._data.copy()


class ChatMessageDropReason:
    """
    Reason a chat message was dropped instead of being delivered.

    Methods
    -------
    code
        Machine-readable code indicating why the message was dropped.
    message
        Human-readable message explaining why the message was dropped.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChatMessageDropReasonDict) -> None:
        self._data: ChatMessageDropReasonDict = data

    @overload
    def __getitem__(self, key: Literal['code']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['message']) -> str: ...

    def __getitem__(self, key: ChatMessageDropReasonKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return f"ChatMessageDropReason(code={self.code!r}, message={self.message!r})"

    @property
    def code(self) -> str:
        """
        Code explaining why the message was dropped.

        Returns
        -------
        str
            Drop reason code (for example, ``'slow_mode'`` or
            ``'automod_held'``).
        """
        return self._data['code']

    @property
    def message(self) -> str:
        """
        Message explaining why the message was dropped.

        Returns
        -------
        str
            Drop reason description.
        """
        return self._data['message']

    def to_dict(self) -> ChatMessageDropReasonDict:
        """
        Return a shallow copy of the underlying drop reason dictionary.

        Returns
        -------
        ChatMessageDropReasonDict
            Copy of the drop reason data.
        """
        return self._data.copy()


class SentChatMessage:
    """
    Result of sending a message to a broadcaster's chat room.

    Methods
    -------
    message_id
        ID for the message that was sent.
    is_sent
        Whether the message passed all checks and was sent.
    drop_reason
        Reason the message was dropped, if it was not sent.
    """

    __slots__ = ('_data',)

    def __init__(self, data: SentChatMessageDict) -> None:
        self._data: SentChatMessageDict = data

    @overload
    def __getitem__(self, key: Literal['message_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['is_sent']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['drop_reason']) -> ChatMessageDropReasonDict | None: ...

    def __getitem__(self, key: SentChatMessageKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"SentChatMessage(message_id={self.message_id!r}, "
            f"is_sent={self.is_sent!r}, "
            f"drop_reason={self.drop_reason!r})"
        )

    @property
    def message_id(self) -> str:
        """
        ID for the message that was sent.

        Returns
        -------
        str
            Chat message ID.
        """
        return self._data['message_id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, SentChatMessage):
            return NotImplemented
        return self.message_id == other.message_id

    def __hash__(self) -> int:
        return hash(self.message_id)

    @property
    def is_sent(self) -> bool:
        """
        Whether the message passed all checks and was sent.

        Returns
        -------
        bool
            ``True`` if the message was delivered; otherwise ``False``.
        """
        return self._data['is_sent']

    @property
    def drop_reason(self) -> ChatMessageDropReason | None:
        """
        Reason the message was dropped, if any.

        Returns
        -------
        ChatMessageDropReason | None
            Drop reason details, or ``None`` if the message was sent.
        """
        reason = self._data['drop_reason']
        return ChatMessageDropReason(reason) if reason is not None else None

    def to_dict(self) -> SentChatMessageDict:
        """
        Return a shallow copy of the underlying sent chat message dictionary.

        Returns
        -------
        SentChatMessageDict
            Copy of the sent chat message data.
        """
        return self._data.copy()


class PinnedMessageCheermote:
    """
    Cheermote metadata within a pinned chat message fragment.

    Methods
    -------
    prefix
        Cheermote prefix.
    bits
        Number of Bits cheered.
    tier
        Cheermote tier level.
    """

    __slots__ = ('_data',)

    def __init__(self, data: PinnedMessageCheermoteDict) -> None:
        self._data: PinnedMessageCheermoteDict = data

    @overload
    def __getitem__(self, key: Literal['prefix']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['bits']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['tier']) -> int: ...

    def __getitem__(self, key: PinnedMessageCheermoteKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"PinnedMessageCheermote(prefix={self.prefix!r}, "
            f"bits={self.bits!r}, "
            f"tier={self.tier!r})"
        )

    @property
    def prefix(self) -> str:
        """
        Cheermote prefix.

        Returns
        -------
        str
            Cheermote prefix string.
        """
        return self._data['prefix']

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

    @property
    def tier(self) -> int:
        """
        Cheermote tier level.

        Returns
        -------
        int
            Cheermote tier threshold.
        """
        return self._data['tier']

    def to_dict(self) -> PinnedMessageCheermoteDict:
        """
        Return a shallow copy of the underlying cheermote metadata dictionary.

        Returns
        -------
        PinnedMessageCheermoteDict
            Copy of the cheermote metadata.
        """
        return self._data.copy()


class PinnedMessageEmote:
    """
    Emote metadata within a pinned chat message fragment.

    Methods
    -------
    id
        Emote ID.
    emote_set_id
        Emote set ID.
    owner_id
        ID of the emote owner.
    format
        Emote format list.
    """

    __slots__ = ('_data',)

    def __init__(self, data: PinnedMessageEmoteDict) -> None:
        self._data: PinnedMessageEmoteDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['emote_set_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['owner_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['format']) -> List[str]: ...

    def __getitem__(self, key: PinnedMessageEmoteKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"PinnedMessageEmote(id={self.id!r}, "
            f"emote_set_id={self.emote_set_id!r}, "
            f"owner_id={self.owner_id!r}, "
            f"format={self.format!r})"
        )

    @property
    def id(self) -> str:
        """
        Emote ID.

        Returns
        -------
        str
            Emote identifier.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, PinnedMessageEmote):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def emote_set_id(self) -> str:
        """
        Emote set ID.

        Returns
        -------
        str
            Emote set identifier.
        """
        return self._data['emote_set_id']

    @property
    def owner_id(self) -> str:
        """
        ID of the emote owner.

        Returns
        -------
        str
            Emote owner user ID.
        """
        return self._data['owner_id']

    @property
    def format(self) -> List[str]:
        """
        Emote format as a single-item list.

        Returns
        -------
        List[str]
            List containing ``'animated'`` or ``'static'``.
        """
        return self._data['format']

    def to_dict(self) -> PinnedMessageEmoteDict:
        """
        Return a shallow copy of the underlying emote metadata dictionary.

        Returns
        -------
        PinnedMessageEmoteDict
            Copy of the emote metadata.
        """
        return self._data.copy()


class PinnedMessageFragment:
    """
    Ordered fragment within a pinned chat message's content.

    Methods
    -------
    type
        Fragment type (``'text'``, ``'emote'``, ``'cheermote'``, or ``'mention'``).
    text
        Fragment text.
    cheermote
        Cheermote metadata, if this is a cheermote fragment.
    emote
        Emote metadata, if this is an emote fragment.
    mention
        Mentioned user identity, if this is a mention fragment.
    """

    __slots__ = ('_data',)

    def __init__(self, data: PinnedMessageFragmentDict) -> None:
        self._data: PinnedMessageFragmentDict = data

    @overload
    def __getitem__(self, key: Literal['type']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['text']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['cheermote']) -> PinnedMessageCheermoteDict | None: ...

    @overload
    def __getitem__(self, key: Literal['emote']) -> PinnedMessageEmoteDict | None: ...

    @overload
    def __getitem__(self, key: Literal['mention']) -> PinnedMessageMentionDict | None: ...

    def __getitem__(self, key: PinnedMessageFragmentKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"PinnedMessageFragment(type={self.type!r}, "
            f"text={self.text!r}, "
            f"cheermote={self.cheermote!r}, "
            f"emote={self.emote!r}, "
            f"mention={self.mention!r})"
        )

    @property
    def type(self) -> str:
        """
        Fragment type.

        Returns
        -------
        str
            One of ``'text'``, ``'emote'``, ``'cheermote'``, or ``'mention'``.
        """
        return self._data['type']

    @property
    def text(self) -> str:
        """
        Fragment text.

        Returns
        -------
        str
            Text content for the fragment.
        """
        return self._data['text']

    @property
    def cheermote(self) -> PinnedMessageCheermote | None:
        """
        Cheermote metadata for the fragment.

        Returns
        -------
        PinnedMessageCheermote | None
            Cheermote details, or ``None`` if not a cheermote fragment.
        """
        cheermote = self._data['cheermote']
        return PinnedMessageCheermote(cheermote) if cheermote is not None else None

    @property
    def emote(self) -> PinnedMessageEmote | None:
        """
        Emote metadata for the fragment.

        Returns
        -------
        PinnedMessageEmote | None
            Emote details, or ``None`` if not an emote fragment.
        """
        emote = self._data['emote']
        return PinnedMessageEmote(emote) if emote is not None else None

    @property
    def mention(self) -> User | None:
        """
        Mentioned user metadata for the fragment.

        Returns
        -------
        User | None
            Mentioned user identity, or ``None`` if not a mention fragment.
        """
        mention = self._data['mention']
        if mention is None:
            return None
        return User(
            {
                'id': mention['user_id'],
                'login': mention['user_login'],
                'name': mention['user_name'],
            }
        )

    def to_dict(self) -> PinnedMessageFragmentDict:
        """
        Return a shallow copy of the underlying message fragment dictionary.

        Returns
        -------
        PinnedMessageFragmentDict
            Copy of the message fragment data.
        """
        return self._data.copy()


class PinnedMessageContent:
    """
    Plain text and parsed fragments of a pinned chat message.

    Methods
    -------
    text
        Plain text of the message.
    fragments
        Ordered list of message fragments.
    """

    __slots__ = ('_data',)

    def __init__(self, data: PinnedMessageContentDict) -> None:
        self._data: PinnedMessageContentDict = data

    @overload
    def __getitem__(self, key: Literal['text']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['fragments']) -> List[PinnedMessageFragmentDict]: ...

    def __getitem__(self, key: PinnedMessageContentKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return f"PinnedMessageContent(text={self.text!r}, fragments={self.fragments!r})"

    @property
    def text(self) -> str:
        """
        Plain text of the message.

        Returns
        -------
        str
            Full message text.
        """
        return self._data['text']

    @property
    def fragments(self) -> List[PinnedMessageFragment]:
        """
        Ordered list of message fragments.

        Returns
        -------
        List[PinnedMessageFragment]
            Parsed fragments making up the message.
        """
        return [PinnedMessageFragment(fragment) for fragment in self._data['fragments']]

    def to_dict(self) -> PinnedMessageContentDict:
        """
        Return a shallow copy of the underlying message content dictionary.

        Returns
        -------
        PinnedMessageContentDict
            Copy of the message content data.
        """
        return self._data.copy()


class PinnedChatMessage:
    """
    Currently pinned chat message in a broadcaster's chat room.

    Methods
    -------
    message_id
        ID of the pinned chat message.
    broadcaster_id
        ID of the broadcaster.
    sender
        User who sent the pinned message.
    pinned_by
        User who pinned the message.
    message
        Pinned message content, if available.
    starts_at
        Timestamp when the message was pinned.
    ends_at
        Expiration timestamp of the pin, or ``None`` if pinned until stream ends.
    updated_at
        Timestamp of the last update to the pin.
    """

    __slots__ = ('_data',)

    def __init__(self, data: PinnedChatMessageDict) -> None:
        self._data: PinnedChatMessageDict = data

    @overload
    def __getitem__(self, key: Literal['message_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['sender_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['sender_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['sender_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['pinned_by_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['pinned_by_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['pinned_by_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['message']) -> PinnedMessageContentDict | None: ...

    @overload
    def __getitem__(self, key: Literal['starts_at']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['ends_at']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['updated_at']) -> str: ...

    def __getitem__(self, key: PinnedChatMessageKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"PinnedChatMessage(message_id={self.message_id!r}, "
            f"broadcaster_id={self.broadcaster_id!r}, "
            f"sender={self.sender!r}, "
            f"pinned_by={self.pinned_by!r}, "
            f"message={self.message!r}, "
            f"starts_at={self.starts_at!r}, "
            f"ends_at={self.ends_at!r}, "
            f"updated_at={self.updated_at!r})"
        )

    @property
    def message_id(self) -> str:
        """
        ID of the pinned chat message.

        Returns
        -------
        str
            Chat message ID.
        """
        return self._data['message_id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, PinnedChatMessage):
            return NotImplemented
        return self.message_id == other.message_id

    def __hash__(self) -> int:
        return hash(self.message_id)

    @property
    def broadcaster_id(self) -> str:
        """
        ID of the broadcaster.

        Returns
        -------
        str
            Broadcaster user ID.
        """
        return self._data['broadcaster_id']

    @property
    def sender(self) -> User:
        """
        User who sent the pinned message.

        Returns
        -------
        User
            Sender user identity.
        """
        return User(
            {
                'id': self._data['sender_user_id'],
                'login': self._data['sender_user_login'],
                'name': self._data['sender_user_name'],
            }
        )

    @property
    def pinned_by(self) -> User:
        """
        User who pinned the message.

        Returns
        -------
        User
            Pinning user identity.
        """
        return User(
            {
                'id': self._data['pinned_by_user_id'],
                'login': self._data['pinned_by_user_login'],
                'name': self._data['pinned_by_user_name'],
            }
        )

    @property
    def message(self) -> PinnedMessageContent | None:
        """
        Pinned message content.

        Returns
        -------
        PinnedMessageContent | None
            Message content and fragments, or ``None`` if unavailable.
        """
        message = self._data['message']
        return PinnedMessageContent(message) if message is not None else None

    @property
    def starts_at(self) -> datetime:
        """
        Timestamp when the message was pinned.

        Returns
        -------
        datetime.datetime
            UTC-aware pin start timestamp.
        """
        return parse_datetime(self._data['starts_at'])

    @property
    def ends_at(self) -> datetime | None:
        """
        Expiration timestamp of the pin.

        Returns
        -------
        datetime.datetime | None
            UTC-aware expiry timestamp, or ``None`` if pinned until the
            stream ends.
        """
        ends_at = self._data['ends_at']
        return parse_datetime(ends_at) if ends_at else None

    @property
    def updated_at(self) -> datetime:
        """
        Timestamp of the last update to the pin.

        Returns
        -------
        datetime.datetime
            UTC-aware last update timestamp.
        """
        return parse_datetime(self._data['updated_at'])

    def to_dict(self) -> PinnedChatMessageDict:
        """
        Return a shallow copy of the underlying pinned chat message dictionary.

        Returns
        -------
        PinnedChatMessageDict
            Copy of the pinned chat message data.
        """
        return self._data.copy()


class ChatSettings:
    """
    Chat room moderation and participation settings for a broadcaster's channel.

    Methods
    -------
    broadcaster_id
        ID of the broadcaster whose settings these are.
    emote_mode
        Whether chat messages must contain only emotes.
    follower_mode
        Whether chat is restricted to followers only.
    follower_mode_duration
        Minutes users must follow before chatting, if ``follower_mode`` is enabled.
    moderator_id
        ID of the moderator, when non-moderator chat delay fields are included.
    non_moderator_chat_delay
        Whether a short delay is applied before non-moderator messages appear.
    non_moderator_chat_delay_duration
        Delay duration in seconds before messages appear, when enabled.
    slow_mode
        Whether a wait period is enforced between user messages.
    slow_mode_wait_time
        Seconds users must wait between messages, if ``slow_mode`` is enabled.
    subscriber_mode
        Whether only subscribers may talk in the chat room.
    unique_chat_mode
        Whether users must post only unique messages.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChatSettingsDict) -> None:
        self._data: ChatSettingsDict = data

    @overload
    def __getitem__(self, key: Literal['broadcaster_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['emote_mode']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['follower_mode']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['follower_mode_duration']) -> int | None: ...

    @overload
    def __getitem__(self, key: Literal['moderator_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['non_moderator_chat_delay']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['non_moderator_chat_delay_duration']) -> int | None: ...

    @overload
    def __getitem__(self, key: Literal['slow_mode']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['slow_mode_wait_time']) -> int | None: ...

    @overload
    def __getitem__(self, key: Literal['subscriber_mode']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['unique_chat_mode']) -> bool: ...

    def __getitem__(self, key: ChatSettingsKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChatSettings(broadcaster_id={self.broadcaster_id!r}, "
            f"emote_mode={self.emote_mode!r}, "
            f"follower_mode={self.follower_mode!r}, "
            f"follower_mode_duration={self.follower_mode_duration!r}, "
            f"moderator_id={self.moderator_id!r}, "
            f"non_moderator_chat_delay={self.non_moderator_chat_delay!r}, "
            f"non_moderator_chat_delay_duration={self.non_moderator_chat_delay_duration!r}, "
            f"slow_mode={self.slow_mode!r}, "
            f"slow_mode_wait_time={self.slow_mode_wait_time!r}, "
            f"subscriber_mode={self.subscriber_mode!r}, "
            f"unique_chat_mode={self.unique_chat_mode!r})"
        )

    @property
    def broadcaster_id(self) -> str:
        """
        ID of the broadcaster.

        Returns
        -------
        str
            Broadcaster user ID.
        """
        return self._data['broadcaster_id']

    @property
    def emote_mode(self) -> bool:
        """
        Whether chat messages must contain only emotes.

        Returns
        -------
        bool
            ``True`` if emote-only mode is enabled.
        """
        return self._data['emote_mode']

    @property
    def follower_mode(self) -> bool:
        """
        Whether the broadcaster restricts the chat room to followers only.

        Returns
        -------
        bool
            ``True`` if follower-only mode is enabled.
        """
        return self._data['follower_mode']

    @property
    def follower_mode_duration(self) -> int | None:
        """
        Length of time users must follow before participating in chat.

        Returns
        -------
        int | None
            Required follow duration in minutes, or ``None`` if
            ``follower_mode`` is ``False``.
        """
        return self._data['follower_mode_duration']

    @property
    def moderator_id(self) -> str | None:
        """
        Moderator ID associated with the chat delay settings.

        Returns
        -------
        str | None
            Moderator user ID when included, otherwise ``None``.
        """
        return self._data.get('moderator_id')

    @property
    def non_moderator_chat_delay(self) -> bool | None:
        """
        Whether a short delay is applied before non-moderator messages appear.

        Returns
        -------
        bool | None
            ``True`` if enabled, ``False`` if disabled, or ``None`` when
            omitted.
        """
        return self._data.get('non_moderator_chat_delay')

    @property
    def non_moderator_chat_delay_duration(self) -> int | None:
        """
        Amount of time messages are delayed before appearing in chat.

        Returns
        -------
        int | None
            Delay in seconds, or ``None`` if disabled or omitted.
        """
        return self._data.get('non_moderator_chat_delay_duration')

    @property
    def slow_mode(self) -> bool:
        """
        Whether the broadcaster limits how often users may send messages.

        Returns
        -------
        bool
            ``True`` if slow mode is enabled.
        """
        return self._data['slow_mode']

    @property
    def slow_mode_wait_time(self) -> int | None:
        """
        Amount of time users must wait between sending messages.

        Returns
        -------
        int | None
            Wait time in seconds, or ``None`` if ``slow_mode`` is ``False``.
        """
        return self._data['slow_mode_wait_time']

    @property
    def subscriber_mode(self) -> bool:
        """
        Whether only subscribers may talk in the chat room.

        Returns
        -------
        bool
            ``True`` if subscriber-only mode is enabled.
        """
        return self._data['subscriber_mode']

    @property
    def unique_chat_mode(self) -> bool:
        """
        Whether users are required to post only unique messages in chat.

        Returns
        -------
        bool
            ``True`` if unique-chat mode is enabled.
        """
        return self._data['unique_chat_mode']

    def to_dict(self) -> ChatSettingsDict:
        """
        Return a shallow copy of the underlying chat settings dictionary.

        Returns
        -------
        ChatSettingsDict
            Copy of the chat settings data.
        """
        return self._data.copy()


class SharedChatParticipant:
    """
    Channel actively participating in a shared chat session.

    Methods
    -------
    broadcaster_id
        User ID of the participating channel.
    """

    __slots__ = ('_data',)

    def __init__(self, data: SharedChatParticipantDict) -> None:
        self._data: SharedChatParticipantDict = data

    def __getitem__(self, key: SharedChatParticipantKey) -> str:
        return self._data[key]

    def __repr__(self) -> str:
        return f"SharedChatParticipant(broadcaster_id={self.broadcaster_id!r})"

    @property
    def broadcaster_id(self) -> str:
        """
        User ID of the participant channel.

        Returns
        -------
        str
            Participant broadcaster user ID.
        """
        return self._data['broadcaster_id']

    def to_dict(self) -> SharedChatParticipantDict:
        """
        Return a shallow copy of the underlying participant dictionary.

        Returns
        -------
        SharedChatParticipantDict
            Copy of the shared chat participant data.
        """
        return self._data.copy()


class SharedChatSession:
    """
    Active shared chat session across Twitch channels.

    Methods
    -------
    session_id
        Unique identifier for the shared chat session.
    host_broadcaster_id
        User ID of the host channel.
    participants
        Channels actively participating in the session.
    created_at
        UTC timestamp when the session was created.
    updated_at
        UTC timestamp when the session was last updated.
    """

    __slots__ = ('_data',)

    def __init__(self, data: SharedChatSessionDict) -> None:
        self._data: SharedChatSessionDict = data

    @overload
    def __getitem__(self, key: Literal['session_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['host_broadcaster_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['participants']) -> List[SharedChatParticipantDict]: ...

    @overload
    def __getitem__(self, key: Literal['created_at']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['updated_at']) -> str: ...

    def __getitem__(self, key: SharedChatSessionKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"SharedChatSession(session_id={self.session_id!r}, "
            f"host_broadcaster_id={self.host_broadcaster_id!r}, "
            f"participants={self.participants!r}, "
            f"created_at={self.created_at!r}, "
            f"updated_at={self.updated_at!r})"
        )

    @property
    def session_id(self) -> str:
        """
        Unique identifier for the shared chat session.

        Returns
        -------
        str
            Shared chat session ID.
        """
        return self._data['session_id']

    @property
    def host_broadcaster_id(self) -> str:
        """
        User ID of the host channel.

        Returns
        -------
        str
            Host broadcaster user ID.
        """
        return self._data['host_broadcaster_id']

    @property
    def participants(self) -> List[SharedChatParticipant]:
        """
        List of channels actively participating in the session.

        Returns
        -------
        List[SharedChatParticipant]
            Active participant channels.
        """
        return [SharedChatParticipant(participant) for participant in self._data['participants']]

    @property
    def created_at(self) -> datetime:
        """
        UTC timestamp when the session was created.

        Returns
        -------
        datetime.datetime
            UTC-aware creation timestamp.
        """
        return parse_datetime(self._data['created_at'])

    @property
    def updated_at(self) -> datetime:
        """
        UTC timestamp when the session was last updated.

        Returns
        -------
        datetime.datetime
            UTC-aware last update timestamp.
        """
        return parse_datetime(self._data['updated_at'])

    def to_dict(self) -> SharedChatSessionDict:
        """
        Return a shallow copy of the underlying shared chat session dictionary.

        Returns
        -------
        SharedChatSessionDict
            Copy of the shared chat session data.
        """
        return self._data.copy()
