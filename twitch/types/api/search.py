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
    'SearchCategoryDict',
    'SearchCategoryKey',
    'SearchChannelDict',
    'SearchChannelKey',
)

SearchCategoryKey = Literal[
    'id',
    'name',
    'box_art_url',
]


class SearchCategoryDict(TypedDict):
    id: str
    name: str
    box_art_url: str


SearchChannelKey = Literal[
    'broadcaster_language',
    'broadcaster_login',
    'display_name',
    'game_id',
    'game_name',
    'id',
    'is_live',
    'tag_ids',
    'tags',
    'thumbnail_url',
    'title',
    'started_at',
]


class SearchChannelDict(TypedDict):
    broadcaster_language: str
    broadcaster_login: str
    display_name: str
    game_id: str
    game_name: str
    id: str
    is_live: bool
    tag_ids: List[str]
    tags: List[str]
    thumbnail_url: str
    title: str
    started_at: str
