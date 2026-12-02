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

from ...models.users import User
from ...utils import parse_datetime

if TYPE_CHECKING:
    from datetime import datetime

    from ...types.eventsub.channel_moderation import (
        ChannelBanDict,
        ChannelBanKey,
        ChannelModerateAutoModTermsDict,
        ChannelModerateAutoModTermsKey,
        ChannelModerateBanDict,
        ChannelModerateBanKey,
        ChannelModerateDeleteDict,
        ChannelModerateDeleteKey,
        ChannelModerateDict,
        ChannelModerateFollowersDict,
        ChannelModerateFollowersKey,
        ChannelModerateKey,
        ChannelModerateRaidDict,
        ChannelModerateRaidKey,
        ChannelModerateSlowDict,
        ChannelModerateSlowKey,
        ChannelModerateTimeoutDict,
        ChannelModerateTimeoutKey,
        ChannelModerateUnbanRequestDict,
        ChannelModerateUnbanRequestKey,
        ChannelModerateUserDict,
        ChannelModerateV2Dict,
        ChannelModerateV2Key,
        ChannelModerateWarnDict,
        ChannelModerateWarnKey,
        ChannelModeratorAddDict,
        ChannelModeratorAddKey,
        ChannelModeratorRemoveDict,
        ChannelModeratorRemoveKey,
        ChannelShieldModeBeginDict,
        ChannelShieldModeBeginKey,
        ChannelShieldModeEndDict,
        ChannelShieldModeEndKey,
        ChannelSuspiciousUserMessageCheermoteDict,
        ChannelSuspiciousUserMessageCheermoteKey,
        ChannelSuspiciousUserMessageContentDict,
        ChannelSuspiciousUserMessageContentKey,
        ChannelSuspiciousUserMessageDict,
        ChannelSuspiciousUserMessageEmoteDict,
        ChannelSuspiciousUserMessageEmoteKey,
        ChannelSuspiciousUserMessageFragmentDict,
        ChannelSuspiciousUserMessageFragmentKey,
        ChannelSuspiciousUserMessageKey,
        ChannelSuspiciousUserUpdateDict,
        ChannelSuspiciousUserUpdateKey,
        ChannelUnbanDict,
        ChannelUnbanKey,
        ChannelUnbanRequestCreateDict,
        ChannelUnbanRequestCreateKey,
        ChannelUnbanRequestResolveDict,
        ChannelUnbanRequestResolveKey,
        ChannelWarningAcknowledgeDict,
        ChannelWarningAcknowledgeKey,
        ChannelWarningSendDict,
        ChannelWarningSendKey,
    )

__all__ = (
    'ChannelBan',
    'ChannelModerate',
    'ChannelModerateAutoModTerms',
    'ChannelModerateBan',
    'ChannelModerateDelete',
    'ChannelModerateFollowers',
    'ChannelModerateRaid',
    'ChannelModerateSlow',
    'ChannelModerateTimeout',
    'ChannelModerateUnbanRequest',
    'ChannelModerateV2',
    'ChannelModerateWarn',
    'ChannelModeratorAdd',
    'ChannelModeratorRemove',
    'ChannelShieldModeBegin',
    'ChannelShieldModeEnd',
    'ChannelSuspiciousUserMessage',
    'ChannelSuspiciousUserMessageCheermote',
    'ChannelSuspiciousUserMessageContent',
    'ChannelSuspiciousUserMessageEmote',
    'ChannelSuspiciousUserMessageFragment',
    'ChannelSuspiciousUserUpdate',
    'ChannelUnban',
    'ChannelUnbanRequestCreate',
    'ChannelUnbanRequestResolve',
    'ChannelWarningAcknowledge',
    'ChannelWarningSend',
)





def _optional_mod_user(data: ChannelModerateUserDict | None) -> User | None:
    if data is None:
        return None
    return User(
        {
            'id': data['user_id'],
            'login': data['user_login'],
            'name': data['user_name'],
        }
    )


class ChannelBan:
    """
    Event payload raised when a viewer is timed out or banned from a channel.

    Methods
    -------
    user
        User who was banned or timed out.
    broadcaster
        Broadcaster whose channel the ban occurred in.
    moderator
        Moderator or broadcaster who issued the ban.
    reason
        Reason behind the ban, or an empty string if none was provided.
    banned_at
        UTC timestamp when the user was banned or put in a timeout.
    ends_at
        UTC timestamp when the timeout ends, or ``None`` for permanent bans.
    is_permanent
        Whether the ban is permanent.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelBanDict) -> None:
        self._data: ChannelBanDict = data

    @overload
    def __getitem__(self, key: Literal['user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['moderator_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['moderator_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['moderator_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['reason']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['banned_at']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['ends_at']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['is_permanent']) -> bool: ...

    def __getitem__(self, key: ChannelBanKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelBan(user={self.user!r}, "
            f"broadcaster={self.broadcaster!r}, "
            f"moderator={self.moderator!r}, "
            f"reason={self.reason!r}, "
            f"banned_at={self.banned_at!r}, "
            f"ends_at={self.ends_at!r}, "
            f"is_permanent={self.is_permanent!r})"
        )

    @property
    def user(self) -> User:
        """
        User who was banned or timed out on the specified channel.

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
    def broadcaster(self) -> User:
        """
        Broadcaster whose channel the ban occurred in.

        Returns
        -------
        User
            Broadcaster identity.
        """
        return User(
            {
                'id': self._data['broadcaster_user_id'],
                'login': self._data['broadcaster_user_login'],
                'name': self._data['broadcaster_user_name'],
            }
        )

    @property
    def moderator(self) -> User:
        """
        Issuer of the ban or timeout.

        Returns
        -------
        User
            Moderator identity.
        """
        return User(
            {
                'id': self._data['moderator_user_id'],
                'login': self._data['moderator_user_login'],
                'name': self._data['moderator_user_name'],
            }
        )

    @property
    def reason(self) -> str:
        """
        Reason behind the ban, or an empty string if none was given.

        Returns
        -------
        str
            Ban reason.
        """
        return self._data['reason']

    @property
    def banned_at(self) -> datetime:
        """
        UTC timestamp when the user was banned or put in a timeout.

        Returns
        -------
        datetime.datetime
            UTC-aware timestamp.
        """
        return parse_datetime(self._data['banned_at'])

    @property
    def ends_at(self) -> datetime | None:
        """
        UTC timestamp when the timeout ends, or ``None`` if permanent.

        Returns
        -------
        datetime.datetime | None
            UTC-aware expiration timestamp, or ``None`` if ``is_permanent`` is
            ``True``.
        """
        ends_at = self._data['ends_at']
        return parse_datetime(ends_at) if ends_at is not None else None

    @property
    def is_permanent(self) -> bool:
        """
        Whether the ban is permanent or a timeout.

        Returns
        -------
        bool
            ``True`` for a permanent ban; ``False`` for a timeout.
        """
        return self._data['is_permanent']

    def to_dict(self) -> ChannelBanDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelBanDict
            Copy of the event data.
        """
        return self._data.copy()


class ChannelModerateFollowers:
    """
    Metadata associated with the followers-only moderation command.

    Methods
    -------
    follow_duration_minutes
        Required follow duration in minutes to chat.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelModerateFollowersDict) -> None:
        self._data: ChannelModerateFollowersDict = data

    def __getitem__(self, key: ChannelModerateFollowersKey) -> int:
        return self._data[key]

    def __repr__(self) -> str:
        return f"ChannelModerateFollowers(follow_duration_minutes={self.follow_duration_minutes!r})"

    @property
    def follow_duration_minutes(self) -> int:
        """
        Length of time, in minutes, that followers must have followed to chat.

        Returns
        -------
        int
            Follow duration in minutes.
        """
        return self._data['follow_duration_minutes']

    def to_dict(self) -> ChannelModerateFollowersDict:
        """
        Return a shallow copy of the underlying followers metadata dictionary.

        Returns
        -------
        ChannelModerateFollowersDict
            Copy of the followers metadata.
        """
        return self._data.copy()


class ChannelModerateSlow:
    """
    Metadata associated with the slow-mode moderation command.

    Methods
    -------
    wait_time_seconds
        Seconds users must wait between sending messages.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelModerateSlowDict) -> None:
        self._data: ChannelModerateSlowDict = data

    def __getitem__(self, key: ChannelModerateSlowKey) -> int:
        return self._data[key]

    def __repr__(self) -> str:
        return f"ChannelModerateSlow(wait_time_seconds={self.wait_time_seconds!r})"

    @property
    def wait_time_seconds(self) -> int:
        """
        Amount of time, in seconds, that users need to wait between messages.

        Returns
        -------
        int
            Wait time in seconds.
        """
        return self._data['wait_time_seconds']

    def to_dict(self) -> ChannelModerateSlowDict:
        """
        Return a shallow copy of the underlying slow-mode metadata dictionary.

        Returns
        -------
        ChannelModerateSlowDict
            Copy of the slow-mode metadata.
        """
        return self._data.copy()


class ChannelModerateBan:
    """
    Metadata associated with a ban moderation action.

    Methods
    -------
    user
        User being banned.
    reason
        Reason given for the ban.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelModerateBanDict) -> None:
        self._data: ChannelModerateBanDict = data

    @overload
    def __getitem__(self, key: Literal['user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['reason']) -> str | None: ...

    def __getitem__(self, key: ChannelModerateBanKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return f"ChannelModerateBan(user={self.user!r}, reason={self.reason!r})"

    @property
    def user(self) -> User:
        """
        User being banned.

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
    def reason(self) -> str | None:
        """
        Reason given for the ban, or an empty string / ``None`` if omitted.

        Returns
        -------
        str | None
            Ban reason.
        """
        return self._data['reason']

    def to_dict(self) -> ChannelModerateBanDict:
        """
        Return a shallow copy of the underlying ban metadata dictionary.

        Returns
        -------
        ChannelModerateBanDict
            Copy of the ban metadata.
        """
        return self._data.copy()


class ChannelModerateTimeout:
    """
    Metadata associated with a timeout moderation action.

    Methods
    -------
    user
        User being timed out.
    reason
        Reason given for the timeout.
    expires_at
        UTC timestamp when the timeout ends.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelModerateTimeoutDict) -> None:
        self._data: ChannelModerateTimeoutDict = data

    @overload
    def __getitem__(self, key: Literal['user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['reason']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['expires_at']) -> str: ...

    def __getitem__(self, key: ChannelModerateTimeoutKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelModerateTimeout(user={self.user!r}, "
            f"reason={self.reason!r}, "
            f"expires_at={self.expires_at!r})"
        )

    @property
    def user(self) -> User:
        """
        User being timed out.

        Returns
        -------
        User
            Timed-out user identity.
        """
        return User(
            {
                'id': self._data['user_id'],
                'login': self._data['user_login'],
                'name': self._data['user_name'],
            }
        )

    @property
    def reason(self) -> str | None:
        """
        Reason given for the timeout, or an empty string / ``None`` if omitted.

        Returns
        -------
        str | None
            Timeout reason.
        """
        return self._data['reason']

    @property
    def expires_at(self) -> datetime:
        """
        UTC timestamp when the timeout ends.

        Returns
        -------
        datetime.datetime
            UTC-aware expiration timestamp.
        """
        return parse_datetime(self._data['expires_at'])

    def to_dict(self) -> ChannelModerateTimeoutDict:
        """
        Return a shallow copy of the underlying timeout metadata dictionary.

        Returns
        -------
        ChannelModerateTimeoutDict
            Copy of the timeout metadata.
        """
        return self._data.copy()


class ChannelModerateRaid:
    """
    Metadata associated with a raid moderation command.

    Methods
    -------
    user
        Channel being raided.
    viewer_count
        Number of viewers in the raid.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelModerateRaidDict) -> None:
        self._data: ChannelModerateRaidDict = data

    @overload
    def __getitem__(self, key: Literal['user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['viewer_count']) -> int: ...

    def __getitem__(self, key: ChannelModerateRaidKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return f"ChannelModerateRaid(user={self.user!r}, viewer_count={self.viewer_count!r})"

    @property
    def user(self) -> User:
        """
        User being raided.

        Returns
        -------
        User
            Target channel identity.
        """
        return User(
            {
                'id': self._data['user_id'],
                'login': self._data['user_login'],
                'name': self._data['user_name'],
            }
        )

    @property
    def viewer_count(self) -> int:
        """
        Viewer count for the raid.

        Returns
        -------
        int
            Viewer count.
        """
        return self._data['viewer_count']

    def to_dict(self) -> ChannelModerateRaidDict:
        """
        Return a shallow copy of the underlying raid metadata dictionary.

        Returns
        -------
        ChannelModerateRaidDict
            Copy of the raid metadata.
        """
        return self._data.copy()


class ChannelModerateDelete:
    """
    Metadata associated with a message deletion moderation action.

    Methods
    -------
    user
        User whose message was deleted.
    message_id
        ID of the deleted message.
    message_body
        Body text of the deleted message.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelModerateDeleteDict) -> None:
        self._data: ChannelModerateDeleteDict = data

    @overload
    def __getitem__(self, key: Literal['user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['message_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['message_body']) -> str: ...

    def __getitem__(self, key: ChannelModerateDeleteKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelModerateDelete(user={self.user!r}, "
            f"message_id={self.message_id!r}, "
            f"message_body={self.message_body!r})"
        )

    @property
    def user(self) -> User:
        """
        User whose message is being deleted.

        Returns
        -------
        User
            Message author identity.
        """
        return User(
            {
                'id': self._data['user_id'],
                'login': self._data['user_login'],
                'name': self._data['user_name'],
            }
        )

    @property
    def message_id(self) -> str:
        """
        ID of the message being deleted.

        Returns
        -------
        str
            Deleted message ID.
        """
        return self._data['message_id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ChannelModerateDelete):
            return NotImplemented
        return self.message_id == other.message_id

    def __hash__(self) -> int:
        return hash(self.message_id)

    @property
    def message_body(self) -> str:
        """
        Body of the message being deleted.

        Returns
        -------
        str
            Deleted message text.
        """
        return self._data['message_body']

    def to_dict(self) -> ChannelModerateDeleteDict:
        """
        Return a shallow copy of the underlying delete metadata dictionary.

        Returns
        -------
        ChannelModerateDeleteDict
            Copy of the delete metadata.
        """
        return self._data.copy()


class ChannelModerateAutoModTerms:
    """
    Metadata associated with AutoMod term list changes in a moderation event.

    Methods
    -------
    action
        Change applied (``'add'`` or ``'remove'``).
    list
        Target term list (``'blocked'`` or ``'permitted'``).
    terms
        Terms being added or removed.
    from_automod
        Whether the change resulted from an AutoMod message approve/deny action.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelModerateAutoModTermsDict) -> None:
        self._data: ChannelModerateAutoModTermsDict = data

    @overload
    def __getitem__(self, key: Literal['action']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['list']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['terms']) -> List[str]: ...

    @overload
    def __getitem__(self, key: Literal['from_automod']) -> bool: ...

    def __getitem__(self, key: ChannelModerateAutoModTermsKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelModerateAutoModTerms(action={self.action!r}, "
            f"list={self.list!r}, "
            f"terms={self.terms!r}, "
            f"from_automod={self.from_automod!r})"
        )

    @property
    def action(self) -> str:
        """
        Action applied to the terms list.

        Returns
        -------
        str
            Action (``'add'`` or ``'remove'``).
        """
        return self._data['action']

    @property
    def list(self) -> str:
        """
        AutoMod term list modified.

        Returns
        -------
        str
            List name (``'blocked'`` or ``'permitted'``).
        """
        return self._data['list']

    @property
    def terms(self) -> List[str]:
        """
        Terms being added or removed.

        Returns
        -------
        List[str]
            Modified terms.
        """
        return self._data['terms']

    @property
    def from_automod(self) -> bool:
        """
        Whether the terms were added due to an AutoMod message approve/deny action.

        Returns
        -------
        bool
            ``True`` if triggered by an AutoMod action; otherwise ``False``.
        """
        return self._data['from_automod']

    def to_dict(self) -> ChannelModerateAutoModTermsDict:
        """
        Return a shallow copy of the underlying AutoMod terms dictionary.

        Returns
        -------
        ChannelModerateAutoModTermsDict
            Copy of the AutoMod terms metadata.
        """
        return self._data.copy()


class ChannelModerateUnbanRequest:
    """
    Metadata associated with an unban request moderation decision.

    Methods
    -------
    is_approved
        Whether the unban request was approved.
    user
        Banned user who submitted the unban request.
    moderator_message
        Message included by the moderator explaining the decision.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelModerateUnbanRequestDict) -> None:
        self._data: ChannelModerateUnbanRequestDict = data

    @overload
    def __getitem__(self, key: Literal['is_approved']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['moderator_message']) -> str: ...

    def __getitem__(self, key: ChannelModerateUnbanRequestKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelModerateUnbanRequest(is_approved={self.is_approved!r}, "
            f"user={self.user!r}, "
            f"moderator_message={self.moderator_message!r})"
        )

    @property
    def is_approved(self) -> bool:
        """
        Whether the unban request was approved or denied.

        Returns
        -------
        bool
            ``True`` if approved; ``False`` if denied.
        """
        return self._data['is_approved']

    @property
    def user(self) -> User:
        """
        Banned user associated with the unban request.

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
    def moderator_message(self) -> str:
        """
        Message included by the moderator explaining their approval or denial.

        Returns
        -------
        str
            Moderator message.
        """
        return self._data['moderator_message']

    def to_dict(self) -> ChannelModerateUnbanRequestDict:
        """
        Return a shallow copy of the underlying unban request dictionary.

        Returns
        -------
        ChannelModerateUnbanRequestDict
            Copy of the unban request metadata.
        """
        return self._data.copy()


class ChannelModerateWarn:
    """
    Metadata associated with a chat warning moderation command.

    Methods
    -------
    user
        User being warned.
    reason
        Reason given for the warning, if any.
    chat_rules_cited
        Chat rules cited for the warning, if any.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelModerateWarnDict) -> None:
        self._data: ChannelModerateWarnDict = data

    @overload
    def __getitem__(self, key: Literal['user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['reason']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['chat_rules_cited']) -> List[str] | None: ...

    def __getitem__(self, key: ChannelModerateWarnKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelModerateWarn(user={self.user!r}, "
            f"reason={self.reason!r}, "
            f"chat_rules_cited={self.chat_rules_cited!r})"
        )

    @property
    def user(self) -> User:
        """
        User being warned.

        Returns
        -------
        User
            Warned user identity.
        """
        return User(
            {
                'id': self._data['user_id'],
                'login': self._data['user_login'],
                'name': self._data['user_name'],
            }
        )

    @property
    def reason(self) -> str | None:
        """
        Reason given for the warning, if provided.

        Returns
        -------
        str | None
            Warning reason, or ``None`` if omitted.
        """
        return self._data['reason']

    @property
    def chat_rules_cited(self) -> List[str] | None:
        """
        Chat rules cited for the warning, if any.

        Returns
        -------
        List[str] | None
            Cited chat rules, or ``None`` if none were cited.
        """
        return self._data['chat_rules_cited']

    def to_dict(self) -> ChannelModerateWarnDict:
        """
        Return a shallow copy of the underlying warn metadata dictionary.

        Returns
        -------
        ChannelModerateWarnDict
            Copy of the warn metadata.
        """
        return self._data.copy()


class ChannelModerate:
    """
    Event payload raised when a moderator performs a moderation action (v1).

    Methods
    -------
    broadcaster
        Broadcaster whose channel received the moderation action.
    source_broadcaster
        Channel where the action originally occurred in Shared Chat, if applicable.
    moderator
        User who performed the moderation action.
    action
        Moderation action performed.
    followers
        Followers-only metadata, if applicable.
    slow
        Slow-mode metadata, if applicable.
    vip
        User gaining VIP status, if applicable.
    unvip
        User losing VIP status, if applicable.
    mod
        User gaining moderator status, if applicable.
    unmod
        User losing moderator status, if applicable.
    ban
        Ban metadata, if applicable.
    unban
        User being unbanned, if applicable.
    timeout
        Timeout metadata, if applicable.
    untimeout
        User being untimed out, if applicable.
    raid
        Raid metadata, if applicable.
    unraid
        User no longer being raided, if applicable.
    delete
        Deleted message metadata, if applicable.
    automod_terms
        AutoMod terms change metadata, if applicable.
    unban_request
        Unban request resolution metadata, if applicable.
    shared_chat_ban
        Shared Chat ban metadata, if applicable.
    shared_chat_unban
        User unbanned in Shared Chat, if applicable.
    shared_chat_timeout
        Shared Chat timeout metadata, if applicable.
    shared_chat_untimeout
        User untimed out in Shared Chat, if applicable.
    shared_chat_delete
        Shared Chat deleted message metadata, if applicable.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelModerateDict) -> None:
        self._data: ChannelModerateDict = data

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['source_broadcaster_user_id']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['source_broadcaster_user_login']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['source_broadcaster_user_name']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['moderator_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['moderator_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['moderator_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['action']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['followers']) -> ChannelModerateFollowersDict | None: ...

    @overload
    def __getitem__(self, key: Literal['slow']) -> ChannelModerateSlowDict | None: ...

    @overload
    def __getitem__(self, key: Literal['vip']) -> ChannelModerateUserDict | None: ...

    @overload
    def __getitem__(self, key: Literal['unvip']) -> ChannelModerateUserDict | None: ...

    @overload
    def __getitem__(self, key: Literal['mod']) -> ChannelModerateUserDict | None: ...

    @overload
    def __getitem__(self, key: Literal['unmod']) -> ChannelModerateUserDict | None: ...

    @overload
    def __getitem__(self, key: Literal['ban']) -> ChannelModerateBanDict | None: ...

    @overload
    def __getitem__(self, key: Literal['unban']) -> ChannelModerateUserDict | None: ...

    @overload
    def __getitem__(self, key: Literal['timeout']) -> ChannelModerateTimeoutDict | None: ...

    @overload
    def __getitem__(self, key: Literal['untimeout']) -> ChannelModerateUserDict | None: ...

    @overload
    def __getitem__(self, key: Literal['raid']) -> ChannelModerateRaidDict | None: ...

    @overload
    def __getitem__(self, key: Literal['unraid']) -> ChannelModerateUserDict | None: ...

    @overload
    def __getitem__(self, key: Literal['delete']) -> ChannelModerateDeleteDict | None: ...

    @overload
    def __getitem__(self, key: Literal['automod_terms']) -> ChannelModerateAutoModTermsDict | None: ...

    @overload
    def __getitem__(self, key: Literal['unban_request']) -> ChannelModerateUnbanRequestDict | None: ...

    @overload
    def __getitem__(self, key: Literal['shared_chat_ban']) -> ChannelModerateBanDict | None: ...

    @overload
    def __getitem__(self, key: Literal['shared_chat_unban']) -> ChannelModerateUserDict | None: ...

    @overload
    def __getitem__(self, key: Literal['shared_chat_timeout']) -> ChannelModerateTimeoutDict | None: ...

    @overload
    def __getitem__(self, key: Literal['shared_chat_untimeout']) -> ChannelModerateUserDict | None: ...

    @overload
    def __getitem__(self, key: Literal['shared_chat_delete']) -> ChannelModerateDeleteDict | None: ...

    def __getitem__(self, key: ChannelModerateKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelModerate(broadcaster={self.broadcaster!r}, "
            f"source_broadcaster={self.source_broadcaster!r}, "
            f"moderator={self.moderator!r}, "
            f"action={self.action!r}, "
            f"followers={self.followers!r}, "
            f"slow={self.slow!r}, "
            f"vip={self.vip!r}, "
            f"unvip={self.unvip!r}, "
            f"mod={self.mod!r}, "
            f"unmod={self.unmod!r}, "
            f"ban={self.ban!r}, "
            f"unban={self.unban!r}, "
            f"timeout={self.timeout!r}, "
            f"untimeout={self.untimeout!r}, "
            f"raid={self.raid!r}, "
            f"unraid={self.unraid!r}, "
            f"delete={self.delete!r}, "
            f"automod_terms={self.automod_terms!r}, "
            f"unban_request={self.unban_request!r}, "
            f"shared_chat_ban={self.shared_chat_ban!r}, "
            f"shared_chat_unban={self.shared_chat_unban!r}, "
            f"shared_chat_timeout={self.shared_chat_timeout!r}, "
            f"shared_chat_untimeout={self.shared_chat_untimeout!r}, "
            f"shared_chat_delete={self.shared_chat_delete!r})"
        )

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster whose channel received the moderation action.

        Returns
        -------
        User
            Broadcaster identity.
        """
        return User(
            {
                'id': self._data['broadcaster_user_id'],
                'login': self._data['broadcaster_user_login'],
                'name': self._data['broadcaster_user_name'],
            }
        )

    @property
    def source_broadcaster(self) -> User:
        """
        Channel where the action originally occurred in Shared Chat, if applicable.

        Returns
        -------
        User
            Source broadcaster identity. Fields are empty strings when the
            action occurred in ``broadcaster``'s own channel.
        """
        return User(
            {
                'id': self._data.get('source_broadcaster_user_id', '') or '',
                'login': self._data.get('source_broadcaster_user_login', '') or '',
                'name': self._data.get('source_broadcaster_user_name', '') or '',
            }
        )

    @property
    def moderator(self) -> User:
        """
        User who performed the moderation action.

        Returns
        -------
        User
            Moderator identity.
        """
        return User(
            {
                'id': self._data['moderator_user_id'],
                'login': self._data['moderator_user_login'],
                'name': self._data['moderator_user_name'],
            }
        )

    @property
    def action(self) -> str:
        """
        Type of moderation action performed.

        Returns
        -------
        str
            Action name.
        """
        return self._data['action']

    @property
    def followers(self) -> ChannelModerateFollowers | None:
        """
        Metadata associated with the ``followers`` command.

        Returns
        -------
        ChannelModerateFollowers | None
            Followers metadata, or ``None``.
        """
        followers = self._data['followers']
        return ChannelModerateFollowers(followers) if followers is not None else None

    @property
    def slow(self) -> ChannelModerateSlow | None:
        """
        Metadata associated with the ``slow`` command.

        Returns
        -------
        ChannelModerateSlow | None
            Slow-mode metadata, or ``None``.
        """
        slow = self._data['slow']
        return ChannelModerateSlow(slow) if slow is not None else None

    @property
    def vip(self) -> User | None:
        """
        User gaining VIP status from the ``vip`` command.

        Returns
        -------
        User | None
            Target user identity, or ``None``.
        """
        return _optional_mod_user(self._data['vip'])

    @property
    def unvip(self) -> User | None:
        """
        User losing VIP status from the ``unvip`` command.

        Returns
        -------
        User | None
            Target user identity, or ``None``.
        """
        return _optional_mod_user(self._data['unvip'])

    @property
    def mod(self) -> User | None:
        """
        User gaining moderator status from the ``mod`` command.

        Returns
        -------
        User | None
            Target user identity, or ``None``.
        """
        return _optional_mod_user(self._data['mod'])

    @property
    def unmod(self) -> User | None:
        """
        User losing moderator status from the ``unmod`` command.

        Returns
        -------
        User | None
            Target user identity, or ``None``.
        """
        return _optional_mod_user(self._data['unmod'])

    @property
    def ban(self) -> ChannelModerateBan | None:
        """
        Metadata associated with the ``ban`` command.

        Returns
        -------
        ChannelModerateBan | None
            Ban metadata, or ``None``.
        """
        ban = self._data['ban']
        return ChannelModerateBan(ban) if ban is not None else None

    @property
    def unban(self) -> User | None:
        """
        User being unbanned from the ``unban`` command.

        Returns
        -------
        User | None
            Target user identity, or ``None``.
        """
        return _optional_mod_user(self._data['unban'])

    @property
    def timeout(self) -> ChannelModerateTimeout | None:
        """
        Metadata associated with the ``timeout`` command.

        Returns
        -------
        ChannelModerateTimeout | None
            Timeout metadata, or ``None``.
        """
        timeout = self._data['timeout']
        return ChannelModerateTimeout(timeout) if timeout is not None else None

    @property
    def untimeout(self) -> User | None:
        """
        User being untimed out from the ``untimeout`` command.

        Returns
        -------
        User | None
            Target user identity, or ``None``.
        """
        return _optional_mod_user(self._data['untimeout'])

    @property
    def raid(self) -> ChannelModerateRaid | None:
        """
        Metadata associated with the ``raid`` command.

        Returns
        -------
        ChannelModerateRaid | None
            Raid metadata, or ``None``.
        """
        raid = self._data['raid']
        return ChannelModerateRaid(raid) if raid is not None else None

    @property
    def unraid(self) -> User | None:
        """
        User no longer being raided from the ``unraid`` command.

        Returns
        -------
        User | None
            Target user identity, or ``None``.
        """
        return _optional_mod_user(self._data['unraid'])

    @property
    def delete(self) -> ChannelModerateDelete | None:
        """
        Metadata associated with the ``delete`` command.

        Returns
        -------
        ChannelModerateDelete | None
            Delete metadata, or ``None``.
        """
        delete = self._data['delete']
        return ChannelModerateDelete(delete) if delete is not None else None

    @property
    def automod_terms(self) -> ChannelModerateAutoModTerms | None:
        """
        Metadata associated with AutoMod term list changes.

        Returns
        -------
        ChannelModerateAutoModTerms | None
            AutoMod terms metadata, or ``None``.
        """
        terms = self._data['automod_terms']
        return ChannelModerateAutoModTerms(terms) if terms is not None else None

    @property
    def unban_request(self) -> ChannelModerateUnbanRequest | None:
        """
        Metadata associated with an unban request decision.

        Returns
        -------
        ChannelModerateUnbanRequest | None
            Unban request metadata, or ``None``.
        """
        req = self._data['unban_request']
        return ChannelModerateUnbanRequest(req) if req is not None else None

    @property
    def shared_chat_ban(self) -> ChannelModerateBan | None:
        """
        Information about a ``shared_chat_ban`` event in Shared Chat.

        Returns
        -------
        ChannelModerateBan | None
            Shared Chat ban metadata, or ``None``.
        """
        ban = self._data['shared_chat_ban']
        return ChannelModerateBan(ban) if ban is not None else None

    @property
    def shared_chat_unban(self) -> User | None:
        """
        User unbanned in a ``shared_chat_unban`` event in Shared Chat.

        Returns
        -------
        User | None
            Target user identity, or ``None``.
        """
        return _optional_mod_user(self._data['shared_chat_unban'])

    @property
    def shared_chat_timeout(self) -> ChannelModerateTimeout | None:
        """
        Information about a ``shared_chat_timeout`` event in Shared Chat.

        Returns
        -------
        ChannelModerateTimeout | None
            Shared Chat timeout metadata, or ``None``.
        """
        timeout = self._data['shared_chat_timeout']
        return ChannelModerateTimeout(timeout) if timeout is not None else None

    @property
    def shared_chat_untimeout(self) -> User | None:
        """
        User untimed out in a ``shared_chat_untimeout`` event in Shared Chat.

        Returns
        -------
        User | None
            Target user identity, or ``None``.
        """
        return _optional_mod_user(self._data['shared_chat_untimeout'])

    @property
    def shared_chat_delete(self) -> ChannelModerateDelete | None:
        """
        Information about a ``shared_chat_delete`` event in Shared Chat.

        Returns
        -------
        ChannelModerateDelete | None
            Shared Chat delete metadata, or ``None``.
        """
        delete = self._data['shared_chat_delete']
        return ChannelModerateDelete(delete) if delete is not None else None

    def to_dict(self) -> ChannelModerateDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelModerateDict
            Copy of the event data.
        """
        return self._data.copy()


class ChannelModerateV2:
    """
    Event payload raised when a moderator performs a moderation action (v2).

    Methods
    -------
    broadcaster
        Broadcaster whose channel received the moderation action.
    source_broadcaster
        Channel where the action originally occurred in Shared Chat, if applicable.
    moderator
        User who performed the moderation action.
    action
        Moderation action performed.
    followers
        Followers-only metadata, if applicable.
    slow
        Slow-mode metadata, if applicable.
    vip
        User gaining VIP status, if applicable.
    unvip
        User losing VIP status, if applicable.
    mod
        User gaining moderator status, if applicable.
    unmod
        User losing moderator status, if applicable.
    ban
        Ban metadata, if applicable.
    unban
        User being unbanned, if applicable.
    timeout
        Timeout metadata, if applicable.
    untimeout
        User being untimed out, if applicable.
    raid
        Raid metadata, if applicable.
    unraid
        User no longer being raided, if applicable.
    delete
        Deleted message metadata, if applicable.
    automod_terms
        AutoMod terms change metadata, if applicable.
    unban_request
        Unban request resolution metadata, if applicable.
    warn
        Chat warning metadata, if applicable.
    shared_chat_ban
        Shared Chat ban metadata, if applicable.
    shared_chat_unban
        User unbanned in Shared Chat, if applicable.
    shared_chat_timeout
        Shared Chat timeout metadata, if applicable.
    shared_chat_untimeout
        User untimed out in Shared Chat, if applicable.
    shared_chat_delete
        Shared Chat deleted message metadata, if applicable.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelModerateV2Dict) -> None:
        self._data: ChannelModerateV2Dict = data

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['source_broadcaster_user_id']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['source_broadcaster_user_login']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['source_broadcaster_user_name']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['moderator_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['moderator_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['moderator_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['action']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['followers']) -> ChannelModerateFollowersDict | None: ...

    @overload
    def __getitem__(self, key: Literal['slow']) -> ChannelModerateSlowDict | None: ...

    @overload
    def __getitem__(self, key: Literal['vip']) -> ChannelModerateUserDict | None: ...

    @overload
    def __getitem__(self, key: Literal['unvip']) -> ChannelModerateUserDict | None: ...

    @overload
    def __getitem__(self, key: Literal['mod']) -> ChannelModerateUserDict | None: ...

    @overload
    def __getitem__(self, key: Literal['unmod']) -> ChannelModerateUserDict | None: ...

    @overload
    def __getitem__(self, key: Literal['ban']) -> ChannelModerateBanDict | None: ...

    @overload
    def __getitem__(self, key: Literal['unban']) -> ChannelModerateUserDict | None: ...

    @overload
    def __getitem__(self, key: Literal['timeout']) -> ChannelModerateTimeoutDict | None: ...

    @overload
    def __getitem__(self, key: Literal['untimeout']) -> ChannelModerateUserDict | None: ...

    @overload
    def __getitem__(self, key: Literal['raid']) -> ChannelModerateRaidDict | None: ...

    @overload
    def __getitem__(self, key: Literal['unraid']) -> ChannelModerateUserDict | None: ...

    @overload
    def __getitem__(self, key: Literal['delete']) -> ChannelModerateDeleteDict | None: ...

    @overload
    def __getitem__(self, key: Literal['automod_terms']) -> ChannelModerateAutoModTermsDict | None: ...

    @overload
    def __getitem__(self, key: Literal['unban_request']) -> ChannelModerateUnbanRequestDict | None: ...

    @overload
    def __getitem__(self, key: Literal['warn']) -> ChannelModerateWarnDict | None: ...

    @overload
    def __getitem__(self, key: Literal['shared_chat_ban']) -> ChannelModerateBanDict | None: ...

    @overload
    def __getitem__(self, key: Literal['shared_chat_unban']) -> ChannelModerateUserDict | None: ...

    @overload
    def __getitem__(self, key: Literal['shared_chat_timeout']) -> ChannelModerateTimeoutDict | None: ...

    @overload
    def __getitem__(self, key: Literal['shared_chat_untimeout']) -> ChannelModerateUserDict | None: ...

    @overload
    def __getitem__(self, key: Literal['shared_chat_delete']) -> ChannelModerateDeleteDict | None: ...

    def __getitem__(self, key: ChannelModerateV2Key) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelModerateV2(broadcaster={self.broadcaster!r}, "
            f"source_broadcaster={self.source_broadcaster!r}, "
            f"moderator={self.moderator!r}, "
            f"action={self.action!r}, "
            f"followers={self.followers!r}, "
            f"slow={self.slow!r}, "
            f"vip={self.vip!r}, "
            f"unvip={self.unvip!r}, "
            f"mod={self.mod!r}, "
            f"unmod={self.unmod!r}, "
            f"ban={self.ban!r}, "
            f"unban={self.unban!r}, "
            f"timeout={self.timeout!r}, "
            f"untimeout={self.untimeout!r}, "
            f"raid={self.raid!r}, "
            f"unraid={self.unraid!r}, "
            f"delete={self.delete!r}, "
            f"automod_terms={self.automod_terms!r}, "
            f"unban_request={self.unban_request!r}, "
            f"warn={self.warn!r}, "
            f"shared_chat_ban={self.shared_chat_ban!r}, "
            f"shared_chat_unban={self.shared_chat_unban!r}, "
            f"shared_chat_timeout={self.shared_chat_timeout!r}, "
            f"shared_chat_untimeout={self.shared_chat_untimeout!r}, "
            f"shared_chat_delete={self.shared_chat_delete!r})"
        )

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster whose channel received the moderation action.

        Returns
        -------
        User
            Broadcaster identity.
        """
        return User(
            {
                'id': self._data['broadcaster_user_id'],
                'login': self._data['broadcaster_user_login'],
                'name': self._data['broadcaster_user_name'],
            }
        )

    @property
    def source_broadcaster(self) -> User:
        """
        Channel where the action originally occurred in Shared Chat, if applicable.

        Returns
        -------
        User
            Source broadcaster identity. Fields are empty strings when the
            action occurred in ``broadcaster``'s own channel.
        """
        return User(
            {
                'id': self._data.get('source_broadcaster_user_id', '') or '',
                'login': self._data.get('source_broadcaster_user_login', '') or '',
                'name': self._data.get('source_broadcaster_user_name', '') or '',
            }
        )

    @property
    def moderator(self) -> User:
        """
        User who performed the moderation action.

        Returns
        -------
        User
            Moderator identity.
        """
        return User(
            {
                'id': self._data['moderator_user_id'],
                'login': self._data['moderator_user_login'],
                'name': self._data['moderator_user_name'],
            }
        )

    @property
    def action(self) -> str:
        """
        Action performed.

        Returns
        -------
        str
            Action name.
        """
        return self._data['action']

    @property
    def followers(self) -> ChannelModerateFollowers | None:
        """
        Metadata associated with the ``followers`` command.

        Returns
        -------
        ChannelModerateFollowers | None
            Followers metadata, or ``None``.
        """
        followers = self._data['followers']
        return ChannelModerateFollowers(followers) if followers is not None else None

    @property
    def slow(self) -> ChannelModerateSlow | None:
        """
        Metadata associated with the ``slow`` command.

        Returns
        -------
        ChannelModerateSlow | None
            Slow-mode metadata, or ``None``.
        """
        slow = self._data['slow']
        return ChannelModerateSlow(slow) if slow is not None else None

    @property
    def vip(self) -> User | None:
        """
        User gaining VIP status from the ``vip`` command.

        Returns
        -------
        User | None
            Target user identity, or ``None``.
        """
        return _optional_mod_user(self._data['vip'])

    @property
    def unvip(self) -> User | None:
        """
        User losing VIP status from the ``unvip`` command.

        Returns
        -------
        User | None
            Target user identity, or ``None``.
        """
        return _optional_mod_user(self._data['unvip'])

    @property
    def mod(self) -> User | None:
        """
        User gaining moderator status from the ``mod`` command.

        Returns
        -------
        User | None
            Target user identity, or ``None``.
        """
        return _optional_mod_user(self._data['mod'])

    @property
    def unmod(self) -> User | None:
        """
        User losing moderator status from the ``unmod`` command.

        Returns
        -------
        User | None
            Target user identity, or ``None``.
        """
        return _optional_mod_user(self._data['unmod'])

    @property
    def ban(self) -> ChannelModerateBan | None:
        """
        Metadata associated with the ``ban`` command.

        Returns
        -------
        ChannelModerateBan | None
            Ban metadata, or ``None``.
        """
        ban = self._data['ban']
        return ChannelModerateBan(ban) if ban is not None else None

    @property
    def unban(self) -> User | None:
        """
        User being unbanned from the ``unban`` command.

        Returns
        -------
        User | None
            Target user identity, or ``None``.
        """
        return _optional_mod_user(self._data['unban'])

    @property
    def timeout(self) -> ChannelModerateTimeout | None:
        """
        Metadata associated with the ``timeout`` command.

        Returns
        -------
        ChannelModerateTimeout | None
            Timeout metadata, or ``None``.
        """
        timeout = self._data['timeout']
        return ChannelModerateTimeout(timeout) if timeout is not None else None

    @property
    def untimeout(self) -> User | None:
        """
        User being untimed out from the ``untimeout`` command.

        Returns
        -------
        User | None
            Target user identity, or ``None``.
        """
        return _optional_mod_user(self._data['untimeout'])

    @property
    def raid(self) -> ChannelModerateRaid | None:
        """
        Metadata associated with the ``raid`` command.

        Returns
        -------
        ChannelModerateRaid | None
            Raid metadata, or ``None``.
        """
        raid = self._data['raid']
        return ChannelModerateRaid(raid) if raid is not None else None

    @property
    def unraid(self) -> User | None:
        """
        User no longer being raided from the ``unraid`` command.

        Returns
        -------
        User | None
            Target user identity, or ``None``.
        """
        return _optional_mod_user(self._data['unraid'])

    @property
    def delete(self) -> ChannelModerateDelete | None:
        """
        Metadata associated with the ``delete`` command.

        Returns
        -------
        ChannelModerateDelete | None
            Delete metadata, or ``None``.
        """
        delete = self._data['delete']
        return ChannelModerateDelete(delete) if delete is not None else None

    @property
    def automod_terms(self) -> ChannelModerateAutoModTerms | None:
        """
        Metadata associated with AutoMod term list changes.

        Returns
        -------
        ChannelModerateAutoModTerms | None
            AutoMod terms metadata, or ``None``.
        """
        terms = self._data['automod_terms']
        return ChannelModerateAutoModTerms(terms) if terms is not None else None

    @property
    def unban_request(self) -> ChannelModerateUnbanRequest | None:
        """
        Metadata associated with an unban request decision.

        Returns
        -------
        ChannelModerateUnbanRequest | None
            Unban request metadata, or ``None``.
        """
        req = self._data['unban_request']
        return ChannelModerateUnbanRequest(req) if req is not None else None

    @property
    def warn(self) -> ChannelModerateWarn | None:
        """
        Metadata associated with the ``warn`` command.

        Returns
        -------
        ChannelModerateWarn | None
            Warn metadata, or ``None``.
        """
        warn = self._data['warn']
        return ChannelModerateWarn(warn) if warn is not None else None

    @property
    def shared_chat_ban(self) -> ChannelModerateBan | None:
        """
        Information about a ``shared_chat_ban`` event in Shared Chat.

        Returns
        -------
        ChannelModerateBan | None
            Shared Chat ban metadata, or ``None``.
        """
        ban = self._data['shared_chat_ban']
        return ChannelModerateBan(ban) if ban is not None else None

    @property
    def shared_chat_unban(self) -> User | None:
        """
        User unbanned in a ``shared_chat_unban`` event in Shared Chat.

        Returns
        -------
        User | None
            Target user identity, or ``None``.
        """
        return _optional_mod_user(self._data['shared_chat_unban'])

    @property
    def shared_chat_timeout(self) -> ChannelModerateTimeout | None:
        """
        Information about a ``shared_chat_timeout`` event in Shared Chat.

        Returns
        -------
        ChannelModerateTimeout | None
            Shared Chat timeout metadata, or ``None``.
        """
        timeout = self._data['shared_chat_timeout']
        return ChannelModerateTimeout(timeout) if timeout is not None else None

    @property
    def shared_chat_untimeout(self) -> User | None:
        """
        User untimed out in a ``shared_chat_untimeout`` event in Shared Chat.

        Returns
        -------
        User | None
            Target user identity, or ``None``.
        """
        return _optional_mod_user(self._data['shared_chat_untimeout'])

    @property
    def shared_chat_delete(self) -> ChannelModerateDelete | None:
        """
        Information about a ``shared_chat_delete`` event in Shared Chat.

        Returns
        -------
        ChannelModerateDelete | None
            Shared Chat delete metadata, or ``None``.
        """
        delete = self._data['shared_chat_delete']
        return ChannelModerateDelete(delete) if delete is not None else None

    def to_dict(self) -> ChannelModerateV2Dict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelModerateV2Dict
            Copy of the event data.
        """
        return self._data.copy()


class ChannelModeratorAdd:
    """
    Event payload raised when a user is given moderator privileges on a channel.

    Methods
    -------
    broadcaster
        Broadcaster whose channel gained the moderator.
    user
        New moderator user.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelModeratorAddDict) -> None:
        self._data: ChannelModeratorAddDict = data

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_name']) -> str: ...

    def __getitem__(self, key: ChannelModeratorAddKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return f"ChannelModeratorAdd(broadcaster={self.broadcaster!r}, user={self.user!r})"

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster whose channel gained the moderator.

        Returns
        -------
        User
            Broadcaster identity.
        """
        return User(
            {
                'id': self._data['broadcaster_user_id'],
                'login': self._data['broadcaster_user_login'],
                'name': self._data['broadcaster_user_name'],
            }
        )

    @property
    def user(self) -> User:
        """
        New moderator.

        Returns
        -------
        User
            Moderator user identity.
        """
        return User(
            {
                'id': self._data['user_id'],
                'login': self._data['user_login'],
                'name': self._data['user_name'],
            }
        )

    def to_dict(self) -> ChannelModeratorAddDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelModeratorAddDict
            Copy of the event data.
        """
        return self._data.copy()


class ChannelModeratorRemove:
    """
    Event payload raised when a user has moderator privileges removed.

    Methods
    -------
    broadcaster
        Broadcaster whose channel lost the moderator.
    user
        Removed moderator user.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelModeratorRemoveDict) -> None:
        self._data: ChannelModeratorRemoveDict = data

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_name']) -> str: ...

    def __getitem__(self, key: ChannelModeratorRemoveKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return f"ChannelModeratorRemove(broadcaster={self.broadcaster!r}, user={self.user!r})"

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster whose channel lost the moderator.

        Returns
        -------
        User
            Broadcaster identity.
        """
        return User(
            {
                'id': self._data['broadcaster_user_id'],
                'login': self._data['broadcaster_user_login'],
                'name': self._data['broadcaster_user_name'],
            }
        )

    @property
    def user(self) -> User:
        """
        Removed moderator.

        Returns
        -------
        User
            Former moderator user identity.
        """
        return User(
            {
                'id': self._data['user_id'],
                'login': self._data['user_login'],
                'name': self._data['user_name'],
            }
        )

    def to_dict(self) -> ChannelModeratorRemoveDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelModeratorRemoveDict
            Copy of the event data.
        """
        return self._data.copy()


class ChannelShieldModeBegin:
    """
    Event payload raised when Shield Mode is activated on a channel.

    Methods
    -------
    broadcaster
        Broadcaster whose Shield Mode status was activated.
    moderator
        Moderator or broadcaster who activated Shield Mode.
    started_at
        UTC timestamp when Shield Mode was activated.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelShieldModeBeginDict) -> None:
        self._data: ChannelShieldModeBeginDict = data

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['moderator_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['moderator_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['moderator_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['started_at']) -> str: ...

    def __getitem__(self, key: ChannelShieldModeBeginKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelShieldModeBegin(broadcaster={self.broadcaster!r}, "
            f"moderator={self.moderator!r}, "
            f"started_at={self.started_at!r})"
        )

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster whose Shield Mode status was updated.

        Returns
        -------
        User
            Broadcaster identity.
        """
        return User(
            {
                'id': self._data['broadcaster_user_id'],
                'login': self._data['broadcaster_user_login'],
                'name': self._data['broadcaster_user_name'],
            }
        )

    @property
    def moderator(self) -> User:
        """
        Moderator or broadcaster that activated Shield Mode.

        Returns
        -------
        User
            Moderator identity.
        """
        return User(
            {
                'id': self._data['moderator_user_id'],
                'login': self._data['moderator_user_login'],
                'name': self._data['moderator_user_name'],
            }
        )

    @property
    def started_at(self) -> datetime:
        """
        UTC timestamp when the moderator activated Shield Mode.

        Returns
        -------
        datetime.datetime
            UTC-aware timestamp.
        """
        return parse_datetime(self._data['started_at'])

    def to_dict(self) -> ChannelShieldModeBeginDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelShieldModeBeginDict
            Copy of the event data.
        """
        return self._data.copy()


class ChannelShieldModeEnd:
    """
    Event payload raised when Shield Mode is deactivated on a channel.

    Methods
    -------
    broadcaster
        Broadcaster whose Shield Mode status was deactivated.
    moderator
        Moderator or broadcaster who deactivated Shield Mode.
    ended_at
        UTC timestamp when Shield Mode was deactivated.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelShieldModeEndDict) -> None:
        self._data: ChannelShieldModeEndDict = data

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['moderator_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['moderator_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['moderator_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['ended_at']) -> str: ...

    def __getitem__(self, key: ChannelShieldModeEndKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelShieldModeEnd(broadcaster={self.broadcaster!r}, "
            f"moderator={self.moderator!r}, "
            f"ended_at={self.ended_at!r})"
        )

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster whose Shield Mode status was updated.

        Returns
        -------
        User
            Broadcaster identity.
        """
        return User(
            {
                'id': self._data['broadcaster_user_id'],
                'login': self._data['broadcaster_user_login'],
                'name': self._data['broadcaster_user_name'],
            }
        )

    @property
    def moderator(self) -> User:
        """
        Moderator or broadcaster that deactivated Shield Mode.

        Returns
        -------
        User
            Moderator identity.
        """
        return User(
            {
                'id': self._data['moderator_user_id'],
                'login': self._data['moderator_user_login'],
                'name': self._data['moderator_user_name'],
            }
        )

    @property
    def ended_at(self) -> datetime:
        """
        UTC timestamp when the moderator deactivated Shield Mode.

        Returns
        -------
        datetime.datetime
            UTC-aware timestamp.
        """
        return parse_datetime(self._data['ended_at'])

    def to_dict(self) -> ChannelShieldModeEndDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelShieldModeEndDict
            Copy of the event data.
        """
        return self._data.copy()


class ChannelSuspiciousUserMessageCheermote:
    """
    Cheermote metadata within a suspicious user's chat message fragment.

    Methods
    -------
    prefix
        Name portion of the Cheermote string.
    bits
        Amount of Bits cheered.
    tier
        Minimum number of Bits for the Cheermote tier reached.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelSuspiciousUserMessageCheermoteDict) -> None:
        self._data: ChannelSuspiciousUserMessageCheermoteDict = data

    @overload
    def __getitem__(self, key: Literal['prefix']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['bits']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['tier']) -> int: ...

    def __getitem__(self, key: ChannelSuspiciousUserMessageCheermoteKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelSuspiciousUserMessageCheermote(prefix={self.prefix!r}, "
            f"bits={self.bits!r}, "
            f"tier={self.tier!r})"
        )

    @property
    def prefix(self) -> str:
        """
        Name portion of the Cheermote string used in chat to cheer Bits.

        Returns
        -------
        str
            Cheermote prefix.
        """
        return self._data['prefix']

    @property
    def bits(self) -> int:
        """
        Amount of Bits cheered.

        Returns
        -------
        int
            Bits amount.
        """
        return self._data['bits']

    @property
    def tier(self) -> int:
        """
        Minimum number of Bits for the Cheermote tier that the cheer reached.

        Returns
        -------
        int
            Cheermote tier threshold.
        """
        return self._data['tier']

    def to_dict(self) -> ChannelSuspiciousUserMessageCheermoteDict:
        """
        Return a shallow copy of the underlying cheermote dictionary.

        Returns
        -------
        ChannelSuspiciousUserMessageCheermoteDict
            Copy of the cheermote data.
        """
        return self._data.copy()


class ChannelSuspiciousUserMessageEmote:
    """
    Emote metadata within a suspicious user's chat message fragment.

    Methods
    -------
    id
        ID that uniquely identifies the emote.
    emote_set_id
        ID that identifies the emote set the emote belongs to.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelSuspiciousUserMessageEmoteDict) -> None:
        self._data: ChannelSuspiciousUserMessageEmoteDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['emote_set_id']) -> str: ...

    def __getitem__(self, key: ChannelSuspiciousUserMessageEmoteKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelSuspiciousUserMessageEmote(id={self.id!r}, "
            f"emote_set_id={self.emote_set_id!r})"
        )

    @property
    def id(self) -> str:
        """
        ID that uniquely identifies this emote.

        Returns
        -------
        str
            Emote ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ChannelSuspiciousUserMessageEmote):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def emote_set_id(self) -> str:
        """
        ID that identifies the emote set that the emote belongs to.

        Returns
        -------
        str
            Emote set ID.
        """
        return self._data['emote_set_id']

    def to_dict(self) -> ChannelSuspiciousUserMessageEmoteDict:
        """
        Return a shallow copy of the underlying emote dictionary.

        Returns
        -------
        ChannelSuspiciousUserMessageEmoteDict
            Copy of the emote data.
        """
        return self._data.copy()


class ChannelSuspiciousUserMessageFragment:
    """
    Single fragment of a suspicious user's structured chat message.

    Methods
    -------
    type
        Fragment type (``'text'``, ``'cheermote'``, or ``'emote'``).
    text
        Message text in the fragment.
    cheermote
        Cheermote metadata if the fragment is a Cheermote.
    emote
        Emote metadata if the fragment is an emote.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelSuspiciousUserMessageFragmentDict) -> None:
        self._data: ChannelSuspiciousUserMessageFragmentDict = data

    @overload
    def __getitem__(self, key: Literal['type']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['text']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['cheermote']) -> ChannelSuspiciousUserMessageCheermoteDict | None: ...

    @overload
    def __getitem__(self, key: Literal['emote']) -> ChannelSuspiciousUserMessageEmoteDict | None: ...

    def __getitem__(self, key: ChannelSuspiciousUserMessageFragmentKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelSuspiciousUserMessageFragment(type={self.type!r}, "
            f"text={self.text!r}, "
            f"cheermote={self.cheermote!r}, "
            f"emote={self.emote!r})"
        )

    @property
    def type(self) -> str:
        """
        Type of message fragment.

        Returns
        -------
        str
            Fragment type (``'text'``, ``'cheermote'``, or ``'emote'``).
        """
        return self._data['type']

    @property
    def text(self) -> str:
        """
        Message text in the fragment.

        Returns
        -------
        str
            Fragment text.
        """
        return self._data['text']

    @property
    def cheermote(self) -> ChannelSuspiciousUserMessageCheermote | None:
        """
        Metadata pertaining to the Cheermote, if applicable.

        Returns
        -------
        ChannelSuspiciousUserMessageCheermote | None
            Cheermote metadata, or ``None`` if the fragment is not a Cheermote.
        """
        cheermote = self._data['cheermote']
        return ChannelSuspiciousUserMessageCheermote(cheermote) if cheermote is not None else None

    @property
    def emote(self) -> ChannelSuspiciousUserMessageEmote | None:
        """
        Metadata pertaining to the emote, if applicable.

        Returns
        -------
        ChannelSuspiciousUserMessageEmote | None
            Emote metadata, or ``None`` if the fragment is not an emote.
        """
        emote = self._data['emote']
        return ChannelSuspiciousUserMessageEmote(emote) if emote is not None else None

    def to_dict(self) -> ChannelSuspiciousUserMessageFragmentDict:
        """
        Return a shallow copy of the underlying fragment dictionary.

        Returns
        -------
        ChannelSuspiciousUserMessageFragmentDict
            Copy of the fragment data.
        """
        return self._data.copy()


class ChannelSuspiciousUserMessageContent:
    """
    Structured chat message sent by a suspicious user.

    Methods
    -------
    message_id
        UUID that identifies the message.
    text
        Chat message in plain text.
    fragments
        Ordered list of chat message fragments.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelSuspiciousUserMessageContentDict) -> None:
        self._data: ChannelSuspiciousUserMessageContentDict = data

    @overload
    def __getitem__(self, key: Literal['message_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['text']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['fragments']) -> List[ChannelSuspiciousUserMessageFragmentDict]: ...

    def __getitem__(self, key: ChannelSuspiciousUserMessageContentKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelSuspiciousUserMessageContent(message_id={self.message_id!r}, "
            f"text={self.text!r}, "
            f"fragments={self.fragments!r})"
        )

    @property
    def message_id(self) -> str:
        """
        UUID that identifies the message.

        Returns
        -------
        str
            Message UUID.
        """
        return self._data['message_id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ChannelSuspiciousUserMessageContent):
            return NotImplemented
        return self.message_id == other.message_id

    def __hash__(self) -> int:
        return hash(self.message_id)

    @property
    def text(self) -> str:
        """
        Chat message in plain text.

        Returns
        -------
        str
            Plain-text message.
        """
        return self._data['text']

    @property
    def fragments(self) -> List[ChannelSuspiciousUserMessageFragment]:
        """
        Ordered list of chat message fragments.

        Returns
        -------
        List[ChannelSuspiciousUserMessageFragment]
            Message fragments.
        """
        return [ChannelSuspiciousUserMessageFragment(f) for f in self._data['fragments']]

    def to_dict(self) -> ChannelSuspiciousUserMessageContentDict:
        """
        Return a shallow copy of the underlying message dictionary.

        Returns
        -------
        ChannelSuspiciousUserMessageContentDict
            Copy of the message data.
        """
        return self._data.copy()


class ChannelSuspiciousUserMessage:
    """
    Event payload raised when a suspicious user sends a chat message.

    Methods
    -------
    broadcaster
        Channel where the suspicious user sent the message.
    user
        Suspicious user who sent the message.
    low_trust_status
        Status set for the suspicious user (``'active_monitoring'`` or
        ``'restricted'``).
    shared_ban_channel_ids
        IDs of channels sharing ban info where the user is permanently banned.
    types
        Suspicious user types that apply to the user.
    ban_evasion_evaluation
        Ban evasion likelihood applied by Twitch.
    message
        Structured chat message.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelSuspiciousUserMessageDict) -> None:
        self._data: ChannelSuspiciousUserMessageDict = data

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['low_trust_status']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['shared_ban_channel_ids']) -> List[str] | None: ...

    @overload
    def __getitem__(self, key: Literal['types']) -> List[str]: ...

    @overload
    def __getitem__(self, key: Literal['ban_evasion_evaluation']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['message']) -> ChannelSuspiciousUserMessageContentDict: ...

    def __getitem__(self, key: ChannelSuspiciousUserMessageKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelSuspiciousUserMessage(broadcaster={self.broadcaster!r}, "
            f"user={self.user!r}, "
            f"low_trust_status={self.low_trust_status!r}, "
            f"shared_ban_channel_ids={self.shared_ban_channel_ids!r}, "
            f"types={self.types!r}, "
            f"ban_evasion_evaluation={self.ban_evasion_evaluation!r}, "
            f"message={self.message!r})"
        )

    @property
    def broadcaster(self) -> User:
        """
        Channel where the suspicious user sent the message.

        Returns
        -------
        User
            Broadcaster identity.
        """
        return User(
            {
                'id': self._data['broadcaster_user_id'],
                'login': self._data['broadcaster_user_login'],
                'name': self._data['broadcaster_user_name'],
            }
        )

    @property
    def user(self) -> User:
        """
        Suspicious user that sent the message.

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
    def low_trust_status(self) -> str:
        """
        Status set for the suspicious user.

        Returns
        -------
        str
            Low-trust status (``'active_monitoring'`` or ``'restricted'``).
        """
        return self._data['low_trust_status']

    @property
    def shared_ban_channel_ids(self) -> List[str] | None:
        """
        IDs of channels sharing ban info where the user is permanently banned.

        Returns
        -------
        List[str] | None
            Shared ban channel IDs, or ``None`` if not banned in any of those
            channels.
        """
        return self._data['shared_ban_channel_ids']

    @property
    def types(self) -> List[str]:
        """
        User types that apply to the suspicious user.

        Returns
        -------
        List[str]
            Suspicious user types (such as ``'manually_added'``,
            ``'ban_evader'``, or ``'banned_in_shared_channel'``).
        """
        return self._data['types']

    @property
    def ban_evasion_evaluation(self) -> str:
        """
        Ban evasion likelihood value applied to the user by Twitch.

        Returns
        -------
        str
            Evaluation value (``'possible'``, ``'likely'``, or ``'unknown'``).
        """
        return self._data['ban_evasion_evaluation']

    @property
    def message(self) -> ChannelSuspiciousUserMessageContent:
        """
        Structured chat message.

        Returns
        -------
        ChannelSuspiciousUserMessageContent
            Message content and fragments.
        """
        return ChannelSuspiciousUserMessageContent(self._data['message'])

    def to_dict(self) -> ChannelSuspiciousUserMessageDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelSuspiciousUserMessageDict
            Copy of the event data.
        """
        return self._data.copy()


class ChannelSuspiciousUserUpdate:
    """
    Event payload raised when a user's suspicious user status is manually updated.

    Methods
    -------
    broadcaster
        Channel where the suspicious user's treatment was updated.
    moderator
        Broadcaster or moderator who changed the status.
    user
        Suspicious user whose treatment was updated.
    low_trust_status
        Updated suspicious user status (``'active_monitoring'``,
        ``'restricted'``, or ``'no_treatment'``).
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelSuspiciousUserUpdateDict) -> None:
        self._data: ChannelSuspiciousUserUpdateDict = data

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['moderator_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['moderator_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['moderator_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['low_trust_status']) -> str: ...

    def __getitem__(self, key: ChannelSuspiciousUserUpdateKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelSuspiciousUserUpdate(broadcaster={self.broadcaster!r}, "
            f"moderator={self.moderator!r}, "
            f"user={self.user!r}, "
            f"low_trust_status={self.low_trust_status!r})"
        )

    @property
    def broadcaster(self) -> User:
        """
        Channel where the treatment for a suspicious user was updated.

        Returns
        -------
        User
            Broadcaster identity.
        """
        return User(
            {
                'id': self._data['broadcaster_user_id'],
                'login': self._data['broadcaster_user_login'],
                'name': self._data['broadcaster_user_name'],
            }
        )

    @property
    def moderator(self) -> User:
        """
        Broadcaster or moderator who changed the status.

        Returns
        -------
        User
            Moderator identity.
        """
        return User(
            {
                'id': self._data['moderator_user_id'],
                'login': self._data['moderator_user_login'],
                'name': self._data['moderator_user_name'],
            }
        )

    @property
    def user(self) -> User:
        """
        Suspicious user whose treatment was updated.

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
    def low_trust_status(self) -> str:
        """
        Suspicious user status set for the user.

        Returns
        -------
        str
            Low-trust status (``'active_monitoring'``, ``'restricted'``, or
            ``'no_treatment'``).
        """
        return self._data['low_trust_status']

    def to_dict(self) -> ChannelSuspiciousUserUpdateDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelSuspiciousUserUpdateDict
            Copy of the event data.
        """
        return self._data.copy()


class ChannelUnban:
    """
    Event payload raised when a viewer is unbanned or their timeout is removed.

    Methods
    -------
    user
        User who was unbanned.
    broadcaster
        Broadcaster whose channel the unban occurred in.
    moderator
        Issuer of the unban.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelUnbanDict) -> None:
        self._data: ChannelUnbanDict = data

    @overload
    def __getitem__(self, key: Literal['user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['moderator_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['moderator_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['moderator_user_name']) -> str: ...

    def __getitem__(self, key: ChannelUnbanKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelUnban(user={self.user!r}, "
            f"broadcaster={self.broadcaster!r}, "
            f"moderator={self.moderator!r})"
        )

    @property
    def user(self) -> User:
        """
        User who was unbanned on the specified channel.

        Returns
        -------
        User
            Unbanned user identity.
        """
        return User(
            {
                'id': self._data['user_id'],
                'login': self._data['user_login'],
                'name': self._data['user_name'],
            }
        )

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster whose channel the unban occurred in.

        Returns
        -------
        User
            Broadcaster identity.
        """
        return User(
            {
                'id': self._data['broadcaster_user_id'],
                'login': self._data['broadcaster_user_login'],
                'name': self._data['broadcaster_user_name'],
            }
        )

    @property
    def moderator(self) -> User:
        """
        Issuer of the unban.

        Returns
        -------
        User
            Moderator identity.
        """
        return User(
            {
                'id': self._data['moderator_user_id'],
                'login': self._data['moderator_user_login'],
                'name': self._data['moderator_user_name'],
            }
        )

    def to_dict(self) -> ChannelUnbanDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelUnbanDict
            Copy of the event data.
        """
        return self._data.copy()


class ChannelUnbanRequestCreate:
    """
    Event payload raised when a user creates an unban request.

    Methods
    -------
    id
        ID of the unban request.
    broadcaster
        Broadcaster for the channel the unban request was created for.
    user
        User requesting to be unbanned.
    text
        Message sent in the unban request.
    created_at
        UTC timestamp when the unban request was created.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelUnbanRequestCreateDict) -> None:
        self._data: ChannelUnbanRequestCreateDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['text']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['created_at']) -> str: ...

    def __getitem__(self, key: ChannelUnbanRequestCreateKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelUnbanRequestCreate(id={self.id!r}, "
            f"broadcaster={self.broadcaster!r}, "
            f"user={self.user!r}, "
            f"text={self.text!r}, "
            f"created_at={self.created_at!r})"
        )

    @property
    def id(self) -> str:
        """
        ID of the unban request.

        Returns
        -------
        str
            Unban request ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ChannelUnbanRequestCreate):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster for the channel the unban request was created for.

        Returns
        -------
        User
            Broadcaster identity.
        """
        return User(
            {
                'id': self._data['broadcaster_user_id'],
                'login': self._data['broadcaster_user_login'],
                'name': self._data['broadcaster_user_name'],
            }
        )

    @property
    def user(self) -> User:
        """
        User requesting to be unbanned.

        Returns
        -------
        User
            Requester identity.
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
        Message sent in the unban request, or an empty string if omitted.

        Returns
        -------
        str
            Request text.
        """
        return self._data['text']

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

    def to_dict(self) -> ChannelUnbanRequestCreateDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelUnbanRequestCreateDict
            Copy of the event data.
        """
        return self._data.copy()


class ChannelUnbanRequestResolve:
    """
    Event payload raised when an unban request is resolved.

    Methods
    -------
    id
        ID of the unban request.
    broadcaster
        Broadcaster for the channel the unban request was updated for.
    moderator
        Broadcaster or moderator who resolved the request, if applicable.
    user
        User who requested to be unbanned.
    resolution_text
        Text supplied when approving or denying the request, if applicable.
    status
        Resolution status (``'approved'``, ``'canceled'``, or ``'denied'``).
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelUnbanRequestResolveDict) -> None:
        self._data: ChannelUnbanRequestResolveDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['moderator_user_id']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['moderator_user_login']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['moderator_user_name']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['resolution_text']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['status']) -> str: ...

    def __getitem__(self, key: ChannelUnbanRequestResolveKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelUnbanRequestResolve(id={self.id!r}, "
            f"broadcaster={self.broadcaster!r}, "
            f"moderator={self.moderator!r}, "
            f"user={self.user!r}, "
            f"resolution_text={self.resolution_text!r}, "
            f"status={self.status!r})"
        )

    @property
    def id(self) -> str:
        """
        ID of the unban request.

        Returns
        -------
        str
            Unban request ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ChannelUnbanRequestResolve):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster for the channel the unban request was updated for.

        Returns
        -------
        User
            Broadcaster identity.
        """
        return User(
            {
                'id': self._data['broadcaster_user_id'],
                'login': self._data['broadcaster_user_login'],
                'name': self._data['broadcaster_user_name'],
            }
        )

    @property
    def moderator(self) -> User:
        """
        Broadcaster or moderator who approved or denied the request, if any.

        Returns
        -------
        User
            Moderator identity. Fields are empty strings when the user
            canceled or was automatically approved by being unbanned.
        """
        return User(
            {
                'id': self._data.get('moderator_user_id', '') or '',
                'login': self._data.get('moderator_user_login', '') or '',
                'name': self._data.get('moderator_user_name', '') or '',
            }
        )

    @property
    def user(self) -> User:
        """
        User that requested to be unbanned.

        Returns
        -------
        User
            Requester identity.
        """
        return User(
            {
                'id': self._data['user_id'],
                'login': self._data['user_login'],
                'name': self._data['user_name'],
            }
        )

    @property
    def resolution_text(self) -> str | None:
        """
        Text supplied when approving or denying the request, if applicable.

        Returns
        -------
        str | None
            Resolution text, or ``None`` if canceled or auto-approved.
        """
        return self._data['resolution_text']

    @property
    def status(self) -> str:
        """
        Request's resolution status.

        Returns
        -------
        str
            Status (``'approved'``, ``'canceled'``, or ``'denied'``).
        """
        return self._data['status']

    def to_dict(self) -> ChannelUnbanRequestResolveDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelUnbanRequestResolveDict
            Copy of the event data.
        """
        return self._data.copy()


class ChannelWarningAcknowledge:
    """
    Event payload raised when a user acknowledges a chat warning.

    Methods
    -------
    broadcaster
        Broadcaster whose chat issued the warning.
    user
        User who acknowledged the warning.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelWarningAcknowledgeDict) -> None:
        self._data: ChannelWarningAcknowledgeDict = data

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_name']) -> str: ...

    def __getitem__(self, key: ChannelWarningAcknowledgeKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return f"ChannelWarningAcknowledge(broadcaster={self.broadcaster!r}, user={self.user!r})"

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster whose chat the warning was acknowledged in.

        Returns
        -------
        User
            Broadcaster identity.
        """
        return User(
            {
                'id': self._data['broadcaster_user_id'],
                'login': self._data['broadcaster_user_login'],
                'name': self._data['broadcaster_user_name'],
            }
        )

    @property
    def user(self) -> User:
        """
        User that acknowledged their warning.

        Returns
        -------
        User
            Warned user identity.
        """
        return User(
            {
                'id': self._data['user_id'],
                'login': self._data['user_login'],
                'name': self._data['user_name'],
            }
        )

    def to_dict(self) -> ChannelWarningAcknowledgeDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelWarningAcknowledgeDict
            Copy of the event data.
        """
        return self._data.copy()


class ChannelWarningSend:
    """
    Event payload raised when a warning is sent to a user in chat.

    Methods
    -------
    broadcaster
        Broadcaster whose chat issued the warning.
    moderator
        Moderator or broadcaster who sent the warning.
    user
        User being warned.
    reason
        Reason given for the warning, if any.
    chat_rules_cited
        Chat rules cited for the warning, if any.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelWarningSendDict) -> None:
        self._data: ChannelWarningSendDict = data

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['moderator_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['moderator_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['moderator_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['reason']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['chat_rules_cited']) -> List[str] | None: ...

    def __getitem__(self, key: ChannelWarningSendKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelWarningSend(broadcaster={self.broadcaster!r}, "
            f"moderator={self.moderator!r}, "
            f"user={self.user!r}, "
            f"reason={self.reason!r}, "
            f"chat_rules_cited={self.chat_rules_cited!r})"
        )

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster whose chat issued the warning.

        Returns
        -------
        User
            Broadcaster identity.
        """
        return User(
            {
                'id': self._data['broadcaster_user_id'],
                'login': self._data['broadcaster_user_login'],
                'name': self._data['broadcaster_user_name'],
            }
        )

    @property
    def moderator(self) -> User:
        """
        Moderator or broadcaster who sent the warning.

        Returns
        -------
        User
            Moderator identity.
        """
        return User(
            {
                'id': self._data['moderator_user_id'],
                'login': self._data['moderator_user_login'],
                'name': self._data['moderator_user_name'],
            }
        )

    @property
    def user(self) -> User:
        """
        User being warned.

        Returns
        -------
        User
            Warned user identity.
        """
        return User(
            {
                'id': self._data['user_id'],
                'login': self._data['user_login'],
                'name': self._data['user_name'],
            }
        )

    @property
    def reason(self) -> str | None:
        """
        Reason given for the warning, if provided.

        Returns
        -------
        str | None
            Warning reason, or ``None`` if no custom reason was given.
        """
        return self._data['reason']

    @property
    def chat_rules_cited(self) -> List[str] | None:
        """
        Chat rules cited for the warning, if any.

        Returns
        -------
        List[str] | None
            Cited chat rules, or ``None`` if no rules were cited.
        """
        return self._data['chat_rules_cited']

    def to_dict(self) -> ChannelWarningSendDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelWarningSendDict
            Copy of the event data.
        """
        return self._data.copy()
