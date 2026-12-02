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

from typing import Literal, TypedDict

__all__ = (
    'CharityAmountDict',
    'CharityAmountKey',
    'CharityCampaignDict',
    'CharityCampaignKey',
    'CharityDonationDict',
    'CharityDonationKey',
)

CharityAmountKey = Literal[
    'value',
    'decimal_places',
    'currency',
]


class CharityAmountDict(TypedDict):
    value: int
    decimal_places: int
    currency: str


CharityCampaignKey = Literal[
    'id',
    'broadcaster_id',
    'broadcaster_login',
    'broadcaster_name',
    'charity_name',
    'charity_description',
    'charity_logo',
    'charity_website',
    'current_amount',
    'target_amount',
]


class CharityCampaignDict(TypedDict):
    id: str
    broadcaster_id: str
    broadcaster_login: str
    broadcaster_name: str
    charity_name: str
    charity_description: str
    charity_logo: str
    charity_website: str
    current_amount: CharityAmountDict
    target_amount: CharityAmountDict


CharityDonationKey = Literal[
    'id',
    'campaign_id',
    'user_id',
    'user_login',
    'user_name',
    'amount',
]


class CharityDonationDict(TypedDict):
    id: str
    campaign_id: str
    user_id: str
    user_login: str
    user_name: str
    amount: CharityAmountDict
