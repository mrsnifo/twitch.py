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

from typing import Any, Literal, TypedDict, List

from ..api.charity import CharityAmountDict

__all__ = (
    'ChannelChatClearDict',
    'ChannelChatClearKey',
    'ChannelChatClearUserMessagesDict',
    'ChannelChatClearUserMessagesKey',
    'ChannelChatMessageContentDict',
    'ChannelChatMessageContentKey',
    'ChannelChatMessageDeleteDict',
    'ChannelChatMessageDeleteKey',
    'ChannelChatMessageDict',
    'ChannelChatMessageFragmentDict',
    'ChannelChatMessageFragmentKey',
    'ChannelChatMessageKey',
    'ChannelChatNotificationDict',
    'ChannelChatNotificationKey',
    'ChannelChatSettingsUpdateDict',
    'ChannelChatSettingsUpdateKey',
    'ChannelChatUserMessageHoldDict',
    'ChannelChatUserMessageHoldKey',
    'ChannelChatUserMessageUpdateDict',
    'ChannelChatUserMessageUpdateKey',
    'ChannelSharedChatBeginDict',
    'ChannelSharedChatBeginKey',
    'ChannelSharedChatEndDict',
    'ChannelSharedChatEndKey',
    'ChannelSharedChatParticipantDict',
    'ChannelSharedChatParticipantKey',
    'ChannelSharedChatUpdateDict',
    'ChannelSharedChatUpdateKey',
    'ChatBadgeDict',
    'ChatBadgeKey',
    'ChatMessageCheerDict',
    'ChatMessageCheerKey',
    'ChatMessageCheermoteDict',
    'ChatMessageCheermoteKey',
    'ChatMessageEmoteDict',
    'ChatMessageEmoteKey',
    'ChatMessageGifDict',
    'ChatMessageGifKey',
    'ChatMessageMentionDict',
    'ChatMessageMentionKey',
    'ChatMessageReplyDict',
    'ChatMessageReplyKey',
    'ChatNotificationAnnouncementDict',
    'ChatNotificationAnnouncementKey',
    'ChatNotificationBitsBadgeTierDict',
    'ChatNotificationBitsBadgeTierKey',
    'ChatNotificationCharityDonationDict',
    'ChatNotificationCharityDonationKey',
    'ChatNotificationCommunitySubGiftDict',
    'ChatNotificationCommunitySubGiftKey',
    'ChatNotificationFragmentDict',
    'ChatNotificationFragmentKey',
    'ChatNotificationGiftPaidUpgradeDict',
    'ChatNotificationGiftPaidUpgradeKey',
    'ChatNotificationGiftedDropsSummaryDict',
    'ChatNotificationGiftedDropsSummaryKey',
    'ChatNotificationMessageDict',
    'ChatNotificationMessageKey',
    'ChatNotificationModiversaryDict',
    'ChatNotificationModiversaryKey',
    'ChatNotificationPayItForwardDict',
    'ChatNotificationPayItForwardKey',
    'ChatNotificationPrimePaidUpgradeDict',
    'ChatNotificationPrimePaidUpgradeKey',
    'ChatNotificationRaidDict',
    'ChatNotificationRaidKey',
    'ChatNotificationResubDict',
    'ChatNotificationResubKey',
    'ChatNotificationSubDict',
    'ChatNotificationSubGiftDict',
    'ChatNotificationSubGiftKey',
    'ChatNotificationSubKey',
    'ChatNotificationWatchStreakDict',
    'ChatNotificationWatchStreakKey',
    'ChatUserMessageContentDict',
    'ChatUserMessageContentKey',
    'ChatUserMessageEmoteDict',
    'ChatUserMessageEmoteKey',
    'ChatUserMessageFragmentDict',
    'ChatUserMessageFragmentKey',
)

ChannelChatSettingsUpdateKey = Literal[
    'broadcaster_user_id',
    'broadcaster_user_login',
    'broadcaster_user_name',
    'emote_mode',
    'follower_mode',
    'follower_mode_duration_minutes',
    'slow_mode',
    'slow_mode_wait_time_seconds',
    'subscriber_mode',
    'unique_chat_mode',
]


class ChannelChatSettingsUpdateDict(TypedDict):
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    emote_mode: bool
    follower_mode: bool
    follower_mode_duration_minutes: int | None
    slow_mode: bool
    slow_mode_wait_time_seconds: int | None
    subscriber_mode: bool
    unique_chat_mode: bool


ChannelChatClearKey = Literal[
    'broadcaster_user_id',
    'broadcaster_user_name',
    'broadcaster_user_login',
]


class ChannelChatClearDict(TypedDict):
    broadcaster_user_id: str
    broadcaster_user_name: str
    broadcaster_user_login: str


ChannelChatClearUserMessagesKey = Literal[
    'broadcaster_user_id',
    'broadcaster_user_name',
    'broadcaster_user_login',
    'target_user_id',
    'target_user_name',
    'target_user_login',
]


class ChannelChatClearUserMessagesDict(TypedDict):
    broadcaster_user_id: str
    broadcaster_user_name: str
    broadcaster_user_login: str
    target_user_id: str
    target_user_name: str
    target_user_login: str


ChatMessageCheermoteKey = Literal[
    'prefix',
    'bits',
    'tier',
]


class ChatMessageCheermoteDict(TypedDict):
    prefix: str
    bits: int
    tier: int


ChatMessageEmoteKey = Literal[
    'id',
    'emote_set_id',
    'owner_id',
    'format',
]


class ChatMessageEmoteDict(TypedDict):
    id: str
    emote_set_id: str
    owner_id: str
    format: List[str]


ChatMessageMentionKey = Literal[
    'user_id',
    'user_name',
    'user_login',
]


class ChatMessageMentionDict(TypedDict):
    user_id: str
    user_name: str
    user_login: str


ChatMessageGifKey = Literal[
    'id',
    'url',
]


class ChatMessageGifDict(TypedDict):
    id: str
    url: str


ChannelChatMessageFragmentKey = Literal[
    'type',
    'text',
    'cheermote',
    'emote',
    'mention',
    'gif',
]


class ChannelChatMessageFragmentDict(TypedDict):
    type: str
    text: str
    cheermote: ChatMessageCheermoteDict | None
    emote: ChatMessageEmoteDict | None
    mention: ChatMessageMentionDict | None
    gif: ChatMessageGifDict | None


ChannelChatMessageContentKey = Literal[
    'text',
    'fragments',
]


class ChannelChatMessageContentDict(TypedDict):
    text: str
    fragments: List[ChannelChatMessageFragmentDict]


ChatBadgeKey = Literal[
    'set_id',
    'id',
    'info',
]


class ChatBadgeDict(TypedDict):
    set_id: str
    id: str
    info: str


ChatMessageCheerKey = Literal['bits']


class ChatMessageCheerDict(TypedDict):
    bits: int


ChatMessageReplyKey = Literal[
    'parent_message_id',
    'parent_message_body',
    'parent_user_id',
    'parent_user_name',
    'parent_user_login',
    'thread_message_id',
    'thread_user_id',
    'thread_user_name',
    'thread_user_login',
]


class ChatMessageReplyDict(TypedDict):
    parent_message_id: str
    parent_message_body: str
    parent_user_id: str
    parent_user_name: str
    parent_user_login: str
    thread_message_id: str
    thread_user_id: str
    thread_user_name: str
    thread_user_login: str


ChannelChatMessageKey = Literal[
    'broadcaster_user_id',
    'broadcaster_user_name',
    'broadcaster_user_login',
    'chatter_user_id',
    'chatter_user_name',
    'chatter_user_login',
    'message_id',
    'message',
    'message_type',
    'badges',
    'cheer',
    'color',
    'reply',
    'channel_points_custom_reward_id',
    'channel_points_animation_id',
    'source_broadcaster_user_id',
    'source_broadcaster_user_name',
    'source_broadcaster_user_login',
    'source_message_id',
    'source_badges',
    'is_source_only',
]


class ChannelChatMessageDict(TypedDict):
    broadcaster_user_id: str
    broadcaster_user_name: str
    broadcaster_user_login: str
    chatter_user_id: str
    chatter_user_name: str
    chatter_user_login: str
    message_id: str
    message: ChannelChatMessageContentDict
    message_type: str
    badges: List[ChatBadgeDict]
    cheer: ChatMessageCheerDict | None
    color: str
    reply: ChatMessageReplyDict | None
    channel_points_custom_reward_id: str | None
    channel_points_animation_id: str | None
    source_broadcaster_user_id: str | None
    source_broadcaster_user_name: str | None
    source_broadcaster_user_login: str | None
    source_message_id: str | None
    source_badges: List[ChatBadgeDict] | None
    is_source_only: bool | None


ChannelChatMessageDeleteKey = Literal[
    'broadcaster_user_id',
    'broadcaster_user_name',
    'broadcaster_user_login',
    'target_user_id',
    'target_user_name',
    'target_user_login',
    'message_id',
]


class ChannelChatMessageDeleteDict(TypedDict):
    broadcaster_user_id: str
    broadcaster_user_name: str
    broadcaster_user_login: str
    target_user_id: str
    target_user_name: str
    target_user_login: str
    message_id: str


ChatNotificationFragmentKey = Literal[
    'type',
    'text',
    'cheermote',
    'emote',
    'mention',
]


class ChatNotificationFragmentDict(TypedDict):
    type: str
    text: str
    cheermote: None
    emote: ChatMessageEmoteDict | None
    mention: ChatMessageMentionDict | None


ChatNotificationMessageKey = Literal[
    'text',
    'fragments',
]


class ChatNotificationMessageDict(TypedDict):
    text: str
    fragments: List[ChatNotificationFragmentDict]


ChatNotificationSubKey = Literal[
    'sub_tier',
    'is_prime',
    'is_free_trial',
    'duration_months',
]


class ChatNotificationSubDict(TypedDict):
    sub_tier: str
    is_prime: bool
    is_free_trial: bool
    duration_months: int


ChatNotificationResubKey = Literal[
    'cumulative_months',
    'duration_months',
    'streak_months',
    'sub_tier',
    'is_prime',
    'is_free_trial',
    'is_gift',
    'gifter_is_anonymous',
    'gifter_user_id',
    'gifter_user_name',
    'gifter_user_login',
]


class ChatNotificationResubDict(TypedDict):
    cumulative_months: int
    duration_months: int
    streak_months: int | None
    sub_tier: str
    is_prime: bool
    is_free_trial: bool
    is_gift: bool
    gifter_is_anonymous: bool | None
    gifter_user_id: str | None
    gifter_user_name: str | None
    gifter_user_login: str | None


ChatNotificationSubGiftKey = Literal[
    'duration_months',
    'cumulative_total',
    'recipient_user_id',
    'recipient_user_name',
    'recipient_user_login',
    'sub_tier',
    'community_gift_id',
]


class ChatNotificationSubGiftDict(TypedDict):
    duration_months: int
    cumulative_total: int | None
    recipient_user_id: str
    recipient_user_name: str
    recipient_user_login: str
    sub_tier: str
    community_gift_id: str | None


ChatNotificationCommunitySubGiftKey = Literal[
    'id',
    'total',
    'sub_tier',
    'cumulative_total',
]


class ChatNotificationCommunitySubGiftDict(TypedDict):
    id: str
    total: int
    sub_tier: str
    cumulative_total: int | None


ChatNotificationGiftPaidUpgradeKey = Literal[
    'gifter_is_anonymous',
    'gifter_user_id',
    'gifter_user_name',
    'gifter_user_login',
]


class ChatNotificationGiftPaidUpgradeDict(TypedDict):
    gifter_is_anonymous: bool
    gifter_user_id: str | None
    gifter_user_name: str | None
    gifter_user_login: str | None


ChatNotificationPrimePaidUpgradeKey = Literal['sub_tier']


class ChatNotificationPrimePaidUpgradeDict(TypedDict):
    sub_tier: str


ChatNotificationPayItForwardKey = Literal[
    'recipient_user_id',
    'recipient_user_name',
    'recipient_user_login',
    'gifter_is_anonymous',
    'gifter_user_id',
    'gifter_user_name',
    'gifter_user_login',
]


class ChatNotificationPayItForwardDict(TypedDict):
    recipient_user_id: str | None
    recipient_user_name: str | None
    recipient_user_login: str | None
    gifter_is_anonymous: bool
    gifter_user_id: str | None
    gifter_user_name: str | None
    gifter_user_login: str | None


ChatNotificationRaidKey = Literal[
    'user_id',
    'user_name',
    'user_login',
    'viewer_count',
    'profile_image_url',
]


class ChatNotificationRaidDict(TypedDict):
    user_id: str
    user_name: str
    user_login: str
    viewer_count: int
    profile_image_url: str


ChatNotificationAnnouncementKey = Literal['color']


class ChatNotificationAnnouncementDict(TypedDict):
    color: str


ChatNotificationBitsBadgeTierKey = Literal['tier']


class ChatNotificationBitsBadgeTierDict(TypedDict):
    tier: int


ChatNotificationCharityDonationKey = Literal[
    'charity_name',
    'amount',
]


class ChatNotificationCharityDonationDict(TypedDict):
    charity_name: str
    amount: CharityAmountDict


ChatNotificationWatchStreakKey = Literal[
    'streak_count',
    'channel_points_awarded',
]


class ChatNotificationWatchStreakDict(TypedDict):
    streak_count: int
    channel_points_awarded: int


ChatNotificationModiversaryKey = Literal['months']


class ChatNotificationModiversaryDict(TypedDict):
    months: int


ChatNotificationGiftedDropsSummaryKey = Literal['recipient_count']


class ChatNotificationGiftedDropsSummaryDict(TypedDict):
    recipient_count: int


ChannelChatNotificationKey = Literal[
    'broadcaster_user_id',
    'broadcaster_user_name',
    'broadcaster_user_login',
    'chatter_user_id',
    'chatter_user_name',
    'chatter_user_login',
    'chatter_is_anonymous',
    'color',
    'badges',
    'system_message',
    'message_id',
    'message',
    'notice_type',
    'sub',
    'resub',
    'sub_gift',
    'community_sub_gift',
    'gift_paid_upgrade',
    'prime_paid_upgrade',
    'pay_it_forward',
    'raid',
    'unraid',
    'announcement',
    'bits_badge_tier',
    'charity_donation',
    'watch_streak',
    'modiversary',
    'gifted_drops_summary',
    'source_broadcaster_user_id',
    'source_broadcaster_user_name',
    'source_broadcaster_user_login',
    'source_message_id',
    'source_badges',
    'is_source_only',
    'shared_chat_sub',
    'shared_chat_resub',
    'shared_chat_sub_gift',
    'shared_chat_community_sub_gift',
    'shared_chat_gift_paid_upgrade',
    'shared_chat_prime_paid_upgrade',
    'shared_chat_pay_it_forward',
    'shared_chat_raid',
    'shared_chat_announcement',
    'shared_chat_modiversary',
    'shared_chat_gifted_drops_summary',
]


class ChannelChatNotificationDict(TypedDict):
    broadcaster_user_id: str
    broadcaster_user_name: str
    broadcaster_user_login: str
    chatter_user_id: str | None
    chatter_user_name: str | None
    chatter_user_login: str | None
    chatter_is_anonymous: bool
    color: str
    badges: List[ChatBadgeDict]
    system_message: str
    message_id: str
    message: ChatNotificationMessageDict
    notice_type: str
    sub: ChatNotificationSubDict | None
    resub: ChatNotificationResubDict | None
    sub_gift: ChatNotificationSubGiftDict | None
    community_sub_gift: ChatNotificationCommunitySubGiftDict | None
    gift_paid_upgrade: ChatNotificationGiftPaidUpgradeDict | None
    prime_paid_upgrade: ChatNotificationPrimePaidUpgradeDict | None
    pay_it_forward: ChatNotificationPayItForwardDict | None
    raid: ChatNotificationRaidDict | None
    unraid: dict[str, Any] | None
    announcement: ChatNotificationAnnouncementDict | None
    bits_badge_tier: ChatNotificationBitsBadgeTierDict | None
    charity_donation: ChatNotificationCharityDonationDict | None
    watch_streak: ChatNotificationWatchStreakDict | None
    modiversary: ChatNotificationModiversaryDict | None
    gifted_drops_summary: ChatNotificationGiftedDropsSummaryDict | None
    source_broadcaster_user_id: str | None
    source_broadcaster_user_name: str | None
    source_broadcaster_user_login: str | None
    source_message_id: str | None
    source_badges: List[ChatBadgeDict] | None
    is_source_only: bool | None
    shared_chat_sub: ChatNotificationSubDict | None
    shared_chat_resub: ChatNotificationResubDict | None
    shared_chat_sub_gift: ChatNotificationSubGiftDict | None
    shared_chat_community_sub_gift: ChatNotificationCommunitySubGiftDict | None
    shared_chat_gift_paid_upgrade: ChatNotificationGiftPaidUpgradeDict | None
    shared_chat_prime_paid_upgrade: ChatNotificationPrimePaidUpgradeDict | None
    shared_chat_pay_it_forward: ChatNotificationPayItForwardDict | None
    shared_chat_raid: ChatNotificationRaidDict | None
    shared_chat_announcement: ChatNotificationAnnouncementDict | None
    shared_chat_modiversary: ChatNotificationModiversaryDict | None
    shared_chat_gifted_drops_summary: ChatNotificationGiftedDropsSummaryDict | None


ChatUserMessageEmoteKey = Literal[
    'id',
    'emote_set_id',
]


class ChatUserMessageEmoteDict(TypedDict):
    id: str
    emote_set_id: str


ChatUserMessageFragmentKey = Literal[
    'type',
    'text',
    'emote',
    'cheermote',
]


class ChatUserMessageFragmentDict(TypedDict):
    type: str
    text: str
    emote: ChatUserMessageEmoteDict | None
    cheermote: ChatMessageCheermoteDict | None


ChatUserMessageContentKey = Literal[
    'text',
    'fragments',
]


class ChatUserMessageContentDict(TypedDict):
    text: str
    fragments: List[ChatUserMessageFragmentDict]


ChannelChatUserMessageHoldKey = Literal[
    'broadcaster_user_id',
    'broadcaster_user_login',
    'broadcaster_user_name',
    'user_id',
    'user_login',
    'user_name',
    'message_id',
    'message',
]


class ChannelChatUserMessageHoldDict(TypedDict):
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    user_id: str
    user_login: str
    user_name: str
    message_id: str
    message: ChatUserMessageContentDict


ChannelChatUserMessageUpdateKey = Literal[
    'broadcaster_user_id',
    'broadcaster_user_login',
    'broadcaster_user_name',
    'user_id',
    'user_login',
    'user_name',
    'status',
    'message_id',
    'message',
]


class ChannelChatUserMessageUpdateDict(TypedDict):
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    user_id: str
    user_login: str
    user_name: str
    status: str
    message_id: str
    message: ChatUserMessageContentDict


ChannelSharedChatParticipantKey = Literal[
    'broadcaster_user_id',
    'broadcaster_user_name',
    'broadcaster_user_login',
]


class ChannelSharedChatParticipantDict(TypedDict):
    broadcaster_user_id: str
    broadcaster_user_name: str
    broadcaster_user_login: str


ChannelSharedChatBeginKey = Literal[
    'session_id',
    'broadcaster_user_id',
    'broadcaster_user_name',
    'broadcaster_user_login',
    'host_broadcaster_user_id',
    'host_broadcaster_user_name',
    'host_broadcaster_user_login',
    'participants',
]


class ChannelSharedChatBeginDict(TypedDict):
    session_id: str
    broadcaster_user_id: str
    broadcaster_user_name: str
    broadcaster_user_login: str
    host_broadcaster_user_id: str
    host_broadcaster_user_name: str
    host_broadcaster_user_login: str
    participants: List[ChannelSharedChatParticipantDict]


ChannelSharedChatEndKey = Literal[
    'session_id',
    'broadcaster_user_id',
    'broadcaster_user_name',
    'broadcaster_user_login',
    'host_broadcaster_user_id',
    'host_broadcaster_user_name',
    'host_broadcaster_user_login',
]


class ChannelSharedChatEndDict(TypedDict):
    session_id: str
    broadcaster_user_id: str
    broadcaster_user_name: str
    broadcaster_user_login: str
    host_broadcaster_user_id: str
    host_broadcaster_user_name: str
    host_broadcaster_user_login: str


ChannelSharedChatUpdateKey = ChannelSharedChatBeginKey
ChannelSharedChatUpdateDict = ChannelSharedChatBeginDict
