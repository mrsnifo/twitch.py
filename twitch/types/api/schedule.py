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

from .helix import PaginationDict

__all__ = (
    'ChannelScheduleDict',
    'ChannelScheduleKey',
    'ChannelScheduleResponseDict',
    'ScheduleCategoryDict',
    'ScheduleCategoryKey',
    'ScheduleSegmentDict',
    'ScheduleSegmentKey',
    'ScheduleVacationDict',
    'ScheduleVacationKey',
)

ScheduleCategoryKey = Literal[
    'id',
    'name',
]


class ScheduleCategoryDict(TypedDict):
    id: str
    name: str


ScheduleSegmentKey = Literal[
    'id',
    'start_time',
    'end_time',
    'title',
    'canceled_until',
    'category',
    'is_recurring',
]


class ScheduleSegmentDict(TypedDict):
    id: str
    start_time: str
    end_time: str | None
    title: str
    canceled_until: str | None
    category: ScheduleCategoryDict | None
    is_recurring: bool


ScheduleVacationKey = Literal[
    'start_time',
    'end_time',
]


class ScheduleVacationDict(TypedDict):
    start_time: str
    end_time: str


ChannelScheduleKey = Literal[
    'segments',
    'broadcaster_id',
    'broadcaster_name',
    'broadcaster_login',
    'vacation',
]


class ChannelScheduleDict(TypedDict):
    segments: List[ScheduleSegmentDict]
    broadcaster_id: str
    broadcaster_name: str
    broadcaster_login: str
    vacation: ScheduleVacationDict | None


class ChannelScheduleResponseDict(TypedDict):
    data: ChannelScheduleDict
    pagination: PaginationDict
