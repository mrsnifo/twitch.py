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

__all__ = (
    'ChannelBanDict',
    'ChannelBanKey',
    'ChannelModerateAutoModTermsDict',
    'ChannelModerateAutoModTermsKey',
    'ChannelModerateBanDict',
    'ChannelModerateBanKey',
    'ChannelModerateDeleteDict',
    'ChannelModerateDeleteKey',
    'ChannelModerateDict',
    'ChannelModerateFollowersDict',
    'ChannelModerateFollowersKey',
    'ChannelModerateKey',
    'ChannelModerateRaidDict',
    'ChannelModerateRaidKey',
    'ChannelModerateSlowDict',
    'ChannelModerateSlowKey',
    'ChannelModerateTimeoutDict',
    'ChannelModerateTimeoutKey',
    'ChannelModerateUnbanRequestDict',
    'ChannelModerateUnbanRequestKey',
    'ChannelModerateUserDict',
    'ChannelModerateUserKey',
    'ChannelModerateV2Dict',
    'ChannelModerateV2Key',
    'ChannelModerateWarnDict',
    'ChannelModerateWarnKey',
    'ChannelModeratorAddDict',
    'ChannelModeratorAddKey',
    'ChannelModeratorRemoveDict',
    'ChannelModeratorRemoveKey',
    'ChannelShieldModeBeginDict',
    'ChannelShieldModeBeginKey',
    'ChannelShieldModeEndDict',
    'ChannelShieldModeEndKey',
    'ChannelSuspiciousUserMessageCheermoteDict',
    'ChannelSuspiciousUserMessageCheermoteKey',
    'ChannelSuspiciousUserMessageContentDict',
    'ChannelSuspiciousUserMessageContentKey',
    'ChannelSuspiciousUserMessageDict',
    'ChannelSuspiciousUserMessageEmoteDict',
    'ChannelSuspiciousUserMessageEmoteKey',
    'ChannelSuspiciousUserMessageFragmentDict',
    'ChannelSuspiciousUserMessageFragmentKey',
    'ChannelSuspiciousUserMessageKey',
    'ChannelSuspiciousUserUpdateDict',
    'ChannelSuspiciousUserUpdateKey',
    'ChannelUnbanDict',
    'ChannelUnbanKey',
    'ChannelUnbanRequestCreateDict',
    'ChannelUnbanRequestCreateKey',
    'ChannelUnbanRequestResolveDict',
    'ChannelUnbanRequestResolveKey',
    'ChannelWarningAcknowledgeDict',
    'ChannelWarningAcknowledgeKey',
    'ChannelWarningSendDict',
    'ChannelWarningSendKey',
)

ChannelBanKey = Literal[
    'user_id',
    'user_login',
    'user_name',
    'broadcaster_user_id',
    'broadcaster_user_login',
    'broadcaster_user_name',
    'moderator_user_id',
    'moderator_user_login',
    'moderator_user_name',
    'reason',
    'banned_at',
    'ends_at',
    'is_permanent',
]


class ChannelBanDict(TypedDict):
    user_id: str
    user_login: str
    user_name: str
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    moderator_user_id: str
    moderator_user_login: str
    moderator_user_name: str
    reason: str
    banned_at: str
    ends_at: str | None
    is_permanent: bool


ChannelModerateUserKey = Literal[
    'user_id',
    'user_login',
    'user_name',
]


class ChannelModerateUserDict(TypedDict):
    user_id: str
    user_login: str
    user_name: str


ChannelModerateFollowersKey = Literal['follow_duration_minutes']


class ChannelModerateFollowersDict(TypedDict):
    follow_duration_minutes: int


ChannelModerateSlowKey = Literal['wait_time_seconds']


class ChannelModerateSlowDict(TypedDict):
    wait_time_seconds: int


ChannelModerateBanKey = Literal[
    'user_id',
    'user_login',
    'user_name',
    'reason',
]


class ChannelModerateBanDict(TypedDict):
    user_id: str
    user_login: str
    user_name: str
    reason: str | None


ChannelModerateTimeoutKey = Literal[
    'user_id',
    'user_login',
    'user_name',
    'reason',
    'expires_at',
]


class ChannelModerateTimeoutDict(TypedDict):
    user_id: str
    user_login: str
    user_name: str
    reason: str | None
    expires_at: str


ChannelModerateRaidKey = Literal[
    'user_id',
    'user_login',
    'user_name',
    'viewer_count',
]


class ChannelModerateRaidDict(TypedDict):
    user_id: str
    user_login: str
    user_name: str
    viewer_count: int


ChannelModerateDeleteKey = Literal[
    'user_id',
    'user_login',
    'user_name',
    'message_id',
    'message_body',
]


class ChannelModerateDeleteDict(TypedDict):
    user_id: str
    user_login: str
    user_name: str
    message_id: str
    message_body: str


ChannelModerateAutoModTermsKey = Literal[
    'action',
    'list',
    'terms',
    'from_automod',
]


class ChannelModerateAutoModTermsDict(TypedDict):
    action: str
    list: str
    terms: List[str]
    from_automod: bool


ChannelModerateUnbanRequestKey = Literal[
    'is_approved',
    'user_id',
    'user_login',
    'user_name',
    'moderator_message',
]


class ChannelModerateUnbanRequestDict(TypedDict):
    is_approved: bool
    user_id: str
    user_login: str
    user_name: str
    moderator_message: str


ChannelModerateWarnKey = Literal[
    'user_id',
    'user_login',
    'user_name',
    'reason',
    'chat_rules_cited',
]


class ChannelModerateWarnDict(TypedDict):
    user_id: str
    user_login: str
    user_name: str
    reason: str | None
    chat_rules_cited: List[str] | None


ChannelModerateKey = Literal[
    'broadcaster_user_id',
    'broadcaster_user_login',
    'broadcaster_user_name',
    'source_broadcaster_user_id',
    'source_broadcaster_user_login',
    'source_broadcaster_user_name',
    'moderator_user_id',
    'moderator_user_login',
    'moderator_user_name',
    'action',
    'followers',
    'slow',
    'vip',
    'unvip',
    'mod',
    'unmod',
    'ban',
    'unban',
    'timeout',
    'untimeout',
    'raid',
    'unraid',
    'delete',
    'automod_terms',
    'unban_request',
    'shared_chat_ban',
    'shared_chat_unban',
    'shared_chat_timeout',
    'shared_chat_untimeout',
    'shared_chat_delete',
]


class ChannelModerateDict(TypedDict):
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    source_broadcaster_user_id: str | None
    source_broadcaster_user_login: str | None
    source_broadcaster_user_name: str | None
    moderator_user_id: str
    moderator_user_login: str
    moderator_user_name: str
    action: str
    followers: ChannelModerateFollowersDict | None
    slow: ChannelModerateSlowDict | None
    vip: ChannelModerateUserDict | None
    unvip: ChannelModerateUserDict | None
    mod: ChannelModerateUserDict | None
    unmod: ChannelModerateUserDict | None
    ban: ChannelModerateBanDict | None
    unban: ChannelModerateUserDict | None
    timeout: ChannelModerateTimeoutDict | None
    untimeout: ChannelModerateUserDict | None
    raid: ChannelModerateRaidDict | None
    unraid: ChannelModerateUserDict | None
    delete: ChannelModerateDeleteDict | None
    automod_terms: ChannelModerateAutoModTermsDict | None
    unban_request: ChannelModerateUnbanRequestDict | None
    shared_chat_ban: ChannelModerateBanDict | None
    shared_chat_unban: ChannelModerateUserDict | None
    shared_chat_timeout: ChannelModerateTimeoutDict | None
    shared_chat_untimeout: ChannelModerateUserDict | None
    shared_chat_delete: ChannelModerateDeleteDict | None


ChannelModerateV2Key = Literal[
    'broadcaster_user_id',
    'broadcaster_user_login',
    'broadcaster_user_name',
    'source_broadcaster_user_id',
    'source_broadcaster_user_login',
    'source_broadcaster_user_name',
    'moderator_user_id',
    'moderator_user_login',
    'moderator_user_name',
    'action',
    'followers',
    'slow',
    'vip',
    'unvip',
    'mod',
    'unmod',
    'ban',
    'unban',
    'timeout',
    'untimeout',
    'raid',
    'unraid',
    'delete',
    'automod_terms',
    'unban_request',
    'warn',
    'shared_chat_ban',
    'shared_chat_unban',
    'shared_chat_timeout',
    'shared_chat_untimeout',
    'shared_chat_delete',
]


class ChannelModerateV2Dict(TypedDict):
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    source_broadcaster_user_id: str | None
    source_broadcaster_user_login: str | None
    source_broadcaster_user_name: str | None
    moderator_user_id: str
    moderator_user_login: str
    moderator_user_name: str
    action: str
    followers: ChannelModerateFollowersDict | None
    slow: ChannelModerateSlowDict | None
    vip: ChannelModerateUserDict | None
    unvip: ChannelModerateUserDict | None
    mod: ChannelModerateUserDict | None
    unmod: ChannelModerateUserDict | None
    ban: ChannelModerateBanDict | None
    unban: ChannelModerateUserDict | None
    timeout: ChannelModerateTimeoutDict | None
    untimeout: ChannelModerateUserDict | None
    raid: ChannelModerateRaidDict | None
    unraid: ChannelModerateUserDict | None
    delete: ChannelModerateDeleteDict | None
    automod_terms: ChannelModerateAutoModTermsDict | None
    unban_request: ChannelModerateUnbanRequestDict | None
    warn: ChannelModerateWarnDict | None
    shared_chat_ban: ChannelModerateBanDict | None
    shared_chat_unban: ChannelModerateUserDict | None
    shared_chat_timeout: ChannelModerateTimeoutDict | None
    shared_chat_untimeout: ChannelModerateUserDict | None
    shared_chat_delete: ChannelModerateDeleteDict | None


ChannelModeratorAddKey = Literal[
    'broadcaster_user_id',
    'broadcaster_user_login',
    'broadcaster_user_name',
    'user_id',
    'user_login',
    'user_name',
]


class ChannelModeratorAddDict(TypedDict):
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    user_id: str
    user_login: str
    user_name: str


ChannelModeratorRemoveKey = Literal[
    'broadcaster_user_id',
    'broadcaster_user_login',
    'broadcaster_user_name',
    'user_id',
    'user_login',
    'user_name',
]


class ChannelModeratorRemoveDict(TypedDict):
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    user_id: str
    user_login: str
    user_name: str


ChannelShieldModeBeginKey = Literal[
    'broadcaster_user_id',
    'broadcaster_user_login',
    'broadcaster_user_name',
    'moderator_user_id',
    'moderator_user_login',
    'moderator_user_name',
    'started_at',
]


class ChannelShieldModeBeginDict(TypedDict):
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    moderator_user_id: str
    moderator_user_login: str
    moderator_user_name: str
    started_at: str


ChannelShieldModeEndKey = Literal[
    'broadcaster_user_id',
    'broadcaster_user_login',
    'broadcaster_user_name',
    'moderator_user_id',
    'moderator_user_login',
    'moderator_user_name',
    'ended_at',
]


class ChannelShieldModeEndDict(TypedDict):
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    moderator_user_id: str
    moderator_user_login: str
    moderator_user_name: str
    ended_at: str


ChannelSuspiciousUserMessageCheermoteKey = Literal[
    'prefix',
    'bits',
    'tier',
]


class ChannelSuspiciousUserMessageCheermoteDict(TypedDict):
    prefix: str
    bits: int
    tier: int


ChannelSuspiciousUserMessageEmoteKey = Literal[
    'id',
    'emote_set_id',
]


class ChannelSuspiciousUserMessageEmoteDict(TypedDict):
    id: str
    emote_set_id: str


ChannelSuspiciousUserMessageFragmentKey = Literal[
    'type',
    'text',
    'cheermote',
    'emote',
]


class ChannelSuspiciousUserMessageFragmentDict(TypedDict):
    type: str
    text: str
    cheermote: ChannelSuspiciousUserMessageCheermoteDict | None
    emote: ChannelSuspiciousUserMessageEmoteDict | None


ChannelSuspiciousUserMessageContentKey = Literal[
    'message_id',
    'text',
    'fragments',
]


class ChannelSuspiciousUserMessageContentDict(TypedDict):
    message_id: str
    text: str
    fragments: List[ChannelSuspiciousUserMessageFragmentDict]


ChannelSuspiciousUserMessageKey = Literal[
    'broadcaster_user_id',
    'broadcaster_user_name',
    'broadcaster_user_login',
    'user_id',
    'user_name',
    'user_login',
    'low_trust_status',
    'shared_ban_channel_ids',
    'types',
    'ban_evasion_evaluation',
    'message',
]


class ChannelSuspiciousUserMessageDict(TypedDict):
    broadcaster_user_id: str
    broadcaster_user_name: str
    broadcaster_user_login: str
    user_id: str
    user_name: str
    user_login: str
    low_trust_status: str
    shared_ban_channel_ids: List[str] | None
    types: List[str]
    ban_evasion_evaluation: str
    message: ChannelSuspiciousUserMessageContentDict


ChannelSuspiciousUserUpdateKey = Literal[
    'broadcaster_user_id',
    'broadcaster_user_name',
    'broadcaster_user_login',
    'moderator_user_id',
    'moderator_user_name',
    'moderator_user_login',
    'user_id',
    'user_name',
    'user_login',
    'low_trust_status',
]


class ChannelSuspiciousUserUpdateDict(TypedDict):
    broadcaster_user_id: str
    broadcaster_user_name: str
    broadcaster_user_login: str
    moderator_user_id: str
    moderator_user_name: str
    moderator_user_login: str
    user_id: str
    user_name: str
    user_login: str
    low_trust_status: str


ChannelUnbanKey = Literal[
    'user_id',
    'user_login',
    'user_name',
    'broadcaster_user_id',
    'broadcaster_user_login',
    'broadcaster_user_name',
    'moderator_user_id',
    'moderator_user_login',
    'moderator_user_name',
]


class ChannelUnbanDict(TypedDict):
    user_id: str
    user_login: str
    user_name: str
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    moderator_user_id: str
    moderator_user_login: str
    moderator_user_name: str


ChannelUnbanRequestCreateKey = Literal[
    'id',
    'broadcaster_user_id',
    'broadcaster_user_login',
    'broadcaster_user_name',
    'user_id',
    'user_login',
    'user_name',
    'text',
    'created_at',
]


class ChannelUnbanRequestCreateDict(TypedDict):
    id: str
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    user_id: str
    user_login: str
    user_name: str
    text: str
    created_at: str


ChannelUnbanRequestResolveKey = Literal[
    'id',
    'broadcaster_user_id',
    'broadcaster_user_login',
    'broadcaster_user_name',
    'moderator_user_id',
    'moderator_user_login',
    'moderator_user_name',
    'user_id',
    'user_login',
    'user_name',
    'resolution_text',
    'status',
]


class ChannelUnbanRequestResolveDict(TypedDict):
    id: str
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    moderator_user_id: str | None
    moderator_user_login: str | None
    moderator_user_name: str | None
    user_id: str
    user_login: str
    user_name: str
    resolution_text: str | None
    status: str


ChannelWarningAcknowledgeKey = Literal[
    'broadcaster_user_id',
    'broadcaster_user_login',
    'broadcaster_user_name',
    'user_id',
    'user_login',
    'user_name',
]


class ChannelWarningAcknowledgeDict(TypedDict):
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    user_id: str
    user_login: str
    user_name: str


ChannelWarningSendKey = Literal[
    'broadcaster_user_id',
    'broadcaster_user_login',
    'broadcaster_user_name',
    'moderator_user_id',
    'moderator_user_login',
    'moderator_user_name',
    'user_id',
    'user_login',
    'user_name',
    'reason',
    'chat_rules_cited',
]


class ChannelWarningSendDict(TypedDict):
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    moderator_user_id: str
    moderator_user_login: str
    moderator_user_name: str
    user_id: str
    user_login: str
    user_name: str
    reason: str | None
    chat_rules_cited: List[str] | None
