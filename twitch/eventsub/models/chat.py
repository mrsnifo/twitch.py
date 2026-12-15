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

from ...models.charity import CharityAmount
from ...models.users import User

if TYPE_CHECKING:
    from typing import Any

    from ...types.api.charity import CharityAmountDict
    from ...types.eventsub.chat import (
        ChannelChatClearDict,
        ChannelChatClearKey,
        ChannelChatClearUserMessagesDict,
        ChannelChatClearUserMessagesKey,
        ChannelChatMessageContentDict,
        ChannelChatMessageContentKey,
        ChannelChatMessageDeleteDict,
        ChannelChatMessageDeleteKey,
        ChannelChatMessageDict,
        ChannelChatMessageFragmentDict,
        ChannelChatMessageFragmentKey,
        ChannelChatMessageKey,
        ChannelChatNotificationDict,
        ChannelChatNotificationKey,
        ChannelChatSettingsUpdateDict,
        ChannelChatSettingsUpdateKey,
        ChannelChatUserMessageHoldDict,
        ChannelChatUserMessageHoldKey,
        ChannelChatUserMessageUpdateDict,
        ChannelChatUserMessageUpdateKey,
        ChannelSharedChatBeginDict,
        ChannelSharedChatBeginKey,
        ChannelSharedChatEndDict,
        ChannelSharedChatEndKey,
        ChannelSharedChatParticipantDict,
        ChannelSharedChatUpdateDict,
        ChannelSharedChatUpdateKey,
        ChatBadgeDict,
        ChatBadgeKey,
        ChatMessageCheerDict,
        ChatMessageCheerKey,
        ChatMessageCheermoteDict,
        ChatMessageCheermoteKey,
        ChatMessageEmoteDict,
        ChatMessageEmoteKey,
        ChatMessageGifDict,
        ChatMessageGifKey,
        ChatMessageMentionDict,
        ChatMessageReplyDict,
        ChatMessageReplyKey,
        ChatNotificationAnnouncementDict,
        ChatNotificationAnnouncementKey,
        ChatNotificationBitsBadgeTierDict,
        ChatNotificationBitsBadgeTierKey,
        ChatNotificationCharityDonationDict,
        ChatNotificationCharityDonationKey,
        ChatNotificationCommunitySubGiftDict,
        ChatNotificationCommunitySubGiftKey,
        ChatNotificationFragmentDict,
        ChatNotificationFragmentKey,
        ChatNotificationGiftPaidUpgradeDict,
        ChatNotificationGiftPaidUpgradeKey,
        ChatNotificationGiftedDropsSummaryDict,
        ChatNotificationGiftedDropsSummaryKey,
        ChatNotificationMessageDict,
        ChatNotificationMessageKey,
        ChatNotificationModiversaryDict,
        ChatNotificationModiversaryKey,
        ChatNotificationPayItForwardDict,
        ChatNotificationPayItForwardKey,
        ChatNotificationPrimePaidUpgradeDict,
        ChatNotificationPrimePaidUpgradeKey,
        ChatNotificationRaidDict,
        ChatNotificationRaidKey,
        ChatNotificationResubDict,
        ChatNotificationResubKey,
        ChatNotificationSubDict,
        ChatNotificationSubGiftDict,
        ChatNotificationSubGiftKey,
        ChatNotificationSubKey,
        ChatNotificationWatchStreakDict,
        ChatNotificationWatchStreakKey,
        ChatUserMessageContentDict,
        ChatUserMessageContentKey,
        ChatUserMessageEmoteDict,
        ChatUserMessageEmoteKey,
        ChatUserMessageFragmentDict,
        ChatUserMessageFragmentKey,
    )

__all__ = (
    'ChannelChatClear',
    'ChannelChatClearUserMessages',
    'ChannelChatMessage',
    'ChannelChatMessageContent',
    'ChannelChatMessageDelete',
    'ChannelChatMessageFragment',
    'ChannelChatNotification',
    'ChannelChatSettingsUpdate',
    'ChannelChatUserMessageHold',
    'ChannelChatUserMessageUpdate',
    'ChannelSharedChatBegin',
    'ChannelSharedChatEnd',
    'ChannelSharedChatUpdate',
    'ChatBadge',
    'ChatMessageCheer',
    'ChatMessageCheermote',
    'ChatMessageEmote',
    'ChatMessageGif',
    'ChatMessageReply',
    'ChatNotificationAnnouncement',
    'ChatNotificationBitsBadgeTier',
    'ChatNotificationCharityDonation',
    'ChatNotificationCommunitySubGift',
    'ChatNotificationFragment',
    'ChatNotificationGiftPaidUpgrade',
    'ChatNotificationGiftedDropsSummary',
    'ChatNotificationMessage',
    'ChatNotificationModiversary',
    'ChatNotificationPayItForward',
    'ChatNotificationPrimePaidUpgrade',
    'ChatNotificationRaid',
    'ChatNotificationResub',
    'ChatNotificationSub',
    'ChatNotificationSubGift',
    'ChatNotificationWatchStreak',
    'ChatUserMessageContent',
    'ChatUserMessageEmote',
    'ChatUserMessageFragment',
)





def _optional_mention(data: ChatMessageMentionDict | None) -> User | None:
    if data is None:
        return None
    return User(
        {
            'id': data['user_id'],
            'login': data['user_login'],
            'name': data['user_name'],
        }
    )


class ChannelChatSettingsUpdate:
    """
    Event payload raised when chat room settings change in a channel.

    Methods
    -------
    broadcaster
        Broadcaster whose chat settings were updated.
    emote_mode
        Whether chat messages must contain only emotes.
    follower_mode
        Whether the chat room is restricted to followers.
    follower_mode_duration_minutes
        Minutes followers must have followed to chat, or ``None``.
    slow_mode
        Whether a message rate limit delay is active.
    slow_mode_wait_time_seconds
        Seconds users must wait between messages, or ``None``.
    subscriber_mode
        Whether only subscribers can talk in chat.
    unique_chat_mode
        Whether users must post only unique messages.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelChatSettingsUpdateDict) -> None:
        self._data: ChannelChatSettingsUpdateDict = data

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['emote_mode']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['follower_mode']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['follower_mode_duration_minutes']) -> int | None: ...

    @overload
    def __getitem__(self, key: Literal['slow_mode']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['slow_mode_wait_time_seconds']) -> int | None: ...

    @overload
    def __getitem__(self, key: Literal['subscriber_mode']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['unique_chat_mode']) -> bool: ...

    def __getitem__(self, key: ChannelChatSettingsUpdateKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelChatSettingsUpdate(broadcaster={self.broadcaster!r}, "
            f"emote_mode={self.emote_mode!r}, "
            f"follower_mode={self.follower_mode!r}, "
            f"follower_mode_duration_minutes={self.follower_mode_duration_minutes!r}, "
            f"slow_mode={self.slow_mode!r}, "
            f"slow_mode_wait_time_seconds={self.slow_mode_wait_time_seconds!r}, "
            f"subscriber_mode={self.subscriber_mode!r}, "
            f"unique_chat_mode={self.unique_chat_mode!r})"
        )

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster whose chat settings were updated.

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
    def emote_mode(self) -> bool:
        """
        Whether chat messages must contain only emotes.

        Returns
        -------
        bool
            ``True`` if emote-only mode is active; otherwise ``False``.
        """
        return self._data['emote_mode']

    @property
    def follower_mode(self) -> bool:
        """
        Whether the chat room is restricted to followers only.

        Returns
        -------
        bool
            ``True`` if follower-only mode is active; otherwise ``False``.
        """
        return self._data['follower_mode']

    @property
    def follower_mode_duration_minutes(self) -> int | None:
        """
        Length of time, in minutes, that followers must have followed to chat.

        Returns
        -------
        int | None
            Required follow duration in minutes, or ``None`` if
            ``follower_mode`` is ``False``.
        """
        return self._data['follower_mode_duration_minutes']

    @property
    def slow_mode(self) -> bool:
        """
        Whether the broadcaster limits how often users may send messages.

        Returns
        -------
        bool
            ``True`` if slow mode is active; otherwise ``False``.
        """
        return self._data['slow_mode']

    @property
    def slow_mode_wait_time_seconds(self) -> int | None:
        """
        Amount of time, in seconds, that users must wait between messages.

        Returns
        -------
        int | None
            Wait time in seconds, or ``None`` if ``slow_mode`` is ``False``.
        """
        return self._data['slow_mode_wait_time_seconds']

    @property
    def subscriber_mode(self) -> bool:
        """
        Whether only subscribers can talk in the chat room.

        Returns
        -------
        bool
            ``True`` if subscriber-only mode is active; otherwise ``False``.
        """
        return self._data['subscriber_mode']

    @property
    def unique_chat_mode(self) -> bool:
        """
        Whether users must post only unique messages in the chat room.

        Returns
        -------
        bool
            ``True`` if unique chat mode is active; otherwise ``False``.
        """
        return self._data['unique_chat_mode']

    def to_dict(self) -> ChannelChatSettingsUpdateDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelChatSettingsUpdateDict
            Copy of the event data.
        """
        return self._data.copy()


class ChannelChatClear:
    """
    Event payload raised when all messages are cleared from a chat room.

    Methods
    -------
    broadcaster
        Broadcaster whose chat room was cleared.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelChatClearDict) -> None:
        self._data: ChannelChatClearDict = data

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_login']) -> str: ...

    def __getitem__(self, key: ChannelChatClearKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return f"ChannelChatClear(broadcaster={self.broadcaster!r})"

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster whose chat room was cleared.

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

    def to_dict(self) -> ChannelChatClearDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelChatClearDict
            Copy of the event data.
        """
        return self._data.copy()


class ChannelChatClearUserMessages:
    """
    Event payload raised when a user's messages are cleared from chat.

    Methods
    -------
    broadcaster
        Broadcaster whose chat room had the user's messages cleared.
    target_user
        User whose messages were deleted due to a ban or timeout.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelChatClearUserMessagesDict) -> None:
        self._data: ChannelChatClearUserMessagesDict = data

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['target_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['target_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['target_user_login']) -> str: ...

    def __getitem__(self, key: ChannelChatClearUserMessagesKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelChatClearUserMessages(broadcaster={self.broadcaster!r}, "
            f"target_user={self.target_user!r})"
        )

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster whose chat room had the user's messages cleared.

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
    def target_user(self) -> User:
        """
        User that was banned or put in a timeout, clearing their messages.

        Returns
        -------
        User
            Target user identity.
        """
        return User(
            {
                'id': self._data['target_user_id'],
                'login': self._data['target_user_login'],
                'name': self._data['target_user_name'],
            }
        )

    def to_dict(self) -> ChannelChatClearUserMessagesDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelChatClearUserMessagesDict
            Copy of the event data.
        """
        return self._data.copy()


class ChatMessageCheermote:
    """
    Cheermote metadata within a chat message fragment.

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

    def __init__(self, data: ChatMessageCheermoteDict) -> None:
        self._data: ChatMessageCheermoteDict = data

    @overload
    def __getitem__(self, key: Literal['prefix']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['bits']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['tier']) -> int: ...

    def __getitem__(self, key: ChatMessageCheermoteKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChatMessageCheermote(prefix={self.prefix!r}, "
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

    def to_dict(self) -> ChatMessageCheermoteDict:
        """
        Return a shallow copy of the underlying cheermote dictionary.

        Returns
        -------
        ChatMessageCheermoteDict
            Copy of the cheermote data.
        """
        return self._data.copy()


class ChatMessageEmote:
    """
    Emote metadata within a chat message fragment.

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

    def __init__(self, data: ChatMessageEmoteDict) -> None:
        self._data: ChatMessageEmoteDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['emote_set_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['owner_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['format']) -> List[str]: ...

    def __getitem__(self, key: ChatMessageEmoteKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChatMessageEmote(id={self.id!r}, "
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
        if not isinstance(other, ChatMessageEmote):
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

    def to_dict(self) -> ChatMessageEmoteDict:
        """
        Return a shallow copy of the underlying emote dictionary.

        Returns
        -------
        ChatMessageEmoteDict
            Copy of the emote data.
        """
        return self._data.copy()


class ChatMessageGif:
    """
    GIF metadata within a chat message fragment.

    Methods
    -------
    id
        ID that uniquely identifies the GIF.
    url
        URL of the GIF asset.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChatMessageGifDict) -> None:
        self._data: ChatMessageGifDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['url']) -> str: ...

    def __getitem__(self, key: ChatMessageGifKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return f"ChatMessageGif(id={self.id!r}, url={self.url!r})"

    @property
    def id(self) -> str:
        """
        ID that uniquely identifies this GIF.

        Returns
        -------
        str
            GIF ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ChatMessageGif):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def url(self) -> str:
        """
        URL of the GIF asset.

        Returns
        -------
        str
            Full GIF asset URL.
        """
        return self._data['url']

    def to_dict(self) -> ChatMessageGifDict:
        """
        Return a shallow copy of the underlying GIF dictionary.

        Returns
        -------
        ChatMessageGifDict
            Copy of the GIF data.
        """
        return self._data.copy()


class ChannelChatMessageFragment:
    """
    Single fragment of a structured chat message.

    Methods
    -------
    type
        Fragment type (``'text'``, ``'cheermote'``, ``'emote'``, ``'mention'``,
        or ``'gif'``).
    text
        Message text in the fragment.
    cheermote
        Cheermote metadata if the fragment is a Cheermote.
    emote
        Emote metadata if the fragment is an emote.
    mention
        Mentioned user if the fragment is a mention.
    gif
        GIF metadata if the fragment is a GIF.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelChatMessageFragmentDict) -> None:
        self._data: ChannelChatMessageFragmentDict = data

    @overload
    def __getitem__(self, key: Literal['type']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['text']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['cheermote']) -> ChatMessageCheermoteDict | None: ...

    @overload
    def __getitem__(self, key: Literal['emote']) -> ChatMessageEmoteDict | None: ...

    @overload
    def __getitem__(self, key: Literal['mention']) -> ChatMessageMentionDict | None: ...

    @overload
    def __getitem__(self, key: Literal['gif']) -> ChatMessageGifDict | None: ...

    def __getitem__(self, key: ChannelChatMessageFragmentKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelChatMessageFragment(type={self.type!r}, "
            f"text={self.text!r}, "
            f"cheermote={self.cheermote!r}, "
            f"emote={self.emote!r}, "
            f"mention={self.mention!r}, "
            f"gif={self.gif!r})"
        )

    @property
    def type(self) -> str:
        """
        Type of message fragment.

        Returns
        -------
        str
            Fragment type (``'text'``, ``'cheermote'``, ``'emote'``,
            ``'mention'``, or ``'gif'``).
        """
        return self._data['type']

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
    def cheermote(self) -> ChatMessageCheermote | None:
        """
        Metadata pertaining to the Cheermote, if applicable.

        Returns
        -------
        ChatMessageCheermote | None
            Cheermote metadata, or ``None``.
        """
        cheermote = self._data['cheermote']
        return ChatMessageCheermote(cheermote) if cheermote is not None else None

    @property
    def emote(self) -> ChatMessageEmote | None:
        """
        Metadata pertaining to the emote, if applicable.

        Returns
        -------
        ChatMessageEmote | None
            Emote metadata, or ``None``.
        """
        emote = self._data['emote']
        return ChatMessageEmote(emote) if emote is not None else None

    @property
    def mention(self) -> User | None:
        """
        Mentioned user, if the fragment is a mention.

        Returns
        -------
        User | None
            Mentioned user identity, or ``None``.
        """
        return _optional_mention(self._data['mention'])

    @property
    def gif(self) -> ChatMessageGif | None:
        """
        Metadata pertaining to the GIF, if applicable.

        Returns
        -------
        ChatMessageGif | None
            GIF metadata, or ``None``.
        """
        gif = self._data['gif']
        return ChatMessageGif(gif) if gif is not None else None

    def to_dict(self) -> ChannelChatMessageFragmentDict:
        """
        Return a shallow copy of the underlying fragment dictionary.

        Returns
        -------
        ChannelChatMessageFragmentDict
            Copy of the fragment data.
        """
        return self._data.copy()


class ChannelChatMessageContent:
    """
    Structured chat message text and fragments.

    Methods
    -------
    text
        Chat message in plain text.
    fragments
        Ordered list of chat message fragments.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelChatMessageContentDict) -> None:
        self._data: ChannelChatMessageContentDict = data

    @overload
    def __getitem__(self, key: Literal['text']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['fragments']) -> List[ChannelChatMessageFragmentDict]: ...

    def __getitem__(self, key: ChannelChatMessageContentKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return f"ChannelChatMessageContent(text={self.text!r}, fragments={self.fragments!r})"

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
    def fragments(self) -> List[ChannelChatMessageFragment]:
        """
        Ordered list of chat message fragments.

        Returns
        -------
        List[ChannelChatMessageFragment]
            Message fragments.
        """
        return [ChannelChatMessageFragment(f) for f in self._data['fragments']]

    def to_dict(self) -> ChannelChatMessageContentDict:
        """
        Return a shallow copy of the underlying message dictionary.

        Returns
        -------
        ChannelChatMessageContentDict
            Copy of the message data.
        """
        return self._data.copy()


class ChatBadge:
    """
    Chat badge displayed next to a chatter's name.

    Methods
    -------
    set_id
        ID identifying the badge set.
    id
        ID identifying the badge version.
    info
        Metadata related to the badge, or an empty string.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChatBadgeDict) -> None:
        self._data: ChatBadgeDict = data

    @overload
    def __getitem__(self, key: Literal['set_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['info']) -> str: ...

    def __getitem__(self, key: ChatBadgeKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return f"ChatBadge(set_id={self.set_id!r}, id={self.id!r}, info={self.info!r})"

    @property
    def set_id(self) -> str:
        """
        ID that identifies this set of chat badges.

        Returns
        -------
        str
            Badge set ID.
        """
        return self._data['set_id']

    @property
    def id(self) -> str:
        """
        ID that identifies this version of the badge.

        Returns
        -------
        str
            Badge version ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ChatBadge):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def info(self) -> str:
        """
        Metadata related to the badge, or an empty string if none.

        Returns
        -------
        str
            Badge metadata string.
        """
        return self._data['info']

    def to_dict(self) -> ChatBadgeDict:
        """
        Return a shallow copy of the underlying badge dictionary.

        Returns
        -------
        ChatBadgeDict
            Copy of the badge data.
        """
        return self._data.copy()


class ChatMessageCheer:
    """
    Cheer metadata when a chat message includes Bits.

    Methods
    -------
    bits
        Amount of Bits the user cheered.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChatMessageCheerDict) -> None:
        self._data: ChatMessageCheerDict = data

    def __getitem__(self, key: ChatMessageCheerKey) -> int:
        return self._data[key]

    def __repr__(self) -> str:
        return f"ChatMessageCheer(bits={self.bits!r})"

    @property
    def bits(self) -> int:
        """
        Amount of Bits the user cheered.

        Returns
        -------
        int
            Bits amount.
        """
        return self._data['bits']

    def to_dict(self) -> ChatMessageCheerDict:
        """
        Return a shallow copy of the underlying cheer dictionary.

        Returns
        -------
        ChatMessageCheerDict
            Copy of the cheer data.
        """
        return self._data.copy()


class ChatMessageReply:
    """
    Reply metadata when a chat message is a reply to another message.

    Methods
    -------
    parent_message_id
        ID of the parent message being replied to.
    parent_message_body
        Body text of the parent message.
    parent_user
        Sender of the parent message.
    thread_message_id
        ID of the root parent message of the reply thread.
    thread_user
        Sender of the root parent message of the reply thread.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChatMessageReplyDict) -> None:
        self._data: ChatMessageReplyDict = data

    @overload
    def __getitem__(self, key: Literal['parent_message_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['parent_message_body']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['parent_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['parent_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['parent_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['thread_message_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['thread_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['thread_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['thread_user_login']) -> str: ...

    def __getitem__(self, key: ChatMessageReplyKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChatMessageReply(parent_message_id={self.parent_message_id!r}, "
            f"parent_message_body={self.parent_message_body!r}, "
            f"parent_user={self.parent_user!r}, "
            f"thread_message_id={self.thread_message_id!r}, "
            f"thread_user={self.thread_user!r})"
        )

    @property
    def parent_message_id(self) -> str:
        """
        ID that uniquely identifies the parent message being replied to.

        Returns
        -------
        str
            Parent message ID.
        """
        return self._data['parent_message_id']

    @property
    def parent_message_body(self) -> str:
        """
        Message body of the parent message.

        Returns
        -------
        str
            Parent message text.
        """
        return self._data['parent_message_body']

    @property
    def parent_user(self) -> User:
        """
        Sender of the parent message.

        Returns
        -------
        User
            Parent message sender identity.
        """
        return User(
            {
                'id': self._data['parent_user_id'],
                'login': self._data['parent_user_login'],
                'name': self._data['parent_user_name'],
            }
        )

    @property
    def thread_message_id(self) -> str:
        """
        ID that identifies the parent message of the reply thread.

        Returns
        -------
        str
            Thread root message ID.
        """
        return self._data['thread_message_id']

    @property
    def thread_user(self) -> User:
        """
        Sender of the thread's parent message.

        Returns
        -------
        User
            Thread root sender identity.
        """
        return User(
            {
                'id': self._data['thread_user_id'],
                'login': self._data['thread_user_login'],
                'name': self._data['thread_user_name'],
            }
        )

    def to_dict(self) -> ChatMessageReplyDict:
        """
        Return a shallow copy of the underlying reply dictionary.

        Returns
        -------
        ChatMessageReplyDict
            Copy of the reply data.
        """
        return self._data.copy()


class ChannelChatMessage:
    """
    Event payload raised when any user sends a message to a channel's chat room.

    Methods
    -------
    broadcaster
        Broadcaster whose chat room received the message.
    chatter
        User who sent the message.
    message_id
        UUID identifying the message.
    message
        Structured chat message.
    message_type
        Type of chat message.
    badges
        List of chat badges for the chatter.
    cheer
        Cheer metadata if the message is a cheer.
    color
        Hexadecimal RGB color of the user's name in chat.
    reply
        Reply metadata if the message is a reply.
    channel_points_custom_reward_id
        ID of a redeemed custom Channel Points reward, if applicable.
    channel_points_animation_id
        Animation ID for a Power-ups message effect, if applicable.
    source_broadcaster
        Source channel broadcaster in Shared Chat, if applicable.
    source_message_id
        Source message UUID in Shared Chat, if applicable.
    source_badges
        Chatter's badges in the source channel in Shared Chat, if applicable.
    is_source_only
        Whether the message was sent only to the source channel in Shared Chat.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelChatMessageDict) -> None:
        self._data: ChannelChatMessageDict = data

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['chatter_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['chatter_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['chatter_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['message_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['message']) -> ChannelChatMessageContentDict: ...

    @overload
    def __getitem__(self, key: Literal['message_type']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['badges']) -> List[ChatBadgeDict]: ...

    @overload
    def __getitem__(self, key: Literal['cheer']) -> ChatMessageCheerDict | None: ...

    @overload
    def __getitem__(self, key: Literal['color']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['reply']) -> ChatMessageReplyDict | None: ...

    @overload
    def __getitem__(self, key: Literal['channel_points_custom_reward_id']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['channel_points_animation_id']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['source_broadcaster_user_id']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['source_broadcaster_user_name']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['source_broadcaster_user_login']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['source_message_id']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['source_badges']) -> List[ChatBadgeDict] | None: ...

    @overload
    def __getitem__(self, key: Literal['is_source_only']) -> bool | None: ...

    def __getitem__(self, key: ChannelChatMessageKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelChatMessage(broadcaster={self.broadcaster!r}, "
            f"chatter={self.chatter!r}, "
            f"message_id={self.message_id!r}, "
            f"message={self.message!r}, "
            f"message_type={self.message_type!r}, "
            f"badges={self.badges!r}, "
            f"cheer={self.cheer!r}, "
            f"color={self.color!r}, "
            f"reply={self.reply!r}, "
            f"channel_points_custom_reward_id={self.channel_points_custom_reward_id!r}, "
            f"channel_points_animation_id={self.channel_points_animation_id!r}, "
            f"source_broadcaster={self.source_broadcaster!r}, "
            f"source_message_id={self.source_message_id!r}, "
            f"source_badges={self.source_badges!r}, "
            f"is_source_only={self.is_source_only!r})"
        )

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster whose chat room received the message.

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
    def chatter(self) -> User:
        """
        User that sent the message.

        Returns
        -------
        User
            Chatter identity.
        """
        return User(
            {
                'id': self._data['chatter_user_id'],
                'login': self._data['chatter_user_login'],
                'name': self._data['chatter_user_name'],
            }
        )

    @property
    def message_id(self) -> str:
        """
        UUID that identifies the message.

        Returns
        -------
        str
            Message UUID.
        """
        return self._data['message_id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ChannelChatMessage):
            return NotImplemented
        return self.message_id == other.message_id

    def __hash__(self) -> int:
        return hash(self.message_id)

    @property
    def message(self) -> ChannelChatMessageContent:
        """
        Structured chat message.

        Returns
        -------
        ChannelChatMessageContent
            Message content and fragments.
        """
        return ChannelChatMessageContent(self._data['message'])

    @property
    def message_type(self) -> str:
        """
        Type of chat message.

        Returns
        -------
        str
            Message type (such as ``'text'`` or ``'channel_points_highlighted'``).
        """
        return self._data['message_type']

    @property
    def badges(self) -> List[ChatBadge]:
        """
        List of chat badges for the chatter.

        Returns
        -------
        List[ChatBadge]
            Chat badges.
        """
        return [ChatBadge(b) for b in self._data['badges']]

    @property
    def cheer(self) -> ChatMessageCheer | None:
        """
        Cheer metadata if this message is a cheer.

        Returns
        -------
        ChatMessageCheer | None
            Cheer metadata, or ``None``.
        """
        cheer = self._data['cheer']
        return ChatMessageCheer(cheer) if cheer is not None else None

    @property
    def color(self) -> str:
        """
        Hexadecimal RGB color of the user's name in chat, or an empty string.

        Returns
        -------
        str
            Color hex string (for example, ``'#00FF7F'``), or ``''``.
        """
        return self._data['color']

    @property
    def reply(self) -> ChatMessageReply | None:
        """
        Reply metadata if this message is a reply.

        Returns
        -------
        ChatMessageReply | None
            Reply metadata, or ``None``.
        """
        reply = self._data['reply']
        return ChatMessageReply(reply) if reply is not None else None

    @property
    def channel_points_custom_reward_id(self) -> str | None:
        """
        ID of a Channel Points custom reward that was redeemed, if any.

        Returns
        -------
        str | None
            Custom reward ID, or ``None``.
        """
        return self._data['channel_points_custom_reward_id']

    @property
    def channel_points_animation_id(self) -> str | None:
        """
        ID for the animation selected as part of a Power-ups message effect.

        Returns
        -------
        str | None
            Animation ID, or ``None`` unless ``message_type`` is
            ``'power_ups_message_effect'``.
        """
        return self._data['channel_points_animation_id']

    @property
    def source_broadcaster(self) -> User:
        """
        Broadcaster of the channel the message was sent from in Shared Chat.

        Returns
        -------
        User
            Source broadcaster identity. Fields are empty strings when sent in
            ``broadcaster``'s own channel.
        """
        return User(
            {
                'id': self._data.get('source_broadcaster_user_id', '') or '',
                'login': self._data.get('source_broadcaster_user_login', '') or '',
                'name': self._data.get('source_broadcaster_user_name', '') or '',
            }
        )

    @property
    def source_message_id(self) -> str | None:
        """
        UUID of the source message from the originating Shared Chat channel.

        Returns
        -------
        str | None
            Source message UUID, or ``None``.
        """
        return self._data['source_message_id']

    @property
    def source_badges(self) -> List[ChatBadge] | None:
        """
        Chatter's badges in the originating Shared Chat channel, if applicable.

        Returns
        -------
        List[ChatBadge] | None
            Source channel badges, or ``None``.
        """
        badges = self._data['source_badges']
        return [ChatBadge(b) for b in badges] if badges is not None else None

    @property
    def is_source_only(self) -> bool | None:
        """
        Whether a message in a Shared Chat session was sent only to the source channel.

        Returns
        -------
        bool | None
            ``True``/``False`` during a Shared Chat session, or ``None``
            outside Shared Chat.
        """
        return self._data['is_source_only']

    def to_dict(self) -> ChannelChatMessageDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelChatMessageDict
            Copy of the event data.
        """
        return self._data.copy()


class ChannelChatMessageDelete:
    """
    Event payload raised when a specific message is removed from chat.

    Methods
    -------
    broadcaster
        Broadcaster whose chat room had the message deleted.
    target_user
        User whose message was deleted.
    message_id
        UUID of the message that was removed.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelChatMessageDeleteDict) -> None:
        self._data: ChannelChatMessageDeleteDict = data

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['target_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['target_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['target_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['message_id']) -> str: ...

    def __getitem__(self, key: ChannelChatMessageDeleteKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelChatMessageDelete(broadcaster={self.broadcaster!r}, "
            f"target_user={self.target_user!r}, "
            f"message_id={self.message_id!r})"
        )

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster whose chat room had the message deleted.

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
    def target_user(self) -> User:
        """
        User whose message was deleted.

        Returns
        -------
        User
            Target user identity.
        """
        return User(
            {
                'id': self._data['target_user_id'],
                'login': self._data['target_user_login'],
                'name': self._data['target_user_name'],
            }
        )

    @property
    def message_id(self) -> str:
        """
        UUID that identifies the message that was removed.

        Returns
        -------
        str
            Deleted message UUID.
        """
        return self._data['message_id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ChannelChatMessageDelete):
            return NotImplemented
        return self.message_id == other.message_id

    def __hash__(self) -> int:
        return hash(self.message_id)

    def to_dict(self) -> ChannelChatMessageDeleteDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelChatMessageDeleteDict
            Copy of the event data.
        """
        return self._data.copy()


class ChatNotificationFragment:
    """
    Single fragment of a chat notification message.

    Methods
    -------
    type
        Fragment type (``'text'``, ``'emote'``, or ``'mention'``).
    text
        Message text in the fragment.
    emote
        Emote metadata if the fragment is an emote.
    mention
        Mentioned user if the fragment is a mention.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChatNotificationFragmentDict) -> None:
        self._data: ChatNotificationFragmentDict = data

    @overload
    def __getitem__(self, key: Literal['type']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['text']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['cheermote']) -> None: ...

    @overload
    def __getitem__(self, key: Literal['emote']) -> ChatMessageEmoteDict | None: ...

    @overload
    def __getitem__(self, key: Literal['mention']) -> ChatMessageMentionDict | None: ...

    def __getitem__(self, key: ChatNotificationFragmentKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChatNotificationFragment(type={self.type!r}, "
            f"text={self.text!r}, "
            f"emote={self.emote!r}, "
            f"mention={self.mention!r})"
        )

    @property
    def type(self) -> str:
        """
        Type of message fragment.

        Returns
        -------
        str
            Fragment type (``'text'``, ``'emote'``, or ``'mention'``).
        """
        return self._data['type']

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
    def emote(self) -> ChatMessageEmote | None:
        """
        Metadata pertaining to the emote, if applicable.

        Returns
        -------
        ChatMessageEmote | None
            Emote metadata, or ``None``.
        """
        emote = self._data['emote']
        return ChatMessageEmote(emote) if emote is not None else None

    @property
    def mention(self) -> User | None:
        """
        Mentioned user, if the fragment is a mention.

        Returns
        -------
        User | None
            Mentioned user identity, or ``None``.
        """
        return _optional_mention(self._data['mention'])

    def to_dict(self) -> ChatNotificationFragmentDict:
        """
        Return a shallow copy of the underlying fragment dictionary.

        Returns
        -------
        ChatNotificationFragmentDict
            Copy of the fragment data.
        """
        return self._data.copy()


class ChatNotificationMessage:
    """
    Structured chat message included in a chat notification.

    Methods
    -------
    text
        Chat message in plain text.
    fragments
        Ordered list of chat message fragments.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChatNotificationMessageDict) -> None:
        self._data: ChatNotificationMessageDict = data

    @overload
    def __getitem__(self, key: Literal['text']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['fragments']) -> List[ChatNotificationFragmentDict]: ...

    def __getitem__(self, key: ChatNotificationMessageKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return f"ChatNotificationMessage(text={self.text!r}, fragments={self.fragments!r})"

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
    def fragments(self) -> List[ChatNotificationFragment]:
        """
        Ordered list of chat message fragments.

        Returns
        -------
        List[ChatNotificationFragment]
            Message fragments.
        """
        return [ChatNotificationFragment(f) for f in self._data['fragments']]

    def to_dict(self) -> ChatNotificationMessageDict:
        """
        Return a shallow copy of the underlying message dictionary.

        Returns
        -------
        ChatNotificationMessageDict
            Copy of the message data.
        """
        return self._data.copy()


class ChatNotificationSub:
    """
    Subscription details for a ``sub`` chat notification.

    Methods
    -------
    sub_tier
        Subscription tier (``'1000'``, ``'2000'``, or ``'3000'``).
    is_prime
        Whether the subscription was obtained through Amazon Prime.
    is_free_trial
        Whether the notice is for the start of a free trial.
    duration_months
        Number of months the subscription is for.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChatNotificationSubDict) -> None:
        self._data: ChatNotificationSubDict = data

    @overload
    def __getitem__(self, key: Literal['sub_tier']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['is_prime']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['is_free_trial']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['duration_months']) -> int: ...

    def __getitem__(self, key: ChatNotificationSubKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChatNotificationSub(sub_tier={self.sub_tier!r}, "
            f"is_prime={self.is_prime!r}, "
            f"is_free_trial={self.is_free_trial!r}, "
            f"duration_months={self.duration_months!r})"
        )

    @property
    def sub_tier(self) -> str:
        """
        Type of subscription plan being used.

        Returns
        -------
        str
            Subscription tier (``'1000'``, ``'2000'``, or ``'3000'``).
        """
        return self._data['sub_tier']

    @property
    def is_prime(self) -> bool:
        """
        Whether the subscription was obtained through Amazon Prime.

        Returns
        -------
        bool
            ``True`` if Prime; otherwise ``False``.
        """
        return self._data['is_prime']

    @property
    def is_free_trial(self) -> bool:
        """
        Whether the notice is for the start of a free trial.

        Returns
        -------
        bool
            ``True`` if for the start of a free trial; otherwise ``False``.
        """
        return self._data['is_free_trial']

    @property
    def duration_months(self) -> int:
        """
        Number of months the subscription is for.

        Returns
        -------
        int
            Subscription duration in months.
        """
        return self._data['duration_months']

    def to_dict(self) -> ChatNotificationSubDict:
        """
        Return a shallow copy of the underlying sub notification dictionary.

        Returns
        -------
        ChatNotificationSubDict
            Copy of the sub notification data.
        """
        return self._data.copy()


class ChatNotificationResub:
    """
    Resubscription details for a ``resub`` chat notification.

    Methods
    -------
    cumulative_months
        Total number of months the user has subscribed.
    duration_months
        Number of months the subscription is for.
    streak_months
        Consecutive months subscribed, or ``None`` if not shared.
    sub_tier
        Subscription tier (``'1000'``, ``'2000'``, or ``'3000'``).
    is_prime
        Whether the subscription is a Prime subscription.
    is_free_trial
        Whether the notice is for the start of a free trial.
    is_gift
        Whether the resub was a result of a gift.
    gifter_is_anonymous
        Whether the gift was anonymous, if gifted.
    gifter
        Subscription gifter, if gifted and non-anonymous.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChatNotificationResubDict) -> None:
        self._data: ChatNotificationResubDict = data

    @overload
    def __getitem__(self, key: Literal['cumulative_months']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['duration_months']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['streak_months']) -> int | None: ...

    @overload
    def __getitem__(self, key: Literal['sub_tier']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['is_prime']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['is_free_trial']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['is_gift']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['gifter_is_anonymous']) -> bool | None: ...

    @overload
    def __getitem__(self, key: Literal['gifter_user_id']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['gifter_user_name']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['gifter_user_login']) -> str | None: ...

    def __getitem__(self, key: ChatNotificationResubKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChatNotificationResub(cumulative_months={self.cumulative_months!r}, "
            f"duration_months={self.duration_months!r}, "
            f"streak_months={self.streak_months!r}, "
            f"sub_tier={self.sub_tier!r}, "
            f"is_prime={self.is_prime!r}, "
            f"is_free_trial={self.is_free_trial!r}, "
            f"is_gift={self.is_gift!r}, "
            f"gifter_is_anonymous={self.gifter_is_anonymous!r}, "
            f"gifter={self.gifter!r})"
        )

    @property
    def cumulative_months(self) -> int:
        """
        Total number of months the user has subscribed.

        Returns
        -------
        int
            Cumulative subscribed months.
        """
        return self._data['cumulative_months']

    @property
    def duration_months(self) -> int:
        """
        Number of months the subscription is for.

        Returns
        -------
        int
            Subscription duration in months.
        """
        return self._data['duration_months']

    @property
    def streak_months(self) -> int | None:
        """
        Number of consecutive months the user has been subscribed, if shared.

        Returns
        -------
        int | None
            Consecutive streak months, or ``None`` if not shared.
        """
        return self._data['streak_months']

    @property
    def sub_tier(self) -> str:
        """
        Type of subscription plan being used.

        Returns
        -------
        str
            Subscription tier (``'1000'``, ``'2000'``, or ``'3000'``).
        """
        return self._data['sub_tier']

    @property
    def is_prime(self) -> bool:
        """
        Whether this subscription is a Prime subscription.

        Returns
        -------
        bool
            ``True`` if Prime; otherwise ``False``.
        """
        return self._data['is_prime']

    @property
    def is_free_trial(self) -> bool:
        """
        Whether the notice is for the start of a free trial.

        Returns
        -------
        bool
            ``True`` if for the start of a free trial; otherwise ``False``.
        """
        return self._data['is_free_trial']

    @property
    def is_gift(self) -> bool:
        """
        Whether the resub was a result of a gift.

        Returns
        -------
        bool
            ``True`` if gifted; otherwise ``False``.
        """
        return self._data['is_gift']

    @property
    def gifter_is_anonymous(self) -> bool | None:
        """
        Whether the gift was anonymous, or ``None`` if ``is_gift`` is ``False``.

        Returns
        -------
        bool | None
            ``True`` if anonymous, ``False`` if not, or ``None`` if not a gift.
        """
        return self._data['gifter_is_anonymous']

    @property
    def gifter(self) -> User:
        """
        Subscription gifter, if gifted and not anonymous.

        Returns
        -------
        User
            Gifter identity. Fields are empty strings when not a gift or
            when the gift is anonymous.
        """
        return User(
            {
                'id': self._data.get('gifter_user_id', '') or '',
                'login': self._data.get('gifter_user_login', '') or '',
                'name': self._data.get('gifter_user_name', '') or '',
            }
        )

    def to_dict(self) -> ChatNotificationResubDict:
        """
        Return a shallow copy of the underlying resub notification dictionary.

        Returns
        -------
        ChatNotificationResubDict
            Copy of the resub notification data.
        """
        return self._data.copy()


class ChatNotificationSubGift:
    """
    Gift subscription details for a ``sub_gift`` chat notification.

    Methods
    -------
    duration_months
        Number of months the subscription is for.
    cumulative_total
        Number of gifts the gifter has given in this channel, if available.
    recipient
        Subscription gift recipient.
    sub_tier
        Subscription tier (``'1000'``, ``'2000'``, or ``'3000'``).
    community_gift_id
        ID of the associated community gift, if applicable.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChatNotificationSubGiftDict) -> None:
        self._data: ChatNotificationSubGiftDict = data

    @overload
    def __getitem__(self, key: Literal['duration_months']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['cumulative_total']) -> int | None: ...

    @overload
    def __getitem__(self, key: Literal['recipient_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['recipient_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['recipient_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['sub_tier']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['community_gift_id']) -> str | None: ...

    def __getitem__(self, key: ChatNotificationSubGiftKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChatNotificationSubGift(duration_months={self.duration_months!r}, "
            f"cumulative_total={self.cumulative_total!r}, "
            f"recipient={self.recipient!r}, "
            f"sub_tier={self.sub_tier!r}, "
            f"community_gift_id={self.community_gift_id!r})"
        )

    @property
    def duration_months(self) -> int:
        """
        Number of months the subscription is for.

        Returns
        -------
        int
            Subscription duration in months.
        """
        return self._data['duration_months']

    @property
    def cumulative_total(self) -> int | None:
        """
        Number of gifts the gifter has given in this channel, if available.

        Returns
        -------
        int | None
            Cumulative gift count, ``0`` if hidden/unavailable, or ``None`` if
            anonymous.
        """
        return self._data['cumulative_total']

    @property
    def recipient(self) -> User:
        """
        Subscription gift recipient.

        Returns
        -------
        User
            Recipient identity.
        """
        return User(
            {
                'id': self._data['recipient_user_id'],
                'login': self._data['recipient_user_login'],
                'name': self._data['recipient_user_name'],
            }
        )

    @property
    def sub_tier(self) -> str:
        """
        Type of subscription plan being used.

        Returns
        -------
        str
            Subscription tier (``'1000'``, ``'2000'``, or ``'3000'``).
        """
        return self._data['sub_tier']

    @property
    def community_gift_id(self) -> str | None:
        """
        ID of the associated community gift, if applicable.

        Returns
        -------
        str | None
            Community gift ID, or ``None``.
        """
        return self._data['community_gift_id']

    def to_dict(self) -> ChatNotificationSubGiftDict:
        """
        Return a shallow copy of the underlying sub gift notification dictionary.

        Returns
        -------
        ChatNotificationSubGiftDict
            Copy of the sub gift notification data.
        """
        return self._data.copy()


class ChatNotificationCommunitySubGift:
    """
    Community gift subscription details for a ``community_sub_gift`` notice.

    Methods
    -------
    id
        ID of the associated community gift.
    total
        Number of subscriptions being gifted.
    sub_tier
        Subscription tier (``'1000'``, ``'2000'``, or ``'3000'``).
    cumulative_total
        Number of gifts the gifter has given in this channel, if available.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChatNotificationCommunitySubGiftDict) -> None:
        self._data: ChatNotificationCommunitySubGiftDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['total']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['sub_tier']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['cumulative_total']) -> int | None: ...

    def __getitem__(self, key: ChatNotificationCommunitySubGiftKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChatNotificationCommunitySubGift(id={self.id!r}, "
            f"total={self.total!r}, "
            f"sub_tier={self.sub_tier!r}, "
            f"cumulative_total={self.cumulative_total!r})"
        )

    @property
    def id(self) -> str:
        """
        ID of the associated community gift.

        Returns
        -------
        str
            Community gift ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ChatNotificationCommunitySubGift):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def total(self) -> int:
        """
        Number of subscriptions being gifted.

        Returns
        -------
        int
            Total gifted subscriptions.
        """
        return self._data['total']

    @property
    def sub_tier(self) -> str:
        """
        Type of subscription plan being used.

        Returns
        -------
        str
            Subscription tier (``'1000'``, ``'2000'``, or ``'3000'``).
        """
        return self._data['sub_tier']

    @property
    def cumulative_total(self) -> int | None:
        """
        Number of gifts the gifter has given in this channel, if available.

        Returns
        -------
        int | None
            Cumulative gift count, ``0`` if hidden/unavailable, or ``None`` if
            anonymous.
        """
        return self._data['cumulative_total']

    def to_dict(self) -> ChatNotificationCommunitySubGiftDict:
        """
        Return a shallow copy of the underlying community gift dictionary.

        Returns
        -------
        ChatNotificationCommunitySubGiftDict
            Copy of the community gift data.
        """
        return self._data.copy()


class ChatNotificationGiftPaidUpgrade:
    """
    Details for a ``gift_paid_upgrade`` chat notification.

    Methods
    -------
    gifter_is_anonymous
        Whether the gift was given anonymously.
    gifter
        User who gifted the subscription, or ``None`` if anonymous.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChatNotificationGiftPaidUpgradeDict) -> None:
        self._data: ChatNotificationGiftPaidUpgradeDict = data

    @overload
    def __getitem__(self, key: Literal['gifter_is_anonymous']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['gifter_user_id']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['gifter_user_name']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['gifter_user_login']) -> str | None: ...

    def __getitem__(self, key: ChatNotificationGiftPaidUpgradeKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChatNotificationGiftPaidUpgrade(gifter_is_anonymous={self.gifter_is_anonymous!r}, "
            f"gifter={self.gifter!r})"
        )

    @property
    def gifter_is_anonymous(self) -> bool:
        """
        Whether the gift was given anonymously.

        Returns
        -------
        bool
            ``True`` if anonymous; otherwise ``False``.
        """
        return self._data['gifter_is_anonymous']

    @property
    def gifter(self) -> User:
        """
        User who gifted the subscription, if not anonymous.

        Returns
        -------
        User
            Gifter identity. Fields are empty strings when the gifter is
            anonymous.
        """
        return User(
            {
                'id': self._data.get('gifter_user_id', '') or '',
                'login': self._data.get('gifter_user_login', '') or '',
                'name': self._data.get('gifter_user_name', '') or '',
            }
        )

    def to_dict(self) -> ChatNotificationGiftPaidUpgradeDict:
        """
        Return a shallow copy of the underlying gift paid upgrade dictionary.

        Returns
        -------
        ChatNotificationGiftPaidUpgradeDict
            Copy of the gift paid upgrade data.
        """
        return self._data.copy()


class ChatNotificationPrimePaidUpgrade:
    """
    Details for a ``prime_paid_upgrade`` chat notification.

    Methods
    -------
    sub_tier
        Subscription tier (``'1000'``, ``'2000'``, or ``'3000'``).
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChatNotificationPrimePaidUpgradeDict) -> None:
        self._data: ChatNotificationPrimePaidUpgradeDict = data

    def __getitem__(self, key: ChatNotificationPrimePaidUpgradeKey) -> str:
        return self._data[key]

    def __repr__(self) -> str:
        return f"ChatNotificationPrimePaidUpgrade(sub_tier={self.sub_tier!r})"

    @property
    def sub_tier(self) -> str:
        """
        Type of subscription plan being used.

        Returns
        -------
        str
            Subscription tier (``'1000'``, ``'2000'``, or ``'3000'``).
        """
        return self._data['sub_tier']

    def to_dict(self) -> ChatNotificationPrimePaidUpgradeDict:
        """
        Return a shallow copy of the underlying Prime paid upgrade dictionary.

        Returns
        -------
        ChatNotificationPrimePaidUpgradeDict
            Copy of the Prime paid upgrade data.
        """
        return self._data.copy()


class ChatNotificationPayItForward:
    """
    Details for a ``pay_it_forward`` chat notification.

    Methods
    -------
    recipient
        User who received the chatter's gift, or ``None`` for community gifts.
    gifter_is_anonymous
        Whether the original gifter was anonymous.
    gifter
        Original gifter, or ``None`` if anonymous.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChatNotificationPayItForwardDict) -> None:
        self._data: ChatNotificationPayItForwardDict = data

    @overload
    def __getitem__(self, key: Literal['recipient_user_id']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['recipient_user_name']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['recipient_user_login']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['gifter_is_anonymous']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['gifter_user_id']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['gifter_user_name']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['gifter_user_login']) -> str | None: ...

    def __getitem__(self, key: ChatNotificationPayItForwardKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChatNotificationPayItForward(recipient={self.recipient!r}, "
            f"gifter_is_anonymous={self.gifter_is_anonymous!r}, "
            f"gifter={self.gifter!r})"
        )

    @property
    def recipient(self) -> User:
        """
        User who received the chatter's gift subscription, if not a community gift.

        Returns
        -------
        User
            Recipient identity. Fields are empty strings when paid forward to
            the community.
        """
        return User(
            {
                'id': self._data.get('recipient_user_id', '') or '',
                'login': self._data.get('recipient_user_login', '') or '',
                'name': self._data.get('recipient_user_name', '') or '',
            }
        )

    @property
    def gifter_is_anonymous(self) -> bool:
        """
        Whether the user who originally gifted the chatter's subscription was anonymous.

        Returns
        -------
        bool
            ``True`` if anonymous; otherwise ``False``.
        """
        return self._data['gifter_is_anonymous']

    @property
    def gifter(self) -> User:
        """
        User who originally gifted the subscription, if not anonymous.

        Returns
        -------
        User
            Original gifter identity. Fields are empty strings when the
            original gifter is anonymous.
        """
        return User(
            {
                'id': self._data.get('gifter_user_id', '') or '',
                'login': self._data.get('gifter_user_login', '') or '',
                'name': self._data.get('gifter_user_name', '') or '',
            }
        )

    def to_dict(self) -> ChatNotificationPayItForwardDict:
        """
        Return a shallow copy of the underlying pay-it-forward dictionary.

        Returns
        -------
        ChatNotificationPayItForwardDict
            Copy of the pay-it-forward data.
        """
        return self._data.copy()


class ChatNotificationRaid:
    """
    Details for a ``raid`` chat notification.

    Methods
    -------
    user
        Broadcaster raiding this channel.
    viewer_count
        Number of viewers raiding this channel.
    profile_image_url
        Profile image URL of the raiding broadcaster.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChatNotificationRaidDict) -> None:
        self._data: ChatNotificationRaidDict = data

    @overload
    def __getitem__(self, key: Literal['user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['viewer_count']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['profile_image_url']) -> str: ...

    def __getitem__(self, key: ChatNotificationRaidKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChatNotificationRaid(user={self.user!r}, "
            f"viewer_count={self.viewer_count!r}, "
            f"profile_image_url={self.profile_image_url!r})"
        )

    @property
    def user(self) -> User:
        """
        Broadcaster raiding this channel.

        Returns
        -------
        User
            Raiding broadcaster identity.
        """
        return User(
            {
                'id': self._data['user_id'],
                'login': self._data['user_login'],
                'name': self._data['user_name'],
            }
        )

    @property
    def viewer_count(self) -> int:
        """
        Number of viewers raiding this channel.

        Returns
        -------
        int
            Viewer count.
        """
        return self._data['viewer_count']

    @property
    def profile_image_url(self) -> str:
        """
        Profile image URL of the broadcaster raiding this channel.

        Returns
        -------
        str
            Profile image URL.
        """
        return self._data['profile_image_url']

    def to_dict(self) -> ChatNotificationRaidDict:
        """
        Return a shallow copy of the underlying raid notification dictionary.

        Returns
        -------
        ChatNotificationRaidDict
            Copy of the raid notification data.
        """
        return self._data.copy()


class ChatNotificationAnnouncement:
    """
    Details for an ``announcement`` chat notification.

    Methods
    -------
    color
        Color used to highlight the announcement.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChatNotificationAnnouncementDict) -> None:
        self._data: ChatNotificationAnnouncementDict = data

    def __getitem__(self, key: ChatNotificationAnnouncementKey) -> str:
        return self._data[key]

    def __repr__(self) -> str:
        return f"ChatNotificationAnnouncement(color={self.color!r})"

    @property
    def color(self) -> str:
        """
        Color used to highlight the announcement, or an empty string.

        Returns
        -------
        str
            Color name (``'PRIMARY'``, ``'BLUE'``, ``'GREEN'``, ``'ORANGE'``,
            or ``'PURPLE'``), or ``''``.
        """
        return self._data['color']

    def to_dict(self) -> ChatNotificationAnnouncementDict:
        """
        Return a shallow copy of the underlying announcement dictionary.

        Returns
        -------
        ChatNotificationAnnouncementDict
            Copy of the announcement data.
        """
        return self._data.copy()


class ChatNotificationBitsBadgeTier:
    """
    Details for a ``bits_badge_tier`` chat notification.

    Methods
    -------
    tier
        Bits badge tier earned.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChatNotificationBitsBadgeTierDict) -> None:
        self._data: ChatNotificationBitsBadgeTierDict = data

    def __getitem__(self, key: ChatNotificationBitsBadgeTierKey) -> int:
        return self._data[key]

    def __repr__(self) -> str:
        return f"ChatNotificationBitsBadgeTier(tier={self.tier!r})"

    @property
    def tier(self) -> int:
        """
        Tier of the Bits badge the user just earned.

        Returns
        -------
        int
            Bits badge tier.
        """
        return self._data['tier']

    def to_dict(self) -> ChatNotificationBitsBadgeTierDict:
        """
        Return a shallow copy of the underlying Bits badge tier dictionary.

        Returns
        -------
        ChatNotificationBitsBadgeTierDict
            Copy of the Bits badge tier data.
        """
        return self._data.copy()


class ChatNotificationCharityDonation:
    """
    Details for a ``charity_donation`` chat notification.

    Methods
    -------
    charity_name
        Name of the charity.
    amount
        Monetary amount donated.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChatNotificationCharityDonationDict) -> None:
        self._data: ChatNotificationCharityDonationDict = data

    @overload
    def __getitem__(self, key: Literal['charity_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['amount']) -> CharityAmountDict: ...

    def __getitem__(self, key: ChatNotificationCharityDonationKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChatNotificationCharityDonation(charity_name={self.charity_name!r}, "
            f"amount={self.amount!r})"
        )

    @property
    def charity_name(self) -> str:
        """
        Name of the charity.

        Returns
        -------
        str
            Charity name.
        """
        return self._data['charity_name']

    @property
    def amount(self) -> CharityAmount:
        """
        Monetary amount that the user donated.

        Returns
        -------
        CharityAmount
            Donation amount.
        """
        return CharityAmount(self._data['amount'])

    def to_dict(self) -> ChatNotificationCharityDonationDict:
        """
        Return a shallow copy of the underlying charity donation dictionary.

        Returns
        -------
        ChatNotificationCharityDonationDict
            Copy of the charity donation data.
        """
        return self._data.copy()


class ChatNotificationWatchStreak:
    """
    Details for a ``watch_streak`` chat notification.

    Methods
    -------
    streak_count
        Consecutive broadcasts watched.
    channel_points_awarded
        Channel Points awarded for the Watch Streak milestone.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChatNotificationWatchStreakDict) -> None:
        self._data: ChatNotificationWatchStreakDict = data

    @overload
    def __getitem__(self, key: Literal['streak_count']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['channel_points_awarded']) -> int: ...

    def __getitem__(self, key: ChatNotificationWatchStreakKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChatNotificationWatchStreak(streak_count={self.streak_count!r}, "
            f"channel_points_awarded={self.channel_points_awarded!r})"
        )

    @property
    def streak_count(self) -> int:
        """
        Number of consecutive broadcasts for which the user has been watching.

        Returns
        -------
        int
            Watch streak count.
        """
        return self._data['streak_count']

    @property
    def channel_points_awarded(self) -> int:
        """
        Number of Channel Points awarded for the Watch Streak milestone.

        Returns
        -------
        int
            Awarded Channel Points.
        """
        return self._data['channel_points_awarded']

    def to_dict(self) -> ChatNotificationWatchStreakDict:
        """
        Return a shallow copy of the underlying watch streak dictionary.

        Returns
        -------
        ChatNotificationWatchStreakDict
            Copy of the watch streak data.
        """
        return self._data.copy()


class ChatNotificationModiversary:
    """
    Details for a ``modiversary`` chat notification.

    Methods
    -------
    months
        Number of months the user has been a moderator in the channel.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChatNotificationModiversaryDict) -> None:
        self._data: ChatNotificationModiversaryDict = data

    def __getitem__(self, key: ChatNotificationModiversaryKey) -> int:
        return self._data[key]

    def __repr__(self) -> str:
        return f"ChatNotificationModiversary(months={self.months!r})"

    @property
    def months(self) -> int:
        """
        Number of months the user has been a moderator in this channel.

        Returns
        -------
        int
            Moderator tenure in months.
        """
        return self._data['months']

    def to_dict(self) -> ChatNotificationModiversaryDict:
        """
        Return a shallow copy of the underlying modiversary dictionary.

        Returns
        -------
        ChatNotificationModiversaryDict
            Copy of the modiversary data.
        """
        return self._data.copy()


class ChatNotificationGiftedDropsSummary:
    """
    Details for a ``gifted_drops_summary`` chat notification.

    Methods
    -------
    recipient_count
        Number of users who received a gifted Drop.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChatNotificationGiftedDropsSummaryDict) -> None:
        self._data: ChatNotificationGiftedDropsSummaryDict = data

    def __getitem__(self, key: ChatNotificationGiftedDropsSummaryKey) -> int:
        return self._data[key]

    def __repr__(self) -> str:
        return f"ChatNotificationGiftedDropsSummary(recipient_count={self.recipient_count!r})"

    @property
    def recipient_count(self) -> int:
        """
        Number of users who received a gifted Drop.

        Returns
        -------
        int
            Recipient count.
        """
        return self._data['recipient_count']

    def to_dict(self) -> ChatNotificationGiftedDropsSummaryDict:
        """
        Return a shallow copy of the underlying gifted Drops summary dictionary.

        Returns
        -------
        ChatNotificationGiftedDropsSummaryDict
            Copy of the gifted Drops summary data.
        """
        return self._data.copy()


class ChannelChatNotification:
    """
    Event payload raised when a chat notification event occurs in a channel.

    Methods
    -------
    broadcaster
        Broadcaster whose chat room received the notification.
    chatter
        Chatter associated with the notice, or ``None`` if anonymous.
    chatter_is_anonymous
        Whether the chatter is anonymous.
    color
        Hexadecimal RGB color of the user's name in chat.
    badges
        List of chat badges for the chatter.
    system_message
        System message shown in chat for the notice.
    message_id
        UUID identifying the message.
    message
        Structured chat message accompanying the notice.
    notice_type
        Type of notice.
    sub
        Subscription details when ``notice_type`` is ``'sub'``.
    resub
        Resubscription details when ``notice_type`` is ``'resub'``.
    sub_gift
        Gift subscription details when ``notice_type`` is ``'sub_gift'``.
    community_sub_gift
        Community gift details when ``notice_type`` is ``'community_sub_gift'``.
    gift_paid_upgrade
        Gift upgrade details when ``notice_type`` is ``'gift_paid_upgrade'``.
    prime_paid_upgrade
        Prime upgrade details when ``notice_type`` is ``'prime_paid_upgrade'``.
    pay_it_forward
        Pay-it-forward details when ``notice_type`` is ``'pay_it_forward'``.
    raid
        Raid details when ``notice_type`` is ``'raid'``.
    unraid
        Empty dict when ``notice_type`` is ``'unraid'``, otherwise ``None``.
    announcement
        Announcement details when ``notice_type`` is ``'announcement'``.
    bits_badge_tier
        Bits badge tier details when ``notice_type`` is ``'bits_badge_tier'``.
    charity_donation
        Charity donation details when ``notice_type`` is ``'charity_donation'``.
    watch_streak
        Watch Streak details when ``notice_type`` is ``'watch_streak'``.
    modiversary
        Modiversary details when ``notice_type`` is ``'modiversary'``.
    gifted_drops_summary
        Gifted Drops summary when ``notice_type`` is ``'gifted_drops_summary'``.
    source_broadcaster
        Source channel broadcaster in Shared Chat, if applicable.
    source_message_id
        Source message UUID in Shared Chat, if applicable.
    source_badges
        Chatter's badges in the source channel in Shared Chat, if applicable.
    is_source_only
        Whether the notice is sent only to the source channel in Shared Chat.
    shared_chat_sub
        Shared Chat ``sub`` notice details.
    shared_chat_resub
        Shared Chat ``resub`` notice details.
    shared_chat_sub_gift
        Shared Chat ``sub_gift`` notice details.
    shared_chat_community_sub_gift
        Shared Chat ``community_sub_gift`` notice details.
    shared_chat_gift_paid_upgrade
        Shared Chat ``gift_paid_upgrade`` notice details.
    shared_chat_prime_paid_upgrade
        Shared Chat ``prime_paid_upgrade`` notice details.
    shared_chat_pay_it_forward
        Shared Chat ``pay_it_forward`` notice details.
    shared_chat_raid
        Shared Chat ``raid`` notice details.
    shared_chat_announcement
        Shared Chat ``announcement`` notice details.
    shared_chat_modiversary
        Shared Chat ``modiversary`` notice details.
    shared_chat_gifted_drops_summary
        Shared Chat ``gifted_drops_summary`` notice details.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelChatNotificationDict) -> None:
        self._data: ChannelChatNotificationDict = data

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['chatter_user_id']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['chatter_user_name']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['chatter_user_login']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['chatter_is_anonymous']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['color']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['badges']) -> List[ChatBadgeDict]: ...

    @overload
    def __getitem__(self, key: Literal['system_message']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['message_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['message']) -> ChatNotificationMessageDict: ...

    @overload
    def __getitem__(self, key: Literal['notice_type']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['sub']) -> ChatNotificationSubDict | None: ...

    @overload
    def __getitem__(self, key: Literal['resub']) -> ChatNotificationResubDict | None: ...

    @overload
    def __getitem__(self, key: Literal['sub_gift']) -> ChatNotificationSubGiftDict | None: ...

    @overload
    def __getitem__(self, key: Literal['community_sub_gift']) -> ChatNotificationCommunitySubGiftDict | None: ...

    @overload
    def __getitem__(self, key: Literal['gift_paid_upgrade']) -> ChatNotificationGiftPaidUpgradeDict | None: ...

    @overload
    def __getitem__(self, key: Literal['prime_paid_upgrade']) -> ChatNotificationPrimePaidUpgradeDict | None: ...

    @overload
    def __getitem__(self, key: Literal['pay_it_forward']) -> ChatNotificationPayItForwardDict | None: ...

    @overload
    def __getitem__(self, key: Literal['raid']) -> ChatNotificationRaidDict | None: ...

    @overload
    def __getitem__(self, key: Literal['unraid']) -> dict[str, Any] | None: ...

    @overload
    def __getitem__(self, key: Literal['announcement']) -> ChatNotificationAnnouncementDict | None: ...

    @overload
    def __getitem__(self, key: Literal['bits_badge_tier']) -> ChatNotificationBitsBadgeTierDict | None: ...

    @overload
    def __getitem__(self, key: Literal['charity_donation']) -> ChatNotificationCharityDonationDict | None: ...

    @overload
    def __getitem__(self, key: Literal['watch_streak']) -> ChatNotificationWatchStreakDict | None: ...

    @overload
    def __getitem__(self, key: Literal['modiversary']) -> ChatNotificationModiversaryDict | None: ...

    @overload
    def __getitem__(self, key: Literal['gifted_drops_summary']) -> ChatNotificationGiftedDropsSummaryDict | None: ...

    @overload
    def __getitem__(self, key: Literal['source_broadcaster_user_id']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['source_broadcaster_user_name']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['source_broadcaster_user_login']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['source_message_id']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['source_badges']) -> List[ChatBadgeDict] | None: ...

    @overload
    def __getitem__(self, key: Literal['is_source_only']) -> bool | None: ...

    @overload
    def __getitem__(self, key: Literal['shared_chat_sub']) -> ChatNotificationSubDict | None: ...

    @overload
    def __getitem__(self, key: Literal['shared_chat_resub']) -> ChatNotificationResubDict | None: ...

    @overload
    def __getitem__(self, key: Literal['shared_chat_sub_gift']) -> ChatNotificationSubGiftDict | None: ...

    @overload
    def __getitem__(self, key: Literal['shared_chat_community_sub_gift']) -> ChatNotificationCommunitySubGiftDict | None: ...

    @overload
    def __getitem__(self, key: Literal['shared_chat_gift_paid_upgrade']) -> ChatNotificationGiftPaidUpgradeDict | None: ...

    @overload
    def __getitem__(self, key: Literal['shared_chat_prime_paid_upgrade']) -> ChatNotificationPrimePaidUpgradeDict | None: ...

    @overload
    def __getitem__(self, key: Literal['shared_chat_pay_it_forward']) -> ChatNotificationPayItForwardDict | None: ...

    @overload
    def __getitem__(self, key: Literal['shared_chat_raid']) -> ChatNotificationRaidDict | None: ...

    @overload
    def __getitem__(self, key: Literal['shared_chat_announcement']) -> ChatNotificationAnnouncementDict | None: ...

    @overload
    def __getitem__(self, key: Literal['shared_chat_modiversary']) -> ChatNotificationModiversaryDict | None: ...

    @overload
    def __getitem__(self, key: Literal['shared_chat_gifted_drops_summary']) -> ChatNotificationGiftedDropsSummaryDict | None: ...

    def __getitem__(self, key: ChannelChatNotificationKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelChatNotification(broadcaster={self.broadcaster!r}, "
            f"chatter={self.chatter!r}, "
            f"chatter_is_anonymous={self.chatter_is_anonymous!r}, "
            f"color={self.color!r}, "
            f"badges={self.badges!r}, "
            f"system_message={self.system_message!r}, "
            f"message_id={self.message_id!r}, "
            f"message={self.message!r}, "
            f"notice_type={self.notice_type!r}, "
            f"sub={self.sub!r}, "
            f"resub={self.resub!r}, "
            f"sub_gift={self.sub_gift!r}, "
            f"community_sub_gift={self.community_sub_gift!r}, "
            f"gift_paid_upgrade={self.gift_paid_upgrade!r}, "
            f"prime_paid_upgrade={self.prime_paid_upgrade!r}, "
            f"pay_it_forward={self.pay_it_forward!r}, "
            f"raid={self.raid!r}, "
            f"unraid={self.unraid!r}, "
            f"announcement={self.announcement!r}, "
            f"bits_badge_tier={self.bits_badge_tier!r}, "
            f"charity_donation={self.charity_donation!r}, "
            f"watch_streak={self.watch_streak!r}, "
            f"modiversary={self.modiversary!r}, "
            f"gifted_drops_summary={self.gifted_drops_summary!r}, "
            f"source_broadcaster={self.source_broadcaster!r}, "
            f"source_message_id={self.source_message_id!r}, "
            f"source_badges={self.source_badges!r}, "
            f"is_source_only={self.is_source_only!r}, "
            f"shared_chat_sub={self.shared_chat_sub!r}, "
            f"shared_chat_resub={self.shared_chat_resub!r}, "
            f"shared_chat_sub_gift={self.shared_chat_sub_gift!r}, "
            f"shared_chat_community_sub_gift={self.shared_chat_community_sub_gift!r}, "
            f"shared_chat_gift_paid_upgrade={self.shared_chat_gift_paid_upgrade!r}, "
            f"shared_chat_prime_paid_upgrade={self.shared_chat_prime_paid_upgrade!r}, "
            f"shared_chat_pay_it_forward={self.shared_chat_pay_it_forward!r}, "
            f"shared_chat_raid={self.shared_chat_raid!r}, "
            f"shared_chat_announcement={self.shared_chat_announcement!r}, "
            f"shared_chat_modiversary={self.shared_chat_modiversary!r}, "
            f"shared_chat_gifted_drops_summary={self.shared_chat_gifted_drops_summary!r})"
        )

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster whose chat room received the notification.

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
    def chatter(self) -> User:
        """
        User that sent the notification message, or anonymous.

        Returns
        -------
        User
            Chatter identity. Fields are empty strings when
            ``chatter_is_anonymous`` is ``True``.
        """
        return User(
            {
                'id': self._data.get('chatter_user_id', '') or '',
                'login': self._data.get('chatter_user_login', '') or '',
                'name': self._data.get('chatter_user_name', '') or '',
            }
        )

    @property
    def chatter_is_anonymous(self) -> bool:
        """
        Whether the chatter is anonymous.

        Returns
        -------
        bool
            ``True`` if anonymous; otherwise ``False``.
        """
        return self._data['chatter_is_anonymous']

    @property
    def color(self) -> str:
        """
        Color of the user's name in the chat room.

        Returns
        -------
        str
            Color hex string, or ``''``.
        """
        return self._data['color']

    @property
    def badges(self) -> List[ChatBadge]:
        """
        List of chat badges for the chatter in the broadcaster's channel.

        Returns
        -------
        List[ChatBadge]
            Chat badges.
        """
        return [ChatBadge(b) for b in self._data['badges']]

    @property
    def system_message(self) -> str:
        """
        Message Twitch shows in the chat room for this notice.

        Returns
        -------
        str
            System message text, or ``''`` for announcements.
        """
        return self._data['system_message']

    @property
    def message_id(self) -> str:
        """
        UUID that identifies the message.

        Returns
        -------
        str
            Message UUID.
        """
        return self._data['message_id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ChannelChatNotification):
            return NotImplemented
        return self.message_id == other.message_id

    def __hash__(self) -> int:
        return hash(self.message_id)

    @property
    def message(self) -> ChatNotificationMessage:
        """
        Structured chat message.

        Returns
        -------
        ChatNotificationMessage
            Message content and fragments.
        """
        return ChatNotificationMessage(self._data['message'])

    @property
    def notice_type(self) -> str:
        """
        Type of notice.

        Returns
        -------
        str
            Notice type string.
        """
        return self._data['notice_type']

    @property
    def sub(self) -> ChatNotificationSub | None:
        """
        Information about the ``sub`` event.

        Returns
        -------
        ChatNotificationSub | None
            Sub details, or ``None``.
        """
        sub = self._data['sub']
        return ChatNotificationSub(sub) if sub is not None else None

    @property
    def resub(self) -> ChatNotificationResub | None:
        """
        Information about the ``resub`` event.

        Returns
        -------
        ChatNotificationResub | None
            Resub details, or ``None``.
        """
        resub = self._data['resub']
        return ChatNotificationResub(resub) if resub is not None else None

    @property
    def sub_gift(self) -> ChatNotificationSubGift | None:
        """
        Information about the ``sub_gift`` event.

        Returns
        -------
        ChatNotificationSubGift | None
            Gift sub details, or ``None``.
        """
        sub_gift = self._data['sub_gift']
        return ChatNotificationSubGift(sub_gift) if sub_gift is not None else None

    @property
    def community_sub_gift(self) -> ChatNotificationCommunitySubGift | None:
        """
        Information about the ``community_sub_gift`` event.

        Returns
        -------
        ChatNotificationCommunitySubGift | None
            Community gift details, or ``None``.
        """
        community_sub_gift = self._data['community_sub_gift']
        return ChatNotificationCommunitySubGift(community_sub_gift) if community_sub_gift is not None else None

    @property
    def gift_paid_upgrade(self) -> ChatNotificationGiftPaidUpgrade | None:
        """
        Information about the ``gift_paid_upgrade`` event.

        Returns
        -------
        ChatNotificationGiftPaidUpgrade | None
            Gift paid upgrade details, or ``None``.
        """
        gift_paid_upgrade = self._data['gift_paid_upgrade']
        return ChatNotificationGiftPaidUpgrade(gift_paid_upgrade) if gift_paid_upgrade is not None else None

    @property
    def prime_paid_upgrade(self) -> ChatNotificationPrimePaidUpgrade | None:
        """
        Information about the ``prime_paid_upgrade`` event.

        Returns
        -------
        ChatNotificationPrimePaidUpgrade | None
            Prime paid upgrade details, or ``None``.
        """
        prime_paid_upgrade = self._data['prime_paid_upgrade']
        return ChatNotificationPrimePaidUpgrade(prime_paid_upgrade) if prime_paid_upgrade is not None else None

    @property
    def pay_it_forward(self) -> ChatNotificationPayItForward | None:
        """
        Information about the ``pay_it_forward`` event.

        Returns
        -------
        ChatNotificationPayItForward | None
            Pay-it-forward details, or ``None``.
        """
        pay_it_forward = self._data['pay_it_forward']
        return ChatNotificationPayItForward(pay_it_forward) if pay_it_forward is not None else None

    @property
    def raid(self) -> ChatNotificationRaid | None:
        """
        Information about the ``raid`` event.

        Returns
        -------
        ChatNotificationRaid | None
            Raid details, or ``None``.
        """
        raid = self._data['raid']
        return ChatNotificationRaid(raid) if raid is not None else None

    @property
    def unraid(self) -> dict[str, Any] | None:
        """
        Empty payload when ``notice_type`` is ``'unraid'``, otherwise ``None``.

        Returns
        -------
        dict[str, Any] | None
            Empty dictionary for ``unraid``, or ``None``.
        """
        return self._data['unraid']

    @property
    def announcement(self) -> ChatNotificationAnnouncement | None:
        """
        Information about the ``announcement`` event.

        Returns
        -------
        ChatNotificationAnnouncement | None
            Announcement details, or ``None``.
        """
        announcement = self._data['announcement']
        return ChatNotificationAnnouncement(announcement) if announcement is not None else None

    @property
    def bits_badge_tier(self) -> ChatNotificationBitsBadgeTier | None:
        """
        Information about the ``bits_badge_tier`` event.

        Returns
        -------
        ChatNotificationBitsBadgeTier | None
            Bits badge tier details, or ``None``.
        """
        bits_badge_tier = self._data['bits_badge_tier']
        return ChatNotificationBitsBadgeTier(bits_badge_tier) if bits_badge_tier is not None else None

    @property
    def charity_donation(self) -> ChatNotificationCharityDonation | None:
        """
        Information about the ``charity_donation`` event.

        Returns
        -------
        ChatNotificationCharityDonation | None
            Charity donation details, or ``None``.
        """
        charity_donation = self._data['charity_donation']
        return ChatNotificationCharityDonation(charity_donation) if charity_donation is not None else None

    @property
    def watch_streak(self) -> ChatNotificationWatchStreak | None:
        """
        Information about the ``watch_streak`` event.

        Returns
        -------
        ChatNotificationWatchStreak | None
            Watch Streak details, or ``None``.
        """
        watch_streak = self._data['watch_streak']
        return ChatNotificationWatchStreak(watch_streak) if watch_streak is not None else None

    @property
    def modiversary(self) -> ChatNotificationModiversary | None:
        """
        Information about the ``modiversary`` event.

        Returns
        -------
        ChatNotificationModiversary | None
            Modiversary details, or ``None``.
        """
        modiversary = self._data['modiversary']
        return ChatNotificationModiversary(modiversary) if modiversary is not None else None

    @property
    def gifted_drops_summary(self) -> ChatNotificationGiftedDropsSummary | None:
        """
        Information about the ``gifted_drops_summary`` event.

        Returns
        -------
        ChatNotificationGiftedDropsSummary | None
            Gifted Drops summary details, or ``None``.
        """
        summary = self._data['gifted_drops_summary']
        return ChatNotificationGiftedDropsSummary(summary) if summary is not None else None

    @property
    def source_broadcaster(self) -> User:
        """
        Broadcaster of the channel the message was sent from in Shared Chat.

        Returns
        -------
        User
            Source broadcaster identity. Fields are empty strings when sent in
            ``broadcaster``'s own channel.
        """
        return User(
            {
                'id': self._data.get('source_broadcaster_user_id', '') or '',
                'login': self._data.get('source_broadcaster_user_login', '') or '',
                'name': self._data.get('source_broadcaster_user_name', '') or '',
            }
        )

    @property
    def source_message_id(self) -> str | None:
        """
        UUID of the source message from the originating Shared Chat channel.

        Returns
        -------
        str | None
            Source message UUID, or ``None``.
        """
        return self._data['source_message_id']

    @property
    def source_badges(self) -> List[ChatBadge] | None:
        """
        Chatter's badges in the originating Shared Chat channel, if applicable.

        Returns
        -------
        List[ChatBadge] | None
            Source channel badges, or ``None``.
        """
        badges = self._data['source_badges']
        return [ChatBadge(b) for b in badges] if badges is not None else None

    @property
    def is_source_only(self) -> bool | None:
        """
        Whether the notification is only sent to the source channel.

        Returns
        -------
        bool | None
            ``True``/``False`` during a Shared Chat session, or ``None``.
        """
        return self._data['is_source_only']

    @property
    def shared_chat_sub(self) -> ChatNotificationSub | None:
        """
        Information about a ``shared_chat_sub`` event.

        Returns
        -------
        ChatNotificationSub | None
            Shared Chat sub details, or ``None``.
        """
        sub = self._data['shared_chat_sub']
        return ChatNotificationSub(sub) if sub is not None else None

    @property
    def shared_chat_resub(self) -> ChatNotificationResub | None:
        """
        Information about a ``shared_chat_resub`` event.

        Returns
        -------
        ChatNotificationResub | None
            Shared Chat resub details, or ``None``.
        """
        resub = self._data['shared_chat_resub']
        return ChatNotificationResub(resub) if resub is not None else None

    @property
    def shared_chat_sub_gift(self) -> ChatNotificationSubGift | None:
        """
        Information about a ``shared_chat_sub_gift`` event.

        Returns
        -------
        ChatNotificationSubGift | None
            Shared Chat sub gift details, or ``None``.
        """
        sub_gift = self._data['shared_chat_sub_gift']
        return ChatNotificationSubGift(sub_gift) if sub_gift is not None else None

    @property
    def shared_chat_community_sub_gift(self) -> ChatNotificationCommunitySubGift | None:
        """
        Information about a ``shared_chat_community_sub_gift`` event.

        Returns
        -------
        ChatNotificationCommunitySubGift | None
            Shared Chat community gift details, or ``None``.
        """
        community_sub_gift = self._data['shared_chat_community_sub_gift']
        return ChatNotificationCommunitySubGift(community_sub_gift) if community_sub_gift is not None else None

    @property
    def shared_chat_gift_paid_upgrade(self) -> ChatNotificationGiftPaidUpgrade | None:
        """
        Information about a ``shared_chat_gift_paid_upgrade`` event.

        Returns
        -------
        ChatNotificationGiftPaidUpgrade | None
            Shared Chat gift paid upgrade details, or ``None``.
        """
        gift_paid_upgrade = self._data['shared_chat_gift_paid_upgrade']
        return ChatNotificationGiftPaidUpgrade(gift_paid_upgrade) if gift_paid_upgrade is not None else None

    @property
    def shared_chat_prime_paid_upgrade(self) -> ChatNotificationPrimePaidUpgrade | None:
        """
        Information about a ``shared_chat_prime_paid_upgrade`` event.

        Returns
        -------
        ChatNotificationPrimePaidUpgrade | None
            Shared Chat Prime paid upgrade details, or ``None``.
        """
        prime_paid_upgrade = self._data['shared_chat_prime_paid_upgrade']
        return ChatNotificationPrimePaidUpgrade(prime_paid_upgrade) if prime_paid_upgrade is not None else None

    @property
    def shared_chat_pay_it_forward(self) -> ChatNotificationPayItForward | None:
        """
        Information about a ``shared_chat_pay_it_forward`` event.

        Returns
        -------
        ChatNotificationPayItForward | None
            Shared Chat pay-it-forward details, or ``None``.
        """
        pay_it_forward = self._data['shared_chat_pay_it_forward']
        return ChatNotificationPayItForward(pay_it_forward) if pay_it_forward is not None else None

    @property
    def shared_chat_raid(self) -> ChatNotificationRaid | None:
        """
        Information about a ``shared_chat_raid`` event.

        Returns
        -------
        ChatNotificationRaid | None
            Shared Chat raid details, or ``None``.
        """
        raid = self._data['shared_chat_raid']
        return ChatNotificationRaid(raid) if raid is not None else None

    @property
    def shared_chat_announcement(self) -> ChatNotificationAnnouncement | None:
        """
        Information about a ``shared_chat_announcement`` event.

        Returns
        -------
        ChatNotificationAnnouncement | None
            Shared Chat announcement details, or ``None``.
        """
        announcement = self._data['shared_chat_announcement']
        return ChatNotificationAnnouncement(announcement) if announcement is not None else None

    @property
    def shared_chat_modiversary(self) -> ChatNotificationModiversary | None:
        """
        Information about a ``shared_chat_modiversary`` event.

        Returns
        -------
        ChatNotificationModiversary | None
            Shared Chat modiversary details, or ``None``.
        """
        modiversary = self._data['shared_chat_modiversary']
        return ChatNotificationModiversary(modiversary) if modiversary is not None else None

    @property
    def shared_chat_gifted_drops_summary(self) -> ChatNotificationGiftedDropsSummary | None:
        """
        Information about a ``shared_chat_gifted_drops_summary`` event.

        Returns
        -------
        ChatNotificationGiftedDropsSummary | None
            Shared Chat gifted Drops summary details, or ``None``.
        """
        summary = self._data['shared_chat_gifted_drops_summary']
        return ChatNotificationGiftedDropsSummary(summary) if summary is not None else None

    def to_dict(self) -> ChannelChatNotificationDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelChatNotificationDict
            Copy of the event data.
        """
        return self._data.copy()


class ChatUserMessageEmote:
    """
    Emote metadata within a user's held or updated chat message fragment.

    Methods
    -------
    id
        ID that uniquely identifies the emote.
    emote_set_id
        ID that identifies the emote set the emote belongs to.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChatUserMessageEmoteDict) -> None:
        self._data: ChatUserMessageEmoteDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['emote_set_id']) -> str: ...

    def __getitem__(self, key: ChatUserMessageEmoteKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return f"ChatUserMessageEmote(id={self.id!r}, emote_set_id={self.emote_set_id!r})"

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
        if not isinstance(other, ChatUserMessageEmote):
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

    def to_dict(self) -> ChatUserMessageEmoteDict:
        """
        Return a shallow copy of the underlying emote dictionary.

        Returns
        -------
        ChatUserMessageEmoteDict
            Copy of the emote data.
        """
        return self._data.copy()


class ChatUserMessageFragment:
    """
    Single fragment of a user's held or updated chat message.

    Methods
    -------
    type
        Fragment type (``'text'``, ``'cheermote'``, ``'emote'``, or ``'gif'``).
    text
        Message text in the fragment.
    emote
        Emote metadata if the fragment is an emote.
    cheermote
        Cheermote metadata if the fragment is a Cheermote.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChatUserMessageFragmentDict) -> None:
        self._data: ChatUserMessageFragmentDict = data

    @overload
    def __getitem__(self, key: Literal['type']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['text']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['emote']) -> ChatUserMessageEmoteDict | None: ...

    @overload
    def __getitem__(self, key: Literal['cheermote']) -> ChatMessageCheermoteDict | None: ...

    def __getitem__(self, key: ChatUserMessageFragmentKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChatUserMessageFragment(type={self.type!r}, "
            f"text={self.text!r}, "
            f"emote={self.emote!r}, "
            f"cheermote={self.cheermote!r})"
        )

    @property
    def type(self) -> str:
        """
        Type of message fragment.

        Returns
        -------
        str
            Fragment type (``'text'``, ``'cheermote'``, ``'emote'``, or
            ``'gif'``).
        """
        return self._data['type']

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
    def emote(self) -> ChatUserMessageEmote | None:
        """
        Metadata pertaining to the emote, if applicable.

        Returns
        -------
        ChatUserMessageEmote | None
            Emote metadata, or ``None``.
        """
        emote = self._data['emote']
        return ChatUserMessageEmote(emote) if emote is not None else None

    @property
    def cheermote(self) -> ChatMessageCheermote | None:
        """
        Metadata pertaining to the Cheermote, if applicable.

        Returns
        -------
        ChatMessageCheermote | None
            Cheermote metadata, or ``None``.
        """
        cheermote = self._data['cheermote']
        return ChatMessageCheermote(cheermote) if cheermote is not None else None

    def to_dict(self) -> ChatUserMessageFragmentDict:
        """
        Return a shallow copy of the underlying fragment dictionary.

        Returns
        -------
        ChatUserMessageFragmentDict
            Copy of the fragment data.
        """
        return self._data.copy()


class ChatUserMessageContent:
    """
    Body of a user's message held or updated by AutoMod.

    Methods
    -------
    text
        Contents of the message caught by AutoMod.
    fragments
        Ordered list of chat message fragments.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChatUserMessageContentDict) -> None:
        self._data: ChatUserMessageContentDict = data

    @overload
    def __getitem__(self, key: Literal['text']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['fragments']) -> List[ChatUserMessageFragmentDict]: ...

    def __getitem__(self, key: ChatUserMessageContentKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return f"ChatUserMessageContent(text={self.text!r}, fragments={self.fragments!r})"

    @property
    def text(self) -> str:
        """
        Contents of the message caught by AutoMod.

        Returns
        -------
        str
            Message text.
        """
        return self._data['text']

    @property
    def fragments(self) -> List[ChatUserMessageFragment]:
        """
        Ordered list of chat message fragments.

        Returns
        -------
        List[ChatUserMessageFragment]
            Message fragments.
        """
        return [ChatUserMessageFragment(f) for f in self._data['fragments']]

    def to_dict(self) -> ChatUserMessageContentDict:
        """
        Return a shallow copy of the underlying message dictionary.

        Returns
        -------
        ChatUserMessageContentDict
            Copy of the message data.
        """
        return self._data.copy()


class ChannelChatUserMessageHold:
    """
    Event payload raised when a user's chat message is caught by AutoMod.

    Methods
    -------
    broadcaster
        Broadcaster whose chat room held the message.
    user
        Message sender.
    message_id
        ID of the message flagged by AutoMod.
    message
        Body of the held message.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelChatUserMessageHoldDict) -> None:
        self._data: ChannelChatUserMessageHoldDict = data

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
    def __getitem__(self, key: Literal['message_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['message']) -> ChatUserMessageContentDict: ...

    def __getitem__(self, key: ChannelChatUserMessageHoldKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelChatUserMessageHold(broadcaster={self.broadcaster!r}, "
            f"user={self.user!r}, "
            f"message_id={self.message_id!r}, "
            f"message={self.message!r})"
        )

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster whose chat room held the message.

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
        Message sender.

        Returns
        -------
        User
            Sender identity.
        """
        return User(
            {
                'id': self._data['user_id'],
                'login': self._data['user_login'],
                'name': self._data['user_name'],
            }
        )

    @property
    def message_id(self) -> str:
        """
        ID of the message that was flagged by AutoMod.

        Returns
        -------
        str
            Held message ID.
        """
        return self._data['message_id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ChannelChatUserMessageHold):
            return NotImplemented
        return self.message_id == other.message_id

    def __hash__(self) -> int:
        return hash(self.message_id)

    @property
    def message(self) -> ChatUserMessageContent:
        """
        Body of the held message.

        Returns
        -------
        ChatUserMessageContent
            Message content and fragments.
        """
        return ChatUserMessageContent(self._data['message'])

    def to_dict(self) -> ChannelChatUserMessageHoldDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelChatUserMessageHoldDict
            Copy of the event data.
        """
        return self._data.copy()


class ChannelChatUserMessageUpdate:
    """
    Event payload raised when a moderator approves or denies a held message.

    Methods
    -------
    broadcaster
        Broadcaster whose chat room held the message.
    user
        Message sender.
    status
        Message's status (``'approved'``, ``'denied'``, or ``'invalid'``).
    message_id
        ID of the message flagged by AutoMod.
    message
        Body of the message.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelChatUserMessageUpdateDict) -> None:
        self._data: ChannelChatUserMessageUpdateDict = data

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
    def __getitem__(self, key: Literal['status']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['message_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['message']) -> ChatUserMessageContentDict: ...

    def __getitem__(self, key: ChannelChatUserMessageUpdateKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelChatUserMessageUpdate(broadcaster={self.broadcaster!r}, "
            f"user={self.user!r}, "
            f"status={self.status!r}, "
            f"message_id={self.message_id!r}, "
            f"message={self.message!r})"
        )

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster whose chat room held the message.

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
        Message sender.

        Returns
        -------
        User
            Sender identity.
        """
        return User(
            {
                'id': self._data['user_id'],
                'login': self._data['user_login'],
                'name': self._data['user_name'],
            }
        )

    @property
    def status(self) -> str:
        """
        Message's status.

        Returns
        -------
        str
            Status string (``'approved'``, ``'denied'``, or ``'invalid'``).
        """
        return self._data['status']

    @property
    def message_id(self) -> str:
        """
        ID of the message that was flagged by AutoMod.

        Returns
        -------
        str
            Held message ID.
        """
        return self._data['message_id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ChannelChatUserMessageUpdate):
            return NotImplemented
        return self.message_id == other.message_id

    def __hash__(self) -> int:
        return hash(self.message_id)

    @property
    def message(self) -> ChatUserMessageContent:
        """
        Body of the message.

        Returns
        -------
        ChatUserMessageContent
            Message content and fragments.
        """
        return ChatUserMessageContent(self._data['message'])

    def to_dict(self) -> ChannelChatUserMessageUpdateDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelChatUserMessageUpdateDict
            Copy of the event data.
        """
        return self._data.copy()


class ChannelSharedChatBegin:
    """
    Event payload raised when a channel becomes active in a Shared Chat session.

    Methods
    -------
    session_id
        Unique identifier for the Shared Chat session.
    broadcaster
        Channel that became active in the Shared Chat session.
    host_broadcaster
        Host channel of the Shared Chat session.
    participants
        List of channels currently active in the session.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelSharedChatBeginDict) -> None:
        self._data: ChannelSharedChatBeginDict = data

    @overload
    def __getitem__(self, key: Literal['session_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['host_broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['host_broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['host_broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['participants']) -> List[ChannelSharedChatParticipantDict]: ...

    def __getitem__(self, key: ChannelSharedChatBeginKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelSharedChatBegin(session_id={self.session_id!r}, "
            f"broadcaster={self.broadcaster!r}, "
            f"host_broadcaster={self.host_broadcaster!r}, "
            f"participants={self.participants!r})"
        )

    @property
    def session_id(self) -> str:
        """
        Unique identifier for the Shared Chat session.

        Returns
        -------
        str
            Session ID.
        """
        return self._data['session_id']

    @property
    def broadcaster(self) -> User:
        """
        Channel in the subscription condition now active in the session.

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
    def host_broadcaster(self) -> User:
        """
        Host channel of the Shared Chat session.

        Returns
        -------
        User
            Host broadcaster identity.
        """
        return User(
            {
                'id': self._data['host_broadcaster_user_id'],
                'login': self._data['host_broadcaster_user_login'],
                'name': self._data['host_broadcaster_user_name'],
            }
        )

    @property
    def participants(self) -> List[User]:
        """
        Channels active in the Shared Chat session.

        Returns
        -------
        List[User]
            Active participant channel identities.
        """
        return [
            User(
                {
                    'id': p['broadcaster_user_id'],
                    'login': p['broadcaster_user_login'],
                    'name': p['broadcaster_user_name'],
                }
            )
            for p in self._data['participants']
        ]

    def to_dict(self) -> ChannelSharedChatBeginDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelSharedChatBeginDict
            Copy of the event data.
        """
        return self._data.copy()


class ChannelSharedChatEnd:
    """
    Event payload raised when a channel stops being active in a Shared Chat session.

    Methods
    -------
    session_id
        Unique identifier for the Shared Chat session.
    broadcaster
        Channel that is no longer active in the Shared Chat session.
    host_broadcaster
        Host channel of the Shared Chat session.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelSharedChatEndDict) -> None:
        self._data: ChannelSharedChatEndDict = data

    @overload
    def __getitem__(self, key: Literal['session_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['host_broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['host_broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['host_broadcaster_user_login']) -> str: ...

    def __getitem__(self, key: ChannelSharedChatEndKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelSharedChatEnd(session_id={self.session_id!r}, "
            f"broadcaster={self.broadcaster!r}, "
            f"host_broadcaster={self.host_broadcaster!r})"
        )

    @property
    def session_id(self) -> str:
        """
        Unique identifier for the Shared Chat session.

        Returns
        -------
        str
            Session ID.
        """
        return self._data['session_id']

    @property
    def broadcaster(self) -> User:
        """
        Channel in the subscription condition no longer active in the session.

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
    def host_broadcaster(self) -> User:
        """
        Host channel of the Shared Chat session.

        Returns
        -------
        User
            Host broadcaster identity.
        """
        return User(
            {
                'id': self._data['host_broadcaster_user_id'],
                'login': self._data['host_broadcaster_user_login'],
                'name': self._data['host_broadcaster_user_name'],
            }
        )

    def to_dict(self) -> ChannelSharedChatEndDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelSharedChatEndDict
            Copy of the event data.
        """
        return self._data.copy()


class ChannelSharedChatUpdate:
    """
    Event payload raised when participants change in an active Shared Chat session.

    Methods
    -------
    session_id
        Unique identifier for the Shared Chat session.
    broadcaster
        Channel in the subscription condition.
    host_broadcaster
        Host channel of the Shared Chat session.
    participants
        List of channels active in the session after the change.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelSharedChatUpdateDict) -> None:
        self._data: ChannelSharedChatUpdateDict = data

    @overload
    def __getitem__(self, key: Literal['session_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['host_broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['host_broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['host_broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['participants']) -> List[ChannelSharedChatParticipantDict]: ...

    def __getitem__(self, key: ChannelSharedChatUpdateKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelSharedChatUpdate(session_id={self.session_id!r}, "
            f"broadcaster={self.broadcaster!r}, "
            f"host_broadcaster={self.host_broadcaster!r}, "
            f"participants={self.participants!r})"
        )

    @property
    def session_id(self) -> str:
        """
        Unique identifier for the Shared Chat session.

        Returns
        -------
        str
            Session ID.
        """
        return self._data['session_id']

    @property
    def broadcaster(self) -> User:
        """
        Channel in the subscription condition.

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
    def host_broadcaster(self) -> User:
        """
        Host channel of the Shared Chat session.

        Returns
        -------
        User
            Host broadcaster identity.
        """
        return User(
            {
                'id': self._data['host_broadcaster_user_id'],
                'login': self._data['host_broadcaster_user_login'],
                'name': self._data['host_broadcaster_user_name'],
            }
        )

    @property
    def participants(self) -> List[User]:
        """
        Channels active in the Shared Chat session after the change.

        Returns
        -------
        List[User]
            Active participant channel identities.
        """
        return [
            User(
                {
                    'id': p['broadcaster_user_id'],
                    'login': p['broadcaster_user_login'],
                    'name': p['broadcaster_user_name'],
                }
            )
            for p in self._data['participants']
        ]

    def to_dict(self) -> ChannelSharedChatUpdateDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelSharedChatUpdateDict
            Copy of the event data.
        """
        return self._data.copy()
