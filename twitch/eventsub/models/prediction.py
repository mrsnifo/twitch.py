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

from ...models.users import User
from ...utils import parse_datetime

if TYPE_CHECKING:
    from datetime import datetime

    from ...types.eventsub.prediction import (
        ChannelPredictionBeginDict,
        ChannelPredictionBeginKey,
        ChannelPredictionBeginOutcomeDict,
        ChannelPredictionBeginOutcomeKey,
        ChannelPredictionEndDict,
        ChannelPredictionEndKey,
        ChannelPredictionLockDict,
        ChannelPredictionLockKey,
        ChannelPredictionOutcomeDict,
        ChannelPredictionOutcomeKey,
        ChannelPredictionPredictorDict,
        ChannelPredictionPredictorKey,
        ChannelPredictionProgressDict,
        ChannelPredictionProgressKey,
    )

__all__ = (
    'ChannelPredictionBegin',
    'ChannelPredictionBeginOutcome',
    'ChannelPredictionEnd',
    'ChannelPredictionLock',
    'ChannelPredictionOutcome',
    'ChannelPredictionPredictor',
    'ChannelPredictionProgress',
)


class ChannelPredictionBeginOutcome:
    """
    Outcome entry within a ``channel.prediction.begin`` event.

    Methods
    -------
    id
        Outcome ID.
    title
        Outcome title.
    color
        Color for the outcome (``'blue'`` or ``'pink'``).
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelPredictionBeginOutcomeDict) -> None:
        self._data: ChannelPredictionBeginOutcomeDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['title']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['color']) -> str: ...

    def __getitem__(self, key: ChannelPredictionBeginOutcomeKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelPredictionBeginOutcome(id={self.id!r}, "
            f"title={self.title!r}, "
            f"color={self.color!r})"
        )

    @property
    def id(self) -> str:
        """
        Outcome ID.

        Returns
        -------
        str
            Outcome ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ChannelPredictionBeginOutcome):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def title(self) -> str:
        """
        Outcome title.

        Returns
        -------
        str
            Outcome title.
        """
        return self._data['title']

    @property
    def color(self) -> str:
        """
        Color for the outcome.

        Returns
        -------
        str
            Outcome color (``'blue'`` or ``'pink'``).
        """
        return self._data['color']

    def to_dict(self) -> ChannelPredictionBeginOutcomeDict:
        """
        Return a shallow copy of the underlying outcome dictionary.

        Returns
        -------
        ChannelPredictionBeginOutcomeDict
            Copy of the outcome data.
        """
        return self._data.copy()


class ChannelPredictionPredictor:
    """
    Top predictor entry for a Channel Points Prediction outcome.

    Methods
    -------
    user
        User who participated in the Prediction.
    channel_points_won
        Number of Channel Points paid out to the user, or ``None``.
    channel_points_used
        Number of Channel Points used to participate in the Prediction.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelPredictionPredictorDict) -> None:
        self._data: ChannelPredictionPredictorDict = data

    @overload
    def __getitem__(self, key: Literal['user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['channel_points_won']) -> int | None: ...

    @overload
    def __getitem__(self, key: Literal['channel_points_used']) -> int: ...

    def __getitem__(self, key: ChannelPredictionPredictorKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelPredictionPredictor(user={self.user!r}, "
            f"channel_points_won={self.channel_points_won!r}, "
            f"channel_points_used={self.channel_points_used!r})"
        )

    @property
    def user(self) -> User:
        """
        User who participated in the Prediction.

        Returns
        -------
        User
            Predictor user identity.
        """
        return User(
            {
                'id': self._data['user_id'],
                'login': self._data['user_login'],
                'name': self._data['user_name'],
            }
        )

    @property
    def channel_points_won(self) -> int | None:
        """
        Number of Channel Points paid out to the user, including points used.

        Returns
        -------
        int | None
            Points won (``0`` if the outcome did not win or was canceled),
            or ``None`` in Prediction progress and lock events.
        """
        return self._data['channel_points_won']

    @property
    def channel_points_used(self) -> int:
        """
        Number of Channel Points used to participate in the Prediction.

        Returns
        -------
        int
            Channel Points spent.
        """
        return self._data['channel_points_used']

    def to_dict(self) -> ChannelPredictionPredictorDict:
        """
        Return a shallow copy of the underlying predictor dictionary.

        Returns
        -------
        ChannelPredictionPredictorDict
            Copy of the predictor data.
        """
        return self._data.copy()


class ChannelPredictionOutcome:
    """
    Outcome entry with predictor totals within a Prediction progress, lock, or end event.

    Methods
    -------
    id
        Outcome ID.
    title
        Outcome title.
    color
        Color for the outcome (``'blue'`` or ``'pink'``).
    users
        Number of users who chose this outcome.
    channel_points
        Total number of Channel Points used on this outcome.
    top_predictors
        Users who used the most Channel Points on this outcome, highest first.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelPredictionOutcomeDict) -> None:
        self._data: ChannelPredictionOutcomeDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['title']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['color']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['users']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['channel_points']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['top_predictors']) -> List[ChannelPredictionPredictorDict]: ...

    def __getitem__(self, key: ChannelPredictionOutcomeKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelPredictionOutcome(id={self.id!r}, "
            f"title={self.title!r}, "
            f"color={self.color!r}, "
            f"users={self.users!r}, "
            f"channel_points={self.channel_points!r}, "
            f"top_predictors={self.top_predictors!r})"
        )

    @property
    def id(self) -> str:
        """
        Outcome ID.

        Returns
        -------
        str
            Outcome ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ChannelPredictionOutcome):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def title(self) -> str:
        """
        Outcome title.

        Returns
        -------
        str
            Outcome title.
        """
        return self._data['title']

    @property
    def color(self) -> str:
        """
        Color for the outcome.

        Returns
        -------
        str
            Outcome color (``'blue'`` or ``'pink'``).
        """
        return self._data['color']

    @property
    def users(self) -> int:
        """
        Number of users who chose this outcome.

        Returns
        -------
        int
            User count.
        """
        return self._data['users']

    @property
    def channel_points(self) -> int:
        """
        Total number of Channel Points used on this outcome.

        Returns
        -------
        int
            Total Channel Points.
        """
        return self._data['channel_points']

    @property
    def top_predictors(self) -> List[ChannelPredictionPredictor]:
        """
        Users who used the most Channel Points on this outcome, highest first.

        Returns
        -------
        List[ChannelPredictionPredictor]
            Top predictors list.
        """
        return [ChannelPredictionPredictor(p) for p in self._data['top_predictors']]

    def to_dict(self) -> ChannelPredictionOutcomeDict:
        """
        Return a shallow copy of the underlying outcome dictionary.

        Returns
        -------
        ChannelPredictionOutcomeDict
            Copy of the outcome data.
        """
        return self._data.copy()


class ChannelPredictionBegin:
    """
    Event payload raised when a Channel Points Prediction begins on a channel.

    Methods
    -------
    id
        Channel Points Prediction ID.
    broadcaster
        Requested broadcaster.
    title
        Title for the Channel Points Prediction.
    outcomes
        Outcomes for the Channel Points Prediction.
    started_at
        UTC timestamp when the Channel Points Prediction started.
    locks_at
        UTC timestamp when the Channel Points Prediction will automatically lock.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelPredictionBeginDict) -> None:
        self._data: ChannelPredictionBeginDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['title']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['outcomes']) -> List[ChannelPredictionBeginOutcomeDict]: ...

    @overload
    def __getitem__(self, key: Literal['started_at']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['locks_at']) -> str: ...

    def __getitem__(self, key: ChannelPredictionBeginKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelPredictionBegin(id={self.id!r}, "
            f"broadcaster={self.broadcaster!r}, "
            f"title={self.title!r}, "
            f"outcomes={self.outcomes!r}, "
            f"started_at={self.started_at!r}, "
            f"locks_at={self.locks_at!r})"
        )

    @property
    def id(self) -> str:
        """
        Channel Points Prediction ID.

        Returns
        -------
        str
            Prediction ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ChannelPredictionBegin):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def broadcaster(self) -> User:
        """
        Requested broadcaster.

        Returns
        -------
        User
            Broadcaster identity.
        """
        return User(
            {
                'id': self._data['broadcaster_user_id'],
                'login': self._data['broadcaster_user_login'],
                'name': self._data['broadcaster_user_name'],
            }
        )

    @property
    def title(self) -> str:
        """
        Title for the Channel Points Prediction.

        Returns
        -------
        str
            Prediction title.
        """
        return self._data['title']

    @property
    def outcomes(self) -> List[ChannelPredictionBeginOutcome]:
        """
        Outcomes for the Channel Points Prediction.

        Returns
        -------
        List[ChannelPredictionBeginOutcome]
            List of outcomes.
        """
        return [ChannelPredictionBeginOutcome(o) for o in self._data['outcomes']]

    @property
    def started_at(self) -> datetime:
        """
        Time the Channel Points Prediction started.

        Returns
        -------
        datetime.datetime
            Timezone-aware UTC ``datetime``.
        """
        return parse_datetime(self._data['started_at'])

    @property
    def locks_at(self) -> datetime:
        """
        Time the Channel Points Prediction will automatically lock.

        Returns
        -------
        datetime.datetime
            Timezone-aware UTC ``datetime``.
        """
        return parse_datetime(self._data['locks_at'])

    def to_dict(self) -> ChannelPredictionBeginDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelPredictionBeginDict
            Copy of the event data.
        """
        return self._data.copy()


class ChannelPredictionEnd:
    """
    Event payload raised when a Channel Points Prediction ends on a channel.

    Methods
    -------
    id
        Channel Points Prediction ID.
    broadcaster
        Requested broadcaster.
    title
        Title for the Channel Points Prediction.
    winning_outcome_id
        ID of the winning outcome, or ``''`` if canceled.
    outcomes
        Outcomes for the Channel Points Prediction.
    status
        Status of the Prediction (``'resolved'`` or ``'canceled'``).
    started_at
        UTC timestamp when the Channel Points Prediction started.
    ended_at
        UTC timestamp when the Channel Points Prediction ended.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelPredictionEndDict) -> None:
        self._data: ChannelPredictionEndDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['title']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['winning_outcome_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['outcomes']) -> List[ChannelPredictionOutcomeDict]: ...

    @overload
    def __getitem__(self, key: Literal['status']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['started_at']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['ended_at']) -> str: ...

    def __getitem__(self, key: ChannelPredictionEndKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelPredictionEnd(id={self.id!r}, "
            f"broadcaster={self.broadcaster!r}, "
            f"title={self.title!r}, "
            f"winning_outcome_id={self.winning_outcome_id!r}, "
            f"outcomes={self.outcomes!r}, "
            f"status={self.status!r}, "
            f"started_at={self.started_at!r}, "
            f"ended_at={self.ended_at!r})"
        )

    @property
    def id(self) -> str:
        """
        Channel Points Prediction ID.

        Returns
        -------
        str
            Prediction ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ChannelPredictionEnd):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def broadcaster(self) -> User:
        """
        Requested broadcaster.

        Returns
        -------
        User
            Broadcaster identity.
        """
        return User(
            {
                'id': self._data['broadcaster_user_id'],
                'login': self._data['broadcaster_user_login'],
                'name': self._data['broadcaster_user_name'],
            }
        )

    @property
    def title(self) -> str:
        """
        Title for the Channel Points Prediction.

        Returns
        -------
        str
            Prediction title.
        """
        return self._data['title']

    @property
    def winning_outcome_id(self) -> str:
        """
        ID of the winning outcome.

        Returns
        -------
        str
            Winning outcome ID, or ``''`` if ``status`` is ``'canceled'``.
        """
        return self._data['winning_outcome_id']

    @property
    def outcomes(self) -> List[ChannelPredictionOutcome]:
        """
        Outcomes for the Channel Points Prediction, including ``top_predictors``.

        Returns
        -------
        List[ChannelPredictionOutcome]
            List of outcomes.
        """
        return [ChannelPredictionOutcome(o) for o in self._data['outcomes']]

    @property
    def status(self) -> str:
        """
        Status of the Channel Points Prediction.

        Returns
        -------
        str
            Prediction status (``'resolved'`` or ``'canceled'``).
        """
        return self._data['status']

    @property
    def started_at(self) -> datetime:
        """
        Time the Channel Points Prediction started.

        Returns
        -------
        datetime.datetime
            Timezone-aware UTC ``datetime``.
        """
        return parse_datetime(self._data['started_at'])

    @property
    def ended_at(self) -> datetime:
        """
        Time the Channel Points Prediction ended.

        Returns
        -------
        datetime.datetime
            Timezone-aware UTC ``datetime``.
        """
        return parse_datetime(self._data['ended_at'])

    def to_dict(self) -> ChannelPredictionEndDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelPredictionEndDict
            Copy of the event data.
        """
        return self._data.copy()


class ChannelPredictionLock:
    """
    Event payload raised when a Channel Points Prediction is locked on a channel.

    Methods
    -------
    id
        Channel Points Prediction ID.
    broadcaster
        Requested broadcaster.
    title
        Title for the Channel Points Prediction.
    outcomes
        Outcomes for the Channel Points Prediction.
    started_at
        UTC timestamp when the Channel Points Prediction started.
    locked_at
        UTC timestamp when the Channel Points Prediction was locked.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelPredictionLockDict) -> None:
        self._data: ChannelPredictionLockDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['title']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['outcomes']) -> List[ChannelPredictionOutcomeDict]: ...

    @overload
    def __getitem__(self, key: Literal['started_at']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['locked_at']) -> str: ...

    def __getitem__(self, key: ChannelPredictionLockKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelPredictionLock(id={self.id!r}, "
            f"broadcaster={self.broadcaster!r}, "
            f"title={self.title!r}, "
            f"outcomes={self.outcomes!r}, "
            f"started_at={self.started_at!r}, "
            f"locked_at={self.locked_at!r})"
        )

    @property
    def id(self) -> str:
        """
        Channel Points Prediction ID.

        Returns
        -------
        str
            Prediction ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ChannelPredictionLock):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def broadcaster(self) -> User:
        """
        Requested broadcaster.

        Returns
        -------
        User
            Broadcaster identity.
        """
        return User(
            {
                'id': self._data['broadcaster_user_id'],
                'login': self._data['broadcaster_user_login'],
                'name': self._data['broadcaster_user_name'],
            }
        )

    @property
    def title(self) -> str:
        """
        Title for the Channel Points Prediction.

        Returns
        -------
        str
            Prediction title.
        """
        return self._data['title']

    @property
    def outcomes(self) -> List[ChannelPredictionOutcome]:
        """
        Outcomes for the Channel Points Prediction, including ``top_predictors``.

        Returns
        -------
        List[ChannelPredictionOutcome]
            List of outcomes.
        """
        return [ChannelPredictionOutcome(o) for o in self._data['outcomes']]

    @property
    def started_at(self) -> datetime:
        """
        Time the Channel Points Prediction started.

        Returns
        -------
        datetime.datetime
            Timezone-aware UTC ``datetime``.
        """
        return parse_datetime(self._data['started_at'])

    @property
    def locked_at(self) -> datetime:
        """
        Time the Channel Points Prediction was locked.

        Returns
        -------
        datetime.datetime
            Timezone-aware UTC ``datetime``.
        """
        return parse_datetime(self._data['locked_at'])

    def to_dict(self) -> ChannelPredictionLockDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelPredictionLockDict
            Copy of the event data.
        """
        return self._data.copy()


class ChannelPredictionProgress:
    """
    Event payload raised when users participate in a Prediction on a channel.

    Methods
    -------
    id
        Channel Points Prediction ID.
    broadcaster
        Requested broadcaster.
    title
        Title for the Channel Points Prediction.
    outcomes
        Outcomes for the Channel Points Prediction.
    started_at
        UTC timestamp when the Channel Points Prediction started.
    locks_at
        UTC timestamp when the Channel Points Prediction will automatically lock.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelPredictionProgressDict) -> None:
        self._data: ChannelPredictionProgressDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['title']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['outcomes']) -> List[ChannelPredictionOutcomeDict]: ...

    @overload
    def __getitem__(self, key: Literal['started_at']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['locks_at']) -> str: ...

    def __getitem__(self, key: ChannelPredictionProgressKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelPredictionProgress(id={self.id!r}, "
            f"broadcaster={self.broadcaster!r}, "
            f"title={self.title!r}, "
            f"outcomes={self.outcomes!r}, "
            f"started_at={self.started_at!r}, "
            f"locks_at={self.locks_at!r})"
        )

    @property
    def id(self) -> str:
        """
        Channel Points Prediction ID.

        Returns
        -------
        str
            Prediction ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ChannelPredictionProgress):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def broadcaster(self) -> User:
        """
        Requested broadcaster.

        Returns
        -------
        User
            Broadcaster identity.
        """
        return User(
            {
                'id': self._data['broadcaster_user_id'],
                'login': self._data['broadcaster_user_login'],
                'name': self._data['broadcaster_user_name'],
            }
        )

    @property
    def title(self) -> str:
        """
        Title for the Channel Points Prediction.

        Returns
        -------
        str
            Prediction title.
        """
        return self._data['title']

    @property
    def outcomes(self) -> List[ChannelPredictionOutcome]:
        """
        Outcomes for the Channel Points Prediction, including ``top_predictors``.

        Returns
        -------
        List[ChannelPredictionOutcome]
            List of outcomes.
        """
        return [ChannelPredictionOutcome(o) for o in self._data['outcomes']]

    @property
    def started_at(self) -> datetime:
        """
        Time the Channel Points Prediction started.

        Returns
        -------
        datetime.datetime
            Timezone-aware UTC ``datetime``.
        """
        return parse_datetime(self._data['started_at'])

    @property
    def locks_at(self) -> datetime:
        """
        Time the Channel Points Prediction will automatically lock.

        Returns
        -------
        datetime.datetime
            Timezone-aware UTC ``datetime``.
        """
        return parse_datetime(self._data['locks_at'])

    def to_dict(self) -> ChannelPredictionProgressDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelPredictionProgressDict
            Copy of the event data.
        """
        return self._data.copy()
