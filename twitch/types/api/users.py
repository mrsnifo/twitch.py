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

from typing import Literal, NotRequired, TypedDict, List

__all__ = (
    'BlockedUserDict',
    'BlockedUserKey',
    'UserActiveComponentExtensionDict',
    'UserActiveComponentExtensionKey',
    'UserActiveExtensionDict',
    'UserActiveExtensionKey',
    'UserActiveExtensionsDict',
    'UserActiveExtensionsKey',
    'UserAuthorizationDict',
    'UserAuthorizationKey',
    'UserDict',
    'UserExtensionDict',
    'UserExtensionKey',
    'UserInfoDict',
    'UserInfoKey',
    'UserKey',
)

UserKey = Literal[
    'id',
    'login',
    'name',
]


class UserDict(TypedDict):
    id: str
    login: str
    name: str


UserAuthorizationKey = Literal[
    'user_id',
    'user_name',
    'user_login',
    'scopes',
    'has_authorized',
]


class UserAuthorizationDict(TypedDict):
    user_id: str
    user_name: str
    user_login: str
    scopes: List[str]
    has_authorized: bool


UserInfoKey = Literal[
    'id',
    'login',
    'display_name',
    'type',
    'broadcaster_type',
    'description',
    'profile_image_url',
    'offline_image_url',
    'view_count',
    'email',
    'created_at',
]


class UserInfoDict(TypedDict):
    id: str
    login: str
    display_name: str
    type: str
    broadcaster_type: str
    description: str
    profile_image_url: str
    offline_image_url: str
    view_count: int
    email: NotRequired[str]
    created_at: str


BlockedUserKey = Literal[
    'user_id',
    'user_login',
    'display_name',
]


class BlockedUserDict(TypedDict):
    user_id: str
    user_login: str
    display_name: str


UserActiveExtensionKey = Literal[
    'active',
    'id',
    'version',
    'name',
]


class UserActiveExtensionDict(TypedDict):
    active: bool
    id: NotRequired[str]
    version: NotRequired[str]
    name: NotRequired[str]


UserActiveComponentExtensionKey = Literal[
    'active',
    'id',
    'version',
    'name',
    'x',
    'y',
]


class UserActiveComponentExtensionDict(TypedDict):
    active: bool
    id: NotRequired[str]
    version: NotRequired[str]
    name: NotRequired[str]
    x: NotRequired[int]
    y: NotRequired[int]


UserActiveExtensionsKey = Literal[
    'panel',
    'overlay',
    'component',
]


class UserActiveExtensionsDict(TypedDict):
    panel: dict[str, UserActiveExtensionDict]
    overlay: dict[str, UserActiveExtensionDict]
    component: dict[str, UserActiveComponentExtensionDict]


UserExtensionKey = Literal[
    'id',
    'version',
    'name',
    'can_activate',
    'type',
]


class UserExtensionDict(TypedDict):
    id: str
    version: str
    name: str
    can_activate: bool
    type: List[str]
