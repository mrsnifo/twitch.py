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

from ..utils import parse_datetime

if TYPE_CHECKING:
    from datetime import datetime

    from ..types.api.users import (
        UserActiveComponentExtensionDict,
        UserActiveComponentExtensionKey,
        UserActiveExtensionDict,
        UserActiveExtensionKey,
        UserActiveExtensionsDict,
        UserActiveExtensionsKey,
        UserAuthorizationDict,
        UserAuthorizationKey,
        UserDict,
        UserExtensionDict,
        UserExtensionKey,
        UserInfoDict,
        UserInfoKey,
        UserKey,
    )

__all__ = (
    'User',
    'UserActiveComponentExtension',
    'UserActiveExtension',
    'UserActiveExtensions',
    'UserAuthorization',
    'UserExtension',
    'UserInfo',
)


class User:
    """
    Lightweight Twitch user identity.

    Methods
    -------
    id
        User's ID.
    login
        User's login name.
    name
        User's display name.
    """

    __slots__ = ('_data',)

    def __init__(self, data: UserDict) -> None:
        self._data: UserDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['name']) -> str: ...

    def __getitem__(self, key: UserKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"User(id={self.id!r}, "
            f"login={self.login!r}, "
            f"name={self.name!r})"
        )

    @property
    def id(self) -> str:
        """
        User's ID.

        Returns
        -------
        str
            Twitch user ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, User):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def login(self) -> str:
        """
        User's login name.

        Returns
        -------
        str
            Twitch user login name.
        """
        return self._data['login']

    @property
    def name(self) -> str:
        """
        User's display name.

        Returns
        -------
        str
            Twitch user display name.
        """
        return self._data['name']

    def to_dict(self) -> UserDict:
        """
        Return a shallow copy of the underlying user dictionary.

        Returns
        -------
        UserDict
            Copy of the user identity data.
        """
        return self._data.copy()


class UserAuthorization:
    """
    Authorization scopes that a user has granted to an application.

    Methods
    -------
    user
        User who granted or was checked for authorization.
    scopes
        Scopes granted by the user to the client ID.
    has_authorized
        Whether the user has authorized the application.
    """

    __slots__ = ('_data',)

    def __init__(self, data: UserAuthorizationDict) -> None:
        self._data: UserAuthorizationDict = data

    @overload
    def __getitem__(self, key: Literal['user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['scopes']) -> List[str]: ...

    @overload
    def __getitem__(self, key: Literal['has_authorized']) -> bool: ...

    def __getitem__(self, key: UserAuthorizationKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"UserAuthorization(user={self.user!r}, "
            f"scopes={self.scopes!r}, "
            f"has_authorized={self.has_authorized!r})"
        )

    @property
    def user(self) -> User:
        """
        User who granted or was checked for authorization.

        Returns
        -------
        User
            Lightweight user identity.
        """
        return User(
            {
                'id': self._data['user_id'],
                'login': self._data['user_login'],
                'name': self._data['user_name'],
            }
        )

    @property
    def scopes(self) -> List[str]:
        """
        Scopes the user has granted to the application.

        Returns
        -------
        List[str]
            Granted authorization scope names.
        """
        return self._data['scopes']

    @property
    def has_authorized(self) -> bool:
        """
        Whether the user has authorized the application.

        Returns
        -------
        bool
            ``True`` if authorized, otherwise ``False``.
        """
        return self._data['has_authorized']

    def to_dict(self) -> UserAuthorizationDict:
        """
        Return a shallow copy of the underlying user authorization dictionary.

        Returns
        -------
        UserAuthorizationDict
            Copy of the user authorization data.
        """
        return self._data.copy()


class UserInfo:
    """
    Twitch user account details.

    Methods
    -------
    id
        ID that identifies the user.
    login
        User's login name.
    display_name
        User's display name.
    type
        Type of user account.
    broadcaster_type
        Broadcaster partnership tier.
    description
        User's channel description.
    profile_image_url
        URL to the user's profile image.
    offline_image_url
        URL to the user's offline image.
    view_count
        Deprecated channel view count.
    email
        User's verified email address, if authorized and available.
    created_at
        UTC date and time when the user's account was created.
    """

    __slots__ = ('_data',)

    def __init__(self, data: UserInfoDict) -> None:
        self._data: UserInfoDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['display_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['type']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_type']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['description']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['profile_image_url']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['offline_image_url']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['view_count']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['email']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['created_at']) -> str: ...

    def __getitem__(self, key: UserInfoKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"UserInfo(id={self.id!r}, "
            f"login={self.login!r}, "
            f"display_name={self.display_name!r}, "
            f"type={self.type!r}, "
            f"broadcaster_type={self.broadcaster_type!r}, "
            f"description={self.description!r}, "
            f"profile_image_url={self.profile_image_url!r}, "
            f"offline_image_url={self.offline_image_url!r}, "
            f"view_count={self.view_count!r}, "
            f"email={self.email!r}, "
            f"created_at={self.created_at!r})"
        )

    @property
    def id(self) -> str:
        """
        ID that identifies the user.

        Returns
        -------
        str
            User ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, UserInfo):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def login(self) -> str:
        """
        User's login name.

        Returns
        -------
        str
            User login name.
        """
        return self._data['login']

    @property
    def display_name(self) -> str:
        """
        User's display name.

        Returns
        -------
        str
            User display name.
        """
        return self._data['display_name']

    @property
    def type(self) -> str:
        """
        Type of user.

        Returns
        -------
        str
            ``'admin'``, ``'global_mod'``, ``'staff'``, or an empty string
            for a normal user.
        """
        return self._data['type']

    @property
    def broadcaster_type(self) -> str:
        """
        Type of broadcaster.

        Returns
        -------
        str
            ``'affiliate'``, ``'partner'``, or an empty string for a normal
            broadcaster.
        """
        return self._data['broadcaster_type']

    @property
    def description(self) -> str:
        """
        User's description of their channel.

        Returns
        -------
        str
            Channel description text.
        """
        return self._data['description']

    @property
    def profile_image_url(self) -> str:
        """
        URL to the user's profile image.

        Returns
        -------
        str
            Profile image URL.
        """
        return self._data['profile_image_url']

    @property
    def offline_image_url(self) -> str:
        """
        URL to the user's offline image.

        Returns
        -------
        str
            Offline image URL.
        """
        return self._data['offline_image_url']

    @property
    def view_count(self) -> int:
        """
        Number of times the user's channel has been viewed.

        Returns
        -------
        int
            Deprecated channel view count.
        """
        return self._data['view_count']

    @property
    def email(self) -> str | None:
        """
        User's verified email address.

        Returns
        -------
        str | None
            Verified email address when included, or ``None`` if unavailable.
        """
        return self._data.get('email')

    @property
    def created_at(self) -> datetime:
        """
        UTC date and time that the user's account was created.

        Returns
        -------
        datetime
            Timezone-aware UTC account creation timestamp.
        """
        return parse_datetime(self._data['created_at'])

    def to_dict(self) -> UserInfoDict:
        """
        Return a shallow copy of the underlying user dictionary.

        Returns
        -------
        UserInfoDict
            Copy of the user data.
        """
        return self._data.copy()


class UserActiveExtension:
    """
    Configured panel or video-overlay extension slot for a broadcaster.

    Methods
    -------
    active
        Whether an extension is active in this slot.
    id
        ID that identifies the extension, if configured.
    version
        Extension's version, if configured.
    name
        Extension's name, if configured.
    """

    __slots__ = ('_data',)

    def __init__(self, data: UserActiveExtensionDict) -> None:
        self._data: UserActiveExtensionDict = data

    @overload
    def __getitem__(self, key: Literal['active']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['version']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['name']) -> str: ...

    def __getitem__(self, key: UserActiveExtensionKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"UserActiveExtension(active={self.active!r}, "
            f"id={self.id!r}, "
            f"version={self.version!r}, "
            f"name={self.name!r})"
        )

    @property
    def active(self) -> bool:
        """
        Extension's activation state for this slot.

        Returns
        -------
        bool
            ``True`` if configured and active, otherwise ``False``.
        """
        return self._data['active']

    @property
    def id(self) -> str | None:
        """
        ID that identifies the extension.

        Returns
        -------
        str | None
            Extension ID, or ``None`` if the slot is inactive.
        """
        return self._data.get('id')

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, UserActiveExtension):
            return NotImplemented
        if self.id is None or other.id is None:
            return self._data == other._data
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def version(self) -> str | None:
        """
        Extension's version.

        Returns
        -------
        str | None
            Extension version, or ``None`` if the slot is inactive.
        """
        return self._data.get('version')

    @property
    def name(self) -> str | None:
        """
        Extension's name.

        Returns
        -------
        str | None
            Extension name, or ``None`` if the slot is inactive.
        """
        return self._data.get('name')

    def to_dict(self) -> UserActiveExtensionDict:
        """
        Return a shallow copy of the underlying active extension slot dictionary.

        Returns
        -------
        UserActiveExtensionDict
            Copy of the active extension slot data.
        """
        return self._data.copy()


class UserActiveComponentExtension:
    """
    Configured video-component extension slot for a broadcaster.

    Methods
    -------
    active
        Whether an extension is active in this slot.
    id
        ID that identifies the extension, if configured.
    version
        Extension's version, if configured.
    name
        Extension's name, if configured.
    x
        X-coordinate where the extension is placed, if configured.
    y
        Y-coordinate where the extension is placed, if configured.
    """

    __slots__ = ('_data',)

    def __init__(self, data: UserActiveComponentExtensionDict) -> None:
        self._data: UserActiveComponentExtensionDict = data

    @overload
    def __getitem__(self, key: Literal['active']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['version']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['x']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['y']) -> int: ...

    def __getitem__(self, key: UserActiveComponentExtensionKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"UserActiveComponentExtension(active={self.active!r}, "
            f"id={self.id!r}, "
            f"version={self.version!r}, "
            f"name={self.name!r}, "
            f"x={self.x!r}, "
            f"y={self.y!r})"
        )

    @property
    def active(self) -> bool:
        """
        Extension's activation state for this slot.

        Returns
        -------
        bool
            ``True`` if configured and active, otherwise ``False``.
        """
        return self._data['active']

    @property
    def id(self) -> str | None:
        """
        ID that identifies the extension.

        Returns
        -------
        str | None
            Extension ID, or ``None`` if the slot is inactive.
        """
        return self._data.get('id')

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, UserActiveComponentExtension):
            return NotImplemented
        if self.id is None or other.id is None:
            return self._data == other._data
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def version(self) -> str | None:
        """
        Extension's version.

        Returns
        -------
        str | None
            Extension version, or ``None`` if the slot is inactive.
        """
        return self._data.get('version')

    @property
    def name(self) -> str | None:
        """
        Extension's name.

        Returns
        -------
        str | None
            Extension name, or ``None`` if the slot is inactive.
        """
        return self._data.get('name')

    @property
    def x(self) -> int | None:
        """
        X-coordinate where the extension is placed.

        Returns
        -------
        int | None
            Horizontal coordinate, or ``None`` if the slot is inactive.
        """
        return self._data.get('x')

    @property
    def y(self) -> int | None:
        """
        Y-coordinate where the extension is placed.

        Returns
        -------
        int | None
            Vertical coordinate, or ``None`` if the slot is inactive.
        """
        return self._data.get('y')

    def to_dict(self) -> UserActiveComponentExtensionDict:
        """
        Return a shallow copy of the underlying active component extension dictionary.

        Returns
        -------
        UserActiveComponentExtensionDict
            Copy of the active component extension data.
        """
        return self._data.copy()


class UserActiveExtensions:
    """
    Active extensions installed on a broadcaster's channel by slot type.

    Methods
    -------
    panel
        Panel extension slots keyed by slot number.
    overlay
        Video-overlay extension slots keyed by slot number.
    component
        Video-component extension slots keyed by slot number.
    """

    __slots__ = ('_data',)

    def __init__(self, data: UserActiveExtensionsDict) -> None:
        self._data: UserActiveExtensionsDict = data

    @overload
    def __getitem__(self, key: Literal['panel']) -> dict[str, UserActiveExtensionDict]: ...

    @overload
    def __getitem__(self, key: Literal['overlay']) -> dict[str, UserActiveExtensionDict]: ...

    @overload
    def __getitem__(self, key: Literal['component']) -> dict[str, UserActiveComponentExtensionDict]: ...

    def __getitem__(self, key: UserActiveExtensionsKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"UserActiveExtensions(panel={self.panel!r}, "
            f"overlay={self.overlay!r}, "
            f"component={self.component!r})"
        )

    @property
    def panel(self) -> dict[str, UserActiveExtension]:
        """
        Mapping of panel slot numbers to panel extension states.

        Returns
        -------
        dict[str, UserActiveExtension]
            Panel slots keyed by slot identifier (``'1'``, ``'2'``, ``'3'``).
        """
        return {slot: UserActiveExtension(ext) for slot, ext in self._data['panel'].items()}

    @property
    def overlay(self) -> dict[str, UserActiveExtension]:
        """
        Mapping of overlay slot numbers to video-overlay extension states.

        Returns
        -------
        dict[str, UserActiveExtension]
            Overlay slots keyed by slot identifier (``'1'``).
        """
        return {slot: UserActiveExtension(ext) for slot, ext in self._data['overlay'].items()}

    @property
    def component(self) -> dict[str, UserActiveComponentExtension]:
        """
        Mapping of component slot numbers to video-component extension states.

        Returns
        -------
        dict[str, UserActiveComponentExtension]
            Component slots keyed by slot identifier (``'1'``, ``'2'``, ``'3'``).
        """
        return {
            slot: UserActiveComponentExtension(ext)
            for slot, ext in self._data['component'].items()
        }

    def to_dict(self) -> UserActiveExtensionsDict:
        """
        Return a shallow copy of the underlying active extensions dictionary.

        Returns
        -------
        UserActiveExtensionsDict
            Copy of the active extensions data.
        """
        return self._data.copy()


class UserExtension:
    """
    Extension installed on a broadcaster's channel.

    Methods
    -------
    id
        ID that identifies the extension.
    version
        Extension's version.
    name
        Extension's name.
    can_activate
        Whether the extension is configured and can be activated.
    type
        Extension types that can be activated for this extension.
    """

    __slots__ = ('_data',)

    def __init__(self, data: UserExtensionDict) -> None:
        self._data: UserExtensionDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['version']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['can_activate']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['type']) -> List[str]: ...

    def __getitem__(self, key: UserExtensionKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"UserExtension(id={self.id!r}, "
            f"version={self.version!r}, "
            f"name={self.name!r}, "
            f"can_activate={self.can_activate!r}, "
            f"type={self.type!r})"
        )

    @property
    def id(self) -> str:
        """
        ID that identifies the extension.

        Returns
        -------
        str
            Extension ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, UserExtension):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def version(self) -> str:
        """
        Extension's version.

        Returns
        -------
        str
            Extension version string.
        """
        return self._data['version']

    @property
    def name(self) -> str:
        """
        Extension's name.

        Returns
        -------
        str
            Extension display name.
        """
        return self._data['name']

    @property
    def can_activate(self) -> bool:
        """
        Whether the extension is configured and can be activated.

        Returns
        -------
        bool
            ``True`` if ready to activate, otherwise ``False``.
        """
        return self._data['can_activate']

    @property
    def type(self) -> List[str]:
        """
        Extension types supported by this extension.

        Returns
        -------
        List[str]
            Supported activation types (``'component'``, ``'mobile'``,
            ``'overlay'``, ``'panel'``).
        """
        return self._data['type']

    def to_dict(self) -> UserExtensionDict:
        """
        Return a shallow copy of the underlying user extension dictionary.

        Returns
        -------
        UserExtensionDict
            Copy of the user extension data.
        """
        return self._data.copy()
