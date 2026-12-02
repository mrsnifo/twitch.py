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

from typing import Literal, TypedDict, List


class AppAccessTokenDict(TypedDict):
    access_token: str
    expires_in: int
    token_type: str


class UserAccessTokenDict(TypedDict):
    access_token: str
    expires_in: int
    refresh_token: str
    scope: List[str]
    token_type: str


class DeviceAuthorizationDict(TypedDict):
    device_code: str
    expires_in: int
    interval: int
    user_code: str
    verification_uri: str


class ValidateTokenDict(TypedDict):
    client_id: str
    login: str
    scopes: List[str]
    user_id: str
    expires_in: int


class ImplicitGrantTokenDict(TypedDict):
    access_token: str
    scope: List[str]
    state: str
    token_type: str


AppAccessTokenKey = Literal[
    'access_token',
    'expires_in',
    'token_type'
]

UserAccessTokenKey = Literal[
    'access_token',
    'expires_in',
    'refresh_token',
    'scope',
    'token_type'
]

DeviceAuthorizationKey = Literal[
    'device_code',
    'expires_in',
    'interval',
    'user_code',
    'verification_uri'
]

ValidateTokenKey = Literal[
    'client_id',
    'login',
    'scopes',
    'user_id',
    'expires_in'
]

ImplicitGrantTokenKey = Literal[
    'access_token',
    'scope',
    'state',
    'token_type'
]
