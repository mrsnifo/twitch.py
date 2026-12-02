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
from ..utils import parse_datetime

if TYPE_CHECKING:
    from datetime import datetime
    from ..types.api.analytics import (
        DateRangeDict,
        DateRangeKey,
        ExtensionAnalyticsDict,
        ExtensionAnalyticsKey,
        GameAnalyticsDict,
        GameAnalyticsKey,
    )

__all__ = (
    'DateRange',
    'ExtensionAnalytics',
    'GameAnalytics',
)


class DateRange:
    """
    Reporting date range covered by an analytics report.

    Methods
    -------
    started_at
        Earliest date that the report contains data for.
    ended_at
        Latest date that the report contains data for.
    """

    __slots__ = ('_data',)

    def __init__(self, data: DateRangeDict) -> None:
        self._data: DateRangeDict = data

    @overload
    def __getitem__(self, key: Literal['started_at']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['ended_at']) -> str: ...

    def __getitem__(self, key: DateRangeKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return f"DateRange(started_at={self.started_at!r}, ended_at={self.ended_at!r})"

    @property
    def started_at(self) -> datetime:
        """
        Earliest date that the report contains data for.

        Returns
        -------
        datetime.datetime
            UTC-aware timestamp for the start of the report data range.
        """
        return parse_datetime(self._data['started_at'])

    @property
    def ended_at(self) -> datetime:
        """
        Latest date that the report contains data for.

        Returns
        -------
        datetime.datetime
            UTC-aware timestamp for the end of the report data range.
        """
        return parse_datetime(self._data['ended_at'])

    def to_dict(self) -> DateRangeDict:
        """
        Return a shallow copy of the underlying date range dictionary.

        Returns
        -------
        DateRangeDict
            Copy of the date range data.
        """
        return self._data.copy()


class ExtensionAnalytics:
    """
    Analytics report details for a Twitch Extension.

    Methods
    -------
    extension_id
        ID of the extension that the report was generated for.
    url
        Download URL for the CSV analytics report.
    type
        Type of analytics report.
    date_range
        Earliest and latest dates that the report contains data for.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ExtensionAnalyticsDict) -> None:
        self._data: ExtensionAnalyticsDict = data

    @overload
    def __getitem__(self, key: Literal['extension_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['URL']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['type']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['date_range']) -> DateRangeDict: ...

    def __getitem__(self, key: ExtensionAnalyticsKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ExtensionAnalytics(extension_id={self.extension_id!r}, "
            f"url={self.url!r}, "
            f"type={self.type!r}, "
            f"date_range={self.date_range!r})"
        )

    @property
    def extension_id(self) -> str:
        """
        ID of the extension that the report was generated for.

        Returns
        -------
        str
            Extension client ID.
        """
        return self._data['extension_id']

    @property
    def url(self) -> str:
        """
        Download URL for the analytics report.

        Returns
        -------
        str
            Temporary URL to download the CSV report, valid for 5 minutes.
        """
        return self._data['URL']

    @property
    def type(self) -> str:
        """
        Type of analytics report.

        Returns
        -------
        str
            Analytics report type.
        """
        return self._data['type']

    @property
    def date_range(self) -> DateRange:
        """
        Earliest and latest dates that the report contains data for.

        Returns
        -------
        DateRange
            Date range covered by the report.
        """
        return DateRange(self._data['date_range'])

    def to_dict(self) -> ExtensionAnalyticsDict:
        """
        Return a shallow copy of the underlying extension analytics dictionary.

        Returns
        -------
        ExtensionAnalyticsDict
            Copy of the extension analytics data.
        """
        return self._data.copy()


class GameAnalytics:
    """
    Analytics report details for a Twitch game.

    Methods
    -------
    game_id
        ID of the game that the report was generated for.
    url
        Download URL for the CSV analytics report.
    type
        Type of analytics report.
    date_range
        Earliest and latest dates that the report contains data for.
    """

    __slots__ = ('_data',)

    def __init__(self, data: GameAnalyticsDict) -> None:
        self._data: GameAnalyticsDict = data

    @overload
    def __getitem__(self, key: Literal['game_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['URL']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['type']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['date_range']) -> DateRangeDict: ...

    def __getitem__(self, key: GameAnalyticsKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"GameAnalytics(game_id={self.game_id!r}, "
            f"url={self.url!r}, "
            f"type={self.type!r}, "
            f"date_range={self.date_range!r})"
        )

    @property
    def game_id(self) -> str:
        """
        ID of the game that the report was generated for.

        Returns
        -------
        str
            Numeric game ID.
        """
        return self._data['game_id']

    @property
    def url(self) -> str:
        """
        Download URL for the analytics report.

        Returns
        -------
        str
            Temporary URL to download the CSV report, valid for 5 minutes.
        """
        return self._data['URL']

    @property
    def type(self) -> str:
        """
        Type of analytics report.

        Returns
        -------
        str
            Analytics report type.
        """
        return self._data['type']

    @property
    def date_range(self) -> DateRange:
        """
        Earliest and latest dates that the report contains data for.

        Returns
        -------
        DateRange
            Date range covered by the report.
        """
        return DateRange(self._data['date_range'])

    def to_dict(self) -> GameAnalyticsDict:
        """
        Return a shallow copy of the underlying game analytics dictionary.

        Returns
        -------
        GameAnalyticsDict
            Copy of the game analytics data.
        """
        return self._data.copy()
