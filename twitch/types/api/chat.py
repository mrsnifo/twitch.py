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

__all__ = (
    'ChatBadgeSetDict',
    'ChatBadgeSetKey',
    'ChatBadgeVersionDict',
    'ChatBadgeVersionKey',
    'ChatMessageDropReasonDict',
    'ChatMessageDropReasonKey',
    'ChatSettingsDict',
    'ChatSettingsKey',
    'ChatterDict',
    'ChatterKey',
    'EmoteDataDict',
    'EmoteDict',
    'EmoteImagesDict',
    'EmoteImagesKey',
    'EmoteKey',
    'PinnedChatMessageDict',
    'PinnedChatMessageKey',
    'PinnedMessageCheermoteDict',
    'PinnedMessageCheermoteKey',
    'PinnedMessageContentDict',
    'PinnedMessageContentKey',
    'PinnedMessageEmoteDict',
    'PinnedMessageEmoteKey',
    'PinnedMessageFragmentDict',
    'PinnedMessageFragmentKey',
    'PinnedMessageMentionDict',
    'PinnedMessageMentionKey',
    'SentChatMessageDict',
    'SentChatMessageKey',
    'SharedChatParticipantDict',
    'SharedChatParticipantKey',
    'SharedChatSessionDict',
    'SharedChatSessionKey',
    'UserChatColorDict',
    'UserChatColorKey',
)

ChatBadgeVersionKey = Literal[
    'id',
    'image_url_1x',
    'image_url_2x',
    'image_url_4x',
    'title',
    'description',
    'click_action',
    'click_url',
]


class ChatBadgeVersionDict(TypedDict):
    id: str
    image_url_1x: str
    image_url_2x: str
    image_url_4x: str
    title: str
    description: str
    click_action: str | None
    click_url: str | None


ChatBadgeSetKey = Literal[
    'set_id',
    'versions',
]


class ChatBadgeSetDict(TypedDict):
    set_id: str
    versions: List[ChatBadgeVersionDict]


ChatterKey = Literal[
    'user_id',
    'user_login',
    'user_name',
]


class ChatterDict(TypedDict):
    user_id: str
    user_login: str
    user_name: str


UserChatColorKey = Literal[
    'user_id',
    'user_login',
    'user_name',
    'color',
]


class UserChatColorDict(TypedDict):
    user_id: str
    user_login: str
    user_name: str
    color: str


EmoteImagesKey = Literal[
    'url_1x',
    'url_2x',
    'url_4x',
]


class EmoteImagesDict(TypedDict):
    url_1x: str
    url_2x: str
    url_4x: str


EmoteKey = Literal[
    'id',
    'name',
    'images',
    'tier',
    'emote_type',
    'emote_set_id',
    'owner_id',
    'format',
    'scale',
    'theme_mode',
]


class EmoteDict(TypedDict):
    id: str
    name: str
    images: NotRequired[EmoteImagesDict]
    tier: NotRequired[str]
    emote_type: NotRequired[str]
    emote_set_id: NotRequired[str]
    owner_id: NotRequired[str]
    format: List[str]
    scale: List[str]
    theme_mode: List[str]


class EmoteDataDict(TypedDict):
    data: List[EmoteDict]
    template: str


ChatMessageDropReasonKey = Literal[
    'code',
    'message',
]


class ChatMessageDropReasonDict(TypedDict):
    code: str
    message: str


SentChatMessageKey = Literal[
    'message_id',
    'is_sent',
    'drop_reason',
]


class SentChatMessageDict(TypedDict):
    message_id: str
    is_sent: bool
    drop_reason: ChatMessageDropReasonDict | None


PinnedMessageCheermoteKey = Literal[
    'prefix',
    'bits',
    'tier',
]


class PinnedMessageCheermoteDict(TypedDict):
    prefix: str
    bits: int
    tier: int


PinnedMessageEmoteKey = Literal[
    'id',
    'emote_set_id',
    'owner_id',
    'format',
]


class PinnedMessageEmoteDict(TypedDict):
    id: str
    emote_set_id: str
    owner_id: str
    format: List[str]


PinnedMessageMentionKey = Literal[
    'user_id',
    'user_login',
    'user_name',
]


class PinnedMessageMentionDict(TypedDict):
    user_id: str
    user_login: str
    user_name: str


PinnedMessageFragmentKey = Literal[
    'type',
    'text',
    'cheermote',
    'emote',
    'mention',
]


class PinnedMessageFragmentDict(TypedDict):
    type: str
    text: str
    cheermote: PinnedMessageCheermoteDict | None
    emote: PinnedMessageEmoteDict | None
    mention: PinnedMessageMentionDict | None


PinnedMessageContentKey = Literal[
    'text',
    'fragments',
]


class PinnedMessageContentDict(TypedDict):
    text: str
    fragments: List[PinnedMessageFragmentDict]


PinnedChatMessageKey = Literal[
    'message_id',
    'broadcaster_id',
    'sender_user_id',
    'sender_user_login',
    'sender_user_name',
    'pinned_by_user_id',
    'pinned_by_user_login',
    'pinned_by_user_name',
    'message',
    'starts_at',
    'ends_at',
    'updated_at',
]


class PinnedChatMessageDict(TypedDict):
    message_id: str
    broadcaster_id: str
    sender_user_id: str
    sender_user_login: str
    sender_user_name: str
    pinned_by_user_id: str
    pinned_by_user_login: str
    pinned_by_user_name: str
    message: PinnedMessageContentDict | None
    starts_at: str
    ends_at: str | None
    updated_at: str


ChatSettingsKey = Literal[
    'broadcaster_id',
    'emote_mode',
    'follower_mode',
    'follower_mode_duration',
    'moderator_id',
    'non_moderator_chat_delay',
    'non_moderator_chat_delay_duration',
    'slow_mode',
    'slow_mode_wait_time',
    'subscriber_mode',
    'unique_chat_mode',
]


class ChatSettingsDict(TypedDict):
    broadcaster_id: str
    emote_mode: bool
    follower_mode: bool
    follower_mode_duration: int | None
    moderator_id: NotRequired[str]
    non_moderator_chat_delay: NotRequired[bool]
    non_moderator_chat_delay_duration: NotRequired[int | None]
    slow_mode: bool
    slow_mode_wait_time: int | None
    subscriber_mode: bool
    unique_chat_mode: bool


SharedChatParticipantKey = Literal[
    'broadcaster_id',
]


class SharedChatParticipantDict(TypedDict):
    broadcaster_id: str


SharedChatSessionKey = Literal[
    'session_id',
    'host_broadcaster_id',
    'participants',
    'created_at',
    'updated_at',
]


class SharedChatSessionDict(TypedDict):
    session_id: str
    host_broadcaster_id: str
    participants: List[SharedChatParticipantDict]
    created_at: str
    updated_at: str
