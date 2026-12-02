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
    'StreamDict',
    'StreamKey',
    'StreamKeyDict',
    'StreamKeyKey',
    'StreamMarkerDict',
    'StreamMarkerKey',
    'StreamMarkersDict',
    'StreamMarkersKey',
    'StreamMarkerVideoDict',
    'StreamMarkerVideoKey',
)

StreamKey = Literal[
    'id',
    'user_id',
    'user_login',
    'user_name',
    'game_id',
    'game_name',
    'type',
    'title',
    'tags',
    'viewer_count',
    'started_at',
    'language',
    'thumbnail_url',
    'tag_ids',
    'is_mature',
]


class StreamDict(TypedDict):
    id: str
    user_id: str
    user_login: str
    user_name: str
    game_id: str
    game_name: str
    type: str
    title: str
    tags: List[str] | None
    viewer_count: int
    started_at: str
    language: str
    thumbnail_url: str
    tag_ids: List[str]
    is_mature: NotRequired[bool]


StreamKeyKey = Literal['stream_key']


class StreamKeyDict(TypedDict):
    stream_key: str


StreamMarkerKey = Literal[
    'id',
    'created_at',
    'description',
    'position_seconds',
    'URL',
]


class StreamMarkerDict(TypedDict):
    id: str
    created_at: str
    description: str
    position_seconds: int
    URL: NotRequired[str]


StreamMarkerVideoKey = Literal[
    'video_id',
    'markers',
]


class StreamMarkerVideoDict(TypedDict):
    video_id: str
    markers: List[StreamMarkerDict]


StreamMarkersKey = Literal[
    'user_id',
    'user_name',
    'user_login',
    'videos',
]


class StreamMarkersDict(TypedDict):
    user_id: str
    user_name: str
    user_login: str
    videos: List[StreamMarkerVideoDict]
