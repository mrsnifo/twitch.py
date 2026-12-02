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

from ..types.tokens import ImplicitGrantTokenDict

if TYPE_CHECKING:
    from ..types.tokens import (AppAccessTokenDict, AppAccessTokenKey, UserAccessTokenDict, UserAccessTokenKey,
                                DeviceAuthorizationDict, DeviceAuthorizationKey, ValidateTokenDict, ValidateTokenKey,
                                ImplicitGrantTokenKey)

__all__ = ('AppAccessToken', 'UserAccessToken', 'DeviceAuthorization', 'ValidateToken', 'ImplicitGrantToken')


class AppAccessToken:
    """
    App access token returned by Twitch.

    Methods
    -------
    access_token
        OAuth access token.
    expires_in
        Token lifetime in seconds.
    token_type
        Type of the token.
    """

    __slots__ = ('_data',)

    def __init__(self, data: AppAccessTokenDict) -> None:
        self._data: AppAccessTokenDict = data

    @overload
    def __getitem__(self, key: Literal['access_token']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['expires_in']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['token_type']) -> str: ...

    def __getitem__(self, key: AppAccessTokenKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"AppAccessToken(access_token={self.access_token!r}, "
            f"expires_in={self.expires_in!r}, "
            f"token_type={self.token_type!r})"
        )

    @property
    def access_token(self) -> str:
        """OAuth access token."""
        return self._data['access_token']

    @property
    def expires_in(self) -> int:
        """Token lifetime in seconds."""
        return self._data['expires_in']

    @property
    def token_type(self) -> str:
        """Type of the token."""
        return self._data['token_type']

    def to_dict(self) -> AppAccessTokenDict:
        """Return a shallow copy of the underlying token dictionary."""
        return self._data.copy()


class UserAccessToken:
    """
    User access token returned by Twitch.

    Methods
    -------
    access_token
        OAuth access token.
    expires_in
        Token lifetime in seconds.
    refresh_token
        Token used to obtain a new access token.
    scope
        Permissions granted to the application.
    token_type
        Type of the token.
    """

    __slots__ = ('_data',)

    def __init__(self, data: UserAccessTokenDict) -> None:
        self._data: UserAccessTokenDict = data

    @overload
    def __getitem__(self, key: Literal['access_token']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['expires_in']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['refresh_token']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['scope']) -> List[str]: ...

    @overload
    def __getitem__(self, key: Literal['token_type']) -> str: ...

    def __getitem__(self, key: UserAccessTokenKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"UserAccessToken(access_token={self.access_token!r}, "
            f"expires_in={self.expires_in!r}, "
            f"refresh_token={self.refresh_token!r}, "
            f"scope={self.scope!r}, "
            f"token_type={self.token_type!r})"
        )

    @property
    def access_token(self) -> str:
        """OAuth access token."""
        return self._data['access_token']

    @property
    def expires_in(self) -> int:
        """Token lifetime in seconds."""
        return self._data['expires_in']

    @property
    def refresh_token(self) -> str:
        """Token used to obtain a new access token."""
        return self._data['refresh_token']

    @property
    def scope(self) -> List[str]:
        """Permissions granted to the application."""
        return self._data['scope']

    @property
    def token_type(self) -> str:
        """Type of the token."""
        return self._data['token_type']

    def to_dict(self) -> UserAccessTokenDict:
        """Return a shallow copy of the underlying token dictionary."""
        return self._data.copy()


class DeviceAuthorization:
    """
    Device authorization response returned by Twitch.

    Methods
    -------
    device_code
        Code used to authenticate the device.
    expires_in
        Time until the device code expires.
    interval
        Minimum interval between token requests.
    user_code
        Code the user must enter to authorize the device.
    verification_uri
        URL where the user can authorize the device.
    """

    __slots__ = ('_data',)

    def __init__(self, data: DeviceAuthorizationDict) -> None:
        self._data: DeviceAuthorizationDict = data

    @overload
    def __getitem__(self, key: Literal['device_code']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['expires_in']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['interval']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['user_code']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['verification_uri']) -> str: ...

    def __getitem__(self, key: DeviceAuthorizationKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"DeviceAuthorization(device_code={self.device_code!r}, "
            f"expires_in={self.expires_in!r}, "
            f"interval={self.interval!r}, "
            f"user_code={self.user_code!r}, "
            f"verification_uri={self.verification_uri!r})"
        )

    @property
    def device_code(self) -> str:
        """Code used to authenticate the device."""
        return self._data['device_code']

    @property
    def expires_in(self) -> int:
        """Time until the device code expires, in seconds."""
        return self._data['expires_in']

    @property
    def interval(self) -> int:
        """Minimum interval between token requests, in seconds."""
        return self._data['interval']

    @property
    def user_code(self) -> str:
        """Code the user must enter to authorize the device."""
        return self._data['user_code']

    @property
    def verification_uri(self) -> str:
        """URL where the user can authorize the device."""
        return self._data['verification_uri']

    def to_dict(self) -> DeviceAuthorizationDict:
        """Return a shallow copy of the underlying authorization dictionary."""
        return self._data.copy()


class ValidateToken:
    """
    Token validation response returned by Twitch.

    Methods
    -------
    client_id
        Client ID associated with the token.
    login
        Login name of the user associated with the token.
    scopes
        Permissions granted to the token.
    user_id
        User ID associated with the token.
    expires_in
        Time until the token expires, in seconds.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ValidateTokenDict) -> None:
        self._data: ValidateTokenDict = data

    @overload
    def __getitem__(self, key: Literal['client_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['scopes']) -> List[str]: ...

    @overload
    def __getitem__(self, key: Literal['user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['expires_in']) -> int: ...

    def __getitem__(self, key: ValidateTokenKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ValidateToken(client_id={self.client_id!r}, "
            f"login={self.login!r}, "
            f"scopes={self.scopes!r}, "
            f"user_id={self.user_id!r}, "
            f"expires_in={self.expires_in!r})"
        )

    @property
    def client_id(self) -> str:
        """Client ID associated with the token."""
        return self._data['client_id']

    @property
    def login(self) -> str:
        """Login name of the user associated with the token."""
        return self._data['login']

    @property
    def scopes(self) -> List[str]:
        """Permissions granted to the token."""
        return self._data['scopes']

    @property
    def user_id(self) -> str:
        """User ID associated with the token."""
        return self._data['user_id']

    @property
    def expires_in(self) -> int:
        """Time until the token expires, in seconds."""
        return self._data['expires_in']

    def to_dict(self) -> ValidateTokenDict:
        """Return a shallow copy of the underlying validation dictionary."""
        return self._data.copy()


class ImplicitGrantToken:
    """
    Access token returned by the Implicit Grant Flow.

    Methods
    -------
    access_token
        OAuth access token.
    scope
        Permissions granted to the application.
    state
        State string returned by Twitch, used to prevent CSRF attacks.
    token_type
        Type of the token.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ImplicitGrantTokenDict) -> None:
        self._data: ImplicitGrantTokenDict = data

    @overload
    def __getitem__(self, key: Literal['access_token']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['scope']) -> List[str]: ...

    @overload
    def __getitem__(self, key: Literal['state']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['token_type']) -> str: ...

    def __getitem__(self, key: ImplicitGrantTokenKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ImplicitGrantToken(access_token={self.access_token!r}, "
            f"scope={self.scope!r}, "
            f"state={self.state!r}, "
            f"token_type={self.token_type!r})"
        )

    @property
    def access_token(self) -> str:
        """OAuth access token."""
        return self._data['access_token']

    @property
    def scope(self) -> List[str]:
        """Permissions granted to the application."""
        return self._data['scope']

    @property
    def state(self) -> str:
        """State string returned by Twitch, used to prevent CSRF attacks."""
        return self._data['state']

    @property
    def token_type(self) -> str:
        """Type of the token."""
        return self._data['token_type']

    def to_dict(self) -> ImplicitGrantTokenDict:
        """Return a shallow copy of the underlying token dictionary."""
        return self._data.copy()
