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
    from ..types.api.charity import (
        CharityAmountDict,
        CharityAmountKey,
        CharityCampaignDict,
        CharityCampaignKey,
        CharityDonationDict,
        CharityDonationKey,
    )

__all__ = (
    'CharityAmount',
    'CharityCampaign',
    'CharityDonation',
)


class CharityAmount:
    """
    Monetary amount for a charity campaign goal, total, or donation.

    Methods
    -------
    value
        Monetary amount in the currency's minor unit.
    decimal_places
        Number of decimal places used by the currency.
    currency
        ISO-4217 three-letter currency code.
    """

    __slots__ = ('_data',)

    def __init__(self, data: CharityAmountDict) -> None:
        self._data: CharityAmountDict = data

    @overload
    def __getitem__(self, key: Literal['value']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['decimal_places']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['currency']) -> str: ...

    def __getitem__(self, key: CharityAmountKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"CharityAmount(value={self.value!r}, "
            f"decimal_places={self.decimal_places!r}, "
            f"currency={self.currency!r})"
        )

    @property
    def value(self) -> int:
        """
        Monetary amount in the currency's minor unit.

        Returns
        -------
        int
            Amount in minor units (for example, cents for USD).
        """
        return self._data['value']

    @property
    def decimal_places(self) -> int:
        """
        Number of decimal places used by the currency.

        Returns
        -------
        int
            Number of decimal places.
        """
        return self._data['decimal_places']

    @property
    def currency(self) -> str:
        """
        ISO-4217 three-letter currency code for ``value``.

        Returns
        -------
        str
            Three-letter currency code (for example, ``'USD'``).
        """
        return self._data['currency']

    def to_major_units(self) -> float:
        """
        Convert ``value`` from minor units to major currency units.

        Returns
        -------
        float
            Monetary amount in major units calculated as
            ``value / (10 ** decimal_places)``.
        """
        return self.value / (10 ** self.decimal_places)

    def to_dict(self) -> CharityAmountDict:
        """
        Return a shallow copy of the underlying charity amount dictionary.

        Returns
        -------
        CharityAmountDict
            Copy of the charity amount data.
        """
        return self._data.copy()


class CharityCampaign:
    """
    Active charity campaign run by a broadcaster.

    Methods
    -------
    id
        ID that identifies the charity campaign.
    broadcaster
        Broadcaster running the campaign.
    charity_name
        Name of the charity.
    charity_description
        Description of the charity.
    charity_logo
        URL to the charity's logo image.
    charity_website
        URL to the charity's website.
    current_amount
        Current amount of donations received by the campaign.
    target_amount
        Campaign's fundraising goal.
    """

    __slots__ = ('_data',)

    def __init__(self, data: CharityCampaignDict) -> None:
        self._data: CharityCampaignDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['charity_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['charity_description']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['charity_logo']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['charity_website']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['current_amount']) -> CharityAmountDict: ...

    @overload
    def __getitem__(self, key: Literal['target_amount']) -> CharityAmountDict: ...

    def __getitem__(self, key: CharityCampaignKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"CharityCampaign(id={self.id!r}, "
            f"broadcaster={self.broadcaster!r}, "
            f"charity_name={self.charity_name!r}, "
            f"charity_description={self.charity_description!r}, "
            f"charity_logo={self.charity_logo!r}, "
            f"charity_website={self.charity_website!r}, "
            f"current_amount={self.current_amount!r}, "
            f"target_amount={self.target_amount!r})"
        )

    @property
    def id(self) -> str:
        """
        ID that identifies the charity campaign.

        Returns
        -------
        str
            Charity campaign ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, CharityCampaign):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster running the campaign.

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
    def charity_name(self) -> str:
        """
        Charity's name.

        Returns
        -------
        str
            Charity name.
        """
        return self._data['charity_name']

    @property
    def charity_description(self) -> str:
        """
        Description of the charity.

        Returns
        -------
        str
            Charity description.
        """
        return self._data['charity_description']

    @property
    def charity_logo(self) -> str:
        """
        URL to an image of the charity's logo.

        Returns
        -------
        str
            URL of the 100x100 PNG logo image.
        """
        return self._data['charity_logo']

    @property
    def charity_website(self) -> str:
        """
        URL to the charity's website.

        Returns
        -------
        str
            Charity website URL.
        """
        return self._data['charity_website']

    @property
    def current_amount(self) -> CharityAmount:
        """
        Current amount of donations that the campaign has received.

        Returns
        -------
        CharityAmount
            Current donated amount.
        """
        return CharityAmount(self._data['current_amount'])

    @property
    def target_amount(self) -> CharityAmount:
        """
        Campaign's fundraising goal.

        Returns
        -------
        CharityAmount
            Target goal amount, with ``value`` set to ``0`` if no fundraising
            goal has been defined.
        """
        return CharityAmount(self._data['target_amount'])

    def to_dict(self) -> CharityCampaignDict:
        """
        Return a shallow copy of the underlying charity campaign dictionary.

        Returns
        -------
        CharityCampaignDict
            Copy of the charity campaign data.
        """
        return self._data.copy()


class CharityDonation:
    """
    Donation contributed by a user to a broadcaster's charity campaign.

    Methods
    -------
    id
        ID that uniquely identifies the donation across campaigns.
    campaign_id
        ID of the charity campaign the donation applies to.
    user
        User that contributed the donation.
    amount
        Amount of money that the user donated.
    """

    __slots__ = ('_data',)

    def __init__(self, data: CharityDonationDict) -> None:
        self._data: CharityDonationDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['campaign_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['amount']) -> CharityAmountDict: ...

    def __getitem__(self, key: CharityDonationKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"CharityDonation(id={self.id!r}, "
            f"campaign_id={self.campaign_id!r}, "
            f"user={self.user!r}, "
            f"amount={self.amount!r})"
        )

    @property
    def id(self) -> str:
        """
        ID that identifies the donation.

        Returns
        -------
        str
            Unique donation ID across campaigns.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, CharityDonation):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def campaign_id(self) -> str:
        """
        ID that identifies the charity campaign that the donation applies to.

        Returns
        -------
        str
            Charity campaign ID.
        """
        return self._data['campaign_id']

    @property
    def user(self) -> User:
        """
        User that donated money to the campaign.

        Returns
        -------
        User
            Donating user identity.
        """
        return User(
            {
                'id': self._data['user_id'],
                'login': self._data['user_login'],
                'name': self._data['user_name'],
            }
        )

    @property
    def amount(self) -> CharityAmount:
        """
        Amount of money that the user donated.

        Returns
        -------
        CharityAmount
            Donated monetary amount.
        """
        return CharityAmount(self._data['amount'])

    def to_dict(self) -> CharityDonationDict:
        """
        Return a shallow copy of the underlying charity donation dictionary.

        Returns
        -------
        CharityDonationDict
            Copy of the charity donation data.
        """
        return self._data.copy()
