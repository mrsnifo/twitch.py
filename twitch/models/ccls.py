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
    from ..types.api.ccls import (
        ContentClassificationLabelDict,
        ContentClassificationLabelKey,
    )

__all__ = (
    'ContentClassificationLabel',
)


class ContentClassificationLabel:
    """
    Content Classification Label (CCL) that a broadcaster can apply to a channel.

    Methods
    -------
    id
        Unique identifier for the Content Classification Label.
    description
        Localized description of the Content Classification Label.
    name
        Localized name of the Content Classification Label.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ContentClassificationLabelDict) -> None:
        self._data: ContentClassificationLabelDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['description']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['name']) -> str: ...

    def __getitem__(self, key: ContentClassificationLabelKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ContentClassificationLabel(id={self.id!r}, "
            f"description={self.description!r}, "
            f"name={self.name!r})"
        )

    @property
    def id(self) -> str:
        """
        Unique identifier for the Content Classification Label.

        Returns
        -------
        str
            Content Classification Label identifier.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ContentClassificationLabel):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def description(self) -> str:
        """
        Localized description of the Content Classification Label.

        Returns
        -------
        str
            Localized label description.
        """
        return self._data['description']

    @property
    def name(self) -> str:
        """
        Localized name of the Content Classification Label.

        Returns
        -------
        str
            Localized label name.
        """
        return self._data['name']

    def to_dict(self) -> ContentClassificationLabelDict:
        """
        Return a shallow copy of the underlying Content Classification Label dictionary.

        Returns
        -------
        ContentClassificationLabelDict
            Copy of the Content Classification Label data.
        """
        return self._data.copy()
