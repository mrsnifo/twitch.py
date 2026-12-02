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

from typing import TYPE_CHECKING
from .api import AppAPI, UserAPI
import weakref

if TYPE_CHECKING:
    from .http import HTTPClient

__all__ = ('ConnectionState',)


class ConnectionState:
    def __init__(self, http: HTTPClient, **options) -> None:
        self.http: HTTPClient = http
        self.application: AppAPI | None = None
        self._users: weakref.WeakValueDictionary[str, UserAPI] = weakref.WeakValueDictionary()

    def clear(self) -> None:
        self.application: AppAPI | None = None
        self._users: weakref.WeakValueDictionary[str, UserAPI] = weakref.WeakValueDictionary()

    def store_user(self, user_id: str) -> UserAPI:
        try:
            return self._users[user_id]
        except KeyError:
            user = UserAPI(user_id, state=self)  # type: ignore
            self._users[user_id] = user
            return user

    def get_user(self, user_id: str) -> UserAPI | None:
        return self._users.get(user_id)
