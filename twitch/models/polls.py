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
    from ..types.api.polls import (
        PollChoiceDict,
        PollChoiceKey,
        PollDict,
        PollKey,
    )

__all__ = (
    'Poll',
    'PollChoice',
)


class PollChoice:
    """
    Choice option within a channel poll.

    Methods
    -------
    id
        ID that identifies this choice.
    title
        Choice's title.
    votes
        Total number of votes cast for this choice.
    channel_points_votes
        Number of votes cast using Channel Points.
    """

    __slots__ = ('_data',)

    def __init__(self, data: PollChoiceDict) -> None:
        self._data: PollChoiceDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['title']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['votes']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['channel_points_votes']) -> int: ...

    def __getitem__(self, key: PollChoiceKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"PollChoice(id={self.id!r}, "
            f"title={self.title!r}, "
            f"votes={self.votes!r}, "
            f"channel_points_votes={self.channel_points_votes!r})"
        )

    @property
    def id(self) -> str:
        """
        ID that identifies this choice.

        Returns
        -------
        str
            Poll choice ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, PollChoice):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def title(self) -> str:
        """
        Choice's title.

        Returns
        -------
        str
            Choice title (up to 25 characters).
        """
        return self._data['title']

    @property
    def votes(self) -> int:
        """
        Total number of votes cast for this choice.

        Returns
        -------
        int
            Total vote count.
        """
        return self._data['votes']

    @property
    def channel_points_votes(self) -> int:
        """
        Number of votes cast using Channel Points.

        Returns
        -------
        int
            Channel Points vote count.
        """
        return self._data['channel_points_votes']

    def to_dict(self) -> PollChoiceDict:
        """
        Return a shallow copy of the underlying poll choice dictionary.

        Returns
        -------
        PollChoiceDict
            Copy of the poll choice data.
        """
        return self._data.copy()


class Poll:
    """
    Channel poll that viewers can vote on.

    Methods
    -------
    id
        ID that identifies the poll.
    broadcaster
        Broadcaster that created the poll.
    title
        Question that viewers are voting on.
    choices
        List of choices that viewers can choose from.
    channel_points_voting_enabled
        Whether viewers may cast additional votes using Channel Points.
    channel_points_per_vote
        Channel Points required to cast one additional vote.
    status
        Poll's current status.
    duration
        Length of time in seconds that the poll will run for.
    started_at
        UTC timestamp when the poll began.
    ended_at
        UTC timestamp when the poll ended, or ``None`` if still active.
    """

    __slots__ = ('_data',)

    def __init__(self, data: PollDict) -> None:
        self._data: PollDict = data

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
    def __getitem__(self, key: Literal['choices']) -> List[PollChoiceDict]: ...

    @overload
    def __getitem__(self, key: Literal['channel_points_voting_enabled']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['channel_points_per_vote']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['status']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['duration']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['started_at']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['ended_at']) -> str: ...

    def __getitem__(self, key: PollKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"Poll(id={self.id!r}, "
            f"broadcaster={self.broadcaster!r}, "
            f"title={self.title!r}, "
            f"choices={self.choices!r}, "
            f"channel_points_voting_enabled={self.channel_points_voting_enabled!r}, "
            f"channel_points_per_vote={self.channel_points_per_vote!r}, "
            f"status={self.status!r}, "
            f"duration={self.duration!r}, "
            f"started_at={self.started_at!r}, "
            f"ended_at={self.ended_at!r})"
        )

    @property
    def id(self) -> str:
        """
        ID that identifies the poll.

        Returns
        -------
        str
            Poll ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Poll):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster that created the poll.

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
        Question that viewers are voting on.

        Returns
        -------
        str
            Poll title (up to 60 characters).
        """
        return self._data['title']

    @property
    def choices(self) -> List[PollChoice]:
        """
        List of choices that viewers can choose from.

        Returns
        -------
        List[PollChoice]
            Poll choices.
        """
        return [PollChoice(choice) for choice in self._data['choices']]

    @property
    def channel_points_voting_enabled(self) -> bool:
        """
        Whether viewers may cast additional votes using Channel Points.

        Returns
        -------
        bool
            ``True`` if Channel Points voting is enabled.
        """
        return self._data['channel_points_voting_enabled']

    @property
    def channel_points_per_vote(self) -> int:
        """
        Number of Channel Points required to cast one additional vote.

        Returns
        -------
        int
            Channel Points cost per additional vote.
        """
        return self._data['channel_points_per_vote']

    @property
    def status(self) -> str:
        """
        Poll's current status.

        Returns
        -------
        str
            One of ``'ACTIVE'``, ``'COMPLETED'``, ``'TERMINATED'``,
            ``'ARCHIVED'``, ``'MODERATED'``, or ``'INVALID'``.
        """
        return self._data['status']

    @property
    def duration(self) -> int:
        """
        Length of time that the poll will run for.

        Returns
        -------
        int
            Poll duration in seconds.
        """
        return self._data['duration']

    @property
    def started_at(self) -> datetime:
        """
        UTC timestamp when the poll began.

        Returns
        -------
        datetime.datetime
            UTC-aware poll start timestamp.
        """
        return parse_datetime(self._data['started_at'])

    @property
    def ended_at(self) -> datetime | None:
        """
        UTC timestamp when the poll ended.

        Returns
        -------
        datetime.datetime | None
            UTC-aware poll end timestamp, or ``None`` while ``status`` is
            ``'ACTIVE'``.
        """
        ended_at = self._data.get('ended_at')
        return parse_datetime(ended_at) if ended_at else None

    def is_active(self) -> bool:
        """
        Check whether the poll is currently running.

        Returns
        -------
        bool
            ``True`` if ``status`` is ``'ACTIVE'``, otherwise ``False``.
        """
        return self.status == 'ACTIVE'

    def to_dict(self) -> PollDict:
        """
        Return a shallow copy of the underlying poll dictionary.

        Returns
        -------
        PollDict
            Copy of the poll data.
        """
        return self._data.copy()
