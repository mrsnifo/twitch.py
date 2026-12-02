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
from .users import User
from ..utils import parse_datetime

if TYPE_CHECKING:
    from datetime import datetime
    from ..types.api.predictions import (
        PredictionDict,
        PredictionKey,
        PredictionOutcomeDict,
        PredictionOutcomeKey,
        PredictionPredictorDict,
        PredictionPredictorKey,
    )

__all__ = (
    'Prediction',
    'PredictionOutcome',
    'PredictionPredictor',
)


class PredictionPredictor:
    """
    Top predictor viewer entry for a Channel Points Prediction outcome.

    Methods
    -------
    user
        Viewer who predicted on this outcome.
    channel_points_used
        Number of Channel Points the viewer spent.
    channel_points_won
        Number of Channel Points distributed to the viewer.
    """

    __slots__ = ('_data',)

    def __init__(self, data: PredictionPredictorDict) -> None:
        self._data: PredictionPredictorDict = data

    @overload
    def __getitem__(self, key: Literal['user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['channel_points_used']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['channel_points_won']) -> int: ...

    def __getitem__(self, key: PredictionPredictorKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"PredictionPredictor(user={self.user!r}, "
            f"channel_points_used={self.channel_points_used!r}, "
            f"channel_points_won={self.channel_points_won!r})"
        )

    @property
    def user(self) -> User:
        """
        Viewer who predicted on this outcome.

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
    def channel_points_used(self) -> int:
        """
        Number of Channel Points the viewer spent.

        Returns
        -------
        int
            Channel Points wagered.
        """
        return self._data['channel_points_used']

    @property
    def channel_points_won(self) -> int:
        """
        Number of Channel Points distributed to the viewer.

        Returns
        -------
        int
            Channel Points won.
        """
        return self._data['channel_points_won']

    def to_dict(self) -> PredictionPredictorDict:
        """
        Return a shallow copy of the underlying predictor dictionary.

        Returns
        -------
        PredictionPredictorDict
            Copy of the prediction predictor data.
        """
        return self._data.copy()


class PredictionOutcome:
    """
    Possible outcome for a Channel Points Prediction.

    Methods
    -------
    id
        ID that identifies this outcome.
    title
        Outcome's text.
    users
        Number of unique viewers that chose this outcome.
    channel_points
        Total Channel Points spent by viewers on this outcome.
    top_predictors
        List of top predictors for this outcome, or ``None`` if none.
    color
        Color visually identifying this outcome (``'BLUE'`` or ``'PINK'``).
    """

    __slots__ = ('_data',)

    def __init__(self, data: PredictionOutcomeDict) -> None:
        self._data: PredictionOutcomeDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['title']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['users']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['channel_points']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['top_predictors']) -> List[PredictionPredictorDict] | None: ...

    @overload
    def __getitem__(self, key: Literal['color']) -> str: ...

    def __getitem__(self, key: PredictionOutcomeKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"PredictionOutcome(id={self.id!r}, "
            f"title={self.title!r}, "
            f"users={self.users!r}, "
            f"channel_points={self.channel_points!r}, "
            f"top_predictors={self.top_predictors!r}, "
            f"color={self.color!r})"
        )

    @property
    def id(self) -> str:
        """
        ID that identifies this outcome.

        Returns
        -------
        str
            Prediction outcome ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, PredictionOutcome):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def title(self) -> str:
        """
        Outcome's text.

        Returns
        -------
        str
            Outcome title.
        """
        return self._data['title']

    @property
    def users(self) -> int:
        """
        Number of unique viewers that chose this outcome.

        Returns
        -------
        int
            Unique participant count.
        """
        return self._data['users']

    @property
    def channel_points(self) -> int:
        """
        Number of Channel Points spent by viewers on this outcome.

        Returns
        -------
        int
            Total Channel Points wagered on this outcome.
        """
        return self._data['channel_points']

    @property
    def top_predictors(self) -> List[PredictionPredictor] | None:
        """
        List of viewers who were the top predictors for this outcome.

        Returns
        -------
        List[PredictionPredictor] | None
            Top predictors, or ``None`` if there are none.
        """
        predictors = self._data['top_predictors']
        if predictors is None:
            return None
        return [PredictionPredictor(predictor) for predictor in predictors]

    @property
    def color(self) -> str:
        """
        Color that visually identifies this outcome in the UI.

        Returns
        -------
        str
            Outcome color (``'BLUE'`` or ``'PINK'``).
        """
        return self._data['color']

    def to_dict(self) -> PredictionOutcomeDict:
        """
        Return a shallow copy of the underlying prediction outcome dictionary.

        Returns
        -------
        PredictionOutcomeDict
            Copy of the prediction outcome data.
        """
        return self._data.copy()


class Prediction:
    """
    Channel Points Prediction created by a broadcaster.

    Methods
    -------
    id
        ID that identifies this prediction.
    broadcaster
        Broadcaster that created the prediction.
    title
        Question that the prediction asks.
    winning_outcome_id
        ID of the winning outcome, or ``None`` unless ``status`` is ``'RESOLVED'``.
    outcomes
        Possible outcomes for the prediction.
    prediction_window
        Length of time in seconds that the prediction will run for.
    status
        Prediction's current status.
    created_at
        UTC timestamp when the prediction began.
    ended_at
        UTC timestamp when the prediction ended, or ``None`` if active.
    locked_at
        UTC timestamp when the prediction was locked, or ``None`` if unlocked.
    """

    __slots__ = ('_data',)

    def __init__(self, data: PredictionDict) -> None:
        self._data: PredictionDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['title']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['winning_outcome_id']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['outcomes']) -> List[PredictionOutcomeDict]: ...

    @overload
    def __getitem__(self, key: Literal['prediction_window']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['status']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['created_at']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['ended_at']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['locked_at']) -> str | None: ...

    def __getitem__(self, key: PredictionKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"Prediction(id={self.id!r}, "
            f"broadcaster={self.broadcaster!r}, "
            f"title={self.title!r}, "
            f"winning_outcome_id={self.winning_outcome_id!r}, "
            f"outcomes={self.outcomes!r}, "
            f"prediction_window={self.prediction_window!r}, "
            f"status={self.status!r}, "
            f"created_at={self.created_at!r}, "
            f"ended_at={self.ended_at!r}, "
            f"locked_at={self.locked_at!r})"
        )

    @property
    def id(self) -> str:
        """
        ID that identifies this prediction.

        Returns
        -------
        str
            Prediction ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Prediction):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster that created the prediction.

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
    def title(self) -> str:
        """
        Question that the prediction asks.

        Returns
        -------
        str
            Prediction title.
        """
        return self._data['title']

    @property
    def winning_outcome_id(self) -> str | None:
        """
        ID of the winning outcome.

        Returns
        -------
        str | None
            Winning outcome ID when ``status`` is ``'RESOLVED'``, otherwise
            ``None``.
        """
        return self._data['winning_outcome_id']

    @property
    def outcomes(self) -> List[PredictionOutcome]:
        """
        List of possible outcomes for the prediction.

        Returns
        -------
        List[PredictionOutcome]
            Prediction outcomes.
        """
        return [PredictionOutcome(outcome) for outcome in self._data['outcomes']]

    @property
    def prediction_window(self) -> int:
        """
        Length of time in seconds that the prediction will run for.

        Returns
        -------
        int
            Prediction window duration in seconds.
        """
        return self._data['prediction_window']

    @property
    def status(self) -> str:
        """
        Prediction's status.

        Returns
        -------
        str
            One of ``'ACTIVE'``, ``'CANCELED'``, ``'LOCKED'``, or
            ``'RESOLVED'``.
        """
        return self._data['status']

    @property
    def created_at(self) -> datetime:
        """
        UTC timestamp when the prediction began.

        Returns
        -------
        datetime.datetime
            UTC-aware creation timestamp.
        """
        return parse_datetime(self._data['created_at'])

    @property
    def ended_at(self) -> datetime | None:
        """
        UTC timestamp when the prediction ended.

        Returns
        -------
        datetime.datetime | None
            UTC-aware end timestamp, or ``None`` while ``status`` is
            ``'ACTIVE'``.
        """
        ended_at = self._data['ended_at']
        return parse_datetime(ended_at) if ended_at else None

    @property
    def locked_at(self) -> datetime | None:
        """
        UTC timestamp when the prediction was locked.

        Returns
        -------
        datetime.datetime | None
            UTC-aware lock timestamp, or ``None`` if the prediction has not
            been locked.
        """
        locked_at = self._data['locked_at']
        return parse_datetime(locked_at) if locked_at else None

    def is_active(self) -> bool:
        """
        Check whether the prediction is currently active.

        Returns
        -------
        bool
            ``True`` if ``status`` is ``'ACTIVE'``, otherwise ``False``.
        """
        return self.status == 'ACTIVE'

    def to_dict(self) -> PredictionDict:
        """
        Return a shallow copy of the underlying prediction dictionary.

        Returns
        -------
        PredictionDict
            Copy of the prediction data.
        """
        return self._data.copy()
