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
    'ChannelEditorDict',
    'ChannelEditorKey',
    'ChannelFollowerDict',
    'ChannelFollowerKey',
    'ChannelInformationDict',
    'ChannelInformationKey',
    'FollowedChannelDict',
    'FollowedChannelKey',
)

ChannelInformationKey = Literal[
    'broadcaster_id',
    'broadcaster_login',
    'broadcaster_name',
    'broadcaster_language',
    'game_name',
    'game_id',
    'title',
    'delay',
    'tags',
    'content_classification_labels',
    'is_branded_content',
]


class ChannelInformationDict(TypedDict):
    broadcaster_id: str
    broadcaster_login: str
    broadcaster_name: str
    broadcaster_language: str
    game_name: str
    game_id: str
    title: str
    delay: int
    tags: List[str]
    content_classification_labels: List[str]
    is_branded_content: bool


ChannelEditorKey = Literal[
    'user_id',
    'user_name',
    'created_at',
]


class ChannelEditorDict(TypedDict):
    user_id: str
    user_name: str
    created_at: str


FollowedChannelKey = Literal[
    'broadcaster_id',
    'broadcaster_login',
    'broadcaster_name',
    'followed_at',
]


class FollowedChannelDict(TypedDict):
    broadcaster_id: str
    broadcaster_login: str
    broadcaster_name: str
    followed_at: str


ChannelFollowerKey = Literal[
    'user_id',
    'user_login',
    'user_name',
    'followed_at',
]


class ChannelFollowerDict(TypedDict):
    user_id: str
    user_login: str
    user_name: str
    followed_at: str
