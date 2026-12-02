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

from typing import Literal, overload, TYPE_CHECKING
from ..utils import parse_timestamp, utcnow

if TYPE_CHECKING:
    from datetime import datetime
    from ..types.api.ads import (
        AdScheduleDict,
        AdScheduleKey,
        AdSnoozeDict,
        AdSnoozeKey,
        CommercialDict,
        CommercialKey,
    )

__all__ = (
    'AdSchedule',
    'AdSnooze',
    'Commercial',
)


class AdSchedule:
    """
    Ad schedule information for a Twitch channel.

    Includes snooze availability, when the last ad ran, when the next ad is
    scheduled, and remaining pre-roll free time.

    Methods
    -------
    next_ad_at
        Time of the broadcaster's next scheduled ad.
    last_ad_at
        Time of the broadcaster's last ad break.
    duration
        Length of the scheduled upcoming ad break.
    preroll_free_time
        Amount of pre-roll free time remaining for the channel.
    snooze_count
        Number of snoozes available for the broadcaster.
    snooze_refresh_at
        Time when the broadcaster will gain an additional snooze.
    """

    __slots__ = ('_data',)

    def __init__(self, data: AdScheduleDict) -> None:
        self._data: AdScheduleDict = data

    @overload
    def __getitem__(self, key: Literal['next_ad_at']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['last_ad_at']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['duration']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['preroll_free_time']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['snooze_count']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['snooze_refresh_at']) -> int: ...

    def __getitem__(self, key: AdScheduleKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"AdSchedule(next_ad_at={self.next_ad_at!r}, "
            f"last_ad_at={self.last_ad_at!r}, "
            f"duration={self.duration!r}, "
            f"preroll_free_time={self.preroll_free_time!r}, "
            f"snooze_count={self.snooze_count!r}, "
            f"snooze_refresh_at={self.snooze_refresh_at!r})"
        )

    @property
    def next_ad_at(self) -> datetime | None:
        """
        Time of the broadcaster's next scheduled ad.

        Returns
        -------
        datetime.datetime | None
            UTC-aware timestamp of the next scheduled ad, or ``None`` if the
            channel has no ad scheduled or is not live.
        """
        return parse_timestamp(self._data['next_ad_at'])

    @property
    def last_ad_at(self) -> datetime | None:
        """
        Time of the broadcaster's last ad break.

        Returns
        -------
        datetime.datetime | None
            UTC-aware timestamp of the last ad break, or ``None`` if the
            channel has not run an ad or is not live.
        """
        return parse_timestamp(self._data['last_ad_at'])

    @property
    def duration(self) -> int:
        """
        Length of the scheduled upcoming ad break.

        Returns
        -------
        int
            Length in seconds.
        """
        return self._data['duration']

    @property
    def preroll_free_time(self) -> int:
        """
        Amount of pre-roll free time remaining for the channel.

        Returns
        -------
        int
            Remaining time in seconds, or ``0`` if the channel is not
            currently pre-roll free.
        """
        return self._data['preroll_free_time']

    @property
    def snooze_count(self) -> int:
        """
        Number of snoozes available for the broadcaster.

        Returns
        -------
        int
            Available snooze count.
        """
        return self._data['snooze_count']

    @property
    def snooze_refresh_at(self) -> datetime | None:
        """
        Time when the broadcaster will gain an additional snooze.

        Returns
        -------
        datetime.datetime | None
            UTC-aware timestamp when another snooze becomes available, or
            ``None`` if the broadcaster already has the maximum number of
            snoozes.
        """
        return parse_timestamp(self._data['snooze_refresh_at'])

    def can_show_ad(self) -> bool:
        """
        Check whether the scheduled ad time has been reached.

        Returns
        -------
        bool
            ``True`` if an ad is scheduled and the current UTC time is at or
            past ``next_ad_at``, otherwise ``False``.
        """
        next_ad = self.next_ad_at
        if next_ad is None:
            return False
        return utcnow() >= next_ad

    def to_dict(self) -> AdScheduleDict:
        """
        Return a shallow copy of the underlying ad schedule dictionary.

        Returns
        -------
        AdScheduleDict
            Copy of the ad schedule data.
        """
        return self._data.copy()


class AdSnooze:
    """
    Channel snooze and upcoming ad details after snoozing.

    Reflects the updated snooze balance and next scheduled ad after pushing
    back the upcoming automatic mid-roll ad.

    Methods
    -------
    snooze_count
        Number of snoozes available for the broadcaster.
    snooze_refresh_at
        Time when the broadcaster will gain an additional snooze.
    next_ad_at
        Time of the broadcaster's next scheduled ad.
    """

    __slots__ = ('_data',)

    def __init__(self, data: AdSnoozeDict) -> None:
        self._data: AdSnoozeDict = data

    @overload
    def __getitem__(self, key: Literal['snooze_count']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['snooze_refresh_at']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['next_ad_at']) -> int: ...

    def __getitem__(self, key: AdSnoozeKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"AdSnooze(snooze_count={self.snooze_count!r}, "
            f"snooze_refresh_at={self.snooze_refresh_at!r}, "
            f"next_ad_at={self.next_ad_at!r})"
        )

    @property
    def snooze_count(self) -> int:
        """
        Number of snoozes available for the broadcaster.

        Returns
        -------
        int
            Remaining snooze count.
        """
        return self._data['snooze_count']

    @property
    def snooze_refresh_at(self) -> datetime | None:
        """
        Time when the broadcaster will gain an additional snooze.

        Returns
        -------
        datetime.datetime | None
            UTC-aware timestamp when another snooze becomes available, or
            ``None`` if not set.
        """
        return parse_timestamp(self._data['snooze_refresh_at'])

    @property
    def next_ad_at(self) -> datetime | None:
        """
        Time of the broadcaster's next scheduled ad.

        Returns
        -------
        datetime.datetime | None
            UTC-aware timestamp of the next scheduled ad, or ``None`` if not
            set.
        """
        return parse_timestamp(self._data['next_ad_at'])

    def to_dict(self) -> AdSnoozeDict:
        """
        Return a shallow copy of the underlying ad snooze dictionary.

        Returns
        -------
        AdSnoozeDict
            Copy of the ad snooze data.
        """
        return self._data.copy()


class Commercial:
    """
    Status of a start commercial request on a channel.

    Contains the commercial length, status message, and cooldown time before
    another commercial can be run.

    Methods
    -------
    length
        Length of the commercial.
    message
        Message indicating whether Twitch was able to serve an ad.
    retry_after
        Seconds to wait before running another commercial.
    """

    __slots__ = ('_data',)

    def __init__(self, data: CommercialDict) -> None:
        self._data: CommercialDict = data

    @overload
    def __getitem__(self, key: Literal['length']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['message']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['retry_after']) -> int: ...

    def __getitem__(self, key: CommercialKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"Commercial(length={self.length!r}, "
            f"message={self.message!r}, "
            f"retry_after={self.retry_after!r})"
        )

    @property
    def length(self) -> int:
        """
        Length of the commercial.

        Returns
        -------
        int
            Length in seconds, or the channel's maximum ad break length if a
            longer commercial was requested.
        """
        return self._data['length']

    @property
    def message(self) -> str:
        """
        Message indicating whether Twitch was able to serve an ad.

        Returns
        -------
        str
            Status message from Twitch.
        """
        return self._data['message']

    @property
    def retry_after(self) -> int:
        """
        Time to wait before running another commercial.

        Returns
        -------
        int
            Wait time in seconds.
        """
        return self._data['retry_after']

    def to_dict(self) -> CommercialDict:
        """
        Return a shallow copy of the underlying commercial status dictionary.

        Returns
        -------
        CommercialDict
            Copy of the commercial status data.
        """
        return self._data.copy()
