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
    'ClipDict',
    'ClipDownloadDict',
    'ClipDownloadKey',
    'ClipKey',
    'CreatedClipDict',
    'CreatedClipKey',
)

ClipKey = Literal[
    'id',
    'url',
    'embed_url',
    'broadcaster_id',
    'broadcaster_name',
    'creator_id',
    'creator_name',
    'video_id',
    'game_id',
    'language',
    'title',
    'view_count',
    'created_at',
    'thumbnail_url',
    'duration',
    'vod_offset',
    'is_featured',
]


class ClipDict(TypedDict):
    id: str
    url: str
    embed_url: str
    broadcaster_id: str
    broadcaster_name: str
    creator_id: str
    creator_name: str
    video_id: str
    game_id: str
    language: str
    title: str
    view_count: int
    created_at: str
    thumbnail_url: str
    duration: float
    vod_offset: int | None
    is_featured: bool


CreatedClipKey = Literal[
    'id',
    'edit_url',
]


class CreatedClipDict(TypedDict):
    id: str
    edit_url: str


ClipDownloadKey = Literal[
    'clip_id',
    'landscape_download_url',
    'portrait_download_url',
]


class ClipDownloadDict(TypedDict):
    clip_id: str
    landscape_download_url: str | None
    portrait_download_url: str | None
