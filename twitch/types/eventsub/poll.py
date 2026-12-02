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
    'ChannelPollBeginChoiceDict',
    'ChannelPollBeginChoiceKey',
    'ChannelPollBeginDict',
    'ChannelPollBeginKey',
    'ChannelPollChoiceDict',
    'ChannelPollChoiceKey',
    'ChannelPollEndDict',
    'ChannelPollEndKey',
    'ChannelPollProgressDict',
    'ChannelPollProgressKey',
    'ChannelPollVotingSettingsDict',
    'ChannelPollVotingSettingsKey',
)

ChannelPollBeginChoiceKey = Literal[
    'id',
    'title',
]


class ChannelPollBeginChoiceDict(TypedDict):
    id: str
    title: str


ChannelPollChoiceKey = Literal[
    'id',
    'title',
    'bits_votes',
    'channel_points_votes',
    'votes',
]


class ChannelPollChoiceDict(TypedDict):
    id: str
    title: str
    bits_votes: int
    channel_points_votes: int
    votes: int


ChannelPollVotingSettingsKey = Literal[
    'is_enabled',
    'amount_per_vote',
]


class ChannelPollVotingSettingsDict(TypedDict):
    is_enabled: bool
    amount_per_vote: int


ChannelPollBeginKey = Literal[
    'id',
    'broadcaster_user_id',
    'broadcaster_user_login',
    'broadcaster_user_name',
    'title',
    'choices',
    'bits_voting',
    'channel_points_voting',
    'started_at',
    'ends_at',
]


class ChannelPollBeginDict(TypedDict):
    id: str
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    title: str
    choices: List[ChannelPollBeginChoiceDict]
    bits_voting: ChannelPollVotingSettingsDict
    channel_points_voting: ChannelPollVotingSettingsDict
    started_at: str
    ends_at: str


ChannelPollEndKey = Literal[
    'id',
    'broadcaster_user_id',
    'broadcaster_user_login',
    'broadcaster_user_name',
    'title',
    'choices',
    'bits_voting',
    'channel_points_voting',
    'status',
    'started_at',
    'ended_at',
]


class ChannelPollEndDict(TypedDict):
    id: str
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    title: str
    choices: List[ChannelPollChoiceDict]
    bits_voting: ChannelPollVotingSettingsDict
    channel_points_voting: ChannelPollVotingSettingsDict
    status: str
    started_at: str
    ended_at: str


ChannelPollProgressKey = Literal[
    'id',
    'broadcaster_user_id',
    'broadcaster_user_login',
    'broadcaster_user_name',
    'title',
    'choices',
    'bits_voting',
    'channel_points_voting',
    'started_at',
    'ends_at',
]


class ChannelPollProgressDict(TypedDict):
    id: str
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    title: str
    choices: List[ChannelPollChoiceDict]
    bits_voting: ChannelPollVotingSettingsDict
    channel_points_voting: ChannelPollVotingSettingsDict
    started_at: str
    ends_at: str
