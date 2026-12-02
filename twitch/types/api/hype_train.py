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
    'HypeTrainContributionDict',
    'HypeTrainContributionKey',
    'HypeTrainDict',
    'HypeTrainKey',
    'HypeTrainParticipantDict',
    'HypeTrainParticipantKey',
    'HypeTrainRecordDict',
    'HypeTrainRecordKey',
    'HypeTrainStatusDict',
    'HypeTrainStatusKey',
)

HypeTrainContributionKey = Literal[
    'user_id',
    'user_login',
    'user_name',
    'type',
    'total',
]


class HypeTrainContributionDict(TypedDict):
    user_id: str
    user_login: str
    user_name: str
    type: str
    total: int


HypeTrainParticipantKey = Literal[
    'broadcaster_user_id',
    'broadcaster_user_login',
    'broadcaster_user_name',
]


class HypeTrainParticipantDict(TypedDict):
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str


HypeTrainKey = Literal[
    'id',
    'broadcaster_user_id',
    'broadcaster_user_login',
    'broadcaster_user_name',
    'level',
    'total',
    'progress',
    'goal',
    'top_contributions',
    'shared_train_participants',
    'started_at',
    'expires_at',
    'type',
    'is_shared_train',
]


class HypeTrainDict(TypedDict):
    id: str
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    level: int
    total: int
    progress: int
    goal: int
    top_contributions: List[HypeTrainContributionDict]
    shared_train_participants: List[HypeTrainParticipantDict] | None
    started_at: str
    expires_at: str
    type: str
    is_shared_train: bool


HypeTrainRecordKey = Literal[
    'level',
    'total',
    'achieved_at',
]


class HypeTrainRecordDict(TypedDict):
    level: int
    total: int
    achieved_at: str


HypeTrainStatusKey = Literal[
    'current',
    'all_time_high',
    'shared_all_time_high',
]


class HypeTrainStatusDict(TypedDict):
    current: HypeTrainDict | None
    all_time_high: HypeTrainRecordDict | None
    shared_all_time_high: HypeTrainRecordDict | None
