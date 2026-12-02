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
    'AdScheduleDict',
    'AdScheduleKey',
    'AdSnoozeDict',
    'AdSnoozeKey',
    'CommercialDict',
    'CommercialKey',
)

AdScheduleKey = Literal[
    'next_ad_at',
    'last_ad_at',
    'duration',
    'preroll_free_time',
    'snooze_count',
    'snooze_refresh_at',
]


class AdScheduleDict(TypedDict):
    next_ad_at: int
    last_ad_at: int
    duration: int
    preroll_free_time: int
    snooze_count: int
    snooze_refresh_at: int


AdSnoozeKey = Literal[
    'snooze_count',
    'snooze_refresh_at',
    'next_ad_at',
]


class AdSnoozeDict(TypedDict):
    snooze_count: int
    snooze_refresh_at: int
    next_ad_at: int


CommercialKey = Literal[
    'length',
    'message',
    'retry_after',
]


class CommercialDict(TypedDict):
    length: int
    message: str
    retry_after: int
