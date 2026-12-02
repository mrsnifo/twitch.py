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

from __future__ import annotations

from typing import Literal, overload, TYPE_CHECKING, List
from ..utils import parse_datetime
from .users import User

if TYPE_CHECKING:
    from datetime import datetime
    from ..types.api.schedule import (
        ChannelScheduleDict,
        ChannelScheduleKey,
        ScheduleCategoryDict,
        ScheduleCategoryKey,
        ScheduleSegmentDict,
        ScheduleSegmentKey,
        ScheduleVacationDict,
        ScheduleVacationKey,
    )

__all__ = (
    'ChannelSchedule',
    'ScheduleCategory',
    'ScheduleSegment',
    'ScheduleVacation',
)


class ScheduleCategory:
    """
    Content category planned for a scheduled broadcast segment.

    Methods
    -------
    id
        ID that identifies the category.
    name
        Name of the category.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ScheduleCategoryDict) -> None:
        self._data: ScheduleCategoryDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['name']) -> str: ...

    def __getitem__(self, key: ScheduleCategoryKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return f"ScheduleCategory(id={self.id!r}, name={self.name!r})"

    @property
    def id(self) -> str:
        """
        ID that identifies the category that best represents the broadcast.

        Returns
        -------
        str
            Category or game ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ScheduleCategory):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def name(self) -> str:
        """
        Name of the category.

        Returns
        -------
        str
            Category or game title.
        """
        return self._data['name']

    def to_dict(self) -> ScheduleCategoryDict:
        """
        Return a shallow copy of the underlying schedule category dictionary.

        Returns
        -------
        ScheduleCategoryDict
            Copy of the schedule category data.
        """
        return self._data.copy()


class ScheduleSegment:
    """
    Individual broadcast segment within a broadcaster's streaming schedule.

    Methods
    -------
    id
        ID that identifies this broadcast segment.
    start_time
        UTC timestamp when the broadcast starts.
    end_time
        UTC timestamp when the broadcast ends, or ``None`` if open-ended.
    title
        Broadcast segment's title.
    canceled_until
        UTC timestamp matching ``end_time`` if canceled, otherwise ``None``.
    category
        Planned stream category, or ``None`` if not specified.
    is_recurring
        Whether this broadcast is part of a weekly recurring series.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ScheduleSegmentDict) -> None:
        self._data: ScheduleSegmentDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['start_time']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['end_time']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['title']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['canceled_until']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['category']) -> ScheduleCategoryDict | None: ...

    @overload
    def __getitem__(self, key: Literal['is_recurring']) -> bool: ...

    def __getitem__(self, key: ScheduleSegmentKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ScheduleSegment(id={self.id!r}, "
            f"start_time={self.start_time!r}, "
            f"end_time={self.end_time!r}, "
            f"title={self.title!r}, "
            f"canceled_until={self.canceled_until!r}, "
            f"category={self.category!r}, "
            f"is_recurring={self.is_recurring!r})"
        )

    @property
    def id(self) -> str:
        """
        ID that identifies this broadcast segment.

        Returns
        -------
        str
            Schedule segment ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ScheduleSegment):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def start_time(self) -> datetime:
        """
        UTC timestamp when the broadcast starts.

        Returns
        -------
        datetime.datetime
            UTC-aware start timestamp.
        """
        return parse_datetime(self._data['start_time'])

    @property
    def end_time(self) -> datetime | None:
        """
        UTC timestamp when the broadcast ends.

        Returns
        -------
        datetime.datetime | None
            UTC-aware end timestamp, or ``None`` if the segment has no
            duration.
        """
        end_time = self._data['end_time']
        return parse_datetime(end_time) if end_time else None

    @property
    def title(self) -> str:
        """
        Broadcast segment's title.

        Returns
        -------
        str
            Segment title.
        """
        return self._data['title']

    @property
    def canceled_until(self) -> datetime | None:
        """
        UTC timestamp indicating until when a recurring broadcast is canceled.

        Returns
        -------
        datetime.datetime | None
            UTC-aware timestamp matching ``end_time`` if canceled, otherwise
            ``None``.
        """
        canceled_until = self._data['canceled_until']
        return parse_datetime(canceled_until) if canceled_until else None

    @property
    def category(self) -> ScheduleCategory | None:
        """
        Type of content that the broadcaster plans to stream.

        Returns
        -------
        ScheduleCategory | None
            Planned category, or ``None`` if not specified.
        """
        category = self._data['category']
        return ScheduleCategory(category) if category is not None else None

    @property
    def is_recurring(self) -> bool:
        """
        Whether the broadcast is part of a recurring weekly series.

        Returns
        -------
        bool
            ``True`` if recurring weekly; ``False`` if a one-time broadcast.
        """
        return self._data['is_recurring']

    def is_canceled(self) -> bool:
        """
        Check whether this scheduled segment has been canceled.

        Returns
        -------
        bool
            ``True`` if ``canceled_until`` is set, otherwise ``False``.
        """
        return self._data['canceled_until'] is not None

    def to_dict(self) -> ScheduleSegmentDict:
        """
        Return a shallow copy of the underlying schedule segment dictionary.

        Returns
        -------
        ScheduleSegmentDict
            Copy of the schedule segment data.
        """
        return self._data.copy()


class ScheduleVacation:
    """
    Dates when a broadcaster is on vacation and not streaming.

    Methods
    -------
    start_time
        UTC timestamp when the vacation starts.
    end_time
        UTC timestamp when the vacation ends.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ScheduleVacationDict) -> None:
        self._data: ScheduleVacationDict = data

    @overload
    def __getitem__(self, key: Literal['start_time']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['end_time']) -> str: ...

    def __getitem__(self, key: ScheduleVacationKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return f"ScheduleVacation(start_time={self.start_time!r}, end_time={self.end_time!r})"

    @property
    def start_time(self) -> datetime:
        """
        UTC timestamp when the broadcaster's vacation starts.

        Returns
        -------
        datetime.datetime
            UTC-aware vacation start timestamp.
        """
        return parse_datetime(self._data['start_time'])

    @property
    def end_time(self) -> datetime:
        """
        UTC timestamp when the broadcaster's vacation ends.

        Returns
        -------
        datetime.datetime
            UTC-aware vacation end timestamp.
        """
        return parse_datetime(self._data['end_time'])

    def to_dict(self) -> ScheduleVacationDict:
        """
        Return a shallow copy of the underlying vacation dictionary.

        Returns
        -------
        ScheduleVacationDict
            Copy of the vacation data.
        """
        return self._data.copy()


class ChannelSchedule:
    """
    Broadcaster's streaming schedule, segments, and vacation settings.

    Methods
    -------
    segments
        List of broadcasts in the broadcaster's streaming schedule.
    broadcaster
        Broadcaster that owns the broadcast schedule.
    vacation
        Vacation dates if Vacation Mode is enabled, otherwise ``None``.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelScheduleDict) -> None:
        self._data: ChannelScheduleDict = data

    @overload
    def __getitem__(self, key: Literal['segments']) -> List[ScheduleSegmentDict]: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['vacation']) -> ScheduleVacationDict | None: ...

    def __getitem__(self, key: ChannelScheduleKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelSchedule(segments={self.segments!r}, "
            f"broadcaster={self.broadcaster!r}, "
            f"vacation={self.vacation!r})"
        )

    @property
    def segments(self) -> List[ScheduleSegment]:
        """
        List of broadcasts in the broadcaster's streaming schedule.

        Returns
        -------
        List[ScheduleSegment]
            Scheduled broadcast segments.
        """
        return [ScheduleSegment(segment) for segment in self._data['segments']]

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster that owns the broadcast schedule.

        Returns
        -------
        User
            Broadcaster user identity.
        """
        return User(
            {
                'id': self._data['broadcaster_id'],
                'login': self._data['broadcaster_login'],
                'name': self._data['broadcaster_name'],
            }
        )

    @property
    def vacation(self) -> ScheduleVacation | None:
        """
        Dates when the broadcaster is on vacation and not streaming.

        Returns
        -------
        ScheduleVacation | None
            Vacation window, or ``None`` if vacation mode is not enabled.
        """
        vacation = self._data['vacation']
        return ScheduleVacation(vacation) if vacation is not None else None

    def to_dict(self) -> ChannelScheduleDict:
        """
        Return a shallow copy of the underlying channel schedule dictionary.

        Returns
        -------
        ChannelScheduleDict
            Copy of the channel schedule data.
        """
        return self._data.copy()
