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
    'AutoModBlockedTermDetailsDict',
    'AutoModBlockedTermDetailsKey',
    'AutoModBlockedTermDict',
    'AutoModBlockedTermKey',
    'AutoModBoundaryDict',
    'AutoModBoundaryKey',
    'AutoModDetailsDict',
    'AutoModDetailsKey',
    'AutoModMessageCheermoteDict',
    'AutoModMessageCheermoteKey',
    'AutoModMessageDict',
    'AutoModMessageEmoteDict',
    'AutoModMessageEmoteKey',
    'AutoModMessageFragmentDict',
    'AutoModMessageFragmentKey',
    'AutoModMessageHoldDict',
    'AutoModMessageHoldKey',
    'AutoModMessageHoldV2Dict',
    'AutoModMessageHoldV2Key',
    'AutoModMessageKey',
    'AutoModMessageUpdateDict',
    'AutoModMessageUpdateKey',
    'AutoModMessageUpdateV2Dict',
    'AutoModMessageUpdateV2Key',
    'AutoModSettingsUpdateDict',
    'AutoModSettingsUpdateKey',
    'AutoModTermsUpdateDict',
    'AutoModTermsUpdateKey',
)

AutoModMessageEmoteKey = Literal[
    'id',
    'emote_set_id',
]


class AutoModMessageEmoteDict(TypedDict):
    id: str
    emote_set_id: str


AutoModMessageCheermoteKey = Literal[
    'prefix',
    'bits',
    'tier',
]


class AutoModMessageCheermoteDict(TypedDict):
    prefix: str
    bits: int
    tier: int


AutoModMessageFragmentKey = Literal[
    'type',
    'text',
    'emote',
    'cheermote',
]


class AutoModMessageFragmentDict(TypedDict):
    type: str
    text: str
    emote: AutoModMessageEmoteDict | None
    cheermote: AutoModMessageCheermoteDict | None


AutoModMessageKey = Literal[
    'text',
    'fragments',
]


class AutoModMessageDict(TypedDict):
    text: str
    fragments: List[AutoModMessageFragmentDict]


AutoModBoundaryKey = Literal[
    'start_pos',
    'end_pos',
]


class AutoModBoundaryDict(TypedDict):
    start_pos: int
    end_pos: int


AutoModDetailsKey = Literal[
    'category',
    'level',
    'boundaries',
]


class AutoModDetailsDict(TypedDict):
    category: str
    level: int
    boundaries: List[AutoModBoundaryDict]


AutoModBlockedTermKey = Literal[
    'term_id',
    'boundary',
    'owner_broadcaster_user_id',
    'owner_broadcaster_user_login',
    'owner_broadcaster_user_name',
]


class AutoModBlockedTermDict(TypedDict):
    term_id: str
    boundary: AutoModBoundaryDict
    owner_broadcaster_user_id: str
    owner_broadcaster_user_login: str
    owner_broadcaster_user_name: str


AutoModBlockedTermDetailsKey = Literal['terms_found']


class AutoModBlockedTermDetailsDict(TypedDict):
    terms_found: List[AutoModBlockedTermDict]


AutoModMessageHoldKey = Literal[
    'broadcaster_user_id',
    'broadcaster_user_login',
    'broadcaster_user_name',
    'user_id',
    'user_login',
    'user_name',
    'message_id',
    'message',
    'category',
    'level',
    'held_at',
]


class AutoModMessageHoldDict(TypedDict):
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    user_id: str
    user_login: str
    user_name: str
    message_id: str
    message: AutoModMessageDict
    category: str
    level: int
    held_at: str


AutoModMessageHoldV2Key = Literal[
    'broadcaster_user_id',
    'broadcaster_user_login',
    'broadcaster_user_name',
    'user_id',
    'user_login',
    'user_name',
    'message_id',
    'message',
    'held_at',
    'reason',
    'automod',
    'blocked_term',
]


class AutoModMessageHoldV2Dict(TypedDict):
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    user_id: str
    user_login: str
    user_name: str
    message_id: str
    message: AutoModMessageDict
    held_at: str
    reason: str
    automod: AutoModDetailsDict | None
    blocked_term: AutoModBlockedTermDetailsDict | None


AutoModMessageUpdateKey = Literal[
    'broadcaster_user_id',
    'broadcaster_user_login',
    'broadcaster_user_name',
    'user_id',
    'user_login',
    'user_name',
    'moderator_user_id',
    'moderator_user_login',
    'moderator_user_name',
    'message_id',
    'message',
    'category',
    'level',
    'status',
    'held_at',
]


class AutoModMessageUpdateDict(TypedDict):
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    user_id: str
    user_login: str
    user_name: str
    moderator_user_id: str
    moderator_user_login: str
    moderator_user_name: str
    message_id: str
    message: AutoModMessageDict
    category: str
    level: int
    status: str
    held_at: str


AutoModMessageUpdateV2Key = Literal[
    'broadcaster_user_id',
    'broadcaster_user_login',
    'broadcaster_user_name',
    'user_id',
    'user_login',
    'user_name',
    'moderator_user_id',
    'moderator_user_login',
    'moderator_user_name',
    'message_id',
    'message',
    'status',
    'held_at',
    'reason',
    'automod',
    'blocked_term',
]


class AutoModMessageUpdateV2Dict(TypedDict):
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    user_id: str
    user_login: str
    user_name: str
    moderator_user_id: str
    moderator_user_login: str
    moderator_user_name: str
    message_id: str
    message: AutoModMessageDict
    status: str
    held_at: str
    reason: str
    automod: AutoModDetailsDict | None
    blocked_term: AutoModBlockedTermDetailsDict | None


AutoModSettingsUpdateKey = Literal[
    'broadcaster_user_id',
    'broadcaster_user_login',
    'broadcaster_user_name',
    'moderator_user_id',
    'moderator_user_login',
    'moderator_user_name',
    'bullying',
    'overall_level',
    'disability',
    'race_ethnicity_or_religion',
    'misogyny',
    'sexuality_sex_or_gender',
    'aggression',
    'sex_based_terms',
    'swearing',
]


class AutoModSettingsUpdateDict(TypedDict):
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    moderator_user_id: str
    moderator_user_login: str
    moderator_user_name: str
    bullying: int
    overall_level: int | None
    disability: int
    race_ethnicity_or_religion: int
    misogyny: int
    sexuality_sex_or_gender: int
    aggression: int
    sex_based_terms: int
    swearing: int


AutoModTermsUpdateKey = Literal[
    'broadcaster_user_id',
    'broadcaster_user_login',
    'broadcaster_user_name',
    'moderator_user_id',
    'moderator_user_login',
    'moderator_user_name',
    'action',
    'from_automod',
    'terms',
]


class AutoModTermsUpdateDict(TypedDict):
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    moderator_user_id: str
    moderator_user_login: str
    moderator_user_name: str
    action: str
    from_automod: bool
    terms: List[str]
