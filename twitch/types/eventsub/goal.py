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

from typing import Literal, TypedDict

__all__ = (
    'ChannelGoalBeginDict',
    'ChannelGoalBeginKey',
    'ChannelGoalEndDict',
    'ChannelGoalEndKey',
    'ChannelGoalProgressDict',
    'ChannelGoalProgressKey',
)

ChannelGoalBeginKey = Literal[
    'id',
    'broadcaster_user_id',
    'broadcaster_user_name',
    'broadcaster_user_login',
    'type',
    'description',
    'current_amount',
    'target_amount',
    'started_at',
]


class ChannelGoalBeginDict(TypedDict):
    id: str
    broadcaster_user_id: str
    broadcaster_user_name: str
    broadcaster_user_login: str
    type: str
    description: str
    current_amount: int
    target_amount: int
    started_at: str


ChannelGoalProgressKey = Literal[
    'id',
    'broadcaster_user_id',
    'broadcaster_user_name',
    'broadcaster_user_login',
    'type',
    'description',
    'current_amount',
    'target_amount',
    'started_at',
]


class ChannelGoalProgressDict(TypedDict):
    id: str
    broadcaster_user_id: str
    broadcaster_user_name: str
    broadcaster_user_login: str
    type: str
    description: str
    current_amount: int
    target_amount: int
    started_at: str


ChannelGoalEndKey = Literal[
    'id',
    'broadcaster_user_id',
    'broadcaster_user_name',
    'broadcaster_user_login',
    'type',
    'description',
    'is_achieved',
    'current_amount',
    'target_amount',
    'started_at',
    'ended_at',
]


class ChannelGoalEndDict(TypedDict):
    id: str
    broadcaster_user_id: str
    broadcaster_user_name: str
    broadcaster_user_login: str
    type: str
    description: str
    is_achieved: bool
    current_amount: int
    target_amount: int
    started_at: str
    ended_at: str
