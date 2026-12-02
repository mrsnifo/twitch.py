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
from .users import User

if TYPE_CHECKING:
    from datetime import datetime
    from ..types.api.moderation import (
        AutoModSettingsDict,
        AutoModSettingsKey,
        AutoModStatusDict,
        AutoModStatusKey,
        BannedUserDict,
        BannedUserKey,
        BlockedTermDict,
        BlockedTermKey,
        ChannelModeratorDict,
        ChannelModeratorKey,
        ChannelVIPDict,
        ChannelVIPKey,
        ChatUserWarningDict,
        ChatUserWarningKey,
        ShieldModeStatusDict,
        ShieldModeStatusKey,
        SuspiciousChatUserDict,
        SuspiciousChatUserKey,
        UnbanRequestDict,
        UnbanRequestKey,
        UserBanDict,
        UserBanKey,
    )

__all__ = (
    'AutoModSettings',
    'AutoModStatus',
    'BannedUser',
    'BlockedTerm',
    'ChannelVIP',
    'ChatUserWarning',
    'Moderator',
    'ShieldModeStatus',
    'SuspiciousChatUser',
    'UnbanRequest',
    'UserBan',
)


class AutoModSettings:
    """
    AutoMod filtering levels configured for a broadcaster's chat room.

    Methods
    -------
    broadcaster_id
        Broadcaster's ID.
    moderator_id
        Moderator's ID.
    overall_level
        Default AutoMod level, or ``None`` if individual levels are customized
        or AutoMod is unconfigured.
    disability
        AutoMod level for discrimination against disability.
    aggression
        AutoMod level for hostility involving aggression.
    sexuality_sex_or_gender
        AutoMod level for discrimination based on sexuality, sex, or gender.
    misogyny
        AutoMod level for discrimination against women.
    bullying
        AutoMod level for hostility involving name calling or insults.
    swearing
        AutoMod level for profanity.
    race_ethnicity_or_religion
        AutoMod level for racial or religious discrimination.
    sex_based_terms
        AutoMod level for sexual content.
    """

    __slots__ = ('_data',)

    def __init__(self, data: AutoModSettingsDict) -> None:
        self._data: AutoModSettingsDict = data

    @overload
    def __getitem__(self, key: Literal['broadcaster_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['moderator_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['overall_level']) -> int | None: ...

    @overload
    def __getitem__(self, key: Literal['disability']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['aggression']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['sexuality_sex_or_gender']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['misogyny']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['bullying']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['swearing']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['race_ethnicity_or_religion']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['sex_based_terms']) -> int: ...

    def __getitem__(self, key: AutoModSettingsKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"AutoModSettings(broadcaster_id={self.broadcaster_id!r}, "
            f"moderator_id={self.moderator_id!r}, "
            f"overall_level={self.overall_level!r}, "
            f"disability={self.disability!r}, "
            f"aggression={self.aggression!r}, "
            f"sexuality_sex_or_gender={self.sexuality_sex_or_gender!r}, "
            f"misogyny={self.misogyny!r}, "
            f"bullying={self.bullying!r}, "
            f"swearing={self.swearing!r}, "
            f"race_ethnicity_or_religion={self.race_ethnicity_or_religion!r}, "
            f"sex_based_terms={self.sex_based_terms!r})"
        )

    @property
    def broadcaster_id(self) -> str:
        """
        Broadcaster's ID.

        Returns
        -------
        str
            Broadcaster user ID.
        """
        return self._data['broadcaster_id']

    @property
    def moderator_id(self) -> str:
        """
        Moderator's ID.

        Returns
        -------
        str
            Moderator user ID.
        """
        return self._data['moderator_id']

    @property
    def overall_level(self) -> int | None:
        """
        Default AutoMod level for the broadcaster.

        Returns
        -------
        int | None
            Overall AutoMod level (0-4), or ``None`` if individual settings do
            not match a default level or AutoMod is unconfigured.
        """
        return self._data['overall_level']

    @property
    def disability(self) -> int:
        """
        AutoMod level for discrimination against disability.

        Returns
        -------
        int
            Filtering level (0-4).
        """
        return self._data['disability']

    @property
    def aggression(self) -> int:
        """
        AutoMod level for hostility involving aggression.

        Returns
        -------
        int
            Filtering level (0-4).
        """
        return self._data['aggression']

    @property
    def sexuality_sex_or_gender(self) -> int:
        """
        AutoMod level for discrimination based on sexuality, sex, or gender.

        Returns
        -------
        int
            Filtering level (0-4).
        """
        return self._data['sexuality_sex_or_gender']

    @property
    def misogyny(self) -> int:
        """
        AutoMod level for discrimination against women.

        Returns
        -------
        int
            Filtering level (0-4).
        """
        return self._data['misogyny']

    @property
    def bullying(self) -> int:
        """
        AutoMod level for hostility involving name calling or insults.

        Returns
        -------
        int
            Filtering level (0-4).
        """
        return self._data['bullying']

    @property
    def swearing(self) -> int:
        """
        AutoMod level for profanity.

        Returns
        -------
        int
            Filtering level (0-4).
        """
        return self._data['swearing']

    @property
    def race_ethnicity_or_religion(self) -> int:
        """
        AutoMod level for racial or religious discrimination.

        Returns
        -------
        int
            Filtering level (0-4).
        """
        return self._data['race_ethnicity_or_religion']

    @property
    def sex_based_terms(self) -> int:
        """
        AutoMod level for sexual content.

        Returns
        -------
        int
            Filtering level (0-4).
        """
        return self._data['sex_based_terms']

    def to_dict(self) -> AutoModSettingsDict:
        """
        Return a shallow copy of the underlying AutoMod settings dictionary.

        Returns
        -------
        AutoModSettingsDict
            Copy of the AutoMod settings data.
        """
        return self._data.copy()


class BannedUser:
    """
    User who is banned or timed out in a broadcaster's channel.

    Methods
    -------
    user
        Banned or timed-out user.
    expires_at
        UTC timestamp when the timeout expires, or ``None`` if permanently banned.
    created_at
        UTC timestamp when the user was banned or timed out.
    reason
        Reason the user was banned or put in a timeout, if provided.
    moderator
        Moderator that placed the ban or timeout.
    """

    __slots__ = ('_data',)

    def __init__(self, data: BannedUserDict) -> None:
        self._data: BannedUserDict = data

    @overload
    def __getitem__(self, key: Literal['user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['expires_at']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['created_at']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['reason']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['moderator_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['moderator_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['moderator_name']) -> str: ...

    def __getitem__(self, key: BannedUserKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"BannedUser(user={self.user!r}, "
            f"expires_at={self.expires_at!r}, "
            f"created_at={self.created_at!r}, "
            f"reason={self.reason!r}, "
            f"moderator={self.moderator!r})"
        )

    @property
    def user(self) -> User:
        """
        Banned or timed-out user.

        Returns
        -------
        User
            Banned user identity.
        """
        return User(
            {
                'id': self._data['user_id'],
                'login': self._data['user_login'],
                'name': self._data['user_name'],
            }
        )

    @property
    def expires_at(self) -> datetime | None:
        """
        UTC timestamp when the timeout expires.

        Returns
        -------
        datetime.datetime | None
            UTC-aware expiration timestamp, or ``None`` if permanently banned.
        """
        expires_at = self._data['expires_at']
        return parse_datetime(expires_at) if expires_at else None

    @property
    def created_at(self) -> datetime:
        """
        UTC timestamp when the user was banned.

        Returns
        -------
        datetime.datetime
            UTC-aware ban creation timestamp.
        """
        return parse_datetime(self._data['created_at'])

    @property
    def reason(self) -> str:
        """
        Reason the user was banned or put in a timeout.

        Returns
        -------
        str
            Moderation reason, or an empty string if none was provided.
        """
        return self._data['reason']

    @property
    def moderator(self) -> User:
        """
        Moderator that banned the user or put them in a timeout.

        Returns
        -------
        User
            Moderator user identity.
        """
        return User(
            {
                'id': self._data['moderator_id'],
                'login': self._data['moderator_login'],
                'name': self._data['moderator_name'],
            }
        )

    def to_dict(self) -> BannedUserDict:
        """
        Return a shallow copy of the underlying banned user dictionary.

        Returns
        -------
        BannedUserDict
            Copy of the banned user data.
        """
        return self._data.copy()


class UserBan:
    """
    Ban or timeout placed on a user in a broadcaster's chat room.

    Methods
    -------
    broadcaster_id
        Broadcaster whose chat room the user was banned from.
    moderator_id
        Moderator that banned or timed out the user.
    user_id
        User that was banned or put in a timeout.
    created_at
        UTC timestamp when the ban or timeout was placed.
    end_time
        UTC timestamp when the timeout ends, or ``None`` for a permanent ban.
    """

    __slots__ = ('_data',)

    def __init__(self, data: UserBanDict) -> None:
        self._data: UserBanDict = data

    @overload
    def __getitem__(self, key: Literal['broadcaster_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['moderator_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['created_at']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['end_time']) -> str | None: ...

    def __getitem__(self, key: UserBanKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"UserBan(broadcaster_id={self.broadcaster_id!r}, "
            f"moderator_id={self.moderator_id!r}, "
            f"user_id={self.user_id!r}, "
            f"created_at={self.created_at!r}, "
            f"end_time={self.end_time!r})"
        )

    @property
    def broadcaster_id(self) -> str:
        """
        Broadcaster whose chat room the user was banned from chatting in.

        Returns
        -------
        str
            Broadcaster user ID.
        """
        return self._data['broadcaster_id']

    @property
    def moderator_id(self) -> str:
        """
        Moderator that banned or put the user in a timeout.

        Returns
        -------
        str
            Moderator user ID.
        """
        return self._data['moderator_id']

    @property
    def user_id(self) -> str:
        """
        User that was banned or put in a timeout.

        Returns
        -------
        str
            Target user ID.
        """
        return self._data['user_id']

    @property
    def created_at(self) -> datetime:
        """
        UTC timestamp when the ban or timeout was placed.

        Returns
        -------
        datetime.datetime
            UTC-aware creation timestamp.
        """
        return parse_datetime(self._data['created_at'])

    @property
    def end_time(self) -> datetime | None:
        """
        UTC timestamp when the timeout will end.

        Returns
        -------
        datetime.datetime | None
            UTC-aware timeout end timestamp, or ``None`` if the user was
            permanently banned.
        """
        end_time = self._data['end_time']
        return parse_datetime(end_time) if end_time else None

    def to_dict(self) -> UserBanDict:
        """
        Return a shallow copy of the underlying user ban dictionary.

        Returns
        -------
        UserBanDict
            Copy of the user ban data.
        """
        return self._data.copy()


class Moderator:
    """
    User with moderator permissions in a broadcaster's channel.

    Methods
    -------
    user
        Moderator's user identity.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelModeratorDict) -> None:
        self._data: ChannelModeratorDict = data

    @overload
    def __getitem__(self, key: Literal['user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_name']) -> str: ...

    def __getitem__(self, key: ChannelModeratorKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return f"Moderator(user={self.user!r})"

    @property
    def user(self) -> User:
        """
        Moderator's user identity.

        Returns
        -------
        User
            User identity of the moderator.
        """
        return User(
            {
                'id': self._data['user_id'],
                'login': self._data['user_login'],
                'name': self._data['user_name'],
            }
        )

    def to_dict(self) -> ChannelModeratorDict:
        """
        Return a shallow copy of the underlying moderator dictionary.

        Returns
        -------
        ChannelModeratorDict
            Copy of the moderator data.
        """
        return self._data.copy()


class ChannelVIP:
    """
    User with VIP status in a broadcaster's channel.

    Methods
    -------
    user
        VIP's user identity.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelVIPDict) -> None:
        self._data: ChannelVIPDict = data

    @overload
    def __getitem__(self, key: Literal['user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_name']) -> str: ...

    def __getitem__(self, key: ChannelVIPKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return f"ChannelVIP(user={self.user!r})"

    @property
    def user(self) -> User:
        """
        VIP's user identity.

        Returns
        -------
        User
            User identity of the VIP.
        """
        return User(
            {
                'id': self._data['user_id'],
                'login': self._data['user_login'],
                'name': self._data['user_name'],
            }
        )

    def to_dict(self) -> ChannelVIPDict:
        """
        Return a shallow copy of the underlying VIP dictionary.

        Returns
        -------
        ChannelVIPDict
            Copy of the VIP data.
        """
        return self._data.copy()


class BlockedTerm:
    """
    Word or phrase blocked from appearing in a broadcaster's chat room.

    Methods
    -------
    broadcaster_id
        Broadcaster that owns the list of blocked terms.
    moderator_id
        Moderator that blocked the word or phrase.
    id
        ID that identifies this blocked term.
    text
        Blocked word or phrase.
    created_at
        UTC timestamp when the term was blocked.
    updated_at
        UTC timestamp when the term was last updated.
    expires_at
        UTC timestamp when the block expires, or ``None`` if permanent.
    """

    __slots__ = ('_data',)

    def __init__(self, data: BlockedTermDict) -> None:
        self._data: BlockedTermDict = data

    @overload
    def __getitem__(self, key: Literal['broadcaster_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['moderator_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['text']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['created_at']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['updated_at']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['expires_at']) -> str | None: ...

    def __getitem__(self, key: BlockedTermKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"BlockedTerm(broadcaster_id={self.broadcaster_id!r}, "
            f"moderator_id={self.moderator_id!r}, "
            f"id={self.id!r}, "
            f"text={self.text!r}, "
            f"created_at={self.created_at!r}, "
            f"updated_at={self.updated_at!r}, "
            f"expires_at={self.expires_at!r})"
        )

    @property
    def broadcaster_id(self) -> str:
        """
        Broadcaster that owns the list of blocked terms.

        Returns
        -------
        str
            Broadcaster user ID.
        """
        return self._data['broadcaster_id']

    @property
    def moderator_id(self) -> str:
        """
        Moderator that blocked the word or phrase.

        Returns
        -------
        str
            Moderator user ID.
        """
        return self._data['moderator_id']

    @property
    def id(self) -> str:
        """
        ID that identifies this blocked term.

        Returns
        -------
        str
            Blocked term ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, BlockedTerm):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def text(self) -> str:
        """
        Blocked word or phrase.

        Returns
        -------
        str
            Blocked term text.
        """
        return self._data['text']

    @property
    def created_at(self) -> datetime:
        """
        UTC timestamp when the term was blocked.

        Returns
        -------
        datetime.datetime
            UTC-aware creation timestamp.
        """
        return parse_datetime(self._data['created_at'])

    @property
    def updated_at(self) -> datetime:
        """
        UTC timestamp when the term was last updated.

        Returns
        -------
        datetime.datetime
            UTC-aware last update timestamp.
        """
        return parse_datetime(self._data['updated_at'])

    @property
    def expires_at(self) -> datetime | None:
        """
        UTC timestamp when the blocked term expires.

        Returns
        -------
        datetime.datetime | None
            UTC-aware expiration timestamp, or ``None`` if added manually or
            permanently blocked by AutoMod.
        """
        expires_at = self._data['expires_at']
        return parse_datetime(expires_at) if expires_at else None

    def to_dict(self) -> BlockedTermDict:
        """
        Return a shallow copy of the underlying blocked term dictionary.

        Returns
        -------
        BlockedTermDict
            Copy of the blocked term data.
        """
        return self._data.copy()


class AutoModStatus:
    """
    AutoMod enforcement check result for a candidate chat message.

    Methods
    -------
    msg_id
        Caller-defined ID correlating the checked message.
    is_permitted
        Whether Twitch would approve the message for chat.
    """

    __slots__ = ('_data',)

    def __init__(self, data: AutoModStatusDict) -> None:
        self._data: AutoModStatusDict = data

    @overload
    def __getitem__(self, key: Literal['msg_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['is_permitted']) -> bool: ...

    def __getitem__(self, key: AutoModStatusKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return f"AutoModStatus(msg_id={self.msg_id!r}, is_permitted={self.is_permitted!r})"

    @property
    def msg_id(self) -> str:
        """
        Caller-defined ID correlating this message.

        Returns
        -------
        str
            Message ID.
        """
        return self._data['msg_id']

    @property
    def is_permitted(self) -> bool:
        """
        Whether Twitch would approve the message for chat.

        Returns
        -------
        bool
            ``True`` if approved; ``False`` if AutoMod would hold or block it.
        """
        return self._data['is_permitted']

    def to_dict(self) -> AutoModStatusDict:
        """
        Return a shallow copy of the underlying AutoMod status dictionary.

        Returns
        -------
        AutoModStatusDict
            Copy of the AutoMod status data.
        """
        return self._data.copy()


class ShieldModeStatus:
    """
    Broadcaster's Shield Mode activation status and last activation metadata.

    Methods
    -------
    is_active
        Whether Shield Mode is currently active.
    moderator
        Moderator that last activated Shield Mode, if ever activated.
    last_activated_at
        UTC timestamp when Shield Mode was last activated, if ever activated.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ShieldModeStatusDict) -> None:
        self._data: ShieldModeStatusDict = data

    @overload
    def __getitem__(self, key: Literal['is_active']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['moderator_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['moderator_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['moderator_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['last_activated_at']) -> str: ...

    def __getitem__(self, key: ShieldModeStatusKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ShieldModeStatus(is_active={self.is_active!r}, "
            f"moderator={self.moderator!r}, "
            f"last_activated_at={self.last_activated_at!r})"
        )

    @property
    def is_active(self) -> bool:
        """
        Whether Shield Mode is active.

        Returns
        -------
        bool
            ``True`` if Shield Mode is active; otherwise ``False``.
        """
        return self._data['is_active']

    @property
    def moderator(self) -> User | None:
        """
        Moderator that last activated Shield Mode.

        Returns
        -------
        User | None
            Moderator user identity, or ``None`` if never previously activated.
        """
        moderator_id = self._data['moderator_id']
        if not moderator_id:
            return None
        return User(
            {
                'id': moderator_id,
                'login': self._data['moderator_login'],
                'name': self._data['moderator_name'],
            }
        )

    @property
    def last_activated_at(self) -> datetime | None:
        """
        UTC timestamp when Shield Mode was last activated.

        Returns
        -------
        datetime.datetime | None
            UTC-aware activation timestamp, or ``None`` if Shield Mode has not
            been previously activated.
        """
        last_activated = self._data['last_activated_at']
        return parse_datetime(last_activated) if last_activated else None

    def to_dict(self) -> ShieldModeStatusDict:
        """
        Return a shallow copy of the underlying Shield Mode status dictionary.

        Returns
        -------
        ShieldModeStatusDict
            Copy of the Shield Mode status data.
        """
        return self._data.copy()


class SuspiciousChatUser:
    """
    Suspicious user status applied to or removed from a chatter in a channel.

    Methods
    -------
    user_id
        ID of the chatter.
    broadcaster_id
        Broadcaster ID of the channel.
    moderator_id
        ID of the moderator who last updated the status.
    updated_at
        UTC timestamp when the user's status was last updated.
    status
        Suspicious user status (``'ACTIVE_MONITORING'``, ``'RESTRICTED'``, or
        ``'NO_TREATMENT'``).
    types
        Suspicious user classifications associated with the chatter.
    """

    __slots__ = ('_data',)

    def __init__(self, data: SuspiciousChatUserDict) -> None:
        self._data: SuspiciousChatUserDict = data

    @overload
    def __getitem__(self, key: Literal['user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['moderator_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['updated_at']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['status']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['types']) -> List[str]: ...

    def __getitem__(self, key: SuspiciousChatUserKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"SuspiciousChatUser(user_id={self.user_id!r}, "
            f"broadcaster_id={self.broadcaster_id!r}, "
            f"moderator_id={self.moderator_id!r}, "
            f"updated_at={self.updated_at!r}, "
            f"status={self.status!r}, "
            f"types={self.types!r})"
        )

    @property
    def user_id(self) -> str:
        """
        ID of the chatter.

        Returns
        -------
        str
            Target user ID.
        """
        return self._data['user_id']

    @property
    def broadcaster_id(self) -> str:
        """
        Broadcaster ID indicating the channel where the status applies.

        Returns
        -------
        str
            Broadcaster user ID.
        """
        return self._data['broadcaster_id']

    @property
    def moderator_id(self) -> str:
        """
        ID of the moderator who last modified the status.

        Returns
        -------
        str
            Moderator user ID.
        """
        return self._data['moderator_id']

    @property
    def updated_at(self) -> datetime:
        """
        UTC timestamp when the user's suspicious status was last updated.

        Returns
        -------
        datetime.datetime
            UTC-aware last update timestamp.
        """
        return parse_datetime(self._data['updated_at'])

    @property
    def status(self) -> str:
        """
        Type of suspicious status.

        Returns
        -------
        str
            One of ``'ACTIVE_MONITORING'``, ``'RESTRICTED'``, or
            ``'NO_TREATMENT'``.
        """
        return self._data['status']

    @property
    def types(self) -> List[str]:
        """
        Suspicious user classifications associated with this user.

        Returns
        -------
        List[str]
            List of classification strings (such as ``'MANUALLY_ADDED'``,
            ``'DETECTED_BAN_EVADER'``, ``'DETECTED_SUS_CHATTER'``,
            ``'BANNED_IN_SHARED_CHANNEL'``, or ``'UNKNOWN_TYPE'``).
        """
        return self._data['types']

    def to_dict(self) -> SuspiciousChatUserDict:
        """
        Return a shallow copy of the underlying suspicious user dictionary.

        Returns
        -------
        SuspiciousChatUserDict
            Copy of the suspicious chat user data.
        """
        return self._data.copy()


class UnbanRequest:
    """
    Unban request submitted by a banned user for a broadcaster's channel.

    Methods
    -------
    id
        Unban request ID.
    broadcaster
        Broadcaster receiving the request.
    moderator
        Moderator who resolved or canceled the request, if resolved.
    user
        Requestor asking for an unban.
    text
        Text of the request from the requesting user.
    status
        Status of the request.
    created_at
        UTC timestamp when the unban request was created.
    resolved_at
        UTC timestamp when the request was approved or denied, if resolved.
    resolution_text
        Text supplied by the moderator who resolved the request.
    """

    __slots__ = ('_data',)

    def __init__(self, data: UnbanRequestDict) -> None:
        self._data: UnbanRequestDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['moderator_id']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['moderator_login']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['moderator_name']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['text']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['status']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['created_at']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['resolved_at']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['resolution_text']) -> str | None: ...

    def __getitem__(self, key: UnbanRequestKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"UnbanRequest(id={self.id!r}, "
            f"broadcaster={self.broadcaster!r}, "
            f"moderator={self.moderator!r}, "
            f"user={self.user!r}, "
            f"text={self.text!r}, "
            f"status={self.status!r}, "
            f"created_at={self.created_at!r}, "
            f"resolved_at={self.resolved_at!r}, "
            f"resolution_text={self.resolution_text!r})"
        )

    @property
    def id(self) -> str:
        """
        Unban request ID.

        Returns
        -------
        str
            Unique unban request ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, UnbanRequest):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster whose channel received the unban request.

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
    def moderator(self) -> User | None:
        """
        Moderator who approved or denied the request.

        Returns
        -------
        User | None
            Moderator user identity (or requestor if canceled), or ``None``
            while pending.
        """
        moderator_id = self._data['moderator_id']
        moderator_login = self._data['moderator_login']
        moderator_name = self._data['moderator_name']
        if moderator_id is None or moderator_login is None or moderator_name is None:
            return None
        return User(
            {
                'id': moderator_id,
                'login': moderator_login,
                'name': moderator_name,
            }
        )

    @property
    def user(self) -> User:
        """
        Requestor asking for an unban.

        Returns
        -------
        User
            Requestor user identity.
        """
        return User(
            {
                'id': self._data['user_id'],
                'login': self._data['user_login'],
                'name': self._data['user_name'],
            }
        )

    @property
    def text(self) -> str:
        """
        Text of the request from the requesting user.

        Returns
        -------
        str
            Unban request message.
        """
        return self._data['text']

    @property
    def status(self) -> str:
        """
        Status of the unban request.

        Returns
        -------
        str
            One of ``'pending'``, ``'approved'``, ``'denied'``,
            ``'acknowledged'``, or ``'canceled'``.
        """
        return self._data['status']

    @property
    def created_at(self) -> datetime:
        """
        UTC timestamp when the unban request was created.

        Returns
        -------
        datetime.datetime
            UTC-aware creation timestamp.
        """
        return parse_datetime(self._data['created_at'])

    @property
    def resolved_at(self) -> datetime | None:
        """
        UTC timestamp when a moderator or broadcaster resolved the request.

        Returns
        -------
        datetime.datetime | None
            UTC-aware resolution timestamp, or ``None`` if unresolved.
        """
        resolved_at = self._data['resolved_at']
        return parse_datetime(resolved_at) if resolved_at else None

    @property
    def resolution_text(self) -> str | None:
        """
        Text input by the resolver of the unban request.

        Returns
        -------
        str | None
            Resolution note, or ``None`` if unresolved.
        """
        return self._data['resolution_text']

    def to_dict(self) -> UnbanRequestDict:
        """
        Return a shallow copy of the underlying unban request dictionary.

        Returns
        -------
        UnbanRequestDict
            Copy of the unban request data.
        """
        return self._data.copy()


class ChatUserWarning:
    """
    Moderation warning issued to a user in a broadcaster's chat room.

    Methods
    -------
    broadcaster_id
        ID of the channel in which the warning takes effect.
    user_id
        ID of the warned user.
    moderator_id
        ID of the moderator who applied the warning.
    reason
        Reason provided for the warning.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChatUserWarningDict) -> None:
        self._data: ChatUserWarningDict = data

    @overload
    def __getitem__(self, key: Literal['broadcaster_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['moderator_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['reason']) -> str: ...

    def __getitem__(self, key: ChatUserWarningKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChatUserWarning(broadcaster_id={self.broadcaster_id!r}, "
            f"user_id={self.user_id!r}, "
            f"moderator_id={self.moderator_id!r}, "
            f"reason={self.reason!r})"
        )

    @property
    def broadcaster_id(self) -> str:
        """
        ID of the channel in which the warning takes effect.

        Returns
        -------
        str
            Broadcaster user ID.
        """
        return self._data['broadcaster_id']

    @property
    def user_id(self) -> str:
        """
        ID of the warned user.

        Returns
        -------
        str
            Warned user ID.
        """
        return self._data['user_id']

    @property
    def moderator_id(self) -> str:
        """
        ID of the user who applied the warning.

        Returns
        -------
        str
            Moderator user ID.
        """
        return self._data['moderator_id']

    @property
    def reason(self) -> str:
        """
        Reason provided for warning the user.

        Returns
        -------
        str
            Warning reason text.
        """
        return self._data['reason']

    def to_dict(self) -> ChatUserWarningDict:
        """
        Return a shallow copy of the underlying chat warning dictionary.

        Returns
        -------
        ChatUserWarningDict
            Copy of the chat user warning data.
        """
        return self._data.copy()
