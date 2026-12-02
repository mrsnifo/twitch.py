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

from ..api.hype_train import HypeTrainContributionDict, HypeTrainParticipantDict

__all__ = (
    'ChannelHypeTrainBeginDict',
    'ChannelHypeTrainBeginKey',
    'ChannelHypeTrainEndDict',
    'ChannelHypeTrainEndKey',
    'ChannelHypeTrainProgressDict',
    'ChannelHypeTrainProgressKey',
)

ChannelHypeTrainBeginKey = Literal[
    'id',
    'broadcaster_user_id',
    'broadcaster_user_login',
    'broadcaster_user_name',
    'total',
    'progress',
    'goal',
    'top_contributions',
    'level',
    'all_time_high_level',
    'all_time_high_total',
    'shared_train_participants',
    'started_at',
    'expires_at',
    'type',
    'is_shared_train',
]


class ChannelHypeTrainBeginDict(TypedDict):
    id: str
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    total: int
    progress: int
    goal: int
    top_contributions: List[HypeTrainContributionDict]
    level: int
    all_time_high_level: int
    all_time_high_total: int
    shared_train_participants: List[HypeTrainParticipantDict] | None
    started_at: str
    expires_at: str
    type: str
    is_shared_train: bool


ChannelHypeTrainEndKey = Literal[
    'id',
    'broadcaster_user_id',
    'broadcaster_user_login',
    'broadcaster_user_name',
    'total',
    'top_contributions',
    'level',
    'shared_train_participants',
    'started_at',
    'cooldown_ends_at',
    'ended_at',
    'type',
    'is_shared_train',
]


class ChannelHypeTrainEndDict(TypedDict):
    id: str
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    total: int
    top_contributions: List[HypeTrainContributionDict]
    level: int
    shared_train_participants: List[HypeTrainParticipantDict] | None
    started_at: str
    cooldown_ends_at: str
    ended_at: str
    type: str
    is_shared_train: bool


ChannelHypeTrainProgressKey = Literal[
    'id',
    'broadcaster_user_id',
    'broadcaster_user_login',
    'broadcaster_user_name',
    'total',
    'progress',
    'goal',
    'top_contributions',
    'level',
    'shared_train_participants',
    'started_at',
    'expires_at',
    'type',
    'is_shared_train',
]


class ChannelHypeTrainProgressDict(TypedDict):
    id: str
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    total: int
    progress: int
    goal: int
    top_contributions: List[HypeTrainContributionDict]
    level: int
    shared_train_participants: List[HypeTrainParticipantDict] | None
    started_at: str
    expires_at: str
    type: str
    is_shared_train: bool
