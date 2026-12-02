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
    'ChannelTeamDict',
    'ChannelTeamKey',
    'TeamDict',
    'TeamKey',
    'TeamMemberDict',
    'TeamMemberKey',
)

TeamMemberKey = Literal[
    'user_id',
    'user_login',
    'user_name',
]


class TeamMemberDict(TypedDict):
    user_id: str
    user_login: str
    user_name: str


TeamKey = Literal[
    'users',
    'background_image_url',
    'banner',
    'created_at',
    'updated_at',
    'info',
    'thumbnail_url',
    'team_name',
    'team_display_name',
    'id',
]


class TeamDict(TypedDict):
    users: NotRequired[List[TeamMemberDict]]
    background_image_url: str | None
    banner: str | None
    created_at: str | None
    updated_at: str | None
    info: str
    thumbnail_url: str | None
    team_name: str
    team_display_name: str
    id: str


ChannelTeamKey = Literal[
    'broadcaster_id',
    'broadcaster_login',
    'broadcaster_name',
    'background_image_url',
    'banner',
    'created_at',
    'updated_at',
    'info',
    'thumbnail_url',
    'team_name',
    'team_display_name',
    'id',
]


class ChannelTeamDict(TypedDict):
    broadcaster_id: str
    broadcaster_login: str
    broadcaster_name: str
    background_image_url: str | None
    banner: str | None
    created_at: str | None
    updated_at: str | None
    info: str
    thumbnail_url: str | None
    team_name: str
    team_display_name: str
    id: str
