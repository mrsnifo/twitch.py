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

if TYPE_CHECKING:
    from ..types.api.games import GameDict, GameKey

__all__ = (
    'Game',
)


class Game:
    """
    Category or game registered on Twitch.

    Methods
    -------
    id
        ID that identifies the category or game.
    name
        Category or game name.
    box_art_url
        Templated URL to the category or game's box art.
    igdb_id
        IGDB ID used to identify the game, or an empty string if unavailable.
    """

    __slots__ = ('_data',)

    def __init__(self, data: GameDict) -> None:
        self._data: GameDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['box_art_url']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['igdb_id']) -> str: ...

    def __getitem__(self, key: GameKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"Game(id={self.id!r}, "
            f"name={self.name!r}, "
            f"box_art_url={self.box_art_url!r}, "
            f"igdb_id={self.igdb_id!r})"
        )

    @property
    def id(self) -> str:
        """
        ID that identifies the category or game.

        Returns
        -------
        str
            Twitch category or game ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Game):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def name(self) -> str:
        """
        Category or game's name.

        Returns
        -------
        str
            Category or game title.
        """
        return self._data['name']

    @property
    def box_art_url(self) -> str:
        """
        URL template to the category or game's box art.

        Returns
        -------
        str
            Box art URL containing ``'{width}x{height}'`` placeholders.
        """
        return self._data['box_art_url']

    @property
    def igdb_id(self) -> str:
        """
        ID that IGDB uses to identify this game.

        Returns
        -------
        str
            IGDB ID, or an empty string if unavailable to Twitch.
        """
        return self._data['igdb_id']

    def format_box_art_url(self, width: int, height: int) -> str:
        """
        Return the box art URL with ``{width}`` and ``{height}`` populated.

        Parameters
        ----------
        width: int
            Desired image width in pixels.
        height: int
            Desired image height in pixels.

        Returns
        -------
        str
            Formatted box art image URL.
        """
        return self._data['box_art_url'].replace('{width}', str(width)).replace('{height}', str(height))

    def to_dict(self) -> GameDict:
        """
        Return a shallow copy of the underlying game dictionary.

        Returns
        -------
        GameDict
            Copy of the game data.
        """
        return self._data.copy()
