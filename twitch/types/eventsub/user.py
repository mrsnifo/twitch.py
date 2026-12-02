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

from typing import Literal, TypedDict

__all__ = (
    'UserAuthorizationGrantDict',
    'UserAuthorizationGrantKey',
    'UserAuthorizationRevokeDict',
    'UserAuthorizationRevokeKey',
    'UserUpdateDict',
    'UserUpdateKey',
    'UserWhisperContentDict',
    'UserWhisperContentKey',
    'UserWhisperMessageDict',
    'UserWhisperMessageKey',
)

UserAuthorizationGrantKey = Literal[
    'client_id',
    'user_id',
    'user_login',
    'user_name',
]


class UserAuthorizationGrantDict(TypedDict):
    client_id: str
    user_id: str
    user_login: str
    user_name: str


UserAuthorizationRevokeKey = Literal[
    'client_id',
    'user_id',
    'user_login',
    'user_name',
]


class UserAuthorizationRevokeDict(TypedDict):
    client_id: str
    user_id: str
    user_login: str | None
    user_name: str | None


UserUpdateKey = Literal[
    'user_id',
    'user_login',
    'user_name',
    'email',
    'email_verified',
    'description',
]


class UserUpdateDict(TypedDict):
    user_id: str
    user_login: str
    user_name: str
    email: str
    email_verified: bool
    description: str


UserWhisperContentKey = Literal['text']


class UserWhisperContentDict(TypedDict):
    text: str


UserWhisperMessageKey = Literal[
    'from_user_id',
    'from_user_name',
    'from_user_login',
    'to_user_id',
    'to_user_name',
    'to_user_login',
    'whisper_id',
    'whisper',
]


class UserWhisperMessageDict(TypedDict):
    from_user_id: str
    from_user_name: str
    from_user_login: str
    to_user_id: str
    to_user_name: str
    to_user_login: str
    whisper_id: str
    whisper: UserWhisperContentDict
