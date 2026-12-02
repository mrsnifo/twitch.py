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
    'PollChoiceDict',
    'PollChoiceKey',
    'PollDict',
    'PollKey',
)

PollChoiceKey = Literal[
    'id',
    'title',
    'votes',
    'channel_points_votes',
]


class PollChoiceDict(TypedDict):
    id: str
    title: str
    votes: int
    channel_points_votes: int


PollKey = Literal[
    'id',
    'broadcaster_id',
    'broadcaster_name',
    'broadcaster_login',
    'title',
    'choices',
    'channel_points_voting_enabled',
    'channel_points_per_vote',
    'status',
    'duration',
    'started_at',
    'ended_at',
]


class PollDict(TypedDict):
    id: str
    broadcaster_id: str
    broadcaster_name: str
    broadcaster_login: str
    title: str
    choices: List[PollChoiceDict]
    channel_points_voting_enabled: bool
    channel_points_per_vote: int
    status: str
    duration: int
    started_at: str
    ended_at: NotRequired[str]
