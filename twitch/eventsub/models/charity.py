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

from ...models.charity import CharityAmount
from ...models.users import User
from ...utils import parse_datetime

if TYPE_CHECKING:
    from datetime import datetime

    from ...types.api.charity import CharityAmountDict
    from ...types.eventsub.charity import (
        ChannelCharityCampaignDonateDict,
        ChannelCharityCampaignDonateKey,
        ChannelCharityCampaignProgressDict,
        ChannelCharityCampaignProgressKey,
        ChannelCharityCampaignStartDict,
        ChannelCharityCampaignStartKey,
        ChannelCharityCampaignStopDict,
        ChannelCharityCampaignStopKey,
    )

__all__ = (
    'ChannelCharityCampaignDonate',
    'ChannelCharityCampaignProgress',
    'ChannelCharityCampaignStart',
    'ChannelCharityCampaignStop',
)


class ChannelCharityCampaignDonate:
    """
    Event payload raised when a user donates to a broadcaster's charity campaign.

    Methods
    -------
    id
        ID that identifies the donation across campaigns.
    campaign_id
        ID that identifies the charity campaign.
    broadcaster
        Broadcaster running the charity campaign.
    user
        User that donated to the campaign.
    charity_name
        Charity's name.
    charity_description
        Description of the charity.
    charity_logo
        URL to an image of the charity's logo.
    charity_website
        URL to the charity's website, or an empty string.
    amount
        Monetary amount donated.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelCharityCampaignDonateDict) -> None:
        self._data: ChannelCharityCampaignDonateDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['campaign_id']) -> str: ...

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
    def __getitem__(self, key: Literal['charity_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['charity_description']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['charity_logo']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['charity_website']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['amount']) -> CharityAmountDict: ...

    def __getitem__(self, key: ChannelCharityCampaignDonateKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelCharityCampaignDonate(id={self.id!r}, "
            f"campaign_id={self.campaign_id!r}, "
            f"broadcaster={self.broadcaster!r}, "
            f"user={self.user!r}, "
            f"charity_name={self.charity_name!r}, "
            f"charity_description={self.charity_description!r}, "
            f"charity_logo={self.charity_logo!r}, "
            f"charity_website={self.charity_website!r}, "
            f"amount={self.amount!r})"
        )

    @property
    def id(self) -> str:
        """
        ID that identifies the donation.

        Returns
        -------
        str
            Donation ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ChannelCharityCampaignDonate):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def campaign_id(self) -> str:
        """
        ID that identifies the charity campaign.

        Returns
        -------
        str
            Charity campaign ID.
        """
        return self._data['campaign_id']

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster that is running the charity campaign.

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
        User that donated to the charity campaign.

        Returns
        -------
        User
            Donor identity.
        """
        return User(
            {
                'id': self._data['user_id'],
                'login': self._data['user_login'],
                'name': self._data['user_name'],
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
            Charity logo URL.
        """
        return self._data['charity_logo']

    @property
    def charity_website(self) -> str:
        """
        URL to the charity's website, or an empty string if unavailable.

        Returns
        -------
        str
            Charity website URL.
        """
        return self._data['charity_website']

    @property
    def amount(self) -> CharityAmount:
        """
        Monetary amount that the user donated.

        Returns
        -------
        CharityAmount
            Donation amount.
        """
        return CharityAmount(self._data['amount'])

    def to_dict(self) -> ChannelCharityCampaignDonateDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelCharityCampaignDonateDict
            Copy of the event data.
        """
        return self._data.copy()


class ChannelCharityCampaignProgress:
    """
    Event payload raised when progress is made towards a charity campaign's goal.

    Methods
    -------
    id
        ID that identifies the charity campaign.
    broadcaster
        Broadcaster running the charity campaign.
    charity_name
        Charity's name.
    charity_description
        Description of the charity.
    charity_logo
        URL to an image of the charity's logo.
    charity_website
        URL to the charity's website, or an empty string.
    current_amount
        Current amount of donations received by the campaign.
    target_amount
        Campaign's target fundraising goal.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelCharityCampaignProgressDict) -> None:
        self._data: ChannelCharityCampaignProgressDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_name']) -> str: ...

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

    def __getitem__(self, key: ChannelCharityCampaignProgressKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelCharityCampaignProgress(id={self.id!r}, "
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
        if not isinstance(other, ChannelCharityCampaignProgress):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster that is running the charity campaign.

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
            Charity logo URL.
        """
        return self._data['charity_logo']

    @property
    def charity_website(self) -> str:
        """
        URL to the charity's website, or an empty string if unavailable.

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
        Campaign's target fundraising goal.

        Returns
        -------
        CharityAmount
            Target goal amount (``value`` is ``0`` if no goal was set).
        """
        return CharityAmount(self._data['target_amount'])

    def to_dict(self) -> ChannelCharityCampaignProgressDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelCharityCampaignProgressDict
            Copy of the event data.
        """
        return self._data.copy()


class ChannelCharityCampaignStart:
    """
    Event payload raised when a broadcaster starts or resumes a charity campaign.

    Methods
    -------
    id
        ID that identifies the charity campaign.
    broadcaster
        Broadcaster running the charity campaign.
    charity_name
        Charity's name.
    charity_description
        Description of the charity.
    charity_logo
        URL to an image of the charity's logo.
    charity_website
        URL to the charity's website, or an empty string.
    current_amount
        Current amount of donations received by the campaign.
    target_amount
        Campaign's target fundraising goal.
    started_at
        UTC timestamp when the campaign was started or most recently resumed.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelCharityCampaignStartDict) -> None:
        self._data: ChannelCharityCampaignStartDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_name']) -> str: ...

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

    @overload
    def __getitem__(self, key: Literal['started_at']) -> str: ...

    def __getitem__(self, key: ChannelCharityCampaignStartKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelCharityCampaignStart(id={self.id!r}, "
            f"broadcaster={self.broadcaster!r}, "
            f"charity_name={self.charity_name!r}, "
            f"charity_description={self.charity_description!r}, "
            f"charity_logo={self.charity_logo!r}, "
            f"charity_website={self.charity_website!r}, "
            f"current_amount={self.current_amount!r}, "
            f"target_amount={self.target_amount!r}, "
            f"started_at={self.started_at!r})"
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
        if not isinstance(other, ChannelCharityCampaignStart):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster that is running the charity campaign.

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
            Charity logo URL.
        """
        return self._data['charity_logo']

    @property
    def charity_website(self) -> str:
        """
        URL to the charity's website, or an empty string if unavailable.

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
        Campaign's target fundraising goal.

        Returns
        -------
        CharityAmount
            Target goal amount (``value`` is ``0`` if no goal was set).
        """
        return CharityAmount(self._data['target_amount'])

    @property
    def started_at(self) -> datetime:
        """
        UTC timestamp when the campaign was started or most recently resumed.

        Returns
        -------
        datetime.datetime
            UTC-aware timestamp.
        """
        return parse_datetime(self._data['started_at'])

    def to_dict(self) -> ChannelCharityCampaignStartDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelCharityCampaignStartDict
            Copy of the event data.
        """
        return self._data.copy()


class ChannelCharityCampaignStop:
    """
    Event payload raised when a charity campaign stops.

    Methods
    -------
    id
        ID that identifies the charity campaign.
    broadcaster
        Broadcaster who ran the charity campaign.
    charity_name
        Charity's name.
    charity_description
        Description of the charity.
    charity_logo
        URL to an image of the charity's logo.
    charity_website
        URL to the charity's website, or an empty string.
    current_amount
        Amount of donations received as of when the campaign stopped.
    target_amount
        Campaign's target fundraising goal.
    stopped_at
        UTC timestamp when the campaign stopped.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ChannelCharityCampaignStopDict) -> None:
        self._data: ChannelCharityCampaignStopDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_user_name']) -> str: ...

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

    @overload
    def __getitem__(self, key: Literal['stopped_at']) -> str: ...

    def __getitem__(self, key: ChannelCharityCampaignStopKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ChannelCharityCampaignStop(id={self.id!r}, "
            f"broadcaster={self.broadcaster!r}, "
            f"charity_name={self.charity_name!r}, "
            f"charity_description={self.charity_description!r}, "
            f"charity_logo={self.charity_logo!r}, "
            f"charity_website={self.charity_website!r}, "
            f"current_amount={self.current_amount!r}, "
            f"target_amount={self.target_amount!r}, "
            f"stopped_at={self.stopped_at!r})"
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
        if not isinstance(other, ChannelCharityCampaignStop):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster that ran the charity campaign.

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
            Charity logo URL.
        """
        return self._data['charity_logo']

    @property
    def charity_website(self) -> str:
        """
        URL to the charity's website, or an empty string if unavailable.

        Returns
        -------
        str
            Charity website URL.
        """
        return self._data['charity_website']

    @property
    def current_amount(self) -> CharityAmount:
        """
        Amount of donations that the campaign received as of when it stopped.

        Returns
        -------
        CharityAmount
            Final donated amount.
        """
        return CharityAmount(self._data['current_amount'])

    @property
    def target_amount(self) -> CharityAmount:
        """
        Campaign's target fundraising goal.

        Returns
        -------
        CharityAmount
            Target goal amount (``value`` is ``0`` if no goal was set).
        """
        return CharityAmount(self._data['target_amount'])

    @property
    def stopped_at(self) -> datetime:
        """
        UTC timestamp when the campaign stopped.

        Returns
        -------
        datetime.datetime
            UTC-aware timestamp.
        """
        return parse_datetime(self._data['stopped_at'])

    def to_dict(self) -> ChannelCharityCampaignStopDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        ChannelCharityCampaignStopDict
            Copy of the event data.
        """
        return self._data.copy()
