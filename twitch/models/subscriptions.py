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

from .users import User

if TYPE_CHECKING:
    from ..types.api.subscriptions import (
        BroadcasterSubscriptionDict,
        BroadcasterSubscriptionKey,
        UserSubscriptionDict,
        UserSubscriptionKey,
    )

__all__ = (
    'BroadcasterSubscription',
    'UserSubscription',
)

_ANONYMOUS_GIFTER_ID = '274598607'


class BroadcasterSubscription:
    """
    User subscription to a broadcaster's channel.

    Methods
    -------
    broadcaster
        Broadcaster whose channel is subscribed to.
    gifter
        User who gifted the subscription, or ``None`` if not a gift.
    is_free_trial
        Whether the subscription is in a free trial.
    is_gift
        Whether the subscription is a gift subscription.
    plan_name
        Name of the subscription plan.
    tier
        Subscription tier identifier.
    user
        Subscribing user.
    """

    __slots__ = ('_data',)

    def __init__(self, data: BroadcasterSubscriptionDict) -> None:
        self._data: BroadcasterSubscriptionDict = data

    @overload
    def __getitem__(self, key: Literal['broadcaster_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['gifter_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['gifter_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['gifter_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['is_free_trial']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['is_gift']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['plan_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['tier']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_login']) -> str: ...

    def __getitem__(self, key: BroadcasterSubscriptionKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"BroadcasterSubscription(broadcaster={self.broadcaster!r}, "
            f"gifter={self.gifter!r}, "
            f"is_free_trial={self.is_free_trial!r}, "
            f"is_gift={self.is_gift!r}, "
            f"plan_name={self.plan_name!r}, "
            f"tier={self.tier!r}, "
            f"user={self.user!r})"
        )

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster whose channel is subscribed to.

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
    def gifter(self) -> User | None:
        """
        User that gifted the subscription.

        Returns
        -------
        User | None
            Gifter user identity, or ``None`` if ``is_gift`` is ``False``.
        """
        if not self._data['is_gift'] or not self._data['gifter_id']:
            return None
        return User(
            {
                'id': self._data['gifter_id'],
                'login': self._data['gifter_login'],
                'name': self._data['gifter_name'],
            }
        )

    @property
    def is_free_trial(self) -> bool:
        """
        Whether the subscription is in a free trial.

        Returns
        -------
        bool
            ``True`` while the subscription is in a free trial, otherwise ``False``.
        """
        return self._data['is_free_trial']

    @property
    def is_gift(self) -> bool:
        """
        Whether the subscription is a gift subscription.

        Returns
        -------
        bool
            ``True`` if the subscription was gifted, otherwise ``False``.
        """
        return self._data['is_gift']

    @property
    def plan_name(self) -> str:
        """
        Name of the subscription.

        Returns
        -------
        str
            Subscription plan name.
        """
        return self._data['plan_name']

    @property
    def tier(self) -> str:
        """
        Type of subscription tier.

        Returns
        -------
        str
            ``'1000'`` for Tier 1, ``'2000'`` for Tier 2, or ``'3000'`` for Tier 3.
        """
        return self._data['tier']

    @property
    def user(self) -> User:
        """
        Subscribing user.

        Returns
        -------
        User
            Subscriber user identity.
        """
        return User(
            {
                'id': self._data['user_id'],
                'login': self._data['user_login'],
                'name': self._data['user_name'],
            }
        )

    def is_anonymous_gift(self) -> bool:
        """
        Return whether this subscription was gifted anonymously.

        Returns
        -------
        bool
            ``True`` if ``is_gift`` is ``True`` and ``gifter_id`` matches Twitch's
            anonymous gifter account, otherwise ``False``.
        """
        return self._data['is_gift'] and self._data['gifter_id'] == _ANONYMOUS_GIFTER_ID

    def to_dict(self) -> BroadcasterSubscriptionDict:
        """
        Return a shallow copy of the underlying broadcaster subscription dictionary.

        Returns
        -------
        BroadcasterSubscriptionDict
            Copy of the broadcaster subscription data.
        """
        return self._data.copy()


class UserSubscription:
    """
    Subscription status of a user for a broadcaster's channel.

    Methods
    -------
    broadcaster
        Broadcaster whose channel the user is subscribed to.
    gifter
        User that gifted the subscription, if gifted.
    is_free_trial
        Whether the subscription is in a free trial.
    is_gift
        Whether the subscription is a gift subscription.
    tier
        Subscription tier identifier.
    """

    __slots__ = ('_data',)

    def __init__(self, data: UserSubscriptionDict) -> None:
        self._data: UserSubscriptionDict = data

    @overload
    def __getitem__(self, key: Literal['broadcaster_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['gifter_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['gifter_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['gifter_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['is_free_trial']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['is_gift']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['tier']) -> str: ...

    def __getitem__(self, key: UserSubscriptionKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"UserSubscription(broadcaster={self.broadcaster!r}, "
            f"gifter={self.gifter!r}, "
            f"is_free_trial={self.is_free_trial!r}, "
            f"is_gift={self.is_gift!r}, "
            f"tier={self.tier!r})"
        )

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster whose channel the user is subscribed to.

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
    def gifter(self) -> User | None:
        """
        User that gifted the subscription.

        Returns
        -------
        User | None
            Gifter user identity, or ``None`` when not a gift subscription.
        """
        if not self._data['is_gift']:
            return None
        gifter_id = self._data.get('gifter_id')
        gifter_login = self._data.get('gifter_login')
        gifter_name = self._data.get('gifter_name')
        if gifter_id is None or gifter_login is None or gifter_name is None:
            return None
        return User(
            {
                'id': gifter_id,
                'login': gifter_login,
                'name': gifter_name,
            }
        )

    @property
    def is_free_trial(self) -> bool:
        """
        Whether the subscription is in a free trial.

        Returns
        -------
        bool
            ``True`` while the subscription is in a free trial, otherwise ``False``.
        """
        return self._data['is_free_trial']

    @property
    def is_gift(self) -> bool:
        """
        Whether the subscription is a gift subscription.

        Returns
        -------
        bool
            ``True`` if the subscription was gifted, otherwise ``False``.
        """
        return self._data['is_gift']

    @property
    def tier(self) -> str:
        """
        Type of subscription tier.

        Returns
        -------
        str
            ``'1000'`` for Tier 1, ``'2000'`` for Tier 2, or ``'3000'`` for Tier 3.
        """
        return self._data['tier']

    def is_anonymous_gift(self) -> bool:
        """
        Return whether this subscription was gifted anonymously.

        Returns
        -------
        bool
            ``True`` if ``is_gift`` is ``True`` and ``gifter_id`` matches Twitch's
            anonymous gifter account, otherwise ``False``.
        """
        return self._data['is_gift'] and self._data.get('gifter_id') == _ANONYMOUS_GIFTER_ID

    def to_dict(self) -> UserSubscriptionDict:
        """
        Return a shallow copy of the underlying user subscription dictionary.

        Returns
        -------
        UserSubscriptionDict
            Copy of the user subscription data.
        """
        return self._data.copy()
