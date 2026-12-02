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

from ...models.users import User

if TYPE_CHECKING:
    from ...types.eventsub.user import (
        UserAuthorizationGrantDict,
        UserAuthorizationGrantKey,
        UserAuthorizationRevokeDict,
        UserAuthorizationRevokeKey,
        UserUpdateDict,
        UserUpdateKey,
        UserWhisperContentDict,
        UserWhisperContentKey,
        UserWhisperMessageDict,
        UserWhisperMessageKey,
    )

__all__ = (
    'UserAuthorizationGrant',
    'UserAuthorizationRevoke',
    'UserUpdate',
    'UserWhisperContent',
    'UserWhisperMessage',
)


class UserAuthorizationGrant:
    """
    Event payload raised when a user grants authorization to an application.

    Methods
    -------
    client_id
        Client ID of the application that was granted user access.
    user
        User who granted authorization for the application.
    """

    __slots__ = ('_data',)

    def __init__(self, data: UserAuthorizationGrantDict) -> None:
        self._data: UserAuthorizationGrantDict = data

    @overload
    def __getitem__(self, key: Literal['client_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_name']) -> str: ...

    def __getitem__(self, key: UserAuthorizationGrantKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return f"UserAuthorizationGrant(client_id={self.client_id!r}, user={self.user!r})"

    @property
    def client_id(self) -> str:
        """
        Client ID of the application that was granted user access.

        Returns
        -------
        str
            Application client ID.
        """
        return self._data['client_id']

    @property
    def user(self) -> User:
        """
        User who granted authorization for the application.

        Returns
        -------
        User
            Authorizing user identity.
        """
        return User(
            {
                'id': self._data['user_id'],
                'login': self._data['user_login'],
                'name': self._data['user_name'],
            }
        )

    def to_dict(self) -> UserAuthorizationGrantDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        UserAuthorizationGrantDict
            Copy of the event data.
        """
        return self._data.copy()


class UserAuthorizationRevoke:
    """
    Event payload raised when a user's authorization for an application is revoked.

    Methods
    -------
    client_id
        Client ID of the application with revoked user access.
    user
        User whose authorization was revoked.
    """

    __slots__ = ('_data',)

    def __init__(self, data: UserAuthorizationRevokeDict) -> None:
        self._data: UserAuthorizationRevokeDict = data

    @overload
    def __getitem__(self, key: Literal['client_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_login']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['user_name']) -> str | None: ...

    def __getitem__(self, key: UserAuthorizationRevokeKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return f"UserAuthorizationRevoke(client_id={self.client_id!r}, user={self.user!r})"

    @property
    def client_id(self) -> str:
        """
        Client ID of the application with revoked user access.

        Returns
        -------
        str
            Application client ID.
        """
        return self._data['client_id']

    @property
    def user(self) -> User:
        """
        User whose authorization for the client ID was revoked.

        Returns
        -------
        User
            User identity. ``login`` and ``name`` are empty strings if the
            account was permanently removed before the notification was sent.
        """
        return User(
            {
                'id': self._data['user_id'],
                'login': self._data.get('user_login', '') or '',
                'name': self._data.get('user_name', '') or '',
            }
        )

    def to_dict(self) -> UserAuthorizationRevokeDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        UserAuthorizationRevokeDict
            Copy of the event data.
        """
        return self._data.copy()


class UserUpdate:
    """
    Event payload raised when a user updates their display name, email, or description.

    Methods
    -------
    user
        Updated user identity.
    email
        User's email address, or an empty string.
    email_verified
        Whether Twitch has verified the user's email address.
    description
        User's channel description.
    """

    __slots__ = ('_data',)

    def __init__(self, data: UserUpdateDict) -> None:
        self._data: UserUpdateDict = data

    @overload
    def __getitem__(self, key: Literal['user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['email']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['email_verified']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['description']) -> str: ...

    def __getitem__(self, key: UserUpdateKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"UserUpdate(user={self.user!r}, "
            f"email={self.email!r}, "
            f"email_verified={self.email_verified!r}, "
            f"description={self.description!r})"
        )

    @property
    def user(self) -> User:
        """
        Updated user identity.

        Returns
        -------
        User
            User identity.
        """
        return User(
            {
                'id': self._data['user_id'],
                'login': self._data['user_login'],
                'name': self._data['user_name'],
            }
        )

    @property
    def email(self) -> str:
        """
        User's email address, if authorized with ``user:read:email``.

        Returns
        -------
        str
            Email address, or ``''`` if unavailable or unauthorized.
        """
        return self._data['email']

    @property
    def email_verified(self) -> bool:
        """
        Whether Twitch has verified the user's email address.

        Returns
        -------
        bool
            ``True`` if verified; otherwise ``False``.
        """
        return self._data['email_verified']

    @property
    def description(self) -> str:
        """
        User's description.

        Returns
        -------
        str
            Channel description text.
        """
        return self._data['description']

    def to_dict(self) -> UserUpdateDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        UserUpdateDict
            Copy of the event data.
        """
        return self._data.copy()


class UserWhisperContent:
    """
    Body content of a received whisper message.

    Methods
    -------
    text
        Body of the whisper message.
    """

    __slots__ = ('_data',)

    def __init__(self, data: UserWhisperContentDict) -> None:
        self._data: UserWhisperContentDict = data

    def __getitem__(self, key: UserWhisperContentKey) -> str:
        return self._data[key]

    def __repr__(self) -> str:
        return f"UserWhisperContent(text={self.text!r})"

    @property
    def text(self) -> str:
        """
        Body of the whisper message.

        Returns
        -------
        str
            Whisper message text.
        """
        return self._data['text']

    def to_dict(self) -> UserWhisperContentDict:
        """
        Return a shallow copy of the underlying whisper content dictionary.

        Returns
        -------
        UserWhisperContentDict
            Copy of the whisper content data.
        """
        return self._data.copy()


class UserWhisperMessage:
    """
    Event payload raised when a user receives a whisper.

    Methods
    -------
    from_user
        User sending the whisper message.
    to_user
        User receiving the whisper message.
    whisper_id
        Whisper ID.
    whisper
        Whisper message content.
    """

    __slots__ = ('_data',)

    def __init__(self, data: UserWhisperMessageDict) -> None:
        self._data: UserWhisperMessageDict = data

    @overload
    def __getitem__(self, key: Literal['from_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['from_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['from_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['to_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['to_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['to_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['whisper_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['whisper']) -> UserWhisperContentDict: ...

    def __getitem__(self, key: UserWhisperMessageKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"UserWhisperMessage(from_user={self.from_user!r}, "
            f"to_user={self.to_user!r}, "
            f"whisper_id={self.whisper_id!r}, "
            f"whisper={self.whisper!r})"
        )

    @property
    def from_user(self) -> User:
        """
        User sending the whisper message.

        Returns
        -------
        User
            Sender identity.
        """
        return User(
            {
                'id': self._data['from_user_id'],
                'login': self._data['from_user_login'],
                'name': self._data['from_user_name'],
            }
        )

    @property
    def to_user(self) -> User:
        """
        User receiving the whisper message.

        Returns
        -------
        User
            Recipient identity.
        """
        return User(
            {
                'id': self._data['to_user_id'],
                'login': self._data['to_user_login'],
                'name': self._data['to_user_name'],
            }
        )

    @property
    def whisper_id(self) -> str:
        """
        Whisper ID.

        Returns
        -------
        str
            Unique whisper identifier.
        """
        return self._data['whisper_id']

    @property
    def whisper(self) -> UserWhisperContent:
        """
        Whisper message content.

        Returns
        -------
        UserWhisperContent
            Whisper content object.
        """
        return UserWhisperContent(self._data['whisper'])

    def to_dict(self) -> UserWhisperMessageDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        UserWhisperMessageDict
            Copy of the event data.
        """
        return self._data.copy()
