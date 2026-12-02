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

    from ...types.eventsub.automod import (
        AutoModBlockedTermDetailsDict,
        AutoModBlockedTermDetailsKey,
        AutoModBlockedTermDict,
        AutoModBlockedTermKey,
        AutoModBoundaryDict,
        AutoModBoundaryKey,
        AutoModDetailsDict,
        AutoModDetailsKey,
        AutoModMessageCheermoteDict,
        AutoModMessageCheermoteKey,
        AutoModMessageDict,
        AutoModMessageEmoteDict,
        AutoModMessageEmoteKey,
        AutoModMessageFragmentDict,
        AutoModMessageFragmentKey,
        AutoModMessageHoldDict,
        AutoModMessageHoldKey,
        AutoModMessageHoldV2Dict,
        AutoModMessageHoldV2Key,
        AutoModMessageKey,
        AutoModMessageUpdateDict,
        AutoModMessageUpdateKey,
        AutoModMessageUpdateV2Dict,
        AutoModMessageUpdateV2Key,
        AutoModSettingsUpdateDict,
        AutoModSettingsUpdateKey,
        AutoModTermsUpdateDict,
        AutoModTermsUpdateKey,
    )

__all__ = (
    'AutoModBlockedTerm',
    'AutoModBlockedTermDetails',
    'AutoModBoundary',
    'AutoModDetails',
    'AutoModMessage',
    'AutoModMessageCheermote',
    'AutoModMessageEmote',
    'AutoModMessageFragment',
    'AutoModMessageHold',
    'AutoModMessageHoldV2',
    'AutoModMessageUpdate',
    'AutoModMessageUpdateV2',
    'AutoModSettingsUpdate',
    'AutoModTermsUpdate',
)


class AutoModMessageEmote:
    """
    Emote metadata within an AutoMod message fragment.

    Methods
    -------
    id
        ID that uniquely identifies the emote.
    emote_set_id
        ID that identifies the emote set the emote belongs to.
    """

    __slots__ = ('_data',)

    def __init__(self, data: AutoModMessageEmoteDict) -> None:
        self._data: AutoModMessageEmoteDict = data

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['emote_set_id']) -> str: ...

    def __getitem__(self, key: AutoModMessageEmoteKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return f"AutoModMessageEmote(id={self.id!r}, emote_set_id={self.emote_set_id!r})"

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
        if not isinstance(other, AutoModMessageEmote):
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

    def to_dict(self) -> AutoModMessageEmoteDict:
        """
        Return a shallow copy of the underlying emote dictionary.

        Returns
        -------
        AutoModMessageEmoteDict
            Copy of the emote data.
        """
        return self._data.copy()


class AutoModMessageCheermote:
    """
    Cheermote metadata within an AutoMod message fragment.

    Methods
    -------
    prefix
        Lowercase name portion of the Cheermote string.
    bits
        Amount of Bits cheered.
    tier
        Minimum number of Bits for the Cheermote tier reached.
    """

    __slots__ = ('_data',)

    def __init__(self, data: AutoModMessageCheermoteDict) -> None:
        self._data: AutoModMessageCheermoteDict = data

    @overload
    def __getitem__(self, key: Literal['prefix']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['bits']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['tier']) -> int: ...

    def __getitem__(self, key: AutoModMessageCheermoteKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"AutoModMessageCheermote(prefix={self.prefix!r}, "
            f"bits={self.bits!r}, "
            f"tier={self.tier!r})"
        )

    @property
    def prefix(self) -> str:
        """
        Lowercase name portion of the Cheermote string used to cheer Bits.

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

    def to_dict(self) -> AutoModMessageCheermoteDict:
        """
        Return a shallow copy of the underlying cheermote dictionary.

        Returns
        -------
        AutoModMessageCheermoteDict
            Copy of the cheermote data.
        """
        return self._data.copy()


class AutoModMessageFragment:
    """
    Single fragment of an AutoMod-caught message.

    Methods
    -------
    type
        Fragment type (``'text'``, ``'emote'``, or ``'cheermote'``).
    text
        Message text within the fragment.
    emote
        Emote metadata if the fragment is an emote.
    cheermote
        Cheermote metadata if the fragment is a Cheermote.
    """

    __slots__ = ('_data',)

    def __init__(self, data: AutoModMessageFragmentDict) -> None:
        self._data: AutoModMessageFragmentDict = data

    @overload
    def __getitem__(self, key: Literal['type']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['text']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['emote']) -> AutoModMessageEmoteDict | None: ...

    @overload
    def __getitem__(self, key: Literal['cheermote']) -> AutoModMessageCheermoteDict | None: ...

    def __getitem__(self, key: AutoModMessageFragmentKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"AutoModMessageFragment(type={self.type!r}, "
            f"text={self.text!r}, "
            f"emote={self.emote!r}, "
            f"cheermote={self.cheermote!r})"
        )

    @property
    def type(self) -> str:
        """
        Type of fragment.

        Returns
        -------
        str
            Fragment type (``'text'``, ``'emote'``, or ``'cheermote'``).
        """
        return self._data['type']

    @property
    def text(self) -> str:
        """
        Message text within the fragment.

        Returns
        -------
        str
            Fragment text.
        """
        return self._data['text']

    @property
    def emote(self) -> AutoModMessageEmote | None:
        """
        Metadata pertaining to the emote, if applicable.

        Returns
        -------
        AutoModMessageEmote | None
            Emote metadata, or ``None`` if the fragment is not an emote.
        """
        emote = self._data['emote']
        return AutoModMessageEmote(emote) if emote is not None else None

    @property
    def cheermote(self) -> AutoModMessageCheermote | None:
        """
        Metadata pertaining to the Cheermote, if applicable.

        Returns
        -------
        AutoModMessageCheermote | None
            Cheermote metadata, or ``None`` if the fragment is not a Cheermote.
        """
        cheermote = self._data['cheermote']
        return AutoModMessageCheermote(cheermote) if cheermote is not None else None

    def to_dict(self) -> AutoModMessageFragmentDict:
        """
        Return a shallow copy of the underlying fragment dictionary.

        Returns
        -------
        AutoModMessageFragmentDict
            Copy of the fragment data.
        """
        return self._data.copy()


class AutoModMessage:
    """
    Body of a chat message caught by AutoMod.

    Methods
    -------
    text
        Full contents of the caught message.
    fragments
        Ordered list of text, emote, and Cheermote fragments.
    """

    __slots__ = ('_data',)

    def __init__(self, data: AutoModMessageDict) -> None:
        self._data: AutoModMessageDict = data

    @overload
    def __getitem__(self, key: Literal['text']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['fragments']) -> List[AutoModMessageFragmentDict]: ...

    def __getitem__(self, key: AutoModMessageKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return f"AutoModMessage(text={self.text!r}, fragments={self.fragments!r})"

    @property
    def text(self) -> str:
        """
        Contents of the message caught by AutoMod.

        Returns
        -------
        str
            Full message text.
        """
        return self._data['text']

    @property
    def fragments(self) -> List[AutoModMessageFragment]:
        """
        Message split into text, emote, and Cheermote fragments in order.

        Returns
        -------
        List[AutoModMessageFragment]
            Ordered message fragments.
        """
        return [AutoModMessageFragment(f) for f in self._data['fragments']]

    def to_dict(self) -> AutoModMessageDict:
        """
        Return a shallow copy of the underlying message dictionary.

        Returns
        -------
        AutoModMessageDict
            Copy of the message data.
        """
        return self._data.copy()


class AutoModBoundary:
    """
    Character bounds of the problem text in an AutoMod-caught message.

    Methods
    -------
    start_pos
        Zero-based Unicode code point index of the first character.
    end_pos
        Zero-based inclusive Unicode code point index of the last character.
    """

    __slots__ = ('_data',)

    def __init__(self, data: AutoModBoundaryDict) -> None:
        self._data: AutoModBoundaryDict = data

    @overload
    def __getitem__(self, key: Literal['start_pos']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['end_pos']) -> int: ...

    def __getitem__(self, key: AutoModBoundaryKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return f"AutoModBoundary(start_pos={self.start_pos!r}, end_pos={self.end_pos!r})"

    @property
    def start_pos(self) -> int:
        """
        Position of the first character of the problem text.

        Returns
        -------
        int
            Zero-based Unicode code point start index.
        """
        return self._data['start_pos']

    @property
    def end_pos(self) -> int:
        """
        Position of the last character of the problem text (inclusive).

        Returns
        -------
        int
            Zero-based inclusive Unicode code point end index.
        """
        return self._data['end_pos']

    def to_dict(self) -> AutoModBoundaryDict:
        """
        Return a shallow copy of the underlying boundary dictionary.

        Returns
        -------
        AutoModBoundaryDict
            Copy of the boundary data.
        """
        return self._data.copy()


class AutoModDetails:
    """
    Details of the AutoMod check that caught a message.

    Methods
    -------
    category
        AutoMod category of the caught message.
    level
        Severity level from ``1`` (most severe) to ``4``, or ``0`` if undetermined.
    boundaries
        Text boundaries that caused the message to be caught.
    """

    __slots__ = ('_data',)

    def __init__(self, data: AutoModDetailsDict) -> None:
        self._data: AutoModDetailsDict = data

    @overload
    def __getitem__(self, key: Literal['category']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['level']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['boundaries']) -> List[AutoModBoundaryDict]: ...

    def __getitem__(self, key: AutoModDetailsKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"AutoModDetails(category={self.category!r}, "
            f"level={self.level!r}, "
            f"boundaries={self.boundaries!r})"
        )

    @property
    def category(self) -> str:
        """
        AutoMod category of the caught message.

        Returns
        -------
        str
            Category name.
        """
        return self._data['category']

    @property
    def level(self) -> int:
        """
        Level of severity from ``1`` to ``4``, where ``1`` is the most severe.

        Returns
        -------
        int
            Severity level (1-4), or ``0`` if AutoMod could not determine the
            category.
        """
        return self._data['level']

    @property
    def boundaries(self) -> List[AutoModBoundary]:
        """
        Bounds of the text that caused the message to be caught.

        Returns
        -------
        List[AutoModBoundary]
            Text boundaries.
        """
        return [AutoModBoundary(b) for b in self._data['boundaries']]

    def to_dict(self) -> AutoModDetailsDict:
        """
        Return a shallow copy of the underlying AutoMod details dictionary.

        Returns
        -------
        AutoModDetailsDict
            Copy of the AutoMod details data.
        """
        return self._data.copy()


class AutoModBlockedTerm:
    """
    Blocked term or blocked link occurrence found in a held message.

    Methods
    -------
    term_id
        ID of the blocked term found.
    boundary
        Bounds of the text that caused the message to be caught.
    owner_broadcaster
        Broadcaster that owns the blocked term.
    """

    __slots__ = ('_data',)

    def __init__(self, data: AutoModBlockedTermDict) -> None:
        self._data: AutoModBlockedTermDict = data

    @overload
    def __getitem__(self, key: Literal['term_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['boundary']) -> AutoModBoundaryDict: ...

    @overload
    def __getitem__(self, key: Literal['owner_broadcaster_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['owner_broadcaster_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['owner_broadcaster_user_name']) -> str: ...

    def __getitem__(self, key: AutoModBlockedTermKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"AutoModBlockedTerm(term_id={self.term_id!r}, "
            f"boundary={self.boundary!r}, "
            f"owner_broadcaster={self.owner_broadcaster!r})"
        )

    @property
    def term_id(self) -> str:
        """
        ID of the blocked term found.

        Returns
        -------
        str
            Blocked term ID.
        """
        return self._data['term_id']

    @property
    def boundary(self) -> AutoModBoundary:
        """
        Bounds of the text that caused the message to be caught.

        Returns
        -------
        AutoModBoundary
            Text boundary.
        """
        return AutoModBoundary(self._data['boundary'])

    @property
    def owner_broadcaster(self) -> User:
        """
        Broadcaster that owns the blocked term.

        Returns
        -------
        User
            Owning broadcaster identity.
        """
        return User(
            {
                'id': self._data['owner_broadcaster_user_id'],
                'login': self._data['owner_broadcaster_user_login'],
                'name': self._data['owner_broadcaster_user_name'],
            }
        )

    def to_dict(self) -> AutoModBlockedTermDict:
        """
        Return a shallow copy of the underlying blocked term dictionary.

        Returns
        -------
        AutoModBlockedTermDict
            Copy of the blocked term data.
        """
        return self._data.copy()


class AutoModBlockedTermDetails:
    """
    Details of the blocked terms or blocked links that caught a message.

    Methods
    -------
    terms_found
        Blocked terms and blocked links found in the message.
    """

    __slots__ = ('_data',)

    def __init__(self, data: AutoModBlockedTermDetailsDict) -> None:
        self._data: AutoModBlockedTermDetailsDict = data

    def __getitem__(self, key: AutoModBlockedTermDetailsKey) -> List[AutoModBlockedTermDict]:
        return self._data[key]

    def __repr__(self) -> str:
        return f"AutoModBlockedTermDetails(terms_found={self.terms_found!r})"

    @property
    def terms_found(self) -> List[AutoModBlockedTerm]:
        """
        Blocked terms and blocked links found in the message, one entry per occurrence.

        Returns
        -------
        List[AutoModBlockedTerm]
            Matched blocked terms.
        """
        return [AutoModBlockedTerm(t) for t in self._data['terms_found']]

    def to_dict(self) -> AutoModBlockedTermDetailsDict:
        """
        Return a shallow copy of the underlying blocked term details dictionary.

        Returns
        -------
        AutoModBlockedTermDetailsDict
            Copy of the blocked term details data.
        """
        return self._data.copy()


class AutoModMessageHold:
    """
    Event payload raised when AutoMod holds a chatter's message for review (v1).

    Methods
    -------
    broadcaster
        Broadcaster whose channel received the message.
    user
        Chatter who sent the message.
    message_id
        ID of the message flagged by AutoMod.
    message
        Body of the held message.
    category
        AutoMod category that caused the hold.
    level
        Severity level from ``1`` to ``4``, or ``0`` if held for another reason.
    held_at
        UTC timestamp when Twitch received the chat message.
    """

    __slots__ = ('_data',)

    def __init__(self, data: AutoModMessageHoldDict) -> None:
        self._data: AutoModMessageHoldDict = data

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
    def __getitem__(self, key: Literal['message_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['message']) -> AutoModMessageDict: ...

    @overload
    def __getitem__(self, key: Literal['category']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['level']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['held_at']) -> str: ...

    def __getitem__(self, key: AutoModMessageHoldKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"AutoModMessageHold(broadcaster={self.broadcaster!r}, "
            f"user={self.user!r}, "
            f"message_id={self.message_id!r}, "
            f"message={self.message!r}, "
            f"category={self.category!r}, "
            f"level={self.level!r}, "
            f"held_at={self.held_at!r})"
        )

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster in whose channel the message was held.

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
        Chatter who sent the held message.

        Returns
        -------
        User
            Message sender identity.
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
        ID of the message that was flagged by AutoMod.

        Returns
        -------
        str
            Held message ID.
        """
        return self._data['message_id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, AutoModMessageHold):
            return NotImplemented
        return self.message_id == other.message_id

    def __hash__(self) -> int:
        return hash(self.message_id)

    @property
    def message(self) -> AutoModMessage:
        """
        Body of the held message.

        Returns
        -------
        AutoModMessage
            Message text and fragments.
        """
        return AutoModMessage(self._data['message'])

    @property
    def category(self) -> str:
        """
        AutoMod category that caused the hold.

        Returns
        -------
        str
            Category name.
        """
        return self._data['category']

    @property
    def level(self) -> int:
        """
        Level of severity from ``1`` to ``4``, where ``1`` is the most severe.

        Returns
        -------
        int
            Severity level (1-4), or ``0`` if held for another reason such as a
            public blocked term.
        """
        return self._data['level']

    @property
    def held_at(self) -> datetime:
        """
        UTC timestamp when Twitch received the chat message.

        Returns
        -------
        datetime.datetime
            UTC-aware timestamp.
        """
        return parse_datetime(self._data['held_at'])

    def to_dict(self) -> AutoModMessageHoldDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        AutoModMessageHoldDict
            Copy of the event data.
        """
        return self._data.copy()


class AutoModMessageHoldV2:
    """
    Event payload raised when AutoMod holds a chatter's message for review (v2).

    Methods
    -------
    broadcaster
        Broadcaster whose channel received the message.
    user
        Chatter who sent the message.
    message_id
        ID of the held message.
    message
        Body of the held message.
    held_at
        UTC timestamp when Twitch received the chat message.
    reason
        Reason the message was held (``'automod'``, ``'blocked_term'``,
        ``'blocked_link'``, or ``'unknown'``).
    automod
        AutoMod check details when ``reason`` is ``'automod'``.
    blocked_term
        Blocked term or link details when ``reason`` is ``'blocked_term'`` or
        ``'blocked_link'``.
    """

    __slots__ = ('_data',)

    def __init__(self, data: AutoModMessageHoldV2Dict) -> None:
        self._data: AutoModMessageHoldV2Dict = data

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
    def __getitem__(self, key: Literal['message_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['message']) -> AutoModMessageDict: ...

    @overload
    def __getitem__(self, key: Literal['held_at']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['reason']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['automod']) -> AutoModDetailsDict | None: ...

    @overload
    def __getitem__(self, key: Literal['blocked_term']) -> AutoModBlockedTermDetailsDict | None: ...

    def __getitem__(self, key: AutoModMessageHoldV2Key) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"AutoModMessageHoldV2(broadcaster={self.broadcaster!r}, "
            f"user={self.user!r}, "
            f"message_id={self.message_id!r}, "
            f"message={self.message!r}, "
            f"held_at={self.held_at!r}, "
            f"reason={self.reason!r}, "
            f"automod={self.automod!r}, "
            f"blocked_term={self.blocked_term!r})"
        )

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster in whose channel the message was held.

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
        Chatter who sent the held message.

        Returns
        -------
        User
            Message sender identity.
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
        ID of the held message.

        Returns
        -------
        str
            Held message ID.
        """
        return self._data['message_id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, AutoModMessageHoldV2):
            return NotImplemented
        return self.message_id == other.message_id

    def __hash__(self) -> int:
        return hash(self.message_id)

    @property
    def message(self) -> AutoModMessage:
        """
        Body of the held message.

        Returns
        -------
        AutoModMessage
            Message text and fragments.
        """
        return AutoModMessage(self._data['message'])

    @property
    def held_at(self) -> datetime:
        """
        UTC timestamp when Twitch received the chat message.

        Returns
        -------
        datetime.datetime
            UTC-aware timestamp.
        """
        return parse_datetime(self._data['held_at'])

    @property
    def reason(self) -> str:
        """
        Reason why the message was held.

        Returns
        -------
        str
            Hold reason (``'automod'``, ``'blocked_term'``, ``'blocked_link'``,
            or ``'unknown'``).
        """
        return self._data['reason']

    @property
    def automod(self) -> AutoModDetails | None:
        """
        Details of the AutoMod check that caught the message.

        Returns
        -------
        AutoModDetails | None
            AutoMod check details, or ``None`` unless ``reason`` is
            ``'automod'``.
        """
        automod = self._data['automod']
        return AutoModDetails(automod) if automod is not None else None

    @property
    def blocked_term(self) -> AutoModBlockedTermDetails | None:
        """
        Details of the blocked terms or blocked links that caught the message.

        Returns
        -------
        AutoModBlockedTermDetails | None
            Blocked term details, or ``None`` unless ``reason`` is
            ``'blocked_term'`` or ``'blocked_link'``.
        """
        blocked_term = self._data['blocked_term']
        return AutoModBlockedTermDetails(blocked_term) if blocked_term is not None else None

    def to_dict(self) -> AutoModMessageHoldV2Dict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        AutoModMessageHoldV2Dict
            Copy of the event data.
        """
        return self._data.copy()


class AutoModMessageUpdate:
    """
    Event payload raised when a held AutoMod message is approved or denied (v1).

    Methods
    -------
    broadcaster
        Broadcaster whose channel received the message.
    user
        Chatter who sent the message.
    moderator
        Broadcaster or moderator who approved or denied the message.
    message_id
        ID of the message flagged by AutoMod.
    message
        Body of the held message.
    category
        AutoMod category that caused the hold.
    level
        Severity level from ``1`` to ``4``, or ``0`` if held for another reason.
    status
        Moderation decision (``'approved'`` or ``'denied'``).
    held_at
        UTC timestamp when Twitch received the chat message.
    """

    __slots__ = ('_data',)

    def __init__(self, data: AutoModMessageUpdateDict) -> None:
        self._data: AutoModMessageUpdateDict = data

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
    def __getitem__(self, key: Literal['moderator_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['moderator_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['moderator_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['message_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['message']) -> AutoModMessageDict: ...

    @overload
    def __getitem__(self, key: Literal['category']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['level']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['status']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['held_at']) -> str: ...

    def __getitem__(self, key: AutoModMessageUpdateKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"AutoModMessageUpdate(broadcaster={self.broadcaster!r}, "
            f"user={self.user!r}, "
            f"moderator={self.moderator!r}, "
            f"message_id={self.message_id!r}, "
            f"message={self.message!r}, "
            f"category={self.category!r}, "
            f"level={self.level!r}, "
            f"status={self.status!r}, "
            f"held_at={self.held_at!r})"
        )

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster in whose channel the message was held.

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
        Chatter who sent the held message.

        Returns
        -------
        User
            Message sender identity.
        """
        return User(
            {
                'id': self._data['user_id'],
                'login': self._data['user_login'],
                'name': self._data['user_name'],
            }
        )

    @property
    def moderator(self) -> User:
        """
        User who approved or denied the message.

        Returns
        -------
        User
            Moderator or broadcaster identity.
        """
        return User(
            {
                'id': self._data['moderator_user_id'],
                'login': self._data['moderator_user_login'],
                'name': self._data['moderator_user_name'],
            }
        )

    @property
    def message_id(self) -> str:
        """
        ID of the message that was flagged by AutoMod.

        Returns
        -------
        str
            Held message ID.
        """
        return self._data['message_id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, AutoModMessageUpdate):
            return NotImplemented
        return self.message_id == other.message_id

    def __hash__(self) -> int:
        return hash(self.message_id)

    @property
    def message(self) -> AutoModMessage:
        """
        Body of the held message.

        Returns
        -------
        AutoModMessage
            Message text and fragments.
        """
        return AutoModMessage(self._data['message'])

    @property
    def category(self) -> str:
        """
        AutoMod category that caused the hold.

        Returns
        -------
        str
            Category name.
        """
        return self._data['category']

    @property
    def level(self) -> int:
        """
        Level of severity from ``1`` to ``4``, where ``1`` is the most severe.

        Returns
        -------
        int
            Severity level (1-4), or ``0`` if held for another reason such as a
            public blocked term.
        """
        return self._data['level']

    @property
    def status(self) -> str:
        """
        Moderation status of the message.

        Returns
        -------
        str
            Decision status (``'approved'`` or ``'denied'``).
        """
        return self._data['status']

    @property
    def held_at(self) -> datetime:
        """
        UTC timestamp when Twitch received the chat message.

        Returns
        -------
        datetime.datetime
            UTC-aware timestamp.
        """
        return parse_datetime(self._data['held_at'])

    def to_dict(self) -> AutoModMessageUpdateDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        AutoModMessageUpdateDict
            Copy of the event data.
        """
        return self._data.copy()


class AutoModMessageUpdateV2:
    """
    Event payload raised when a held AutoMod message is approved or denied (v2).

    Methods
    -------
    broadcaster
        Broadcaster whose channel received the message.
    user
        Chatter who sent the message.
    moderator
        Broadcaster or moderator who approved or denied the message.
    message_id
        ID of the message flagged by AutoMod.
    message
        Body of the held message.
    status
        Moderation decision (``'approved'`` or ``'denied'``).
    held_at
        UTC timestamp when Twitch received the chat message.
    reason
        Reason the message was caught (``'automod'``, ``'blocked_term'``,
        ``'blocked_link'``, or ``'unknown'``).
    automod
        AutoMod check details when ``reason`` is ``'automod'``.
    blocked_term
        Blocked term or link details when ``reason`` is ``'blocked_term'`` or
        ``'blocked_link'``.
    """

    __slots__ = ('_data',)

    def __init__(self, data: AutoModMessageUpdateV2Dict) -> None:
        self._data: AutoModMessageUpdateV2Dict = data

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
    def __getitem__(self, key: Literal['moderator_user_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['moderator_user_login']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['moderator_user_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['message_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['message']) -> AutoModMessageDict: ...

    @overload
    def __getitem__(self, key: Literal['status']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['held_at']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['reason']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['automod']) -> AutoModDetailsDict | None: ...

    @overload
    def __getitem__(self, key: Literal['blocked_term']) -> AutoModBlockedTermDetailsDict | None: ...

    def __getitem__(self, key: AutoModMessageUpdateV2Key) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"AutoModMessageUpdateV2(broadcaster={self.broadcaster!r}, "
            f"user={self.user!r}, "
            f"moderator={self.moderator!r}, "
            f"message_id={self.message_id!r}, "
            f"message={self.message!r}, "
            f"status={self.status!r}, "
            f"held_at={self.held_at!r}, "
            f"reason={self.reason!r}, "
            f"automod={self.automod!r}, "
            f"blocked_term={self.blocked_term!r})"
        )

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster in whose channel the message was held.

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
        Chatter who sent the held message.

        Returns
        -------
        User
            Message sender identity.
        """
        return User(
            {
                'id': self._data['user_id'],
                'login': self._data['user_login'],
                'name': self._data['user_name'],
            }
        )

    @property
    def moderator(self) -> User:
        """
        User who approved or denied the message.

        Returns
        -------
        User
            Moderator or broadcaster identity.
        """
        return User(
            {
                'id': self._data['moderator_user_id'],
                'login': self._data['moderator_user_login'],
                'name': self._data['moderator_user_name'],
            }
        )

    @property
    def message_id(self) -> str:
        """
        ID of the message that was flagged by AutoMod.

        Returns
        -------
        str
            Held message ID.
        """
        return self._data['message_id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, AutoModMessageUpdateV2):
            return NotImplemented
        return self.message_id == other.message_id

    def __hash__(self) -> int:
        return hash(self.message_id)

    @property
    def message(self) -> AutoModMessage:
        """
        Body of the held message.

        Returns
        -------
        AutoModMessage
            Message text and fragments.
        """
        return AutoModMessage(self._data['message'])

    @property
    def status(self) -> str:
        """
        Moderation status of the message.

        Returns
        -------
        str
            Decision status (``'approved'`` or ``'denied'``).
        """
        return self._data['status']

    @property
    def held_at(self) -> datetime:
        """
        UTC timestamp when Twitch received the chat message.

        Returns
        -------
        datetime.datetime
            UTC-aware timestamp.
        """
        return parse_datetime(self._data['held_at'])

    @property
    def reason(self) -> str:
        """
        Reason why the message was caught.

        Returns
        -------
        str
            Hold reason (``'automod'``, ``'blocked_term'``, ``'blocked_link'``,
            or ``'unknown'``).
        """
        return self._data['reason']

    @property
    def automod(self) -> AutoModDetails | None:
        """
        Details of the AutoMod check that caught the message.

        Returns
        -------
        AutoModDetails | None
            AutoMod check details, or ``None`` unless ``reason`` is
            ``'automod'``.
        """
        automod = self._data['automod']
        return AutoModDetails(automod) if automod is not None else None

    @property
    def blocked_term(self) -> AutoModBlockedTermDetails | None:
        """
        Details of the blocked terms or blocked links that caught the message.

        Returns
        -------
        AutoModBlockedTermDetails | None
            Blocked term details, or ``None`` unless ``reason`` is
            ``'blocked_term'`` or ``'blocked_link'``.
        """
        blocked_term = self._data['blocked_term']
        return AutoModBlockedTermDetails(blocked_term) if blocked_term is not None else None

    def to_dict(self) -> AutoModMessageUpdateV2Dict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        AutoModMessageUpdateV2Dict
            Copy of the event data.
        """
        return self._data.copy()


class AutoModSettingsUpdate:
    """
    Event payload raised when a broadcaster's AutoMod settings are saved.

    Methods
    -------
    broadcaster
        Broadcaster whose AutoMod settings were updated.
    moderator
        User or system account that changed the settings.
    bullying
        AutoMod level for hostility involving name calling or insults.
    overall_level
        Default AutoMod level, or ``None`` when customized per category.
    disability
        AutoMod level for discrimination against disability.
    race_ethnicity_or_religion
        AutoMod level for racial discrimination.
    misogyny
        AutoMod level for discrimination against women.
    sexuality_sex_or_gender
        AutoMod level for discrimination based on sexuality, sex, or gender.
    aggression
        AutoMod level for hostility involving aggression.
    sex_based_terms
        AutoMod level for sexual content.
    swearing
        AutoMod level for profanity.
    """

    __slots__ = ('_data',)

    def __init__(self, data: AutoModSettingsUpdateDict) -> None:
        self._data: AutoModSettingsUpdateDict = data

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
    def __getitem__(self, key: Literal['bullying']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['overall_level']) -> int | None: ...

    @overload
    def __getitem__(self, key: Literal['disability']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['race_ethnicity_or_religion']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['misogyny']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['sexuality_sex_or_gender']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['aggression']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['sex_based_terms']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['swearing']) -> int: ...

    def __getitem__(self, key: AutoModSettingsUpdateKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"AutoModSettingsUpdate(broadcaster={self.broadcaster!r}, "
            f"moderator={self.moderator!r}, "
            f"bullying={self.bullying!r}, "
            f"overall_level={self.overall_level!r}, "
            f"disability={self.disability!r}, "
            f"race_ethnicity_or_religion={self.race_ethnicity_or_religion!r}, "
            f"misogyny={self.misogyny!r}, "
            f"sexuality_sex_or_gender={self.sexuality_sex_or_gender!r}, "
            f"aggression={self.aggression!r}, "
            f"sex_based_terms={self.sex_based_terms!r}, "
            f"swearing={self.swearing!r})"
        )

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster whose AutoMod settings were updated.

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
        User who changed the AutoMod settings.

        Returns
        -------
        User
            Moderator, broadcaster, or Twitch system account identity.
        """
        return User(
            {
                'id': self._data['moderator_user_id'],
                'login': self._data['moderator_user_login'],
                'name': self._data['moderator_user_name'],
            }
        )

    @property
    def bullying(self) -> int:
        """
        AutoMod level for hostility involving name calling or insults.

        Returns
        -------
        int
            Filtering level.
        """
        return self._data['bullying']

    @property
    def overall_level(self) -> int | None:
        """
        Default AutoMod level for the broadcaster.

        Returns
        -------
        int | None
            Default AutoMod level, or ``None`` if the channel's settings do not
            match one of the default levels.
        """
        return self._data['overall_level']

    @property
    def disability(self) -> int:
        """
        AutoMod level for discrimination against disability.

        Returns
        -------
        int
            Filtering level.
        """
        return self._data['disability']

    @property
    def race_ethnicity_or_religion(self) -> int:
        """
        AutoMod level for racial discrimination.

        Returns
        -------
        int
            Filtering level.
        """
        return self._data['race_ethnicity_or_religion']

    @property
    def misogyny(self) -> int:
        """
        AutoMod level for discrimination against women.

        Returns
        -------
        int
            Filtering level.
        """
        return self._data['misogyny']

    @property
    def sexuality_sex_or_gender(self) -> int:
        """
        AutoMod level for discrimination based on sexuality, sex, or gender.

        Returns
        -------
        int
            Filtering level.
        """
        return self._data['sexuality_sex_or_gender']

    @property
    def aggression(self) -> int:
        """
        AutoMod level for hostility involving aggression.

        Returns
        -------
        int
            Filtering level.
        """
        return self._data['aggression']

    @property
    def sex_based_terms(self) -> int:
        """
        AutoMod level for sexual content.

        Returns
        -------
        int
            Filtering level.
        """
        return self._data['sex_based_terms']

    @property
    def swearing(self) -> int:
        """
        AutoMod level for profanity.

        Returns
        -------
        int
            Filtering level.
        """
        return self._data['swearing']

    def to_dict(self) -> AutoModSettingsUpdateDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        AutoModSettingsUpdateDict
            Copy of the event data.
        """
        return self._data.copy()


class AutoModTermsUpdate:
    """
    Event payload raised when terms are added to or removed from AutoMod lists.

    Methods
    -------
    broadcaster
        Broadcaster whose AutoMod term lists were updated.
    moderator
        Broadcaster or moderator who added or removed the terms.
    action
        Status change applied (``'add_permitted'``, ``'remove_permitted'``,
        ``'add_blocked'``, or ``'remove_blocked'``).
    from_automod
        Whether the change resulted from an AutoMod message approve/deny action.
    terms
        List of terms that had a status change.
    """

    __slots__ = ('_data',)

    def __init__(self, data: AutoModTermsUpdateDict) -> None:
        self._data: AutoModTermsUpdateDict = data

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
    def __getitem__(self, key: Literal['action']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['from_automod']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['terms']) -> List[str]: ...

    def __getitem__(self, key: AutoModTermsUpdateKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"AutoModTermsUpdate(broadcaster={self.broadcaster!r}, "
            f"moderator={self.moderator!r}, "
            f"action={self.action!r}, "
            f"from_automod={self.from_automod!r}, "
            f"terms={self.terms!r})"
        )

    @property
    def broadcaster(self) -> User:
        """
        Broadcaster whose AutoMod terms were updated.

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
        User who added or removed the term.

        Returns
        -------
        User
            Moderator or broadcaster identity.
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
        Status change applied to the terms.

        Returns
        -------
        str
            Action name (``'add_permitted'``, ``'remove_permitted'``,
            ``'add_blocked'``, or ``'remove_blocked'``).
        """
        return self._data['action']

    @property
    def from_automod(self) -> bool:
        """
        Whether this term was added or removed due to an AutoMod message action.

        Returns
        -------
        bool
            ``True`` if triggered by approving or denying an AutoMod message;
            otherwise ``False``.
        """
        return self._data['from_automod']

    @property
    def terms(self) -> List[str]:
        """
        List of terms that had a status change.

        Returns
        -------
        List[str]
            Updated terms.
        """
        return self._data['terms']

    def to_dict(self) -> AutoModTermsUpdateDict:
        """
        Return a shallow copy of the underlying event dictionary.

        Returns
        -------
        AutoModTermsUpdateDict
            Copy of the event data.
        """
        return self._data.copy()
