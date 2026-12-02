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
    'PredictionDict',
    'PredictionKey',
    'PredictionOutcomeDict',
    'PredictionOutcomeKey',
    'PredictionPredictorDict',
    'PredictionPredictorKey',
)

PredictionPredictorKey = Literal[
    'user_id',
    'user_name',
    'user_login',
    'channel_points_used',
    'channel_points_won',
]


class PredictionPredictorDict(TypedDict):
    user_id: str
    user_name: str
    user_login: str
    channel_points_used: int
    channel_points_won: int


PredictionOutcomeKey = Literal[
    'id',
    'title',
    'users',
    'channel_points',
    'top_predictors',
    'color',
]


class PredictionOutcomeDict(TypedDict):
    id: str
    title: str
    users: int
    channel_points: int
    top_predictors: List[PredictionPredictorDict] | None
    color: str


PredictionKey = Literal[
    'id',
    'broadcaster_id',
    'broadcaster_name',
    'broadcaster_login',
    'title',
    'winning_outcome_id',
    'outcomes',
    'prediction_window',
    'status',
    'created_at',
    'ended_at',
    'locked_at',
]


class PredictionDict(TypedDict):
    id: str
    broadcaster_id: str
    broadcaster_name: str
    broadcaster_login: str
    title: str
    winning_outcome_id: str | None
    outcomes: List[PredictionOutcomeDict]
    prediction_window: int
    status: str
    created_at: str
    ended_at: str | None
    locked_at: str | None
