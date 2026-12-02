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
    'ChannelPredictionBeginDict',
    'ChannelPredictionBeginKey',
    'ChannelPredictionBeginOutcomeDict',
    'ChannelPredictionBeginOutcomeKey',
    'ChannelPredictionEndDict',
    'ChannelPredictionEndKey',
    'ChannelPredictionLockDict',
    'ChannelPredictionLockKey',
    'ChannelPredictionOutcomeDict',
    'ChannelPredictionOutcomeKey',
    'ChannelPredictionPredictorDict',
    'ChannelPredictionPredictorKey',
    'ChannelPredictionProgressDict',
    'ChannelPredictionProgressKey',
)

ChannelPredictionBeginOutcomeKey = Literal[
    'id',
    'title',
    'color',
]


class ChannelPredictionBeginOutcomeDict(TypedDict):
    id: str
    title: str
    color: str


ChannelPredictionPredictorKey = Literal[
    'user_id',
    'user_login',
    'user_name',
    'channel_points_won',
    'channel_points_used',
]


class ChannelPredictionPredictorDict(TypedDict):
    user_id: str
    user_login: str
    user_name: str
    channel_points_won: int | None
    channel_points_used: int


ChannelPredictionOutcomeKey = Literal[
    'id',
    'title',
    'color',
    'users',
    'channel_points',
    'top_predictors',
]


class ChannelPredictionOutcomeDict(TypedDict):
    id: str
    title: str
    color: str
    users: int
    channel_points: int
    top_predictors: List[ChannelPredictionPredictorDict]


ChannelPredictionBeginKey = Literal[
    'id',
    'broadcaster_user_id',
    'broadcaster_user_login',
    'broadcaster_user_name',
    'title',
    'outcomes',
    'started_at',
    'locks_at',
]


class ChannelPredictionBeginDict(TypedDict):
    id: str
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    title: str
    outcomes: List[ChannelPredictionBeginOutcomeDict]
    started_at: str
    locks_at: str


ChannelPredictionEndKey = Literal[
    'id',
    'broadcaster_user_id',
    'broadcaster_user_login',
    'broadcaster_user_name',
    'title',
    'winning_outcome_id',
    'outcomes',
    'status',
    'started_at',
    'ended_at',
]


class ChannelPredictionEndDict(TypedDict):
    id: str
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    title: str
    winning_outcome_id: str
    outcomes: List[ChannelPredictionOutcomeDict]
    status: str
    started_at: str
    ended_at: str


ChannelPredictionLockKey = Literal[
    'id',
    'broadcaster_user_id',
    'broadcaster_user_login',
    'broadcaster_user_name',
    'title',
    'outcomes',
    'started_at',
    'locked_at',
]


class ChannelPredictionLockDict(TypedDict):
    id: str
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    title: str
    outcomes: List[ChannelPredictionOutcomeDict]
    started_at: str
    locked_at: str


ChannelPredictionProgressKey = Literal[
    'id',
    'broadcaster_user_id',
    'broadcaster_user_login',
    'broadcaster_user_name',
    'title',
    'outcomes',
    'started_at',
    'locks_at',
]


class ChannelPredictionProgressDict(TypedDict):
    id: str
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    title: str
    outcomes: List[ChannelPredictionOutcomeDict]
    started_at: str
    locks_at: str
