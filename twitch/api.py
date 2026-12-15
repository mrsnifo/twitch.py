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

from typing import TYPE_CHECKING, Literal, overload, Any, Iterable, Dict, List

from . import StreamMarkers
from .auth.tokens import AppAccessToken, DeviceAuthorization, UserAccessToken, ValidateToken
from .utils import MISSING, to_rfc3339_string
from datetime import datetime

from .models import (
    AdSchedule, AdSnooze, AutoModSettings, AutoModStatus, UserBan, BannedUser, BitsLeaderboardEntry, BlockedTerm,
    ChannelEditor, ChannelFollower, ChannelInformation, ChannelSchedule, ChannelTeam, ChannelVIP, Chatter,
    CharityCampaign, CharityDonation, ChatBadgeSet, ChatSettings, ChatUserWarning, Cheermote,
    Clip, ClipDownload, Commercial, ContentClassificationLabel, CreatedClip, CreatorGoal,
    CustomPowerUp, CustomReward, CustomRewardRedemption,
    Conduit, ConduitShard, ConduitShardUpdate,
    DropsEntitlement, DropsEntitlementUpdate,
    Emote, ExtensionAnalytics, ExtensionBitsProduct, ExtensionConfigurationSegment,
    ExtensionLiveChannel, ExtensionTransaction,
    FollowedChannel, Game, GameAnalytics, HypeTrainStatus, Moderator, Poll, Prediction, Raid,
    SearchCategory, SearchChannel, SentChatMessage, SharedChatSession, ShieldModeStatus,
    Stream, StreamKey, StreamMarker, SuspiciousChatUser, Team, UnbanRequest,
    User, UserActiveExtensions, UserAuthorization, UserChatColor, UserExtension, UserInfo, UserSubscription,
    BroadcasterSubscription, Video,
)

if TYPE_CHECKING:
    from .state import ConnectionState
    from .eventsub.event import EventSubSubscription
    from .eventsub.state import ClientUserConnectionState
    from .http import PaginatedRequest
    from .types.event import EventSubSubscriptionsDict

__all__ = ('AppAPI', 'UserAPI')


class BaseAPI:
    __slots__ = ('_state', 'id')

    def __init__(self, user_id: str, *, state: ConnectionState) -> None:
        self._state: ConnectionState = state
        self.id = user_id

    def __repr__(self):
        return f"{self.__class__.__name__}(id={self.id})"

    async def add_suspicious_user_status(
            self,
            target_user_id: str,
            moderator_id: str,
            broadcaster_id: str,
            status: Literal['ACTIVE_MONITORING', 'RESTRICTED']
    ) -> SuspiciousChatUser:
        """
        Adds a suspicious user status to a chatter on the broadcaster's channel.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes                       | Authorization Requirements |
        |-------------|---------------------------------------|----------------------------|
        | App Access  | moderator:manage:suspicious_users     | None                       |
        | User Access | moderator:manage:suspicious_users     | Token holder is moderator  |

        Parameters
        ----------
        target_user_id: str
            The ID of the user being given the suspicious status.
        moderator_id:
            The user ID of the moderator who is applying the status.
        status: Literal['ACTIVE_MONITORING', 'RESTRICTED']
            The type of suspicious status. Possible values are: ACTIVE_MONITORING, RESTRICTED
        broadcaster_id: str
            The ID of the broadcaster. Defaults to the current user.

        Returns
        -------
        SuspiciousChatUser
            The suspicious user status that was applied.

        Raises
        ------
        TokenError
            If missing user token with scope.
        BadRequest
            If broadcaster_id is invalid.
            If the status specified was invalid.
            If the status update is not allowed for this user.
        Unauthorized
            If token invalid.
        Forbidden
            If the token user is not a moderator for the broadcaster.
        """
        data = await self._state.http.add_suspicious_user_status(
            self.id,
            broadcaster_id=broadcaster_id,
            moderator_id=moderator_id,
            target_user_id=target_user_id,
            status=status
        )
        return SuspiciousChatUser(data['data'][0])

    async def remove_suspicious_user_status(
            self,
            target_user_id: str,
            moderator_id: str,
            broadcaster_id: str
    ) -> SuspiciousChatUser:
        """
        Removes a suspicious user status from a chatter on the broadcaster's channel.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes                       | Authorization Requirements |
        |-------------|---------------------------------------|----------------------------|
        | App Access  | moderator:manage:suspicious_users     | None                       |
        | User Access | moderator:manage:suspicious_users     | Token holder is moderator  |

        Parameters
        ----------
        target_user_id: str
            The ID of the user having the suspicious status removed.
        moderator_id:
            The user ID of the moderator who is removing the status.
        broadcaster_id: str
            The ID of the broadcaster. Defaults to the current user.

        Returns
        -------
        SuspiciousChatUser
            The suspicious user status that was removed.

        Raises
        ------
        TokenError
            If missing user token with scope.
        BadRequest
            If broadcaster_id is invalid.
            If the status update is not allowed for this user.
        Unauthorized
            If token invalid.
        Forbidden
            If the token user is not a moderator for the broadcaster.
        """
        data = await self._state.http.remove_suspicious_user_status(
            self.id,
            broadcaster_id=broadcaster_id,
            moderator_id=self.id,
            target_user_id=target_user_id
        )
        return SuspiciousChatUser(data['data'][0])

    async def get_cheermotes(self, user_id: str = MISSING) -> List[Cheermote]:
        """
        Gets a list of Cheermotes that users can use to cheer Bits in any Bits-enabled channel's chat room.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes | Authorization Requirements |
        |-------------|-----------------|----------------------------|
        | App Access  | None            | None                       |
        | User Access | None            | None                       |

        Parameters
        ----------
        user_id: str, Optional
            The ID of the broadcaster whose custom Cheermotes should be retrieved.
            If MISSING, the response will include only global Cheermotes.

        Returns
        -------
        List[Cheermote]
            A list of Cheermote objects representing the available Cheermotes

        Raises
        ------
        TokenError
            If missing a valid app access token or user access token.
        BadRequest
            If the user_id parameter is invalid.
        Unauthorized
            If the token is invalid or expired.
        """
        data = await self._state.http.get_cheermotes(self.id, broadcaster_id=user_id)
        return list(Cheermote(cheermote) for cheermote in data['data'])

    async def get_custom_power_ups(
            self,
            broadcaster_id: str,
            power_up_ids: List[str] = MISSING,
            only_manageable_rewards: bool = MISSING
    ) -> List[CustomPowerUp]:
        """
        Gets a list of Custom Power-ups that the specified broadcaster created.

        !!! warning "Beta"

            This endpoint is in beta and may change or be removed without notice.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes                         | Authorization Requirements      |
        |-------------|-----------------------------------------|---------------------------------|
        | App Access  | bits:read or channel:manage:power_ups   | Prior user authorization        |
        | User Access | bits:read or channel:manage:power_ups   | Token holder is the broadcaster |

        Parameters
        ----------
        broadcaster_id: str
            The ID of the broadcaster whose Custom Power-ups you want to get.
            If using a user access token, this ID must match the user ID in the token.
        power_up_ids: List[str], Optional
            IDs to filter the Power-ups by. You may specify a maximum of 50 IDs.
            Duplicate IDs are ignored and only Power-ups that were found are returned.
        only_manageable_rewards: bool, Optional
            Whether to return only the Custom Power-ups that the app may manage (the app
            is identified by the Client-Id header). If MISSING, the Twitch default of
            ``False`` is used.

        Returns
        -------
        List[CustomPowerUp]
            A list of CustomPowerUp objects in ascending order by ID. The list is
            empty if the broadcaster hasn't created Custom Power-ups.

        Raises
        ------
        ValueError
            If power_up_ids contains more than 50 items.
        TokenError
            If missing a valid app access token or user access token with the required scope.
        BadRequest
            If broadcaster_id is missing or too many IDs were specified.
        Unauthorized
            If the token is invalid or does not match the broadcaster.
        Forbidden
            If the broadcaster doesn't have access to Custom Power-ups.
        NotFound
            If none of the specified Custom Power-up IDs were found.
        """
        power_up_ids = power_up_ids or []
        if len(power_up_ids) > 50:
            raise ValueError("power_up_ids must not exceed 50 items")

        data = await self._state.http.get_custom_power_ups(
            self.id,
            broadcaster_id=broadcaster_id,
            power_up_ids=power_up_ids,
            only_manageable_rewards=only_manageable_rewards
        )
        return list(CustomPowerUp(power_up) for power_up in data['data'])

    async def create_custom_power_up(
            self,
            broadcaster_id: str,
            title: str,
            bits: int,
            prompt: str = MISSING,
            is_enabled: bool = MISSING,
            background_color: str = MISSING,
            is_user_input_required: bool = MISSING,
            is_max_per_stream_enabled: bool = MISSING,
            max_per_stream: int = MISSING,
            is_max_per_user_per_stream_enabled: bool = MISSING,
            max_per_user_per_stream: int = MISSING,
            is_global_cooldown_enabled: bool = MISSING,
            global_cooldown_seconds: int = MISSING
    ) -> CustomPowerUp:
        """
        Creates a Custom Power-up in the broadcaster's channel.

        !!! warning "Beta"

            This endpoint is in beta and may change or be removed without notice.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes             | Authorization Requirements      |
        |-------------|-----------------------------|---------------------------------|
        | App Access  | channel:manage:power_ups    | Prior user authorization        |
        | User Access | channel:manage:power_ups    | Token holder is the broadcaster |

        Parameters
        ----------
        broadcaster_id: str
            The ID of the broadcaster to add the Custom Power-up to.
            If using a user access token, this ID must match the user ID in the token.
        title: str
            The Custom Power-up's title. Maximum of 45 characters and must be unique
            (case-insensitive) among all the broadcaster's Custom Power-ups.
        bits: int
            The number of Bits a viewer uses to redeem the Custom Power-up.
            Minimum 10, maximum 10,000.
        prompt: str, Optional
            The prompt shown to the viewer when they redeem the Custom Power-up.
            Specify a prompt if ``is_user_input_required`` is ``True``. Maximum 200 characters.
        is_enabled: bool, Optional
            Whether the Custom Power-up is enabled. Viewers see only enabled Custom Power-ups.
            If MISSING, the Twitch default of ``True`` is used.
        background_color: str, Optional
            The background color in hex format (for example, ``'#9147FF'``). If
            omitted, one is chosen at random.
        is_user_input_required: bool, Optional
            Whether the user needs to enter information when redeeming the Custom Power-up.
            If MISSING, the Twitch default of ``False`` is used.
        is_max_per_stream_enabled: bool, Optional
            Whether to limit redemptions per live stream. If MISSING, the Twitch
            default of ``False`` is used.
        max_per_stream: int, Optional
            Maximum redemptions allowed per live stream. Applied only if
            ``is_max_per_stream_enabled`` is ``True``. Minimum 1.
        is_max_per_user_per_stream_enabled: bool, Optional
            Whether to limit redemptions per user per live stream. If MISSING, the
            Twitch default of ``False`` is used.
        max_per_user_per_stream: int, Optional
            Maximum redemptions allowed per user per live stream. Applied only if
            ``is_max_per_user_per_stream_enabled`` is ``True``. Minimum 1.
        is_global_cooldown_enabled: bool, Optional
            Whether to apply a cooldown period between redemptions. If MISSING, the
            Twitch default of ``False`` is used.
        global_cooldown_seconds: int, Optional
            The cooldown period in seconds. Applied only if
            ``is_global_cooldown_enabled`` is ``True``. Minimum 1, maximum 604,800 (7 days).

        Returns
        -------
        CustomPowerUp
            The Custom Power-up that was created.

        Raises
        ------
        TokenError
            If missing a valid app access token or user access token with the required scope.
        BadRequest
            If the channel already has 50 Custom Power-ups, the title or bits is invalid,
            the title is not unique, AutoMod rejected the content, or a limit
            value is invalid.
        Unauthorized
            If the token is invalid or does not match the broadcaster.
        Forbidden
            If the broadcaster doesn't have access to Custom Power-ups.
        """
        data = await self._state.http.create_custom_power_up(
            self.id,
            broadcaster_id=broadcaster_id,
            title=title,
            bits=bits,
            prompt=prompt,
            is_enabled=is_enabled,
            background_color=background_color,
            is_user_input_required=is_user_input_required,
            is_max_per_stream_enabled=is_max_per_stream_enabled,
            max_per_stream=max_per_stream,
            is_max_per_user_per_stream_enabled=is_max_per_user_per_stream_enabled,
            max_per_user_per_stream=max_per_user_per_stream,
            is_global_cooldown_enabled=is_global_cooldown_enabled,
            global_cooldown_seconds=global_cooldown_seconds
        )
        return CustomPowerUp(data['data'][0])

    async def update_custom_power_up(
            self,
            broadcaster_id: str,
            power_up_id: str,
            is_paused: bool = MISSING,
            title: str = MISSING,
            bits: int = MISSING,
            prompt: str = MISSING,
            is_enabled: bool = MISSING,
            background_color: str = MISSING,
            is_user_input_required: bool = MISSING,
            is_max_per_stream_enabled: bool = MISSING,
            max_per_stream: int = MISSING,
            is_max_per_user_per_stream_enabled: bool = MISSING,
            max_per_user_per_stream: int = MISSING,
            is_global_cooldown_enabled: bool = MISSING,
            global_cooldown_seconds: int = MISSING
    ) -> CustomPowerUp:
        """
        Updates a Custom Power-up. The app used to create the Custom Power-up is the
        only app that may update it.

        !!! warning "Beta"

            This endpoint is in beta and may change or be removed without notice.

        ??? note

            Each limit setting is updated as a pair: ``is_max_per_stream_enabled``
            with ``max_per_stream``, ``is_max_per_user_per_stream_enabled`` with
            ``max_per_user_per_stream``, and ``is_global_cooldown_enabled`` with
            ``global_cooldown_seconds``. If you specify one field of a pair, also
            specify the other.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes             | Authorization Requirements      |
        |-------------|-----------------------------|---------------------------------|
        | App Access  | channel:manage:power_ups    | Prior user authorization        |
        | User Access | channel:manage:power_ups    | Token holder is the broadcaster |

        Parameters
        ----------
        broadcaster_id: str
            The ID of the broadcaster that's updating the Custom Power-up.
            If using a user access token, this ID must match the user ID in the token.
        power_up_id: str
            The ID of the Custom Power-up to update.
        is_paused: bool, Optional
            Whether to pause the Custom Power-up. Viewers can't redeem paused Custom Power-ups.
        title: str, Optional
            The Custom Power-up's title. Maximum of 45 characters and must be unique
            (case-insensitive) among all of the broadcaster's Custom Power-ups.
        bits: int, Optional
            The number of Bits a viewer uses to redeem the Custom Power-up.
            Minimum 10, maximum 10,000.
        prompt: str, Optional
            The prompt shown to the viewer when they redeem the Custom Power-up.
            Maximum 200 characters.
        is_enabled: bool, Optional
            Whether the Custom Power-up is enabled. Viewers see only enabled Custom Power-ups.
        background_color: str, Optional
            The background color in hex format (for example, ``'#9147FF'``).
        is_user_input_required: bool, Optional
            Whether users must enter information to redeem the Custom Power-up.
        is_max_per_stream_enabled: bool, Optional
            Whether to limit redemptions per live stream.
        max_per_stream: int, Optional
            Maximum redemptions allowed per live stream. Applied only if
            ``is_max_per_stream_enabled`` is ``True``. Minimum 1.
        is_max_per_user_per_stream_enabled: bool, Optional
            Whether to limit redemptions per user per live stream.
        max_per_user_per_stream: int, Optional
            Maximum redemptions allowed per user per live stream. Applied only if
            ``is_max_per_user_per_stream_enabled`` is ``True``. Minimum 1.
        is_global_cooldown_enabled: bool, Optional
            Whether to apply a cooldown period between redemptions.
        global_cooldown_seconds: int, Optional
            The cooldown period in seconds. Applied only if
            ``is_global_cooldown_enabled`` is ``True``. Minimum 1, maximum 604,800 (7 days).

        Returns
        -------
        CustomPowerUp
            The Custom Power-up that was updated.

        Raises
        ------
        TokenError
            If missing a valid app access token or user access token with the required scope.
        BadRequest
            If the title, bits, color, prompt, or a limit value is invalid.
        Unauthorized
            If the token is invalid or does not match the broadcaster.
        Forbidden
            If the app didn't create the Custom Power-up, or the broadcaster doesn't
            have access to Custom Power-ups.
        NotFound
            If the Custom Power-up was not found.
        """
        data = await self._state.http.update_custom_power_up(
            self.id,
            broadcaster_id=broadcaster_id,
            power_up_id=power_up_id,
            is_paused=is_paused,
            title=title,
            bits=bits,
            prompt=prompt,
            is_enabled=is_enabled,
            background_color=background_color,
            is_user_input_required=is_user_input_required,
            is_max_per_stream_enabled=is_max_per_stream_enabled,
            max_per_stream=max_per_stream,
            is_max_per_user_per_stream_enabled=is_max_per_user_per_stream_enabled,
            max_per_user_per_stream=max_per_user_per_stream,
            is_global_cooldown_enabled=is_global_cooldown_enabled,
            global_cooldown_seconds=global_cooldown_seconds
        )
        return CustomPowerUp(data['data'][0])

    async def delete_custom_power_up(
            self,
            broadcaster_id: str,
            power_up_id: str
    ) -> None:
        """
        Deletes a Custom Power-up that the broadcaster created. The app used to create
        the Custom Power-up is the only app that may delete it.

        !!! warning "Beta"

            This endpoint is in beta and may change or be removed without notice.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes             | Authorization Requirements      |
        |-------------|-----------------------------|---------------------------------|
        | App Access  | channel:manage:power_ups    | Prior user authorization        |
        | User Access | channel:manage:power_ups    | Token holder is the broadcaster |

        Parameters
        ----------
        broadcaster_id: str
            The ID of the broadcaster that created the Custom Power-up.
            If using a user access token, this ID must match the user ID in the token.
        power_up_id: str
            The ID of the Custom Power-up to delete.

        Raises
        ------
        TokenError
            If missing a valid app access token or user access token with the required scope.
        BadRequest
            If broadcaster_id or power_up_id is missing.
        Unauthorized
            If the token is invalid or does not match the broadcaster.
        Forbidden
            If the app didn't create the Custom Power-up, or the broadcaster doesn't
            have access to Custom Power-ups.
        NotFound
            If the Custom Power-up was not found.
        """
        await self._state.http.delete_custom_power_up(
            self.id,
            broadcaster_id=broadcaster_id,
            power_up_id=power_up_id
        )

    async def create_clip_from_vod(
            self,
            broadcaster_id: str,
            vod_id: str,
            vod_offset: int,
            title: str,
            editor_id: str = MISSING,
            duration: float = MISSING
    ) -> CreatedClip:
        """
        Creates a clip from a broadcaster's VOD on behalf of the broadcaster or an editor of the channel.
        Since a live stream is actively creating a VOD, this endpoint can also be used to create a clip
        from earlier in the current stream.

        The duration of a clip can be from 5 seconds to 60 seconds in length, with a default of 30 seconds
        if not specified.

        vod_offset indicates where the clip will end. In other words, the clip will start at (vod_offset - duration)
        and end at vod_offset. This means that the value of vod_offset must be greater than or equal to the value
        of duration.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes                             | Authorization Requirements            |
        |-------------|---------------------------------------------|---------------------------------------|
        | App Access  | editor:manage:clips or channel:manage:clips | None                                  |
        | User Access | editor:manage:clips or channel:manage:clips | Token holder is editor or broadcaster |

        Parameters
        ----------
        broadcaster_id: str
            The user ID for the channel you want to create a clip for.
        vod_id: str
            ID of the VOD the user wants to clip.
        vod_offset: int
            Offset in the VOD to create the clip. See notes above.
        title: str
            The title of the clip.
        editor_id: str, Optional
            The user ID of the editor for the channel you want to create a clip for.
            If using the broadcaster's auth token, this is the same as broadcaster_id.
            This must match the user_id in the user access token. If MISSING, uses broadcaster_id.
        duration: float, Optional
            The length of the clip, in seconds. Precision is 0.1. Defaults to 30.
            Min: 5 seconds, Max: 60 seconds.

        Returns
        -------
        CreatedClip
            The created clip with edit URL.

        Raises
        ------
        TokenError
            If missing a valid app access token or user access token with required scope.
        BadRequest
            If invalid source type, missing required fields, broadcaster_id is required but not provided,
            broadcaster not found, category is not clippable, title did not pass AutoMod checks,
            or broadcaster is banned.
        Unauthorized
            If the Authorization header is required and must specify user access token,
            the user access token must include the editor:manage:clips or channel:manage:clips scope,
            the OAuth token is not valid, or the ID in the Client-Id header must match the Client ID
            in the OAuth token.
        Forbidden
            If the broadcaster has restricted the ability to capture clips to followers and/or subscribers only,
            the specified broadcaster has not enabled clips on their channel,
            the user defined by the editor_id is not authorized to create Clips,
            or the user is banned or timed out from the broadcaster's channel.
        NotFound
            If the broadcaster in the broadcaster_id query parameter must be broadcasting live,
            the VOD is not found, or the broadcaster_id or the editor_id does not exist.
        """
        if editor_id is MISSING:
            editor_id = broadcaster_id

        data = await self._state.http.create_clip_from_vod(
            self.id,
            editor_id=editor_id,
            broadcaster_id=broadcaster_id,
            vod_id=vod_id,
            vod_offset=vod_offset,
            title=title,
            duration=duration
        )
        return CreatedClip(data['data'][0])

    async def get_channel_emotes(self, user_id: str) -> List[Emote]:
        """
        Gets a list of channel-specific emotes for the specified broadcaster.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes | Authorization Requirements |
        |-------------|-----------------|----------------------------|
        | App Access  | None            | None                       |
        | User Access | None            | None                       |

        Parameters
        ----------
        user_id: str
            The ID of the broadcaster whose channel emotes should be retrieved.

        Returns
        -------
        List[Emote]
            A list of Emote objects representing the channel's custom emotes

        Raises
        ------
        TokenError
            If missing a valid app access token or user access token.
        BadRequest
            If the user_id parameter is invalid.
        Unauthorized
            If the token is invalid or expired.
        """
        data = await self._state.http.get_channel_emotes(self.id, broadcaster_id=user_id)
        return list(Emote(emote) for emote in data['data'])

    async def get_global_emotes(self) -> List[Emote]:
        """
        Gets a list of global emotes available across all Twitch channels.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes | Authorization Requirements |
        |-------------|-----------------|----------------------------|
        | App Access  | None            | None                       |
        | User Access | None            | None                       |

        Returns
        -------
        List[Emote]
            A list of Emote objects representing Twitch's global emotes

        Raises
        ------
        TokenError
            If missing a valid app access token or user access token.
        Unauthorized
            If the token is invalid or expired.
        """
        data = await self._state.http.get_global_emotes(self.id)
        return list(Emote(emote) for emote in data['data'])

    async def get_emote_sets(self, emote_set_ids: List[str]) -> List[Emote]:
        """
        Gets emote sets by their IDs.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes | Authorization Requirements |
        |-------------|-----------------|----------------------------|
        | App Access  | None            | None                       |
        | User Access | None            | None                       |

        Parameters
        ----------
        emote_set_ids: List[str]
            A list of emote set IDs to retrieve. Must contain at least one ID.
            Maximum of 25 IDs allowed.

        Returns
        -------
        List[Emote]
            A list of Emote objects representing the requested emote sets

        Raises
        ------
        ValueError
            If emote_set_ids length is not between 1 and 25.
        TokenError
            If missing a valid app access token or user access token.
        BadRequest
            If any emote set ID is invalid.
        Unauthorized
            If the token is invalid or expired.
        """
        if not (1 <= len(emote_set_ids) <= 25):
            raise ValueError(f"emote_set_ids length must be between 1 and 25")

        data = await self._state.http.get_emote_sets(self.id, emote_set_ids=emote_set_ids)
        return list(Emote(emote) for emote in data['data'])

    async def get_channel_chat_badges(self, user_id: str) -> List[ChatBadgeSet]:
        """
        Gets a list of chat badge sets for the specified broadcaster's channel.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes | Authorization Requirements |
        |-------------|-----------------|----------------------------|
        | App Access  | None            | None                       |
        | User Access | None            | None                       |

        Parameters
        ----------
        user_id: str
            The ID of the broadcaster whose channel chat badges should be retrieved.

        Returns
        -------
        List[ChatBadgeSet]
            A list of ChatBadgeSet objects representing the channel's custom chat badges

        Raises
        ------
        TokenError
            If missing a valid app access token or user access token.
        BadRequest
            If the user_id parameter is invalid.
        Unauthorized
            If the token is invalid or expired.
        """
        data = await self._state.http.get_channel_chat_badges(self.id, broadcaster_id=user_id)
        return list(ChatBadgeSet(badge) for badge in data['data'])

    async def get_global_chat_badges(self) -> List[ChatBadgeSet]:
        """
        Gets a list of global chat badge sets available across all Twitch channels.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes | Authorization Requirements |
        |-------------|-----------------|----------------------------|
        | App Access  | None            | None                       |
        | User Access | None            | None                       |

        Returns
        -------
        List[ChatBadgeSet]
            A list of ChatBadgeSet objects representing Twitch's global chat badges

        Raises
        ------
        TokenError
            If missing a valid app access token or user access token.
        Unauthorized
            If the token is invalid or expired.
        """
        data = await self._state.http.get_global_chat_badges(self.id)
        return list(ChatBadgeSet(badge) for badge in data['data'])

    async def get_chat_settings(self, user_id: str) -> ChatSettings:
        """
        Gets the broadcaster's chat settings.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes | Authorization Requirements |
        |-------------|-----------------|----------------------------|
        | App Access  | None            | None                       |
        | User Access | None            | None                       |

        Parameters
        ----------
        user_id: str
            The ID of the broadcaster whose chat settings should be retrieved.

        Returns
        -------
        ChatSettings
            A ChatSettings object representing the broadcaster's chat settings

        Raises
        ------
        TokenError
            If missing a valid app access token or user access token.
        BadRequest
            If the user_id parameter is invalid.
        Unauthorized
            If the token is invalid or expired.
        """
        data = await self._state.http.get_chat_settings(self.id, broadcaster_id=user_id)
        return ChatSettings(data['data'][0])

    async def get_shared_chat_session(self, user_id: str) -> SharedChatSession | None:
        """
        Retrieves the active shared chat session for a channel.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes | Authorization Requirements |
        |-------------|-----------------|----------------------------|
        | App Access  | None            | None                       |
        | User Access | None            | None                       |

        Parameters
        ----------
        user_id: str
            The User ID of the channel broadcaster.

        Returns
        -------
        SharedChatSession | None
            A SharedChatSession object representing the active shared chat session,
            or None if no session exists.

        Raises
        ------
        TokenError
            If missing a valid app access token or user access token.
        BadRequest
            If the user_id parameter is invalid.
        Unauthorized
            If the token is invalid or expired.

        Note
        ----
        Channels can be streaming together but shared chat can be enabled or disabled.
        """
        data = await self._state.http.get_shared_chat_session(self.id, broadcaster_id=user_id)
        return SharedChatSession(data['data'][0]) if data['data'] else None

    async def get_user_chat_color(self, user_ids: List[str]) -> List[UserChatColor]:
        """
        Gets the color used for the user's name in chat.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes | Authorization Requirements |
        |-------------|-----------------|----------------------------|
        | App Access  | None            | None                       |
        | User Access | None            | None                       |

        Parameters
        ----------
        user_ids: List[str]
            The IDs of the users whose username colors you want to get.
            Maximum of 100 user IDs. IDs that weren't found are ignored.

        Returns
        -------
        List[UserChatColor]
            A list of UserChatColor objects containing user information and their chat colors.

        Raises
        ------
        ValueError
            If user_ids length is not between 1 and 100.
        TokenError
            If missing a valid app access token or user access token.
        BadRequest
            If any user ID is not valid.
        Unauthorized
            If the token is invalid or expired.
        """
        if not (1 <= len(user_ids) <= 100):
            raise ValueError(f"user_ids length must be between 1 and 100")

        data = await self._state.http.get_user_chat_color(self.id, user_ids=user_ids)
        return list(UserChatColor(user_color) for user_color in data['data'] or [])

    async def get_channel_information(self, user_ids: List[str]) -> List[ChannelInformation]:
        """
        Gets information about one or more channels.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes | Authorization Requirements |
        |-------------|-----------------|----------------------------|
        | App Access  | None            | None                       |
        | User Access | None            | None                       |

        Parameters
        ----------
        user_ids: List[str]
            The IDs of the broadcasters whose channels you want to get.
            Maximum of 100 broadcaster IDs. Duplicate IDs and IDs that weren't found are ignored.

        Returns
        -------
        List[ChannelInformation]
            A list of ChannelInformation objects containing information about the specified channels.
            The list is empty if the specified channels weren't found.

        Raises
        ------
        ValueError
            If user_ids length is not between 1 and 100.
        TokenError
            If missing a valid app access token or user access token.
        BadRequest
            If any broadcaster ID is not valid.
        Unauthorized
            If the Authorization header is required or the OAuth token is not valid,
            or the ID in the Client-Id header must match the Client ID in the OAuth token.
        """
        if not (1 <= len(user_ids) <= 100):
            raise ValueError(f"broadcaster_ids length must be between 1 and 100")

        data = await self._state.http.get_channel_information(self.id, broadcaster_ids=user_ids)
        return list(ChannelInformation(channel_info) for channel_info in data['data'] or [])

    async def get_channel_teams(self, user_id: str) -> List[ChannelTeam] | None:
        """
        Gets the list of Twitch teams that the broadcaster is a member of.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes | Authorization Requirements |
        |-------------|-----------------|----------------------------|
        | App Access  | None            | None                       |
        | User Access | None            | None                       |

        Parameters
        ----------
        user_id: str
            The ID of the broadcaster whose teams you want to get.

        Returns
        -------
        List[ChannelTeam]
            A list of ChannelTeam objects containing the teams that the broadcaster
            is a member of.

        Raises
        ------
        TokenError
            If missing a valid app access token or user access token.
        BadRequest
            If the user_id parameter is missing or invalid.
        Unauthorized
            If the Authorization header is required, the access token is not valid,
            or the ID in the Client-Id header does not match the client ID in the access token.
        NotFound
            If the broadcaster was not found.
        """
        data = await self._state.http.get_channel_teams(self.id, broadcaster_id=user_id)
        return list(ChannelTeam(team) for team in data['data']) if data['data'] else None

    async def get_team_by_id(self, team_id: str) -> Team | None:
        """
        Gets information about the specified Twitch team by ID.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes | Authorization Requirements |
        |-------------|-----------------|----------------------------|
        | App Access  | None            | None                       |
        | User Access | None            | None                       |

        Parameters
        ----------
        team_id: str
            The ID of the team to get.

        Returns
        -------
        Team | None
            A Team object containing the team information and list of team members.

        Raises
        ------
        TokenError
            If missing a valid app access token or user access token.
        Unauthorized
            If the Authorization header is required, the access token is not valid,
            or the ID in the Client-Id header does not match the client ID in the access token.
        NotFound
            If the specified team was not found.
        """
        data = await self._state.http.get_teams(self.id, team_id=team_id, team_name=MISSING)
        return Team(data['data'][0]) if data['data'] else None

    async def get_team_by_name(self, team_name: str) -> Team | None:
        """
        Gets information about the specified Twitch team by name.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes | Authorization Requirements |
        |-------------|-----------------|----------------------------|
        | App Access  | None            | None                       |
        | User Access | None            | None                       |

        Parameters
        ----------
        team_name: str
            The name of the team to get.

        Returns
        -------
        Team | None
            A Team object containing the team information and list of team members.

        Raises
        ------
        TokenError
            If missing a valid app access token or user access token.
        Unauthorized
            If the Authorization header is required, the access token is not valid,
            or the ID in the Client-Id header does not match the client ID in the access token.
        NotFound
            If the specified team was not found.
        """
        data = await self._state.http.get_teams(self.id, team_id=MISSING, team_name=team_name)
        return Team(data['data'][0]) if data['data'] else None

    @overload
    async def get_users(self, *, user_ids: List[str]) -> List[UserInfo]:
        ...

    @overload
    async def get_users(self, *, user_logins: List[str]) -> List[UserInfo]:
        ...

    @overload
    async def get_users(self, *, user_ids: List[str], user_logins: List[str]) -> List[UserInfo]:
        ...

    async def get_users(
            self,
            *,
            user_ids: List[str] = MISSING,
            user_logins: List[str] = MISSING
    ) -> List[UserInfo]:
        """
        Gets information about one or more users.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes | Authorization Requirements |
        |-------------|-----------------|----------------------------|
        | App Access  | None            | None                       |
        | User Access | None            | None                       |

        Parameters
        ----------
        user_ids: List[str], Optional
            The IDs of the users to get. Maximum of 100 user IDs total when combined
            with login_names.
        user_logins: List[str], Optional
            The login names of the users to get. Maximum of 100 login names total
            when combined with user_ids.

        Returns
        -------
        List[UserInfo]
            A list of User objects containing user information.

        Raises
        ------
        ValueError
            If no user_ids or user_logins are provided, or if the total number exceeds 100.
        TokenError
            If missing a valid app access token or user access token.
        BadRequest
            If any user ID or login name is not valid.
        Unauthorized
            If the token is invalid or expired.
        """
        user_ids = user_ids or []
        user_logins = user_logins or []
        total_count = len(user_ids) + len(user_logins)
        if not (1 <= total_count <= 100):
            raise ValueError(f"Total number of user_ids and user_logins must be between 1 and 100, got {total_count}")

        data = await self._state.http.get_users(self.id, user_ids=user_ids, user_logins=user_logins)
        return list(UserInfo(user) for user in data['data'] or [])

    def get_top_games(self, limit: int | None = 100) -> PaginatedRequest[Any, Game]:
        """
        Gets information about all top games/categories on Twitch, sorted by viewer count.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes | Authorization Requirements |
        |-------------|-----------------|----------------------------|
        | App Access  | None            | None                       |
        | User Access | None            | None                       |

        Parameters
        ----------
        limit: int | None
            The maximum total number of games to fetch.

        Returns
        -------
        PaginatedRequest[Any, Game]
            A paginated collection of Game objects containing game information,
            sorted by viewer count with the most popular games first.

        Raises
        ------
        TokenError
            If missing a valid app access token or user access token.
        BadRequest
            If the limit parameter is not valid (outside 1-100 range when specified).
        Unauthorized
            If the Authorization header is required, the access token is not valid,
            or the ID in the Client-Id header does not match the client ID in the access token.
        """
        paginated_request = self._state.http.get_top_games(self.id, fetch_limit=limit)
        return paginated_request.transform(lambda data: list(Game(item) for item in data['data']))

    @overload
    async def get_games(self, *, game_ids: List[str]) -> List[Game]:
        ...

    @overload
    async def get_games(self, *, game_names: List[str]) -> List[Game]:
        ...

    @overload
    async def get_games(self, *, igdb_ids: List[str]) -> List[Game]:
        ...

    @overload
    async def get_games(self, *, game_ids: List[str], game_names: List[str]) -> List[Game]:
        ...

    @overload
    async def get_games(self, *, game_ids: List[str], igdb_ids: List[str]) -> List[Game]:
        ...

    @overload
    async def get_games(self, *, game_names: List[str], igdb_ids: List[str]) -> List[Game]:
        ...

    @overload
    async def get_games(self, *, game_ids: List[str], game_names: List[str], igdb_ids: List[str]) -> List[Game]:
        ...

    async def get_games(
            self,
            *,
            game_ids: List[str] = MISSING,
            game_names: List[str] = MISSING,
            igdb_ids: List[str] = MISSING
    ) -> List[Game]:
        """
        Gets information about specified categories or games.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes | Authorization Requirements |
        |-------------|-----------------|----------------------------|
        | App Access  | None            | None                       |
        | User Access | None            | None                       |

        Parameters
        ----------
        game_ids: List[str], Optional
            The IDs of the categories or games to get. You may specify a maximum
            of 100 IDs. The endpoint ignores duplicate and invalid IDs or IDs
            that weren't found.
        game_names: List[str], Optional
            The names of the categories or games to get. The name must exactly
            match the category's or game's title. You may specify a maximum of
            100 names. The endpoint ignores duplicate names and names that
            weren't found.
        igdb_ids: List[str], Optional
            The IGDB IDs of the games to get. You may specify a maximum of 100
            IDs. The endpoint ignores duplicate and invalid IDs or IDs that
            weren't found.

        Returns
        -------
        List[Game]
            A list of Game objects containing information about the specified
            categories and games.

        Raises
        ------
        ValueError
            If no parameters are provided or if the combined number of IDs and
            names exceeds 100.
        TokenError
            If missing a valid app access token or user access token.
        BadRequest
            If any game ID, name, or IGDB ID is invalid.
        Unauthorized
            If the Authorization header is missing, the access token is invalid,
            or the Client-Id header doesn't match the client ID in the token.
        """
        game_ids = game_ids or []
        game_names = game_names or []
        igdb_ids = igdb_ids or []
        if not (1 <= (len(game_ids) + len(game_names) + len(igdb_ids)) <= 100):
            raise ValueError("Total number of game_ids, game_names, and igdb_ids must be between 1 and 100")

        data = await self._state.http.get_games(
            self.id,
            game_names=game_names,
            game_ids=game_ids,
            igdb_ids=igdb_ids
        )
        return list(Game(game) for game in data['data'] or [])

    def search_categories(self, query: str, limit: int | None = 100) -> PaginatedRequest[Any, SearchCategory]:
        """
        Gets the games or categories that match the specified query.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes | Authorization Requirements |
        |-------------|-----------------|----------------------------|
        | App Access  | None            | None                       |
        | User Access | None            | None                       |

        Parameters
        ----------
        query: str
            The query to search for categories.
        limit: int | None
            The maximum total number of categories to fetch.

        Returns
        -------
        PaginatedRequest[Any, SearchCategory]
            A paginated collection of SearchCategory objects that match the query.

        Raises
        ------
        ValueError
            If the query is empty.
        TokenError
            If missing a valid app access token or user access token.
        BadRequest
            If the query parameter is missing.
        Unauthorized
            If the Authorization header is missing, the access token is invalid,
            or the Client-Id header doesn't match the client ID in the token.
        """
        if not query:
            raise ValueError("query cannot be empty")

        paginated_request = self._state.http.search_categories(self.id, query=query, fetch_limit=limit)
        return paginated_request.transform(lambda data: list(SearchCategory(item) for item in data['data']))

    def search_channels(
            self,
            query: str,
            live_only: bool = False,
            limit: int | None = 100
    ) -> PaginatedRequest[Any, SearchChannel]:
        """
        Gets the channels that match the specified query and have streamed content within the past 6 months.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes | Authorization Requirements |
        |-------------|-----------------|----------------------------|
        | App Access  | None            | None                       |
        | User Access | None            | None                       |

        Parameters
        ----------
        query: str
            The query to search for channels.
        live_only: bool
            A Boolean value that determines whether the response includes only channels
            that are currently streaming live.
        limit: int | None
            The maximum total number of channels to fetch.

        Returns
        -------
        PaginatedRequest[Any, SearchChannel]
            A paginated collection of SearchChannel objects that match the query.

        Raises
        ------
        ValueError
            If the query is empty.
        TokenError
            If missing a valid app access token or user access token.
        BadRequest
            If the query parameter is missing.
        Unauthorized
            If the Authorization header is missing, the access token is invalid,
            or the Client-Id header doesn't match the client ID in the token.
        """
        if not query:
            raise ValueError("query cannot be empty")

        paginated_request = self._state.http.search_channels(self.id, query=query, live_only=live_only,
                                                             fetch_limit=limit)
        return paginated_request.transform(lambda data: list(SearchChannel(item) for item in data['data']))

    def get_clips_by_id(
            self,
            clip_ids: List[str],
            is_featured: bool = MISSING
    ) -> PaginatedRequest[Any, Clip]:
        """
        Gets video clips by their IDs.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes | Authorization Requirements |
        |-------------|-----------------|----------------------------|
        | App Access  | None            | None                       |
        | User Access | None            | None                       |

        Parameters
        ----------
        clip_ids: List[str]
            IDs that identify the clips to get. You may specify a maximum of 100 IDs.
            The API ignores duplicate IDs and IDs that aren't found.
        is_featured: bool, Optional
            A Boolean value that determines whether the response includes featured clips.

        Returns
        -------
        PaginatedRequest[Any, Clip]
            A paginated collection of Clip objects in the same order as the input IDs.

        Raises
        ------
        ValueError
            If ids contains fewer than 1 or more than 100 items.
        TokenError
            If missing a valid app access token or user access token.
        BadRequest
            If any clip ID is invalid.
        Unauthorized
            If the Authorization header is missing, the access token is invalid,
            or the Client-Id header doesn't match the client ID in the token.
        """
        if not (1 <= len(clip_ids) <= 100):
            raise ValueError(f"ids must contain between 1 and 100 items")

        paginated_request = self._state.http.get_clips(
            self.id,
            clip_ids=clip_ids,
            is_featured=is_featured,
            fetch_limit=len(clip_ids),
            started_at=MISSING,
            broadcaster_id=MISSING,
            game_id=MISSING,
            ended_at=MISSING
        )
        return paginated_request.transform(lambda data: list(Clip(item) for item in data['data']))

    def get_clips_by_user_id(
            self,
            user_id: str,
            started_at: datetime = MISSING,
            ended_at: datetime = MISSING,
            is_featured: bool = MISSING,
            limit: int | None = 100
    ) -> PaginatedRequest[Any, Clip]:
        """
        Gets video clips that were captured from a broadcaster's streams.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes | Authorization Requirements |
        |-------------|-----------------|----------------------------|
        | App Access  | None            | None                       |
        | User Access | None            | None                       |

        Parameters
        ----------
        user_id: str
            An ID that identifies the broadcaster whose video clips you want to get.
        started_at: datetime, Optional
            The start date used to filter clips. The API returns only clips within
            the start and end date window. Naive datetime objects are treated as UTC.
        ended_at: datetime, Optional
            The end date used to filter clips. If not specified, the time window
            is the start date plus one week. Naive datetime objects are treated as UTC.
        is_featured: bool, Optional
            A Boolean value that determines whether the response includes featured clips.
            If True, returns only clips that are featured. If False, returns only clips
            that aren't featured. All clips are returned if this parameter is not present.
        limit: int | None
            The maximum number of clips to fetch.

        Returns
        -------
        PaginatedRequest[Any, Clip]
            A paginated collection of Clip objects in descending order by view count.

        Raises
        ------
        TokenError
            If missing a valid app access token or user access token.
        BadRequest
            If the user_id or date parameters are invalid.
        Unauthorized
            If the Authorization header is missing, the access token is invalid,
            or the Client-Id header doesn't match the client ID in the token.
        """
        started_at_str = to_rfc3339_string(started_at) if started_at else MISSING
        ended_at_str = to_rfc3339_string(ended_at) if ended_at else MISSING

        paginated_request = self._state.http.get_clips(
            self.id,
            broadcaster_id=user_id,
            started_at=started_at_str,
            ended_at=ended_at_str,
            is_featured=is_featured,
            fetch_limit=limit,
            game_id=MISSING,
            clip_ids=[]
        )
        return paginated_request.transform(lambda data: list(Clip(item) for item in data['data']))

    def get_clips_by_category_id(
            self,
            category_id: str,
            started_at: datetime = MISSING,
            ended_at: datetime = MISSING,
            is_featured: bool = MISSING,
            limit: int | None = 100
    ) -> PaginatedRequest[Any, Clip]:
        """
        Gets video clips that were captured from streams playing a specific game.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes | Authorization Requirements |
        |-------------|-----------------|----------------------------|
        | App Access  | None            | None                       |
        | User Access | None            | None                       |

        Parameters
        ----------
        category_id: str
            An ID that identifies the game/category whose clips you want to get.
        started_at: datetime, Optional
            The start date used to filter clips. The API returns only clips within
            the start and end date window. Naive datetime objects are treated as UTC.
        ended_at: datetime, Optional
            The end date used to filter clips. If not specified, the time window
            is the start date plus one week. Naive datetime objects are treated as UTC.
        is_featured: bool, Optional
            A Boolean value that determines whether the response includes featured clips.
            If True, returns only clips that are featured. If False, returns only clips
            that aren't featured. All clips are returned if this parameter is not present.
        limit: int | None
            The maximum number of clips to fetch.

        Returns
        -------
        PaginatedRequest[Any, Clip]
            A paginated collection of Clip objects in descending order by view count.

        Raises
        ------
        TokenError
            If missing a valid app access token or user access token.
        BadRequest
            If the category_id or date parameters are invalid.
        Unauthorized
            If the Authorization header is missing, the access token is invalid,
            or the Client-Id header doesn't match the client ID in the token.
        NotFound
            If the category_id was not found.
        """
        started_at_str = to_rfc3339_string(started_at) if started_at else MISSING
        ended_at_str = to_rfc3339_string(ended_at) if ended_at else MISSING

        paginated_request = self._state.http.get_clips(
            self.id,
            game_id=category_id,
            started_at=started_at_str,
            ended_at=ended_at_str,
            is_featured=is_featured,
            fetch_limit=limit,
            clip_ids=[],
            broadcaster_id=MISSING
        )
        return paginated_request.transform(lambda data: list(Clip(item) for item in data['data']))

    async def get_clips_downloads(
            self,
            broadcaster_id: str,
            clip_ids: List[str],
            editor_id: str = MISSING
    ) -> List[ClipDownload]:
        """
        Gets URLs to download the video file(s) for the specified clips.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes                             | Authorization Requirements |
        |-------------|---------------------------------------------|----------------------------|
        | App Access  | editor:manage:clips or channel:manage:clips | None                       |
        | User Access | editor:manage:clips or channel:manage:clips | Token holder is editor     |

        Parameters
        ----------
        broadcaster_id: str
            The ID of the broadcaster you want to download clips for.
        clip_ids: List[str]
            IDs that identify the clips to download. Maximum of 10 IDs.
        editor_id: str, Optional
            The User ID of the editor for the channel. If using the broadcaster's auth token,
            this is the same as broadcaster_id. If MISSING, uses broadcaster_id.

        Returns
        -------
        List[ClipDownload]
            A list of ClipDownload objects containing download URLs for each clip.

        Raises
        ------
        ValueError
            If clip_ids contains fewer than 1 or more than 10 items.
        TokenError
            If missing a valid app access token or user access token with required scope.
        BadRequest
            If any ID in broadcaster_id, editor_id, or clip_id is not valid.
        Unauthorized
            If the token is invalid, expired, or missing required scope.
        Forbidden
            If the user is not an editor for the specified broadcaster.
        """
        if not (1 <= len(clip_ids) <= 10):
            raise ValueError(f"clip_ids must contain between 1 and 10 items")

        data = await self._state.http.get_clips_downloads(
            self.id,
            editor_id=editor_id,
            broadcaster_id=broadcaster_id,
            clip_ids=clip_ids
        )
        return list(ClipDownload(item) for item in data['data'])

    def get_videos_by_id(self, video_ids: List[str]) -> PaginatedRequest[Any, Video]:
        """
        Gets information about one or more published videos by their IDs.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes | Authorization Requirements |
        |-------------|-----------------|----------------------------|
        | App Access  | None            | None                       |
        | User Access | None            | None                       |

        Parameters
        ----------
        video_ids: List[str]
            IDs that identify the videos to get. You may specify a maximum of 100 IDs.

        Returns
        -------
        PaginatedRequest[Any, Video]
            A paginated collection of Video objects.

        Raises
        ------
        ValueError
            If video_ids contains fewer than 1 or more than 100 items.
        TokenError
            If missing a valid app access token or user access token.
        BadRequest
            If any video ID is invalid.
        Unauthorized
            If the Authorization header is missing, the access token is invalid,
            or the Client-Id header doesn't match the client ID in the token.
        """
        if not (1 <= len(video_ids) <= 100):
            raise ValueError(f"video_ids must contain between 1 and 100 items")

        paginated_request = self._state.http.get_videos(
            self.id,
            video_ids=video_ids,
            fetch_limit=len(video_ids),
            game_id=MISSING,
            video_type=MISSING,
            sort=MISSING,
            period=MISSING,
            video_user_id=MISSING,
            language=MISSING
        )
        return paginated_request.transform(lambda data: list(Video(item) for item in data['data']))

    def get_videos_by_user_id(
            self,
            user_id: str,
            language: str = MISSING,
            period: Literal['all', 'day', 'month', 'week'] = 'all',
            sort: Literal['time', 'trending', 'views'] = 'time',
            video_type: Literal['all', 'archive', 'highlight', 'upload'] = 'all',
            limit: int | None = 100
    ) -> PaginatedRequest[Any, Video]:
        """
        Gets published videos from a specific user.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes | Authorization Requirements |
        |-------------|-----------------|----------------------------|
        | App Access  | None            | None                       |
        | User Access | None            | None                       |

        Parameters
        ----------
        user_id: str
            The ID of the user whose list of videos you want to get.
        language: str, Optional
            A filter used to filter the list of videos by the language that the video
            owner broadcasts in. Use ISO 639-1 two-letter code (e.g., 'en' for English).
            Use 'other' if the language is not supported.
        period: Literal['all', 'day', 'month', 'week']
            A filter used to filter videos by when they were published.
        sort: Literal['time', 'trending', 'views']
            The order to sort the returned videos.
        video_type: Literal['all', 'archive', 'highlight', 'upload']
            A filter used to filter videos by type.
        limit: int | None
            The maximum number of videos to fetch.

        Returns
        -------
        PaginatedRequest[Any, Video]
            A paginated collection of Video objects.

        Raises
        ------
        TokenError
            If missing a valid app access token or user access token.
        BadRequest
            If the user_id or other filter parameters are invalid.
        Unauthorized
            If the Authorization header is missing, the access token is invalid,
            or the Client-Id header doesn't match the client ID in the token.
        """
        paginated_request = self._state.http.get_videos(
            self.id,
            video_user_id=user_id,
            language=language,
            period=period,
            sort=sort,
            video_type=video_type,
            fetch_limit=limit,
            game_id=MISSING,
            video_ids=[]
        )
        return paginated_request.transform(lambda data: list(Video(item) for item in data['data']))

    def get_videos_by_category_id(
            self,
            category_id: str,
            language: str = MISSING,
            period: Literal['all', 'day', 'month', 'week'] = 'all',
            sort: Literal['time', 'trending', 'views'] = 'time',
            video_type: Literal['all', 'archive', 'highlight', 'upload'] = 'all',
            limit: int | None = 100
    ) -> PaginatedRequest[Any, Video]:
        """
        Gets published videos from a specific game/category.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes | Authorization Requirements |
        |-------------|-----------------|----------------------------|
        | App Access  | None            | None                       |
        | User Access | None            | None                       |

        Parameters
        ----------
        category_id: str
            A category or game ID. The response contains a maximum of 500 videos
            that show this content.
        language: str, Optional
            A filter used to filter the list of videos by the language that the video
            owner broadcasts in. Use ISO 639-1 two-letter code (e.g., 'en' for English).
            Use 'other' if the language is not supported.
        period: Literal['all', 'day', 'month', 'week']
            A filter used to filter videos by when they were published.
        sort: Literal['time', 'trending', 'views']
            The order to sort the returned videos.
        video_type: Literal['all', 'archive', 'highlight', 'upload']
            A filter used to filter videos by type.
        limit: int | None
            The maximum number of videos to fetch. Max 500

        Returns
        -------
        PaginatedRequest[Any, Video]
            A paginated collection of Video objects.

        Raises
        ------
        TokenError
            If missing a valid app access token or user access token.
        BadRequest
            If the category_id or other filter parameters are invalid.
        Unauthorized
            If the Authorization header is missing, the access token is invalid,
            or the Client-Id header doesn't match the client ID in the token.
        NotFound
            If the category_id was not found.
        """
        paginated_request = self._state.http.get_videos(
            self.id,
            game_id=category_id,
            language=language,
            period=period,
            sort=sort,
            video_type=video_type,
            fetch_limit=min(limit or 500, 500) if limit else 500,
            video_ids=[],
            video_user_id=MISSING
        )
        return paginated_request.transform(lambda data: list(Video(item) for item in data['data']))

    @overload
    def get_streams(
            self,
            *,
            user_ids: List[str],
            stream_type: Literal['all', 'live'] = 'all',
            languages: List[str] = MISSING
    ) -> PaginatedRequest[Any, Stream]:
        ...

    @overload
    def get_streams(
            self,
            *,
            user_logins: List[str],
            stream_type: Literal['all', 'live'] = 'all',
            languages: List[str] = MISSING
    ) -> PaginatedRequest[Any, Stream]:
        ...

    @overload
    def get_streams(
            self,
            *,
            game_ids: List[str],
            stream_type: Literal['all', 'live'] = 'all',
            languages: List[str] = MISSING
    ) -> PaginatedRequest[Any, Stream]:
        ...

    @overload
    def get_streams(
            self,
            *,
            user_ids: List[str],
            user_logins: List[str],
            stream_type: Literal['all', 'live'] = 'all',
            languages: List[str] = MISSING
    ) -> PaginatedRequest[Any, Stream]:
        ...

    @overload
    def get_streams(
            self,
            *,
            user_ids: List[str],
            game_ids: List[str],
            stream_type: Literal['all', 'live'] = 'all',
            languages: List[str] = MISSING
    ) -> PaginatedRequest[Any, Stream]:
        ...

    @overload
    def get_streams(
            self,
            *,
            user_logins: List[str],
            game_ids: List[str],
            stream_type: Literal['all', 'live'] = 'all',
            languages: List[str] = MISSING
    ) -> PaginatedRequest[Any, Stream]:
        ...

    @overload
    def get_streams(
            self,
            *,
            user_ids: List[str],
            user_logins: List[str],
            game_ids: List[str],
            stream_type: Literal['all', 'live'] = 'all',
            languages: List[str] = MISSING
    ) -> PaginatedRequest[Any, Stream]:
        ...

    def get_streams(
            self,
            *,
            user_ids: List[str] = MISSING,
            user_logins: List[str] = MISSING,
            game_ids: List[str] = MISSING,
            stream_type: Literal['all', 'live'] = 'all',
            languages: List[str] = MISSING
    ) -> PaginatedRequest[Any, Stream]:
        """
        Gets all live streams.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes | Authorization Requirements |
        |-------------|-----------------|----------------------------|
        | App Access  | None            | None                       |
        | User Access | None            | None                       |

        Parameters
        ----------
        user_ids: List[str], Optional
            User IDs used to filter the list of streams.
            Maximum of 100 IDs.
        user_logins: List[str], Optional
            User login names used to filter the list of streams.
            Maximum of 100 login names.
        game_ids: List[str], Optional
            Game (category) IDs used to filter the list of streams.
            Maximum of 100 IDs.
        stream_type: Literal['all', 'live']
            The type of stream to filter the list of streams by. Possible values are: 'all', 'live'.
            Default is 'all'.
        languages: List[str], Optional
            Language codes used to filter the list of streams.
            Use ISO 639-1 two-letter code (e.g., 'en' for English). Use 'other' if the language is not supported.
            Maximum of 100 language codes.

        Returns
        -------
        PaginatedRequest[Any, Stream]
            A paginated collection of Stream objects.

        Raises
        ------
        ValueError
            If any parameter set exceeds 100 items, or if no filter parameters are provided.
        TokenError
            If missing a valid app access token or user access token.
        BadRequest
            If any user ID, login name, game ID, or language code is not valid, or if the type parameter is invalid.
        Unauthorized
            If the token is invalid or expired.
        """
        user_ids = user_ids or []
        user_logins = user_logins or []
        game_ids = game_ids or []
        languages = languages or []
        for param_name, param_set in [
            ('user_ids', user_ids),
            ('user_logins', user_logins),
            ('game_ids', game_ids),
            ('languages', languages)
        ]:
            if len(param_set) > 100:
                raise ValueError(f"{param_name} must not exceed 100 items")

        if len(user_ids) + len(user_logins) + len(game_ids) == 0:
            raise ValueError("At least one of user_ids, user_logins, or game_ids must be provided")

        paginated_request = self._state.http.get_streams(
            self.id,
            user_ids=user_ids,
            user_logins=user_logins,
            game_ids=game_ids,
            stream_type=stream_type,
            languages=languages,
            fetch_limit=MISSING
        )
        return paginated_request.transform(lambda data: list(Stream(item) for item in data['data']))

    async def get_content_classification_labels(
            self,
            locale: Literal['bg-BG', 'cs-CZ', 'da-DK', 'de-DE', 'el-GR', 'en-GB', 'en-US',
            'es-ES', 'es-MX', 'fi-FI', 'fr-FR', 'hu-HU', 'it-IT', 'ja-JP',
            'ko-KR', 'nl-NL', 'no-NO', 'pl-PL', 'pt-BR', 'pt-PT', 'ro-RO', 'ru-RU',
            'sk-SK', 'sv-SE', 'th-TH', 'tr-TR', 'vi-VN', 'zh-CN', 'zh-TW'] = 'en-US'
    ) -> List[ContentClassificationLabel]:
        """
        Gets information about Twitch content classification labels.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes | Authorization Requirements |
        |-------------|-----------------|----------------------------|
        | App Access  | None            | None                       |
        | User Access | None            | None                       |

        Parameters
        ----------
        locale: str
            Locale for the Content Classification Labels.
            Possible values:
            'bg-BG', 'cs-CZ', 'da-DK', 'de-DE', 'el-GR', 'en-GB',
            'en-US', 'es-ES', 'es-MX', 'fi-FI', 'fr-FR', 'hu-HU', 'it-IT', 'ja-JP',
            'ko-KR', 'nl-NL', 'no-NO', 'pl-PL', 'pt-BR', 'pt-PT', 'ro-RO', 'ru-RU',
            'sk-SK', 'sv-SE', 'th-TH', 'tr-TR', 'vi-VN', 'zh-CN', 'zh-TW'

        Returns
        -------
        List[ContentClassificationLabel]
            A list of ContentClassificationLabel objects containing information about
            the available content classification labels.

        Raises
        ------
        TokenError
            If missing a valid app access token or user access token.
        BadRequest
            If the locale is invalid.
        Unauthorized
            If the token is invalid or expired.
        """
        data = await self._state.http.get_content_classification_labels(self.id, locale=locale)
        return list(ContentClassificationLabel(label) for label in data['data'])

    def get_channel_stream_schedule(
            self,
            user_id: str,
            segment_ids: List[str] = MISSING,
            start_time: datetime = MISSING,
            limit: int | None = 25
    ) -> PaginatedRequest[Any, ChannelSchedule]:
        """
        Gets the broadcaster's streaming schedule.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes | Authorization Requirements |
        |-------------|-----------------|----------------------------|
        | App Access  | None            | None                       |
        | User Access | None            | None                       |

        Parameters
        ----------
        user_id: str
            The ID of the broadcaster that owns the streaming schedule you want to get.
        segment_ids: List[str], Optional
            The IDs of the scheduled segments to return. Maximum of 100 IDs.
        start_time: datetime.datetime, Optional
            The UTC date and time that identifies when in the broadcaster's schedule to start returning segments.
            If not specified, returns segments starting after the current UTC date and time.
            Naive datetime objects are treated as UTC.
        limit: int | None
            The maximum number of segments to fetch.

        Returns
        -------
        PaginatedRequest[Any, ChannelSchedule]
            A paginated collection containing the broadcaster's streaming schedule.

        Raises
        ------
        ValueError
            If segment_ids contains more than 100 IDs.
        TokenError
            If missing a valid app access token or user access token.
        BadRequest
            If the user_id or other parameters are invalid.
        Unauthorized
            If the Authorization header is missing, the access token is invalid,
            or the Client-Id header doesn't match the client ID in the token.
        NotFound
            If the broadcaster has not created a streaming schedule.
        """
        segment_ids = segment_ids or []
        if len(segment_ids) > 100:
            raise ValueError("segment_ids must not exceed 100 items")

        start_time_str = to_rfc3339_string(start_time) if start_time else MISSING

        paginated_request = self._state.http.get_channel_stream_schedule(
            self.id,
            broadcaster_id=user_id,
            segment_ids=segment_ids,
            start_time=start_time_str,
            fetch_limit=limit
        )
        return paginated_request.transform(lambda data: [ChannelSchedule(data['data'])])

    async def update_drops_entitlements(
            self,
            fulfillment_status: Literal["CLAIMED", "FULFILLED"],
            entitlement_ids: List[str]
    ) -> List[DropsEntitlementUpdate]:
        """
        Updates the Drop entitlement's fulfillment status.

        The following table identifies which entitlements are updated based on the type of access token used:

        - App: Updates all entitlements with benefits owned by the organization in the access token.

        - User: Updates all entitlements owned by the user in the access token and where the benefits
          are owned by the organization in the access token.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes | Authorization Requirements      |
        |-------------|-----------------|---------------------------------|
        | App Access  | None            | Client ID owned by organization |
        | User Access | drops:edit      | User member of organization     |

        Parameters
        ----------
        fulfillment_status: Literal["CLAIMED", "FULFILLED"]
            The fulfillment status to set the entitlements to. Possible values are:
        entitlement_ids:List[str]
            A list of IDs that identify the entitlements to update.

        Returns
        -------
        List[DropsEntitlementUpdate]
            A list of DropsEntitlementUpdate objects indicating which entitlements were successfully
            updated and those that weren't.

        Raises
        ------
        ValueError
            If entitlement_ids length exceeds 100.
        TokenError
            If missing a valid app access token or user access token.
            If the Client ID associated with the access token is not owned by a user who is a member
            of the organization that holds ownership of the game.
        BadRequest
            If the value in the fulfillment_status field is not valid.
            If the client in the access token is not associated with a known organization.
            If the owner of the client in the access token is not a member of the organization.
        Unauthorized
            If the access token is not valid.
            If the ID in the Client-Id header must match the Client ID in the access token.
        """
        if not (1 <= len(entitlement_ids) <= 100):
            raise ValueError(f"entitlement_ids length must be between 1 and 100")

        data = await self._state.http.update_drops_entitlements(
            self.id,
            entitlement_ids=entitlement_ids,
            fulfillment_status=fulfillment_status
        )
        return list(DropsEntitlementUpdate(update_data) for update_data in data['data'] or [])

    async def create_eventsub_subscription(
            self,
            subscription_type: str,
            subscription_version: str,
            transport: Dict[str, Any],
            condition: Dict[str, Any]
    ) -> List[EventSubSubscription | List[int]]:
        """
        Creates an EventSub subscription to receive notifications when events occur.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes | Authorization Requirements |
        |-------------|-----------------|----------------------------|
        | App Access  | Varies by type  | For webhook/conduit        |
        | User Access | Varies by type  | For websocket              |

        Parameters
        ----------
        subscription_type: str
            The type of subscription to create. For a list of subscription types,
            see Subscription Types in the Twitch API documentation.
        subscription_version: str
            The version number that identifies the definition of the subscription's data.
        transport: Dict[str, Any]
            The transport details used to send the notifications.
            Must contain 'method' (either 'webhook' or 'websocket') and additional fields based on the method:
            - For webhook: 'callback' (URL) and optionally 'secret'
            - For websocket: 'session_id'
        condition: Dict[str, Any]
            The subscription's parameter values. Contents are determined by the subscription type.

        Returns
        -------
        List[EventSubSubscription | List[int]]
            A list containing:
            - The created EventSubSubscription object
            - A list of (total_subscriptions, total_cost, max_total_cost)

        Raises
        ------
        TokenError
            If using webhooks/conduits without an app access token, or if using WebSockets without a user access token.
        BadRequest
            If the request parameters are invalid or the subscription type/version is not supported.
        Unauthorized
            If the token is invalid or expired.
        Conflict
            If a subscription with the same type and condition already exists.
        Forbidden
            If the scope is insufficient for the subscription type.
        """
        from .eventsub.event import EventSubSubscription
        data = await self._state.http.create_eventsub_subscription(
            self.id,
            subscription_type=subscription_type,
            subscription_version=subscription_version,
            subscription_condition=condition,
            transport=transport,
        )
        return [EventSubSubscription(data['data'][0]), [data['total'], data['total_cost'], data['max_total_cost']]]

    @staticmethod
    def _to_eventsub_subscriptions(data: EventSubSubscriptionsDict) -> List[EventSubSubscription]:
        from .eventsub.event import EventSubSubscription
        return [EventSubSubscription(item) for item in data['data']]

    def get_eventsub_subscriptions(self, limit: int | None = 100) -> PaginatedRequest[Any, EventSubSubscription]:
        """
        Gets a list of all EventSub subscriptions that the client in the access token created.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes | Authorization Requirements |
        |-------------|-----------------|----------------------------|
        | App Access  | None            | For webhook/conduit        |
        | User Access | None            | For websocket              |

        Parameters
        ----------
        limit: int | None
            The maximum total number of EventSub subscriptions to fetch.

        Returns
        -------
        PaginatedRequest[Any, EventSubSubscription]
            A paginated collection of EventSubSubscription objects.

        Raises
        ------
        TokenError
            If using webhooks/conduits without an app access token, or if using WebSockets without a user access token.
        BadRequest
            If the request parameters are invalid.
        Unauthorized
            If the token is invalid or expired.
        """
        paginated_request = self._state.http.get_eventsub_subscriptions(
            self.id,
            fetch_limit=limit,
            subscription_id=MISSING,
            subscriptions_type=MISSING,
            subscription_user_id=MISSING,
            status=MISSING,
        )
        return paginated_request.transform(self._to_eventsub_subscriptions)

    def get_eventsub_subscriptions_by_status(
            self,
            status: Literal[
                'enabled',
                'webhook_callback_verification_pending',
                'webhook_callback_verification_failed',
                'notification_failures_exceeded',
                'authorization_revoked',
                'moderator_removed',
                'guest_star_moderator_removed',
                'user_removed',
                'chat_user_banned',
                'version_removed',
                'beta_maintenance',
                'websocket_disconnected',
                'websocket_failed_ping_pong',
                'websocket_received_inbound_traffic',
                'websocket_connection_unused',
                'websocket_internal_error',
                'websocket_network_timeout',
                'websocket_network_error',
                'websocket_failed_to_reconnect',
                'conduit_deleted',
            ],
            limit: int | None = 100
    ) -> PaginatedRequest[Any, EventSubSubscription]:
        """
        Gets a list of EventSub subscriptions filtered by status.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes | Authorization Requirements |
        |-------------|-----------------|----------------------------|
        | App Access  | None            | For webhook/conduit        |
        | User Access | None            | For websocket              |

        Parameters
        ----------
        status: str
            Filter subscriptions by its status. Possible values are:
            'enabled', 'webhook_callback_verification_pending', 'webhook_callback_verification_failed',
            'notification_failures_exceeded', 'authorization_revoked', 'moderator_removed',
            'guest_star_moderator_removed', 'user_removed', 'chat_user_banned', 'version_removed',
            'beta_maintenance', 'websocket_disconnected', 'websocket_failed_ping_pong',
            'websocket_received_inbound_traffic', 'websocket_connection_unused',
            'websocket_internal_error', 'websocket_network_timeout', 'websocket_network_error',
            'websocket_failed_to_reconnect', 'conduit_deleted'
        limit: int | None
            The maximum total number of EventSub subscriptions to fetch.

        Returns
        -------
        PaginatedRequest[Any, EventSubSubscription]
            A paginated collection of EventSubSubscription objects.

        Raises
        ------
        TokenError
            If using webhooks/conduits without an app access token, or if using WebSockets without a user access token.
        BadRequest
            If the request parameters are invalid.
        Unauthorized
            If the token is invalid or expired.
        """
        paginated_request = self._state.http.get_eventsub_subscriptions(
            self.id,
            status=status,
            fetch_limit=limit,
            subscription_id=MISSING,
            subscriptions_type=MISSING,
            subscription_user_id=MISSING
        )
        return paginated_request.transform(self._to_eventsub_subscriptions)

    def get_eventsub_subscriptions_by_type(
            self,
            subscriptions_type: str,
            limit: int | None = 100
    ) -> PaginatedRequest[Any, EventSubSubscription]:
        """
        Gets a list of EventSub subscriptions filtered by subscription type.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes | Authorization Requirements |
        |-------------|-----------------|----------------------------|
        | App Access  | None            | For webhook/conduit        |
        | User Access | None            | For websocket              |

        Parameters
        ----------
        subscriptions_type: str
            Filter subscriptions by subscription type. For a list of subscription types, see Subscription Types.
        limit: int | None
            The maximum total number of EventSub subscriptions to fetch.

        Returns
        -------
        PaginatedRequest[Any, EventSubSubscription]
            A paginated collection of EventSubSubscription objects.

        Raises
        ------
        TokenError
            If using webhooks/conduits without an app access token, or if using WebSockets without a user access token.
        BadRequest
            If the request parameters are invalid.
        Unauthorized
            If the token is invalid or expired.
        """
        paginated_request = self._state.http.get_eventsub_subscriptions(
            self.id,
            subscriptions_type=subscriptions_type,
            fetch_limit=limit,
            subscription_id=MISSING,
            subscription_user_id=MISSING,
            status=MISSING
        )
        return paginated_request.transform(self._to_eventsub_subscriptions)

    def get_eventsub_subscriptions_by_user_id(
            self,
            user_id: str,
            limit: int | None = 100
    ) -> PaginatedRequest[Any, EventSubSubscription]:
        """
        Gets a list of EventSub subscriptions filtered by user ID.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes | Authorization Requirements |
        |-------------|-----------------|----------------------------|
        | App Access  | None            | For webhook/conduit        |
        | User Access | None            | For websocket              |

        Parameters
        ----------
        user_id: str
            Filter subscriptions by user ID. The response contains subscriptions where this ID matches
            a user ID that you specified in the Condition object when you created the subscription.
        limit: int | None
            The maximum total number of EventSub subscriptions to fetch.

        Returns
        -------
        PaginatedRequest[Any, EventSubSubscription]
            A paginated collection of EventSubSubscription objects.

        Raises
        ------
        TokenError
            If using webhooks/conduits without an app access token, or if using WebSockets without a user access token.
        BadRequest
            If the request parameters are invalid.
        Unauthorized
            If the token is invalid or expired.
        """
        paginated_request = self._state.http.get_eventsub_subscriptions(
            self.id,
            subscription_user_id=user_id,
            fetch_limit=limit,
            subscription_id=MISSING,
            status=MISSING,
            subscriptions_type=MISSING
        )
        return paginated_request.transform(self._to_eventsub_subscriptions)

    async def get_eventsub_subscription_by_id(self, subscription_id: str) -> EventSubSubscription | None:
        """
        Gets a specific EventSub subscription by its ID.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes | Authorization Requirements |
        |-------------|-----------------|----------------------------|
        | App Access  | None            | For webhook/conduit        |
        | User Access | None            | For websocket              |

        Parameters
        ----------
        subscription_id: str
            Returns an array with the subscription matching the ID (as long as it is owned by the client
            making the request), or an empty array if there is no matching subscription.

        Returns
        -------
        EventSubSubscription | None
            The EventSub subscription if found, None if not found or not owned by the client.

        Raises
        ------
        TokenError
            If using webhooks/conduits without an app access token, or if using WebSockets without a user access token.
        BadRequest
            If the request parameters are invalid.
        Unauthorized
            If the token is invalid or expired.
        NotFound
            If the subscription was not found.
        """
        paginated_request = self._state.http.get_eventsub_subscriptions(
            self.id,
            subscription_id=subscription_id,
            fetch_limit=1,
            subscriptions_type=MISSING,
            subscription_user_id=MISSING,
            status=MISSING
        )
        paginated_request = paginated_request.transform(self._to_eventsub_subscriptions)
        subscriptions = await paginated_request.next()
        return subscriptions[0] if subscriptions else None

    async def get_eventsub_subscriptions_summary(self) -> List[int]:
        """
        Gets summary information about your EventSub subscriptions including totals and costs.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes | Authorization Requirements |
        |-------------|-----------------|----------------------------|
        | App Access  | None            | For webhook/conduit        |
        | User Access | None            | For websocket              |

        Returns
        -------
        List[int]
            A list containing (total, total_cost, max_total_cost):
            - total: The total number of subscriptions that you've created
            - total_cost: The sum of all of your subscription costs
            - max_total_cost: The maximum total cost that you're allowed to incur for all subscriptions

        Raises
        ------
        TokenError
            If using webhooks/conduits without an app access token, or if using WebSockets without a user access token.
        BadRequest
            If the request parameters are invalid.
        Unauthorized
            If the token is invalid or expired.
        """
        paginated_request = self._state.http.get_eventsub_subscriptions(
            self.id,
            subscription_id=MISSING,
            fetch_limit=1,
            subscriptions_type=MISSING,
            subscription_user_id=MISSING,
            status=MISSING
        )
        paginated_request = paginated_request.transform(lambda response: [response])
        data = await paginated_request.next()
        if not data:
            return [0, 0, 0]
        summary = data[0]
        return [summary['total'], summary['total_cost'], summary['max_total_cost']]

    async def delete_eventsub_subscription(self, subscription_id: str) -> None:
        """
        Deletes an EventSub subscription.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes | Authorization Requirements |
        |-------------|-----------------|----------------------------|
        | App Access  | None            | For webhook/conduit        |
        | User Access | None            | For websocket              |

        Parameters
        ----------
        subscription_id: str
            The ID of the subscription to delete.

        Raises
        ------
        TokenError
            If using webhooks without an app access token, or if using WebSockets without a user access token.
        BadRequest
            If the subscription_id parameter is missing or invalid.
        Unauthorized
            If the Authorization header is missing, the access token is not valid,
            or the Client-Id header doesn't match the client ID in the access token.
        NotFound
            If the subscription was not found.
        """
        await self._state.http.delete_eventsub_subscription(self.id, subscription_id=subscription_id)

    def get_extension_live_channels(self, extension_id: str, limit: int | None = 100) -> PaginatedRequest[
        ..., ExtensionLiveChannel]:
        """
        Gets a list of broadcasters that are streaming live and have installed or activated the specified extension.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes | Authorization Requirements |
        |-------------|-----------------|----------------------------|
        | App Access  | None            | None                       |
        | User Access | None            | None                       |

        Parameters
        ----------
        extension_id: str
            The ID of the extension whose installed or activated channels you want to get.
        limit: int | None
            The maximum number of items to return.

        Returns
        -------
        PaginatedRequest[Any, ExtensionLiveChannel]
            A paginated collection of ExtensionLiveChannel objects.

        Raises
        ------
        TokenError
            If missing a valid app access token or user access token.
        BadRequest
            If extension_id is missing or invalid.
        Unauthorized
            If the token is invalid or expired.
        """
        paginated_request = self._state.http.get_extension_live_channels(
            self.id,
            extension_id=extension_id,
            fetch_limit=limit
        )
        return paginated_request.transform(lambda data: list(ExtensionLiveChannel(item) for item in data['data']))

    async def get_extension_channel_configuration(self, broadcaster_id: str,
                                                  extension_id: str) -> ExtensionConfigurationSegment:
        """
        Gets the configuration of the extension on the specified channel.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes | Authorization Requirements |
        |-------------|-----------------|----------------------------|
        | App Access  | None            | None                       |
        | User Access | None            | None                       |

        Parameters
        ----------
        broadcaster_id: str
            The ID of the broadcaster (channel) whose extension configuration you want to get.
        extension_id: str
            The ID of the extension whose configuration you want to get.

        Returns
        -------
        ExtensionConfigurationSegment
            The extension configuration on the channel.

        Raises
        ------
        TokenError
            If missing a valid app access token or user access token.
        BadRequest
            If parameters are invalid.
        Unauthorized
            If the token is invalid or expired.
        NotFound
            If the configuration was not found.
        """
        data = await self._state.http.get_extension_channel_configuration(
            self.id,
            broadcaster_id=broadcaster_id,
            extension_id=extension_id
        )
        return ExtensionConfigurationSegment(data['data'][0])


class AppAPI(BaseAPI):
    def __init__(self, app_user_id: str, *, state: ConnectionState) -> None:
        super().__init__(app_user_id, state=state)

    async def get_client_credentials_token(self) -> AppAccessToken:
        """
        Gets an app access token using the client credentials grant flow.

        The client ID and client secret configured on the application are used
        automatically; you do not need to pass them.

        Returns
        -------
        AppAccessToken
            The app access token and its metadata.

        Raises
        ------
        BadRequest
            If the client ID is invalid.
        Forbidden
            If the client secret is invalid.
        Unauthorized
            If the client credentials are invalid.
        """
        data = await self._state.http.get_client_credentials_token(self.id)
        return AppAccessToken(data)

    async def exchange_authorization_code(self, code: str, redirect_uri: str) -> UserAccessToken:
        """
        Exchanges an authorization code for a user access token.

        Parameters
        ----------
        code: str
            The authorization code returned to the redirect URI.
        redirect_uri: str
            The redirect URI used during the authorization request. It must match exactly.

        Returns
        -------
        UserAccessToken
            The user access token, refresh token, and granted scopes.

        Raises
        ------
        BadRequest
            If the authorization code is invalid, expired, or the redirect URI does not match.
        Unauthorized
            If the client credentials are invalid.
        """
        data = await self._state.http.exchange_authorization_code(self.id, code=code, redirect_uri=redirect_uri)
        return UserAccessToken(data)

    async def exchange_pkce_authorization_code(
            self,
            code: str,
            redirect_uri: str,
            code_verifier: str
    ) -> UserAccessToken:
        """
        Exchanges a PKCE authorization code for a user access token.

        Parameters
        ----------
        code: str
            The authorization code returned to the redirect URI.
        redirect_uri: str
            The redirect URI used during the authorization request. It must match exactly.
        code_verifier: str
            The PKCE code verifier used to generate the authorization code challenge.

        Returns
        -------
        UserAccessToken
            The user access token, refresh token, and granted scopes.

        Raises
        ------
        BadRequest
            If the authorization code, redirect URI, or code verifier is invalid.
        Unauthorized
            If the client credentials are invalid.
        """
        data = await self._state.http.exchange_pkce_authorization_code(
            self.id,
            code=code,
            redirect_uri=redirect_uri,
            code_verifier=code_verifier
        )
        return UserAccessToken(data)

    async def request_device_code(self, scopes: Iterable[str] = ()) -> DeviceAuthorization:
        """
        Requests a device code for the device code grant flow.

        Parameters
        ----------
        scopes: Iterable[str]
            The scopes to request. If empty, no scopes are requested.

        Returns
        -------
        DeviceAuthorization
            The device code, user code, verification URI, and polling interval.

        Raises
        ------
        BadRequest
            If the client ID or scopes are invalid.
        Forbidden
            If the client is not authorized for the device code flow.
        """
        data = await self._state.http.request_device_code(self.id, scopes=scopes)
        return DeviceAuthorization(data)

    async def exchange_device_code(self, device_code: str) -> UserAccessToken:
        """
        Exchanges a device code for a user access token.

        Parameters
        ----------
        device_code: str
            The device code returned by :meth:`request_device_code`.

        Returns
        -------
        UserAccessToken
            The user access token, refresh token, and granted scopes.

        Raises
        ------
        BadRequest
            If the device code is invalid, expired, or the user has not authorized yet.
        Unauthorized
            If the client credentials are invalid.
        """
        data = await self._state.http.exchange_device_code(self.id, device_code=device_code)
        return UserAccessToken(data)

    async def validate_access_token(self, token: str) -> ValidateToken:
        """
        Validates an access token.

        Parameters
        ----------
        token: str
            The access token to validate.

        Returns
        -------
        ValidateToken
            Information about the token, including its owner, scopes, and expiry.

        Raises
        ------
        Unauthorized
            If the token is invalid.
        """
        data = await self._state.http.validate_access_token(self.id, token=token)
        return ValidateToken(data)

    async def refresh_access_token(self, refresh_token: str) -> UserAccessToken:
        """
        Refreshes a user access token.

        Parameters
        ----------
        refresh_token: str
            The refresh token used to obtain a new access token.

        Returns
        -------
        UserAccessToken
            The new user access token and refresh token.

        Raises
        ------
        BadRequest
            If the refresh token is invalid.
        Unauthorized
            If the refresh token is expired or invalid.
        """
        data = await self._state.http.refresh_access_token(self.id, refresh_token=refresh_token)
        return UserAccessToken(data)

    async def revoke_access_token(self, token: str) -> None:
        """
        Revokes an access token.

        Parameters
        ----------
        token: str
            The access token to revoke.

        Raises
        ------
        BadRequest
            If the access token is invalid.
        """
        await self._state.http.revoke_access_token(self.id, token=token)

    async def send_chat_message(
            self,
            broadcaster_id: str,
            sender_id: str,
            message: str,
            reply_message_id: str = MISSING,
            for_source_only: bool = MISSING
    ) -> SentChatMessage:
        """
        Sends a message to the broadcaster's chat room using an app access token.

        ???+ tip

            This method is safer than sending messages directly as it only works in
            channels that have explicitly authorized your app.

        Token and Authorization Requirements::

        | Token Type | Required Scopes         | Authorization Requirements                       |
        |------------|-------------------------|--------------------------------------------------|
        | App Access | user:write:chat         | Token holder can send to chat                    |
        |            | user:bot                | Required from chatting user                      |
        |            | channel:bot             | Required from broadcaster or moderator status    |

        Parameters
        ----------
        broadcaster_id: str
            The ID of the broadcaster whose chat room the message will be sent to.
        sender_id: str
            The ID of the user sending the message. This ID must match the user ID
            in the user access token.
        message: str
            The message to send. Max 500 characters. Can include emoticons using
            their case-sensitive names without colons (e.g., bleedPurple).
        reply_message_id: str, Optional
            The ID of the message to reply to.
        for_source_only: bool, Optional
            Whether the message is sent only to the source channel. Note: This parameter
            can only be set when using an App Access Token. Default behavior changes
            to True on May 19, 2025.

        Returns
        -------
        SentChatMessage
            The status of the sent-message.

        Raises
        ------
        ValueError
            If message length > 500.
        TokenError
            If missing app token with required scopes.
        BadRequest
            If invalid parameters or message content.
        Unauthorized
            If the token is invalid or expired.
        Forbidden
            If not permitted to send messages to this chat room.
        """
        if len(message) > 500:
            raise ValueError("message must be <= 500 characters")

        data = await self._state.http.send_chat_message(
            self.id,
            broadcaster_id=broadcaster_id,
            sender_id=sender_id,
            message=message,
            reply_parent_message_id=reply_message_id,
            for_source_only=for_source_only
        )
        return SentChatMessage(data['data'][0])

    def get_drops_entitlements(
            self,
            entitlement_ids: List[str] = MISSING,
            user_id: str = MISSING,
            game_id: str = MISSING,
            fulfillment_status: Literal['CLAIMED', 'FULFILLED'] = MISSING,
            limit: int | None = 1000
    ) -> PaginatedRequest[Any, DropsEntitlement]:
        """
        Gets an organization's list of entitlements that have been granted to a game, a user, or both.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes | Authorization Requirements   |
        |-------------|-----------------|------------------------------|
        | App Access  | None            | Client owned by organization |

        Note
        ----
        Entitlements are returned unsorted. Use fulfillment_status and game_id to filter results.
        To retrieve entitlements for a specific game, use the game_id parameter to filter results.

        Parameters
        ----------
        entitlement_ids: List[str], Optional
            IDs that identify the entitlements to get.
            Maximum of 100 IDs.
        user_id: str, Optional
            An ID that identifies a user that was granted entitlements.
        game_id: str, Optional
            An ID that identifies a game that offered entitlements.
        fulfillment_status: Literal['CLAIMED', 'FULFILLED'], Optional
            The entitlement's fulfillment status. Used to filter the list to only those with the specified status.
            Possible values are: 'CLAIMED', 'FULFILLED'.
        limit: int | None
            The maximum total number of drops entitlements to fetch.

        Returns
        -------
        PaginatedRequest[Any, DropsEntitlement]
            A paginated collection of DropsEntitlement objects.

        Raises
        ------
        ValueError
            If ids length exceeds 100.
        TokenError
            If missing a valid app access token.
        BadRequest
            If the fulfillment_status value is not valid, or client is not associated with a known organization,
            or owner of client is not a member of organization.
        Unauthorized
            If Client-Id header doesn't match the Client ID in the access token, or Authorization header is missing,
            or access token is not valid.
        Forbidden
            If organization doesn't own the game specified in game_id, or organization doesn't own the entitlements
            specified in ids.
        """
        entitlement_ids = entitlement_ids or []
        if len(entitlement_ids) > 100:
            raise ValueError("entitlement_ids must not exceed 100 items")

        paginated_request = self._state.http.get_drops_entitlements(
            self.id,
            entitlement_ids=entitlement_ids,
            target_user_id=user_id,
            game_id=game_id,
            fulfillment_status=fulfillment_status,
            fetch_limit=limit
        )
        return paginated_request.transform(lambda data: list(
            DropsEntitlement(item) for item in data['data']
        ))

    async def get_conduits(self) -> List[Conduit]:
        """
        Gets information about the conduits for EventSub.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes | Authorization Requirements |
        |-------------|-----------------|----------------------------|
        | App Access  | None            | None                       |

        Returns
        -------
        List[Conduit]
            A list of Conduit objects.

        Raises
        ------
        TokenError
            If missing a valid app access token.
        Unauthorized
            If the token is invalid or expired.
        """
        data = await self._state.http.get_conduits(self.id)
        return list(Conduit(conduit) for conduit in data['data'])

    async def create_conduit(self, shard_count: int) -> Conduit:
        """
        Creates a conduit for EventSub.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes | Authorization Requirements |
        |-------------|-----------------|----------------------------|
        | App Access  | None            | None                       |

        Parameters
        ----------
        shard_count: int
            The number of shards to create. Max 20000.

        Returns
        -------
        Conduit
            The created Conduit.

        Raises
        ------
        ValueError
            If shard_count > 20000.
        TokenError
            If missing a valid app access token.
        BadRequest
            If shard_count is invalid.
        Unauthorized
            If the token is invalid or expired.
        RateLimited
            reached the maximum conduits allowed.
        """
        if shard_count > 20000:
            raise ValueError("shard_count must be <= 20000")
        data = await self._state.http.create_conduit(self.id, shard_count=shard_count)
        return Conduit(data['data'][0])

    async def update_conduit(self, conduit_id: str, shard_count: int) -> Conduit:
        """
        Updates a conduit's shard count.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes | Authorization Requirements |
        |-------------|-----------------|----------------------------|
        | App Access  | None            | None                       |

        Parameters
        ----------
        conduit_id: str
            The ID of the conduit to update.
        shard_count: int
            The new number of shards. Max 20000.

        Returns
        -------
        Conduit
            The updated Conduit.

        Raises
        ------
        ValueError
            If shard_count > 20000.
        TokenError
            If missing a valid app access token.
        BadRequest
            If conduit_id or shard_count is invalid.
        Unauthorized
            If the token is invalid or expired.
        NotFound
            If the conduit was not found.
        """
        if shard_count > 20000:
            raise ValueError("shard_count must be <= 20000")
        data = await self._state.http.update_conduit(self.id, conduit_id=conduit_id, shard_count=shard_count)
        return Conduit(data['data'][0])

    async def delete_conduit(self, conduit_id: str) -> None:
        """
        Deletes a conduit.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes | Authorization Requirements |
        |-------------|-----------------|----------------------------|
        | App Access  | None            | None                       |

        Parameters
        ----------
        conduit_id: str
            The ID of the conduit to delete.

        Raises
        ------
        TokenError
            If missing a valid app access token.
        BadRequest
            If conduit_id is invalid.
        Unauthorized
            If the token is invalid or expired.
        NotFound
            If the conduit was not found.
        """
        await self._state.http.delete_conduit(self.id, conduit_id=conduit_id)

    def get_conduit_shards(
            self,
            conduit_id: str,
            status: str = MISSING,
            limit: int | None = 100
    ) -> PaginatedRequest[Any, ConduitShard]:
        """
        Gets the shards for a conduit.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes | Authorization Requirements |
        |-------------|-----------------|----------------------------|
        | App Access  | None            | None                       |

        Parameters
        ----------
        conduit_id: str
            The ID of the conduit.
        status: str, Optional
            Filter by shard status.
        limit: int | None
            The maximum number of shards to return.

        Returns
        -------
        PaginatedRequest[Any, ConduitShard]
            A paginated collection of ConduitShard objects.

        Raises
        ------
        TokenError
            If missing a valid app access token.
        BadRequest
            If conduit_id or status is invalid.
        Unauthorized
            If the token is invalid or expired.
        NotFound
            If the conduit was not found.
        """
        paginated_request = self._state.http.get_conduit_shards(
            self.id,
            conduit_id=conduit_id,
            status=status,
            fetch_limit=limit
        )
        return paginated_request.transform(lambda data: list(ConduitShard(item) for item in data['data']))

    async def update_conduit_shards(self, conduit_id: str, shards: List[Dict[str, Any]]) -> ConduitShardUpdate:
        """
        Updates the shards for a conduit.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes | Authorization Requirements |
        |-------------|-----------------|----------------------------|
        | App Access  | None            | None                       |

        Parameters
        ----------
        conduit_id: str
            The ID of the conduit.
        shards: List[Dict[str, Any]]
            The list of shard updates.

        Returns
        -------
        ConduitShardUpdate
            The update status.

        Raises
        ------
        TokenError
            If missing a valid app access token.
        BadRequest
            If conduit_id or shards are invalid.
        Unauthorized
            If the token is invalid or expired.
        NotFound
            If the conduit was not found.
        """
        data = await self._state.http.update_conduit_shards(
            self.id,
            conduit_id=conduit_id,
            shards=shards
        )
        return ConduitShardUpdate(data)

    def get_extension_transactions(
            self,
            extension_id: str,
            transaction_ids: List[str] = MISSING,
            limit: int | None = 100
    ) -> PaginatedRequest[Any, ExtensionTransaction]:
        """
        Gets transactions for the specified extension.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes | Authorization Requirements            |
        |-------------|-----------------|---------------------------------------|
        | App Access  | None            | Client ID matches extension client ID |

        Parameters
        ----------
        extension_id: str
            The ID of the extension.
        transaction_ids: List[str], Optional
            Transaction IDs to look up. Max 100.
        limit: int | None
            The maximum number of items to return.

        Returns
        -------
        PaginatedRequest[Any, ExtensionTransaction]
            A paginated collection of ExtensionTransaction objects.

        Raises
        ------
        ValueError
            If transaction_ids > 100.
        TokenError
            If missing token.
        BadRequest
            If extension_id or transaction_ids are invalid.
        Unauthorized
            If token invalid or client ID mismatch.
        """
        transaction_ids = transaction_ids or []
        if len(transaction_ids) > 100:
            raise ValueError("transaction_ids must not exceed 100 items")

        paginated_request = self._state.http.get_extension_transactions(
            self.id,
            extension_id=extension_id,
            transaction_ids=transaction_ids,
            fetch_limit=limit
        )
        return paginated_request.transform(lambda data: list(
            ExtensionTransaction(item) for item in data['data']))

    async def get_extension_bits_products(
            self,
            extension_id: str,
            should_include_all: bool = False
    ) -> List[ExtensionBitsProduct]:
        """
        Gets the Bits products for the specified extension.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes | Authorization Requirements            |
        |-------------|-----------------|---------------------------------------|
        | App Access  | None            | Client ID matches extension client ID |

        Parameters
        ----------
        extension_id: str
            The ID of the extension.
        should_include_all: bool
            Whether to include expired products.

        Returns
        -------
        List[ExtensionBitsProduct]
            A list of ExtensionBitsProduct objects.

        Raises
        ------
        TokenError
            If missing token.
        BadRequest
            The ID in the Client-Id header must belong to an extension.
        Unauthorized
            If token invalid or client ID mismatch.
        """
        data = await self._state.http.get_extension_bits_products(
            self.id,
            extension_id=extension_id,
            should_include_all=should_include_all
        )
        return list(ExtensionBitsProduct(item) for item in data['data'])

    async def update_extension_bits_product(
            self,
            extension_id: str,
            sku: str,
            cost: Dict[str, Any],
            name: str,
            in_development: bool = False,
            display_name: str = MISSING,
            expiration: str = MISSING,
            is_broadcast: bool = False
    ) -> ExtensionBitsProduct:
        """
        Updates or creates a Bits product for the extension.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes | Authorization Requirements            |
        |-------------|-----------------|---------------------------------------|
        | App Access  | None            | Client ID matches extension client ID |

        Parameters
        ----------
        extension_id: str
            The ID of the extension.
        sku: str
            The SKU of the product.
        cost: Dict[str, Any]
            The cost of the product.
        name: str
            The name of the product.
        in_development: bool
            Whether the product is in development.
        display_name: str, Optional
            The display name.
        expiration: str, Optional
            The expiration date.
        is_broadcast: bool
            Whether the product is broadcast.

        Returns
        -------
        ExtensionBitsProduct
            The updated or created product.

        Raises
        ------
        TokenError
            If missing token.
        BadRequest
            If parameters are invalid.
        Unauthorized
            If token invalid or client ID mismatch.
        """
        data = await self._state.http.update_extension_bits_product(
            self.id,
            extension_id=extension_id,
            sku=sku,
            cost=cost,
            name=name,
            in_development=in_development,
            display_name=display_name,
            expiration=expiration,
            is_broadcast=is_broadcast
        )
        return ExtensionBitsProduct(data['data'][0])

    async def get_user_authorizations(self, user_ids: List[str]) -> List[UserAuthorization]:
        """
        Gets the authorization scopes that the specified user(s) have granted the application.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes | Authorization Requirements |
        |-------------|-----------------|----------------------------|
        | App Access  | None            | None                       |

        Parameters
        ----------
        user_ids: List[str]
            The ID of the user(s) you want to check authorization for.
            Maximum of 10 IDs allowed.

        Returns
        -------
        List[UserAuthorization]
            A list of UserAuthorization objects containing user information and their authorized scopes.

        Raises
        ------
        ValueError
            If user_ids length exceeds 10.
        TokenError
            If missing a valid app access token.
        BadRequest
            If invalid parameters or missing parameters.
        Unauthorized
            If the access token is not valid, or Authorization header is required and must specify an app access token.
        Forbidden
            If the client-id in the header must match the client ID in the access token.
        """
        if not (1 <= len(user_ids) <= 10):
            raise ValueError("user_ids length must be between 1 and 10")

        data = await self._state.http.get_user_authorizations(self.id, user_ids=user_ids)
        return list(UserAuthorization(item) for item in data['data'] or [])


class UserAPI(BaseAPI):
    if TYPE_CHECKING:
        _state: ClientUserConnectionState

    __slots__ = ('__weakref__',)

    def __init__(self, user_id: str, *, state: ClientUserConnectionState) -> None:
        super().__init__(user_id, state=state)
        self.id: str = user_id

    async def add_suspicious_user_status(
            self,
            target_user_id: str,
            status: Literal['ACTIVE_MONITORING', 'RESTRICTED'],
            moderator_id: str = MISSING,
            broadcaster_id: str = MISSING
    ) -> SuspiciousChatUser:
        return await super().add_suspicious_user_status(
            target_user_id=target_user_id,
            status=status,
            moderator_id=moderator_id or self.id,
            broadcaster_id=broadcaster_id or self.id
        )

    async def remove_suspicious_user_status(
            self,
            target_user_id: str,
            moderator_id: str = MISSING,
            broadcaster_id: str = MISSING
    ) -> SuspiciousChatUser:
        return await super().remove_suspicious_user_status(
            target_user_id=target_user_id,
            moderator_id=moderator_id or self.id,
            broadcaster_id=broadcaster_id or self.id
        )

    async def create_clip_from_vod(
            self,
            vod_id: str,
            vod_offset: int,
            title: str,
            broadcaster_id: str = MISSING,
            editor_id: str = MISSING,
            duration: float = MISSING
    ) -> CreatedClip:
        return await super().create_clip_from_vod(
            broadcaster_id=broadcaster_id or self.id,
            vod_id=vod_id,
            vod_offset=vod_offset,
            title=title,
            editor_id=editor_id,
            duration=duration
        )

    async def get_clips_downloads(
            self,
            broadcaster_id: str,
            clip_ids: List[str],
            editor_id: str = MISSING
    ) -> List[ClipDownload]:
        return await super().get_clips_downloads(
            broadcaster_id=broadcaster_id,
            clip_ids=clip_ids,
            editor_id=editor_id or self.id
        )

    async def delete_eventsub_subscription(self, subscription_id: str) -> None:
        await super().delete_eventsub_subscription(subscription_id)
        await self._state.remove_subscription(subscription_id=subscription_id, cost=None)

    async def get_channel_emotes(self, user_id: str = MISSING) -> List[Emote]:
        return await super().get_channel_emotes(user_id or self.id)

    async def get_channel_chat_badges(self, user_id: str = MISSING) -> List[ChatBadgeSet]:
        return await super().get_channel_chat_badges(user_id or self.id)

    async def get_chat_settings(self, user_id: str = MISSING) -> ChatSettings:
        return await super().get_chat_settings(user_id or self.id)

    async def get_shared_chat_session(self, user_id: str = MISSING) -> SharedChatSession | None:
        return await super().get_shared_chat_session(user_id or self.id)

    async def get_user_chat_color(self, user_ids: List[str] = MISSING) -> List[UserChatColor]:
        return await super().get_user_chat_color(user_ids or [self.id])

    async def get_channel_information(self, user_ids: List[str] = MISSING) -> List[ChannelInformation]:
        return await super().get_channel_information(user_ids or [self.id])

    async def get_channel_teams(self, user_id: str = MISSING) -> List[ChannelTeam] | None:
        return await super().get_channel_teams(user_id or self.id)

    def get_channel_stream_schedule(
            self,
            user_id: str = MISSING,
            segment_ids: List[str] = MISSING,
            start_time: datetime = MISSING,
            limit: int | None = 25
    ) -> PaginatedRequest[Any, ChannelSchedule]:
        return super().get_channel_stream_schedule(user_id or self.id, segment_ids, start_time, limit)

    def get_clips_by_user_id(
            self,
            user_id: str = MISSING,
            started_at: datetime = MISSING,
            ended_at: datetime = MISSING,
            is_featured: bool = MISSING,
            limit: int | None = 100
    ) -> PaginatedRequest[Any, Clip]:
        return super().get_clips_by_user_id(user_id or self.id, started_at, ended_at, is_featured, limit)

    def get_videos_by_user_id(
            self,
            user_id: str = MISSING,
            language: str = MISSING,
            period: Literal['all', 'day', 'month', 'week'] = 'all',
            sort: Literal['time', 'trending', 'views'] = 'time',
            video_type: Literal['all', 'archive', 'highlight', 'upload'] = 'all',
            limit: int | None = 100
    ) -> PaginatedRequest[Any, Video]:
        return super().get_videos_by_user_id(user_id or self.id, language, period, sort, video_type, limit)

    def get_eventsub_subscriptions_by_user_id(
            self,
            user_id: str = MISSING,
            limit: int | None = 100
    ) -> PaginatedRequest[Any, EventSubSubscription]:
        return super().get_eventsub_subscriptions_by_user_id(user_id or self.id, limit)

    async def get_custom_power_ups(
            self,
            power_up_ids: List[str] = MISSING,
            only_manageable_rewards: bool = MISSING,
            broadcaster_id: str = MISSING
    ) -> List[CustomPowerUp]:
        return await super().get_custom_power_ups(
            broadcaster_id=broadcaster_id or self.id,
            power_up_ids=power_up_ids,
            only_manageable_rewards=only_manageable_rewards
        )

    async def create_custom_power_up(
            self,
            title: str,
            bits: int,
            prompt: str = MISSING,
            is_enabled: bool = MISSING,
            background_color: str = MISSING,
            is_user_input_required: bool = MISSING,
            is_max_per_stream_enabled: bool = MISSING,
            max_per_stream: int = MISSING,
            is_max_per_user_per_stream_enabled: bool = MISSING,
            max_per_user_per_stream: int = MISSING,
            is_global_cooldown_enabled: bool = MISSING,
            global_cooldown_seconds: int = MISSING,
            broadcaster_id: str = MISSING
    ) -> CustomPowerUp:
        return await super().create_custom_power_up(
            broadcaster_id=broadcaster_id or self.id,
            title=title,
            bits=bits,
            prompt=prompt,
            is_enabled=is_enabled,
            background_color=background_color,
            is_user_input_required=is_user_input_required,
            is_max_per_stream_enabled=is_max_per_stream_enabled,
            max_per_stream=max_per_stream,
            is_max_per_user_per_stream_enabled=is_max_per_user_per_stream_enabled,
            max_per_user_per_stream=max_per_user_per_stream,
            is_global_cooldown_enabled=is_global_cooldown_enabled,
            global_cooldown_seconds=global_cooldown_seconds
        )

    async def update_custom_power_up(
            self,
            power_up_id: str,
            is_paused: bool = MISSING,
            title: str = MISSING,
            bits: int = MISSING,
            prompt: str = MISSING,
            is_enabled: bool = MISSING,
            background_color: str = MISSING,
            is_user_input_required: bool = MISSING,
            is_max_per_stream_enabled: bool = MISSING,
            max_per_stream: int = MISSING,
            is_max_per_user_per_stream_enabled: bool = MISSING,
            max_per_user_per_stream: int = MISSING,
            is_global_cooldown_enabled: bool = MISSING,
            global_cooldown_seconds: int = MISSING,
            broadcaster_id: str = MISSING
    ) -> CustomPowerUp:
        return await super().update_custom_power_up(
            broadcaster_id=broadcaster_id or self.id,
            power_up_id=power_up_id,
            is_paused=is_paused,
            title=title,
            bits=bits,
            prompt=prompt,
            is_enabled=is_enabled,
            background_color=background_color,
            is_user_input_required=is_user_input_required,
            is_max_per_stream_enabled=is_max_per_stream_enabled,
            max_per_stream=max_per_stream,
            is_max_per_user_per_stream_enabled=is_max_per_user_per_stream_enabled,
            max_per_user_per_stream=max_per_user_per_stream,
            is_global_cooldown_enabled=is_global_cooldown_enabled,
            global_cooldown_seconds=global_cooldown_seconds
        )

    async def delete_custom_power_up(
            self,
            power_up_id: str,
            broadcaster_id: str = MISSING
    ) -> None:
        await super().delete_custom_power_up(
            broadcaster_id=broadcaster_id or self.id,
            power_up_id=power_up_id
        )

    async def start_commercial(self, length: int) -> Commercial:
        """
        Starts a commercial on the authenticated user's channel.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes | Authorization Requirements |
        |-------------|-----------------|----------------------------|
        | User Access | channel:edit:commercial | Token holder is partner/affiliate and live |

        Parameters
        ----------
        length: int
            The length of the commercial to run, in seconds. Twitch tries to serve
            a commercial that's the requested length, but it may be shorter or longer.
            Must be between 1 and 180 seconds.

        Returns
        -------
        Commercial
            The commercial start response containing length, message, and retry_after.

        Raises
        ------
        ValueError
            If length is not between 1 and 180 seconds.
        TokenError
            If missing a valid user access token with scope.
        BadRequest
            If the broadcaster is not streaming live, not a partner/affiliate,
            or is still in cooldown period from a previous commercial.
        Unauthorized
            If the token doesn't have the required scope or doesn't match the broadcaster.
        NotFound
            If the broadcaster ID was not found.
        """
        if not 1 <= length <= 180:
            raise ValueError("length must be between 1 and 180")
        data = await self._state.http.start_commercial(self.id, length=length)
        return Commercial(data['data'][0])

    async def send_chat_message(
            self,
            message: str,
            broadcaster_id: str = MISSING,
            reply_message_id: str = MISSING
    ) -> SentChatMessage:
        """
        Sends a message to the broadcaster's chat room.

        ??? warning

            Improper use can result in account termination. Recommended to use only
            in your own channel or with explicit moderator permission.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes | Authorization Requirements                              |
        |-------------|-----------------|---------------------------------------------------------|
        | User Access | user:write:chat | Token holder can send to chat, bot scopes if applicable |

        Parameters
        ----------
        message: str
            The message to send. Max 500 characters.
        broadcaster_id: str, Optional
            The ID of the broadcaster whose chat room the message will be sent to.
        reply_message_id: str, Optional
            The ID of the message to reply to.

        Returns
        -------
        SentChatMessage
            The status of the sent-message.

        Raises
        ------
        ValueError
            If message length > 500.
        TokenError
            If missing user token with scope.
        BadRequest
            If invalid parameters.
        Unauthorized
            If the token is invalid or expired.
        Forbidden
            If not permitted to send.
        """
        if len(message) > 500:
            raise ValueError("message must be <= 500 characters")

        data = await self._state.http.send_chat_message(
            self.id,
            broadcaster_id=broadcaster_id or self.id,
            sender_id=self.id,
            message=message,
            reply_parent_message_id=reply_message_id,
            for_source_only=MISSING
        )
        return SentChatMessage(data['data'][0])

    def get_ad_schedule(self) -> PaginatedRequest[Any, AdSchedule]:
        """
        Gets the ad schedule for the broadcaster.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes  | Authorization Requirements      |
        |-------------|------------------|---------------------------------|
        | User Access | channel:read:ads | Token holder is the broadcaster |

        Returns
        -------
        PaginatedRequest[Any, AdSchedule]
            A paginated collection of AdSchedule objects.

        Raises
        ------
        TokenError
            If missing user token with scope.
        BadRequest
            If broadcaster_id is invalid.
        Unauthorized
            If token invalid.
        Forbidden
            If the token user is not the broadcaster.
        """
        paginated_request = self._state.http.get_ad_schedule(self.id, broadcaster_id=self.id)
        return paginated_request.transform(lambda data: list(AdSchedule(item) for item in data['data']))

    async def snooze_next_ad(self) -> AdSnooze:
        """
        Snoozes the next ad for the broadcaster.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes    | Authorization Requirements      |
        |-------------|--------------------|---------------------------------|
        | User Access | channel:manage:ads | Token holder is the broadcaster |

        Returns
        -------
        AdSnooze
            The snooze information.

        Raises
        ------
        TokenError
            If missing user token with scope.
        BadRequest
            If broadcaster_id is invalid.
        Unauthorized
            If token invalid.
        Forbidden
            If the token user is not the broadcaster.
        """
        data = await self._state.http.snooze_next_ad(self.id, broadcaster_id=self.id)
        return AdSnooze(data['data'][0])

    def get_extension_analytics(
            self,
            extension_id: str = MISSING,
            report_type: str = MISSING,
            started_at: datetime = MISSING,
            ended_at: datetime = MISSING,
            limit: int | None = 100
    ) -> PaginatedRequest[Any, ExtensionAnalytics]:
        """
        Gets analytics reports for extensions.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes           | Authorization Requirements      |
        |-------------|---------------------------|---------------------------------|
        | User Access | analytics:read:extensions | Token holder owns the extension |

        Parameters
        ----------
        extension_id: str, Optional
            The ID of the extension.
        report_type: str, Optional
            The type of report.
        started_at: datetime, Optional
            The start date.
        ended_at: datetime, Optional
            The end date.
        limit: int | None
            The maximum number of reports.

        Returns
        -------
        PaginatedRequest[Any, ExtensionAnalytics]
            A paginated collection of ExtensionAnalytics objects.

        Raises
        ------
        TokenError
            If missing user token with scope.
        BadRequest
            If parameters are invalid.
        Unauthorized
            If token invalid.
        Forbidden
            If the token user does not own the extension.
        """
        started_at_str = to_rfc3339_string(started_at) if started_at else MISSING
        ended_at_str = to_rfc3339_string(ended_at) if ended_at else MISSING
        paginated_request = self._state.http.get_extension_analytics(
            self.id,
            extension_id=extension_id,
            report_type=report_type,
            started_at=started_at_str,
            ended_at=ended_at_str,
            fetch_limit=limit
        )
        return paginated_request.transform(lambda data: list(ExtensionAnalytics(item) for item in data['data']))

    def get_game_analytics(
            self,
            game_id: str = MISSING,
            report_type: str = MISSING,
            started_at: datetime = MISSING,
            ended_at: datetime = MISSING,
            limit: int | None = 100
    ) -> PaginatedRequest[Any, GameAnalytics]:
        """
        Gets analytics reports for games.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes      | Authorization Requirements |
        |-------------|----------------------|----------------------------|
        | User Access | analytics:read:games | Token holder owns the game |

        Parameters
        ----------
        game_id: str, Optional
            The ID of the game.
        report_type: str, Optional
            The type of report.
        started_at: datetime, Optional
            The start date.
        ended_at: datetime, Optional
            The end date.
        limit: int | None
            The maximum number of reports.

        Returns
        -------
        PaginatedRequest[Any, GameAnalytics]
            A paginated collection of GameAnalytics objects.

        Raises
        ------
        TokenError
            If missing user token with scope.
        BadRequest
            If parameters are invalid.
        Unauthorized
            If token invalid.
        Forbidden
            If the token user does not own the game.
        """
        started_at_str = to_rfc3339_string(started_at) if started_at else MISSING
        ended_at_str = to_rfc3339_string(ended_at) if ended_at else MISSING
        paginated_request = self._state.http.get_game_analytics(
            self.id,
            game_id=game_id,
            report_type=report_type,
            started_at=started_at_str,
            ended_at=ended_at_str,
            fetch_limit=limit
        )
        return paginated_request.transform(lambda data: list(GameAnalytics(item) for item in data['data']))

    async def get_bits_leaderboard(
            self,
            count: int = 10,
            period: Literal['day', 'week', 'month', 'year', 'all'] = 'all',
            started_at: datetime = MISSING,
            user_id_filter: str = MISSING
    ) -> List[BitsLeaderboardEntry]:
        """
        Gets the Bits leaderboard for the authenticated broadcaster.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes | Authorization Requirements      |
        |-------------|-----------------|---------------------------------|
        | User Access | bits:read       | Token holder is the broadcaster |

        Parameters
        ----------
        count: int
            The number of entries to return. Max 100.
        period: Literal['day', 'week', 'month', 'year', 'all']
            The period for the leaderboard.
        started_at: datetime, Optional
            The start time for the period.
        user_id_filter: str, Optional
            The user ID to filter by.

        Returns
        -------
        List[BitsLeaderboardEntry]
            A list of BitsLeaderboardEntry objects.

        Raises
        ------
        ValueError
            If count > 100.
        TokenError
            If missing user token with scope.
        BadRequest
            If parameters are invalid.
        Unauthorized
            If token invalid.
        Forbidden
            If the token user is not the broadcaster.
        """
        if count > 100:
            raise ValueError("count must be <= 100")
        started_at_str = to_rfc3339_string(started_at) if started_at else MISSING
        data = await self._state.http.get_bits_leaderboard(
            self.id,
            count=count,
            period=period,
            started_at=started_at_str,
            user_id_filter=user_id_filter
        )
        return list(BitsLeaderboardEntry(item) for item in data['data'])

    async def get_charity_campaign(self) -> CharityCampaign:
        """
        Gets the charity campaign for the broadcaster.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes      | Authorization Requirements      |
        |-------------|----------------------|---------------------------------|
        | User Access | channel:read:charity | Token holder is the broadcaster |

        Returns
        -------
        CharityCampaign
            The charity campaign.

        Raises
        ------
        TokenError
            If missing user token with scope.
        BadRequest
            If broadcaster_id is invalid.
        Unauthorized
            If token invalid.
        Forbidden
            If the token user is not the broadcaster.
        NotFound
            If no active campaign.
        """
        data = await self._state.http.get_charity_campaign(self.id, broadcaster_id=self.id)
        return CharityCampaign(data['data'][0])

    def get_charity_campaign_donations(
            self,
            limit: int | None = 100
    ) -> PaginatedRequest[Any, CharityDonation]:
        """
        Gets the charity donations for the broadcaster's campaign.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes      | Authorization Requirements      |
        |-------------|----------------------|---------------------------------|
        | User Access | channel:read:charity | Token holder is the broadcaster |

        Parameters
        ----------
        limit: int | None
            The maximum number of donations to return.

        Returns
        -------
        PaginatedRequest[Any, CharityDonation]
            A paginated collection of CharityDonation objects.

        Raises
        ------
        TokenError
            If missing user token with scope.
        BadRequest
            If broadcaster_id is invalid.
        Unauthorized
            If token invalid.
        Forbidden
            If the token user is not the broadcaster.
        NotFound
            If no active campaign.
        """
        paginated_request = self._state.http.get_charity_campaign_donations(
            self.id,
            broadcaster_id=self.id,
            fetch_limit=limit
        )

        return paginated_request.transform(lambda data: list(
            CharityDonation(item) for item in data['data']
        ))

    def get_chatters(
            self,
            broadcaster_id: str = MISSING,
            limit: int | None = 100
    ) -> PaginatedRequest[Any, Chatter]:
        """
        Gets the list of chatters in the broadcaster's chat room.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes         | Authorization Requirements |
        |-------------|-------------------------|----------------------------|
        | User Access | moderator:read:chatters | Token holder is moderator  |

        Parameters
        ----------
        broadcaster_id: str, Optional
            The ID of the broadcaster.
        limit: int | None
            The maximum number of chatters to return.

        Returns
        -------
        PaginatedRequest[Any, Chatter]
            A paginated collection of Chatter objects.

        Raises
        ------
        TokenError
            If missing user token with scope.
        BadRequest
            If broadcaster_id is invalid.
        Unauthorized
            If token invalid.
        Forbidden
            If the token user is not a moderator for the broadcaster.
        """
        paginated_request = self._state.http.get_chatters(
            self.id,
            broadcaster_id=broadcaster_id or self.id,
            moderator_id=self.id,
            fetch_limit=limit
        )
        return paginated_request.transform(lambda data: list(Chatter(item) for item in data['data']))

    async def update_chat_settings(self,
                                   settings: Dict[str, Any],
                                   broadcaster_id: str = MISSING
                                   ) -> ChatSettings:
        """
        Updates the channel's chat settings.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes                | Authorization Requirements |
        |-------------|--------------------------------|----------------------------|
        | User Access | moderator:manage:chat_settings | Token holder is moderator  |

        Parameters
        ----------
        broadcaster_id: str, Optional
            The ID of the broadcaster.
        settings: Dict[str, Any]
            The settings to update.

        Returns
        -------
        ChatSettings
            The updated chat settings.

        Raises
        ------
        TokenError
            If missing user token with scope.
        BadRequest
            If broadcaster_id or settings are invalid.
        Unauthorized
            If token invalid.
        Forbidden
            If the token user is not a moderator for the broadcaster.
        """
        data = await self._state.http.update_chat_settings(
            self.id,
            broadcaster_id=broadcaster_id or self.id,
            moderator_id=self.id,
            settings=settings
        )
        return ChatSettings(data['data'][0])

    async def send_chat_announcement(self,
                                     message: str,
                                     broadcaster_id: str = MISSING,
                                     color: Literal['blue', 'green', 'orange', 'purple', 'primary'] = 'primary',
                                     ) -> None:
        """
        Sends an announcement to the channel's chat.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes                | Authorization Requirements |
        |-------------|--------------------------------|----------------------------|
        | User Access | moderator:manage:announcements | Token holder is moderator  |

        Parameters
        ----------
        broadcaster_id: str, Optional
            The ID of the broadcaster.
        message: str
            The announcement message.
        color: Literal['blue', 'green', 'orange', 'purple', 'primary']
            The color of the announcement.

        Raises
        ------
        TokenError
            If missing user token with scope.
        BadRequest
            If broadcaster_id, message, or color are invalid.
        Unauthorized
            If token invalid.
        Forbidden
            If the token user is not a moderator for the broadcaster.
        """
        await self._state.http.send_chat_announcement(
            self.id,
            broadcaster_id=broadcaster_id or self.id,
            moderator_id=self.id,
            message=message,
            color=color
        )

    async def send_shoutout(self,
                            to_broadcaster_id: str,
                            from_broadcaster_id: str = MISSING,
                            ) -> None:
        """
        Sends a shoutout to another broadcaster.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes            | Authorization Requirements |
        |-------------|----------------------------|----------------------------|
        | User Access | moderator:manage:shoutouts | Token holder is moderator  |

        Parameters
        ----------
        from_broadcaster_id: str, Optional
            The ID of the broadcaster sending the shoutout.
        to_broadcaster_id: str
            The ID of the broadcaster receiving the shoutout.

        Raises
        ------
        TokenError
            If missing user token with scope.
        BadRequest
            If broadcaster IDs are invalid.
        Unauthorized
            If token invalid.
        Forbidden
            If the token user is not a moderator for the from_broadcaster.
        """
        await self._state.http.send_shoutout(
            self.id,
            from_broadcaster_id=from_broadcaster_id or self.id,
            to_broadcaster_id=to_broadcaster_id,
            moderator_id=self.id
        )

    async def update_chat_color(self, color: str) -> None:
        """
        Updates the color used for the user's name in chat.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes        | Authorization Requirements |
        |-------------|------------------------|----------------------------|
        | User Access | user:manage:chat_color | Token holder is the user   |

        Parameters
        ----------
        color: str
            The color to set.

        Raises
        ------
        TokenError
            If missing user token with scope.
        BadRequest
            If color is invalid.
        Unauthorized
            If token invalid.
        """
        await self._state.http.update_user_chat_color(self.id, color=color)

    async def delete_chat_messages(self,
                                   broadcaster_id: str = MISSING,
                                   message_id: str = MISSING
                                   ) -> None:
        """
        Deletes chat messages in the channel.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes                | Authorization Requirements |
        |-------------|--------------------------------|----------------------------|
        | User Access | moderator:manage:chat_messages | Token holder is moderator  |

        Parameters
        ----------
        broadcaster_id: str, Optional
            The ID of the broadcaster.
        message_id: str, Optional
            The ID of the message to delete. If MISSING, deletes all.

        Raises
        ------
        TokenError
            If missing user token with scope.
        BadRequest
            If broadcaster_id or message_id are invalid.
        Unauthorized
            If token invalid.
        Forbidden
            If the token user is not a moderator for the broadcaster.
        """
        broadcaster_id = broadcaster_id or self.id
        await self._state.http.delete_chat_messages(
            self.id,
            broadcaster_id=broadcaster_id,
            moderator_id=self.id,
            message_id=message_id
        )

    async def warn_chat_user(self,
                             user_id: str,
                             reason: str,
                             broadcaster_id: str = MISSING
                             ) -> ChatUserWarning:
        """
        Warns a user in chat.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes           | Authorization Requirements |
        |-------------|---------------------------|----------------------------|
        | User Access | moderator:manage:warnings | Token holder is moderator  |

        Parameters
        ----------
        broadcaster_id: str, Optional
            The ID of the broadcaster.
        user_id: str
            The ID of the user to warn.
        reason: str
            The reason for the warning.

        Returns
        -------
        ChatUserWarning
            The warn status.

        Raises
        ------
        TokenError
            If missing user token with scope.
        BadRequest
            If broadcaster_id, user_id, or reason are invalid.
        Unauthorized
            If token invalid.
        Forbidden
            If the token user is not a moderator for the broadcaster.
        """
        broadcaster_id = broadcaster_id or self.id
        data = await self._state.http.warn_chat_user(
            self.id,
            broadcaster_id=broadcaster_id,
            moderator_id=self.id,
            user_id_warn=user_id,
            reason=reason)
        return ChatUserWarning(data['data'][0])

    async def create_clip(self, broadcaster_id: str, has_delay: bool = False) -> CreatedClip:
        """
        Creates a clip from the broadcaster's stream.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes | Authorization Requirements                |
        |-------------|-----------------|-------------------------------------------|
        | User Access | clips:edit      | Token holder is the broadcaster or editor |

        Parameters
        ----------
        broadcaster_id: str
            The ID of the broadcaster whose stream you want to create a clip from.
        has_delay: bool
            Whether to delay the clip.

        Returns
        -------
        Clip
            The created clip.

        Raises
        ------
        TokenError
            If missing user token with scope.
        BadRequest
            If broadcaster_id is invalid.
        Unauthorized
            If token invalid.
        Forbidden
            If the token user is not the broadcaster or editor.
        """
        data = await self._state.http.create_clip(self.id, broadcaster_id=broadcaster_id, has_delay=has_delay)
        return CreatedClip(data['data'][0])

    async def get_creator_goals(self) -> List[CreatorGoal]:
        """
        Gets the creator goals for the broadcaster.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes    | Authorization Requirements      |
        |-------------|--------------------|---------------------------------|
        | User Access | channel:read:goals | Token holder is the broadcaster |

        Returns
        -------
        List[CreatorGoal]
            A list of CreatorGoal objects.

        Raises
        ------
        TokenError
            If missing user token with scope.
        BadRequest
            If broadcaster_id is invalid.
        Unauthorized
            If token invalid.
        Forbidden
            If the token user is not the broadcaster.
        """
        data = await self._state.http.get_creator_goals(self.id, broadcaster_id=self.id)
        return list(CreatorGoal(item) for item in data['data'])

    async def get_hype_train_status(self) -> HypeTrainStatus:
        """
        Gets the Hype Train status for the broadcaster.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes         | Authorization Requirements      |
        |-------------|-------------------------|---------------------------------|
        | User Access | channel:read:hype_train | Token holder is the broadcaster |

        Returns
        -------
        HypeTrainStatus
            The current Hype Train status including current train and records.

        Raises
        ------
        TokenError
            If missing user token with scope.
        BadRequest
            If broadcaster_id is invalid.
        Unauthorized
            If token invalid.
        Forbidden
            If the token user is not the broadcaster.
        """
        data = await self._state.http.get_hype_train_status(self.id, broadcaster_id=self.id)
        return HypeTrainStatus(data['data'][0])

    async def check_automod_status(self,
                                   messages: List[Dict[str, Any]],
                                   ) -> List[AutoModStatus]:
        """
        Checks if messages are held by AutoMod.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes          | Authorization Requirements |
        |-------------|--------------------------|----------------------------|
        | User Access | moderator:manage:automod | Token holder is moderator  |

        Parameters
        ----------
        messages: List[Dict[str, Any]]
            The messages to check.

        Returns
        -------
        List[AutoModStatus]
            The AutoMod status for each message.

        Raises
        ------
        TokenError
            If missing user token with scope.
        BadRequest
            If broadcaster_id or messages are invalid.
        Unauthorized
            If token invalid.
        Forbidden
            If the token user is not a moderator for the broadcaster.
        """
        data = await self._state.http.check_automod_status(self.id, broadcaster_id=self.id, messages=messages)
        return list(AutoModStatus(item) for item in data['data'])

    async def manage_held_automod_messages(self,
                                           msg_id: str,
                                           action: Literal['ALLOW', 'DENY']
                                           ) -> None:
        """
        Manages held AutoMod messages.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes                  | Authorization Requirements |
        |-------------|-----------------------------------|---------------------------|
        | User Access | moderator:manage:automod_messages | Token holder is moderator |

        Parameters
        ----------
        msg_id: str
            The message ID.
        action: Literal['ALLOW', 'DENY']
            The action to take.

        Raises
        ------
        TokenError
            If missing user token with scope.
        BadRequest
            If msg_id or action are invalid.
        Unauthorized
            If token invalid.
        NotFound
            If the message was not found.
        """
        await self._state.http.manage_held_automod_messages(self.id, msg_id=msg_id, action=action)

    async def get_automod_settings(self, broadcaster_id: str = MISSING) -> AutoModSettings:
        """
        Gets the AutoMod settings for the channel.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes                 | Authorization Requirements |
        |-------------|---------------------------------|----------------------------|
        | User Access | moderator:read:automod_settings | Token holder is moderator  |

        Parameters
        ----------
        broadcaster_id: str, Optional
            The ID of the broadcaster.

        Returns
        -------
        AutoModSettings
            The AutoMod settings.

        Raises
        ------
        TokenError
            If missing user token with scope.
        BadRequest
            If broadcaster_id is invalid.
        Unauthorized
            If token invalid.
        Forbidden
            If the token user is not a moderator for the broadcaster.
        """
        data = await self._state.http.get_automod_settings(
            self.id,
            broadcaster_id=broadcaster_id or self.id,
            moderator_id=self.id
        )
        return AutoModSettings(data['data'][0])

    async def update_automod_settings(self,
                                      settings: Dict[str, Any],
                                      broadcaster_id: str = MISSING,
                                      ) -> AutoModSettings:
        """
        Updates the AutoMod settings for the channel.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes                   | Authorization Requirements |
        |-------------|-----------------------------------|----------------------------|
        | User Access | moderator:manage:automod_settings | Token holder is moderator  |

        Parameters
        ----------
        broadcaster_id: str, Optional
            The ID of the broadcaster.
        settings: Dict[str, Any]
            The settings to update.

        Returns
        -------
        AutoModSettings
            The updated AutoMod settings.

        Raises
        ------
        TokenError
            If missing user token with scope.
        BadRequest
            If broadcaster_id or settings are invalid.
        Unauthorized
            If token invalid.
        Forbidden
            If the token user is not a moderator for the broadcaster.
        """
        data = await self._state.http.update_automod_settings(
            self.id,
            broadcaster_id=broadcaster_id or self.id,
            moderator_id=self.id,
            settings=settings
        )
        return AutoModSettings(data['data'][0])

    def get_banned_users(
            self,
            broadcaster_id: str = MISSING,
            user_ids: List[str] = MISSING,
            limit: int | None = 100
    ) -> PaginatedRequest[Any, BannedUser]:
        """
        Gets the banned users in the channel.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes | Authorization Requirements |
        |-------------|-----------------|----------------------------|
        | User Access | moderation:read | Token holder is moderator  |

        Parameters
        ----------
        broadcaster_id: str, Optional
            The ID of the broadcaster.
        user_ids: List[str], Optional
            User IDs to filter by. Max 100.
        limit: int | None
            The maximum number of banned users to return.

        Returns
        -------
        PaginatedRequest[Any, BannedUser]
            A paginated collection of BannedUser objects.

        Raises
        ------
        ValueError
            If user_ids > 100.
        TokenError
            If missing user token with scope.
        BadRequest
            If broadcaster_id or user_ids are invalid.
        Unauthorized
            If token invalid.
        Forbidden
            If the token user is not a moderator for the broadcaster.
        """
        user_ids = user_ids or []
        if len(user_ids) > 100:
            raise ValueError("user_ids must not exceed 100 items")
        paginated_request = self._state.http.get_banned_users(
            self.id,
            broadcaster_id=broadcaster_id or self.id,
            moderator_id=self.id,
            user_ids=user_ids,
            fetch_limit=limit
        )
        return paginated_request.transform(lambda data: list(
            BannedUser(item) for item in data['data']
        ))

    async def ban_user(self,
                       user_id: str,
                       broadcaster_id: str = MISSING,
                       duration: int = MISSING,
                       reason: str = ''
                       ) -> UserBan:
        """
        Bans a user in the channel.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes               | Authorization Requirements |
        |-------------|-------------------------------|----------------------------|
        | User Access | moderator:manage:banned_users | Token holder is moderator  |

        Parameters
        ----------
        broadcaster_id: str, Optional
            The ID of the broadcaster.
        user_id: str
            The ID of the user to ban.
        duration: int, Optional
            The duration of the ban in seconds.
        reason: str
            The reason for the ban.

        Returns
        -------
        UserBan
            The ban information.

        Raises
        ------
        TokenError
            If missing user token with scope.
        BadRequest
            If broadcaster_id, user_id, duration, or reason are invalid.
        Unauthorized
            If token invalid.
        Forbidden
            If the token user is not a moderator for the broadcaster.
        """
        data = await self._state.http.ban_user(
            self.id,
            broadcaster_id=broadcaster_id or self.id,
            moderator_id=self.id,
            user_id_ban=user_id,
            duration=duration,
            reason=reason
        )
        return UserBan(data['data'][0])

    async def unban_user(self, user_id: str, broadcaster_id: str = MISSING) -> None:
        """
        Unbans a user in the channel.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes               | Authorization Requirements |
        |-------------|-------------------------------|----------------------------|
        | User Access | moderator:manage:banned_users | Token holder is moderator  |

        Parameters
        ----------
        broadcaster_id: str, Optional
            The ID of the broadcaster.
        user_id: str
            The ID of the user to unban.

        Raises
        ------
        TokenError
            If missing user token with scope.
        BadRequest
            If broadcaster_id or user_id are invalid.
        Unauthorized
            If token invalid.
        Forbidden
            If the token user is not a moderator for the broadcaster.
        NotFound
            If the ban was not found.
        """
        await self._state.http.unban_user(
            self.id,
            broadcaster_id=broadcaster_id or self.id,
            moderator_id=self.id,
            user_id_unban=user_id
        )

    def get_unban_requests(
            self,
            broadcaster_id: str = MISSING,
            status: Literal['pending', 'approved', 'denied', 'acknowledged', 'canceled'] = 'pending',
            user_id: str = MISSING,
            limit: int | None = 100
    ) -> PaginatedRequest[Any, UnbanRequest]:
        """
        Gets unban requests for the channel.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes               | Authorization Requirements |
        |-------------|-------------------------------|----------------------------|
        | User Access | moderator:read:unban_requests | Token holder is moderator  |

        Parameters
        ----------
        broadcaster_id: str, Optional
            The ID of the broadcaster.
        status: Literal['pending', 'approved', 'denied', 'acknowledged', 'canceled']
            The status to filter by.
        user_id: str, Optional
            The user ID to filter by.
        limit: int | None
            The maximum number of unban requests to return.

        Returns
        -------
        PaginatedRequest[Any, UnbanRequest]
            A paginated collection of UnbanRequest objects.

        Raises
        ------
        TokenError
            If missing user token with scope.
        BadRequest
            If broadcaster_id or status are invalid.
        Unauthorized
            If token invalid.
        Forbidden
            If the token user is not a moderator for the broadcaster.
        """
        paginated_request = self._state.http.get_unban_requests(
            self.id,
            broadcaster_id=broadcaster_id or self.id,
            moderator_id=self.id,
            status=status,
            user_id_filter=user_id,
            fetch_limit=limit
        )
        return paginated_request.transform(lambda data: list(UnbanRequest(item) for item in data['data']))

    async def resolve_unban_request(self,
                                    unban_request_id: str,
                                    status: Literal['approved', 'denied'],
                                    resolution_text: str = MISSING,
                                    broadcaster_id: str = MISSING
                                    ) -> UnbanRequest:
        """
        Resolves an unban request.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes                 | Authorization Requirements |
        |-------------|---------------------------------|----------------------------|
        | User Access | moderator:manage:unban_requests | Token holder is moderator  |

        Parameters
        ----------
        unban_request_id: str
            The ID of the unban request.
        status: Literal['approved', 'denied']
            The resolution status.
        resolution_text: str, Optional
            The resolution text.
        broadcaster_id: str, Optional
            The ID of the broadcaster.

        Returns
        -------
        UnbanRequest
            The resolved unban request.

        Raises
        ------
        TokenError
            If missing user token with scope.
        BadRequest
            If broadcaster_id, unban_request_id, status, or resolution_text are invalid.
        Unauthorized
            If token invalid.
        Forbidden
            If the token user is not a moderator for the broadcaster.
        NotFound
            If the unban request was not found.
        """
        data = await self._state.http.resolve_unban_request(
            self.id,
            broadcaster_id=broadcaster_id or self.id,
            moderator_id=self.id,
            unban_request_id=unban_request_id,
            status=status,
            resolution_text=resolution_text
        )
        return UnbanRequest(data['data'][0])

    def get_blocked_terms(
            self,
            broadcaster_id: str = MISSING,
            limit: int | None = 100
    ) -> PaginatedRequest[Any, BlockedTerm]:
        """
        Gets the blocked terms in the channel.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes              | Authorization Requirements |
        |-------------|------------------------------|----------------------------|
        | User Access | moderator:read:blocked_terms | Token holder is moderator  |

        Parameters
        ----------
        broadcaster_id: str, Optional
            The ID of the broadcaster.
        limit: int | None
            The maximum number of blocked terms to return.

        Returns
        -------
        PaginatedRequest[Any, BlockedTerm]
            A paginated collection of BlockedTerm objects.

        Raises
        ------
        TokenError
            If missing user token with scope.
        BadRequest
            If broadcaster_id is invalid.
        Unauthorized
            If token invalid.
        Forbidden
            If the token user is not a moderator for the broadcaster.
        """
        paginated_request = self._state.http.get_blocked_terms(
            self.id,
            broadcaster_id=broadcaster_id or self.id,
            moderator_id=self.id,
            fetch_limit=limit
        )
        return paginated_request.transform(lambda data: list(BlockedTerm(item) for item in data['data']))

    async def add_blocked_term(self, text: str, broadcaster_id: str = MISSING) -> BlockedTerm:
        """
        Adds a blocked term to the channel.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes                | Authorization Requirements |
        |-------------|--------------------------------|----------------------------|
        | User Access | moderator:manage:blocked_terms | Token holder is moderator  |

        Parameters
        ----------
        text: str
            The term to block.
        broadcaster_id: str, Optional
            The ID of the broadcaster.
       
        Returns
        -------
        BlockedTerm
            The added blocked term.

        Raises
        ------
        TokenError
            If missing user token with scope.
        BadRequest
            If broadcaster_id or text are invalid.
        Unauthorized
            If token invalid.
        Forbidden
            If the token user is not a moderator for the broadcaster.
        """
        data = await self._state.http.add_blocked_term(self.id,
                                                       broadcaster_id=broadcaster_id or self.id,
                                                       moderator_id=self.id,
                                                       text=text
                                                       )
        return BlockedTerm(data['data'][0])

    async def remove_blocked_term(self, term_id: str, broadcaster_id: str = MISSING) -> None:
        """
        Removes a blocked term from the channel.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes                | Authorization Requirements |
        |-------------|--------------------------------|----------------------------|
        | User Access | moderator:manage:blocked_terms | Token holder is moderator  |

        Parameters
        ----------
        term_id: str
            The ID of the term to remove.
        broadcaster_id: str, Optional
            The ID of the broadcaster.
        

        Raises
        ------
        TokenError
            If missing user token with scope.
        BadRequest
            If broadcaster_id or term_id are invalid.
        Unauthorized
            If token invalid.
        Forbidden
            If the token user is not a moderator for the broadcaster.
        NotFound
            If the term was not found.
        """
        await self._state.http.remove_blocked_term(
            self.id,
            broadcaster_id=broadcaster_id or self.id,
            moderator_id=self.id,
            term_id=term_id
        )

    def get_moderators(self,
                       user_ids: List[str] = MISSING,
                       limit: int | None = 100
                       ) -> PaginatedRequest[Any, Moderator]:
        """
        Gets the moderators in the channel.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes | Authorization Requirements               |
        |-------------|-----------------|------------------------------------------|
        | User Access | moderation:read | Token holder is broadcaster or moderator |

        Parameters
        ----------
        user_ids: List[str], Optional
            User IDs to filter by. Max 100.
        limit: int | None
            The maximum number of moderators to return.

        Returns
        -------
        PaginatedRequest[Any, Moderator]
            A paginated collection of Moderator objects.

        Raises
        ------
        ValueError
            If user_ids > 100.
        TokenError
            If missing user token with scope.
        BadRequest
            If broadcaster_id or user_ids are invalid.
        Unauthorized
            If token invalid.
        Forbidden
            If the token user is not the broadcaster or moderator.
        """
        user_ids = user_ids or []
        if len(user_ids) > 100:
            raise ValueError("user_ids must not exceed 100 items")
        paginated_request = self._state.http.get_moderators(
            self.id,
            broadcaster_id=self.id,
            user_ids=user_ids,
            fetch_limit=limit
        )
        return paginated_request.transform(lambda data: list(Moderator(item) for item in data['data']))

    async def add_channel_moderator(self, user_id: str) -> None:
        """
        Adds a moderator to the channel.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes           | Authorization Requirements  |
        |-------------|---------------------------|-----------------------------|
        | User Access | channel:manage:moderators | Token holder is broadcaster |

        Parameters
        ----------
        user_id: str
            The ID of the user to add as moderator.
        
        Raises
        ------
        TokenError
            If missing user token with scope.
        BadRequest
            If broadcaster_id or user_id are invalid.
        Unauthorized
            If token invalid.
        Forbidden
            If the token user is not the broadcaster.
        """
        await self._state.http.add_channel_moderator(
            self.id,
            broadcaster_id=self.id,
            user_id_mod=user_id
        )

    async def remove_channel_moderator(self, user_id: str) -> None:
        """
        Removes a moderator from the channel.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes           | Authorization Requirements  |
        |-------------|---------------------------|-----------------------------|
        | User Access | channel:manage:moderators | Token holder is broadcaster |

        Parameters
        ----------
        user_id: str
            The ID of the user to remove as moderator.

        Raises
        ------
        TokenError
            If missing user token with scope.
        BadRequest
            If broadcaster_id or user_id are invalid.
        Unauthorized
            If token invalid.
        Forbidden
            If the token user is not the broadcaster.
        NotFound
            If the moderator was not found.
        """
        await self._state.http.remove_channel_moderator(self.id, broadcaster_id=self.id, user_id_mod=user_id)

    def get_vips(self,
                 user_ids: List[str] = MISSING,
                 limit: int | None = 100
                 ) -> PaginatedRequest[Any, ChannelVIP]:
        """
        Gets the VIPs in the channel.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes   | Authorization Requirements               |
        |-------------|-------------------|------------------------------------------|
        | User Access | channel:read:vips | Token holder is broadcaster or moderator |

        Parameters
        ----------
        user_ids: List[str], Optional
            User IDs to filter by. Max 100.
        limit: int | None
            The maximum number of VIPs to return.

        Returns
        -------
        PaginatedRequest[Any, ChannelVIP]
            A paginated collection of ChannelVIP objects.

        Raises
        ------
        ValueError
            If user_ids > 100.
        TokenError
            If missing user token with scope.
        BadRequest
            If broadcaster_id or user_ids are invalid.
        Unauthorized
            If token invalid.
        Forbidden
            If the token user is not the broadcaster or moderator.
        """
        user_ids = user_ids or []
        if len(user_ids) > 100:
            raise ValueError("user_ids must not exceed 100 items")

        paginated_request = self._state.http.get_vips(
            self.id,
            broadcaster_id=self.id,
            user_ids=user_ids,
            fetch_limit=limit
        )
        return paginated_request.transform(lambda data: list(ChannelVIP(item) for item in data['data']))

    async def add_channel_vip(self, user_id: str) -> None:
        """
        Adds a VIP to the channel.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes     | Authorization Requirements  |
        |-------------|---------------------|-----------------------------|
        | User Access | channel:manage:vips | Token holder is broadcaster |

        Parameters
        ----------
        user_id: str
            The ID of the user to add as VIP.
        Raises
        ------
        TokenError
            If missing user token with scope.
        BadRequest
            If broadcaster_id or user_id are invalid.
        Unauthorized
            If token invalid.
        Forbidden
            If the token user is not the broadcaster.
        """
        await self._state.http.add_channel_vip(self.id, broadcaster_id=self.id, user_id_vip=user_id)

    async def remove_channel_vip(self, user_id: str) -> None:
        """
        Removes a VIP from the channel.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes     | Authorization Requirements  |
        |-------------|---------------------|-----------------------------|
        | User Access | channel:manage:vips | Token holder is broadcaster |

        Parameters
        ----------
        user_id: str
            The ID of the user to remove as VIP.

        Raises
        ------
        TokenError
            If missing user token with scope.
        BadRequest
            If broadcaster_id or user_id are invalid.
        Unauthorized
            If token invalid.
        Forbidden
            If the token user is not the broadcaster.
        NotFound
            If the VIP was not found.
        """
        await self._state.http.remove_channel_vip(self.id, broadcaster_id=self.id, user_id_vip=user_id)

    async def update_shield_mode_status(self,
                                        is_active: bool,
                                        broadcaster_id: str = MISSING
                                        ) -> ShieldModeStatus:
        """
        Updates the Shield Mode status for the channel.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes              | Authorization Requirements |
        |-------------|------------------------------|----------------------------|
        | User Access | moderator:manage:shield_mode | Token holder is moderator  |

        Parameters
        ----------
        is_active: bool
            Whether to activate Shield Mode.
        broadcaster_id: str, Optional
            The ID of the broadcaster.

        Returns
        -------
        ShieldModeStatus
            The Shield Mode status.

        Raises
        ------
        TokenError
            If missing user token with scope.
        BadRequest
            If broadcaster_id is invalid.
        Unauthorized
            If token invalid.
        Forbidden
            If the token user is not a moderator for the broadcaster.
        """
        data = await self._state.http.update_shield_mode_status(
            self.id,
            broadcaster_id=broadcaster_id or self.id,
            moderator_id=self.id,
            is_active=is_active
        )
        return ShieldModeStatus(data['data'][0])

    async def get_shield_mode_status(self, broadcaster_id: str = MISSING) -> ShieldModeStatus:
        """
        Gets the Shield Mode status for the channel.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes            | Authorization Requirements |
        |-------------|----------------------------|----------------------------|
        | User Access | moderator:read:shield_mode | Token holder is moderator  |

        Parameters
        ----------
        broadcaster_id: str, Optional
            The ID of the broadcaster.

        Returns
        -------
        ShieldModeStatus
            The Shield Mode status.

        Raises
        ------
        TokenError
            If missing user token with scope.
        BadRequest
            If broadcaster_id is invalid.
        Unauthorized
            If token invalid.
        Forbidden
            If the token user is not a moderator for the broadcaster.
        """
        data = await self._state.http.get_shield_mode_status(
            self.id,
            broadcaster_id=broadcaster_id or self.id,
            moderator_id=self.id
        )
        return ShieldModeStatus(data['data'][0])

    def get_polls(
            self,
            poll_ids: List[str] = MISSING,
            limit: int | None = 20
    ) -> PaginatedRequest[Any, Poll]:
        """
        Gets polls for the broadcaster.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes    | Authorization Requirements               |
        |-------------|--------------------|------------------------------------------|
        | User Access | channel:read:polls | Token holder is broadcaster or moderator |

        Parameters
        ----------
        poll_ids: List[str], Optional
            Poll IDs to filter by. Max 5.
        limit: int | None
            The maximum number of polls to return.

        Returns
        -------
        PaginatedRequest[Any, Poll]
            A paginated collection of Poll objects.

        Raises
        ------
        ValueError
            If poll_ids > 5.
        TokenError
            If missing user token with scope.
        BadRequest
            If broadcaster_id or poll_ids are invalid.
        Unauthorized
            If token invalid.
        Forbidden
            If the token user is not the broadcaster or moderator.
        """
        poll_ids = poll_ids or []
        if len(poll_ids) > 5:
            raise ValueError("poll_ids must not exceed 5 items")
        paginated_request = self._state.http.get_polls(
            self.id,
            broadcaster_id=self.id,
            poll_ids=poll_ids,
            fetch_limit=limit
        )
        return paginated_request.transform(lambda data: list(Poll(item) for item in data['data']))

    async def create_poll(self,
                          title: str,
                          choices: List[str],
                          duration: int,
                          bits_voting_enabled: bool = False,
                          bits_per_vote: int = 0,
                          channel_points_voting_enabled: bool = False,
                          channel_points_per_vote: int = 0
                          ) -> Poll:
        """
        Creates a poll for the channel.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes      | Authorization Requirements               |
        |-------------|----------------------|------------------------------------------|
        | User Access | channel:manage:polls | Token holder is broadcaster or moderator |

        Parameters
        ----------
        title: str
            The poll title.
        choices: List[str]
            The choices for the poll.
        duration: int
            The duration of the poll in seconds.
        bits_voting_enabled: bool
            Whether Bits voting is enabled.
        bits_per_vote: int
            Bits per vote.
        channel_points_voting_enabled: bool
            Whether Channel Points voting is enabled.
        channel_points_per_vote: int
            Channel Points per vote.

        Returns
        -------
        Poll
            The created poll.

        Raises
        ------
        TokenError
            If missing user token with scope.
        BadRequest
            If parameters are invalid.
        Unauthorized
            If token invalid.
        Forbidden
            If the token user is not the broadcaster or moderator.
        """
        data = await self._state.http.create_poll(
            self.id,
            broadcaster_id=self.id,
            title=title,
            choices=choices,
            duration=duration,
            bits_voting_enabled=bits_voting_enabled,
            bits_per_vote=bits_per_vote,
            channel_points_voting_enabled=channel_points_voting_enabled,
            channel_points_per_vote=channel_points_per_vote
        )
        return Poll(data['data'][0])

    async def end_poll(self,
                       poll_id: str,
                       status: Literal['TERMINATED', 'ARCHIVED']
                       ) -> Poll:
        """
        Ends a poll.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes      | Authorization Requirements               |
        |-------------|----------------------|------------------------------------------|
        | User Access | channel:manage:polls | Token holder is broadcaster or moderator |

        Parameters
        ----------
        poll_id: str
            The ID of the poll.
        status: Literal['TERMINATED', 'ARCHIVED']
            The status to set.

        Returns
        -------
        Poll
            The ended poll.

        Raises
        ------
        TokenError
            If missing user token with scope.
        BadRequest
            If broadcaster_id, poll_id, or status are invalid.
        Unauthorized
            If token invalid.
        Forbidden
            If the token user is not the broadcaster or moderator.
        NotFound
            If the poll was not found.
        """
        data = await self._state.http.end_poll(
            self.id,
            broadcaster_id=self.id,
            poll_id=poll_id,
            status=status
        )
        return Poll(data['data'][0])

    def get_predictions(
            self,
            prediction_ids: List[str] = MISSING,
            limit: int | None = 20
    ) -> PaginatedRequest[Any, Prediction]:
        """
        Gets predictions for the broadcaster.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes          | Authorization Requirements               |
        |-------------|--------------------------|------------------------------------------|
        | User Access | channel:read:predictions | Token holder is broadcaster or moderator |

        Parameters
        ----------
        prediction_ids: List[str], Optional
            Prediction IDs to filter by. Max 5.
        limit: int | None
            The maximum number of predictions to return.

        Returns
        -------
        PaginatedRequest[Any, Prediction]
            A paginated collection of Prediction objects.

        Raises
        ------
        ValueError
            If prediction_ids > 5.
        TokenError
            If missing user token with scope.
        BadRequest
            If broadcaster_id or prediction_ids are invalid.
        Unauthorized
            If token invalid.
        Forbidden
            If the token user is not the broadcaster or moderator.
        """
        prediction_ids = prediction_ids or []
        if len(prediction_ids) > 5:
            raise ValueError("prediction_ids must not exceed 5 items")
        paginated_request = self._state.http.get_predictions(
            self.id,
            broadcaster_id=self.id,
            prediction_ids=prediction_ids,
            fetch_limit=limit
        )
        return paginated_request.transform(lambda data: list(Prediction(item) for item in data['data']))

    async def create_prediction(self,
                                title: str,
                                outcomes: List[str],
                                duration: int
                                ) -> Prediction:
        """
        Creates a prediction for the channel.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes            | Authorization Requirements               |
        |-------------|----------------------------|------------------------------------------|
        | User Access | channel:manage:predictions | Token holder is broadcaster or moderator |

        Parameters
        ----------
        title: str
            The prediction title.
        outcomes: List[str]
            The outcomes for the prediction.
        duration: int
            The duration of the prediction in seconds.

        Returns
        -------
        Prediction
            The created prediction.

        Raises
        ------
        TokenError
            If missing user token with scope.
        BadRequest
            If parameters are invalid.
        Unauthorized
            If token invalid.
        Forbidden
            If the token user is not the broadcaster or moderator.
        """
        data = await self._state.http.create_prediction(
            self.id,
            broadcaster_id=self.id,
            title=title,
            outcomes=outcomes,
            duration=duration
        )
        return Prediction(data['data'][0])

    async def end_prediction(self,
                             prediction_id: str,
                             status: Literal['RESOLVED', 'CANCELED'],
                             winning_outcome_id: str = MISSING
                             ) -> Prediction:
        """
        Ends a prediction.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes            | Authorization Requirements               |
        |-------------|----------------------------|------------------------------------------|
        | User Access | channel:manage:predictions | Token holder is broadcaster or moderator |

        Parameters
        ----------
        prediction_id: str
            The ID of the prediction.
        status: Literal['RESOLVED', 'CANCELED']
            The status to set.
        winning_outcome_id: str, Optional
            The ID of the winning outcome if resolved.

        Returns
        -------
        Prediction
            The ended prediction.

        Raises
        ------
        TokenError
            If missing user token with scope.
        BadRequest
            If broadcaster_id, prediction_id, status, or winning_outcome_id are invalid.
        Unauthorized
            If token invalid.
        Forbidden
            If the token user is not the broadcaster or moderator.
        NotFound
            If the prediction was not found.
        """
        data = await self._state.http.end_prediction(
            self.id,
            broadcaster_id=self.id,
            prediction_id=prediction_id,
            status=status,
            winning_outcome_id=winning_outcome_id
        )
        return Prediction(data['data'][0])

    async def start_raid(self, to_broadcaster_id: str) -> Raid:
        """
        Starts a raid to another channel.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes      | Authorization Requirements  |
        |-------------|----------------------|-----------------------------|
        | User Access | channel:manage:raids | Token holder is broadcaster |

        Parameters
        ----------
        to_broadcaster_id: str
            The ID of the broadcaster to raid.

        Returns
        -------
        Raid
            The raid information.

        Raises
        ------
        TokenError
            If missing user token with scope.
        BadRequest
            If broadcaster_ids are invalid.
        Unauthorized
            If token invalid.
        Forbidden
            If the token user is not the from_broadcaster.
        """
        data = await self._state.http.start_raid(
            self.id,
            from_broadcaster_id=self.id,
            to_broadcaster_id=to_broadcaster_id
        )
        return Raid(data['data'][0])

    async def cancel_raid(self) -> None:
        """
        Cancels a raid.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes      | Authorization Requirements  |
        |-------------|----------------------|-----------------------------|
        | User Access | channel:manage:raids | Token holder is broadcaster |

        Raises
        ------
        TokenError
            If missing user token with scope.
        BadRequest
            If broadcaster_id is invalid.
        Unauthorized
            If token invalid.
        Forbidden
            If the token user is not the broadcaster.
        NotFound
            If no pending raid.
        """
        await self._state.http.cancel_raid(self.id, broadcaster_id=self.id)

    async def update_channel_stream_schedule(self,
                                             is_vacation_enabled: bool,
                                             vacation_start_time: datetime = MISSING,
                                             vacation_end_time: datetime = MISSING,
                                             timezone: str = MISSING
                                             ) -> None:
        """
        Updates the channel's stream schedule.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes         | Authorization Requirements  |
        |-------------|-------------------------|-----------------------------|
        | User Access | channel:manage:schedule | Token holder is broadcaster |

        Parameters
        ----------
        is_vacation_enabled: bool
            Whether vacation is enabled.
        vacation_start_time: datetime, Optional
            Vacation start time.
        vacation_end_time: datetime, Optional
            Vacation end time.
        timezone: str, Optional
            The timezone.

        Raises
        ------
        TokenError
            If missing user token with scope.
        BadRequest
            If broadcaster_id or other parameters are invalid.
        Unauthorized
            If token invalid.
        Forbidden
            If the token user is not the broadcaster.
        """
        vacation_start_time_str = to_rfc3339_string(vacation_start_time) if vacation_start_time else MISSING

        vacation_end_time_str = to_rfc3339_string(vacation_end_time) if vacation_end_time else MISSING

        await self._state.http.update_channel_stream_schedule(
            self.id,
            broadcaster_id=self.id,
            is_vacation_enabled=is_vacation_enabled,
            vacation_start_time=vacation_start_time_str,
            vacation_end_time=vacation_end_time_str,
            timezone=timezone
        )

    async def create_channel_stream_schedule_segment(self,
                                                     start_time: datetime,
                                                     timezone: str,
                                                     is_recurring: bool,
                                                     duration: int = MISSING,
                                                     category_id: str = MISSING,
                                                     title: str = MISSING
                                                     ) -> ChannelSchedule:
        """
        Creates a stream schedule segment.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes         | Authorization Requirements  |
        |-------------|-------------------------|-----------------------------|
        | User Access | channel:manage:schedule | Token holder is broadcaster |

        Parameters
        ----------
        start_time: datetime
            The start time.
        timezone: str
            The timezone.
        is_recurring: bool
            Whether the segment is recurring.
        duration: int, Optional
            The duration.
        category_id: str, Optional
            The category ID.
        title: str, Optional
            The title.

        Returns
        -------
        ChannelSchedule
            The updated schedule.

        Raises
        ------
        TokenError
            If missing user token with scope.
        BadRequest
            If parameters are invalid.
        Unauthorized
            If token invalid.
        Forbidden
            If the token user is not the broadcaster.
        """
        start_time_str = to_rfc3339_string(start_time)
        data = await self._state.http.create_channel_stream_schedule_segment(
            self.id,
            broadcaster_id=self.id,
            start_time=start_time_str,
            timezone=timezone,
            is_recurring=is_recurring,
            duration=duration,
            category_id=category_id,
            title=title
        )
        return ChannelSchedule(data['data'])

    async def update_channel_stream_schedule_segment(self,
                                                     segment_id: str,
                                                     start_time: datetime = MISSING,
                                                     duration: int = MISSING,
                                                     category_id: str = MISSING,
                                                     is_canceled: bool = MISSING,
                                                     timezone: str = MISSING,
                                                     title: str = MISSING
                                                     ) -> ChannelSchedule:
        """
        Updates a stream schedule segment.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes         | Authorization Requirements  |
        |-------------|-------------------------|-----------------------------|
        | User Access | channel:manage:schedule | Token holder is broadcaster |

        Parameters
        ----------
        segment_id: str
            The ID of the segment.
        start_time: datetime, Optional
            The new start time.
        duration: int, Optional
            The new duration.
        category_id: str, Optional
            The new category ID.
        is_canceled: bool, Optional
            Whether to cancel the segment.
        timezone: str, Optional
            The new timezone.
        title: str, Optional
            The new title.
        Returns
        -------
        ChannelSchedule
            The updated schedule.

        Raises
        ------
        TokenError
            If missing user token with scope.
        BadRequest
            If parameters are invalid.
        Unauthorized
            If token invalid.
        Forbidden
            If the token user is not the broadcaster.
        NotFound
            If the segment was not found.
        """
        start_time_str = to_rfc3339_string(start_time) if start_time else MISSING
        data = await self._state.http.update_channel_stream_schedule_segment(
            self.id,
            broadcaster_id=self.id,
            segment_id=segment_id,
            start_time=start_time_str,
            duration=duration,
            category_id=category_id,
            is_canceled=is_canceled,
            timezone=timezone,
            title=title
        )
        return ChannelSchedule(data['data'])

    async def delete_channel_stream_schedule_segment(self, segment_id: str) -> None:
        """
        Deletes a stream schedule segment.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes         | Authorization Requirements  |
        |-------------|-------------------------|-----------------------------|
        | User Access | channel:manage:schedule | Token holder is broadcaster |

        Parameters
        ----------
        segment_id: str
            The ID of the segment.

        Raises
        ------
        TokenError
            If missing user token with scope.
        BadRequest
            If broadcaster_id or segment_id are invalid.
        Unauthorized
            If token invalid.
        Forbidden
            If the token user is not the broadcaster.
        NotFound
            If the segment was not found.
        """
        await self._state.http.delete_channel_stream_schedule_segment(
            self.id,
            broadcaster_id=self.id,
            segment_id=segment_id
        )

    async def create_stream_marker(self,
                                   user_id: str = MISSING,
                                   description: str = MISSING
                                   ) -> StreamMarker:
        """
        Creates a stream marker.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes          | Authorization Requirements            |
        |-------------|--------------------------|---------------------------------------|
        | User Access | channel:manage:broadcast | Token holder is broadcaster or editor |

        Parameters
        ----------
        user_id: str, Optional
            The ID of the broadcaster.
        description: str, Optional
            The description of the marker.

        Returns
        -------
        StreamMarker
            The created marker.

        Raises
        ------
        TokenError
            If missing user token with scope.
        BadRequest
            If user_id or description are invalid.
        Unauthorized
            If token invalid.
        Forbidden
            If the token user is not the broadcaster or editor.
        """
        data = await self._state.http.create_stream_marker(
            self.id,
            user_id_create=user_id or self.id,
            description=description
        )
        return StreamMarker(data['data'][0])

    def get_stream_markers(
            self,
            user_id: str = MISSING,
            video_id: str = MISSING,
            limit: int | None = 100
    ) -> PaginatedRequest[Any, StreamMarkers]:
        """
        Gets stream markers.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes     | Authorization Requirements            |
        |-------------|---------------------|---------------------------------------|
        | User Access | user:read:broadcast | Token holder is broadcaster or editor |

        Parameters
        ----------
        user_id: str, Optional
            The ID of the broadcaster.
        video_id: str, Optional
            The ID of the video.
        limit: int | None
            The maximum number of markers to return.

        Returns
        -------
        PaginatedRequest[Any, StreamMarker]
            A paginated collection of StreamMarker objects.

        Raises
        ------
        TokenError
            If missing user token with scope.
        BadRequest
            If user_id or video_id are invalid.
        Unauthorized
            If token invalid.
        Forbidden
            If the token user is not the broadcaster or editor.
        """
        paginated_request = self._state.http.get_stream_markers(
            self.id,
            user_id_mark=user_id or self.id,
            video_id=video_id,
            fetch_limit=limit
        )
        return paginated_request.transform(lambda data: list(StreamMarkers(item) for item in data['data']))

    def get_broadcaster_subscriptions(
            self,
            user_ids: List[str] = MISSING,
            limit: int | None = 100
    ) -> PaginatedRequest[Any, BroadcasterSubscription]:
        """
        Gets subscribers to the broadcaster.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes            | Authorization Requirements  |
        |-------------|----------------------------|-----------------------------|
        | User Access | channel:read:subscriptions | Token holder is broadcaster |

        Parameters
        ----------
        user_ids: List[str], Optional
            User IDs to filter by. Max 100.
        limit: int | None
            The maximum number of subscriptions to return.

        Returns
        -------
        PaginatedRequest[Any, UserSubscription]
            A paginated collection of UserSubscription objects.

        Raises
        ------
        ValueError
            If user_ids > 100.
        TokenError
            If missing user token with scope.
        BadRequest
            If broadcaster_id or user_ids are invalid.
        Unauthorized
            If token invalid.
        Forbidden
            If the token user is not the broadcaster.
        """
        user_ids = user_ids or []
        if len(user_ids) > 100:
            raise ValueError("user_ids must not exceed 100 items")
        paginated_request = self._state.http.get_broadcaster_subscriptions(
            self.id,
            broadcaster_id=self.id,
            user_ids=user_ids,
            fetch_limit=limit
        )
        return paginated_request.transform(lambda data: list(
            BroadcasterSubscription(item) for item in data['data']
        ))

    async def check_user_subscription(self, broadcaster_id: str) -> UserSubscription:
        """
        Checks if a user is subscribed to the broadcaster.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes            | Authorization Requirements                |
        |-------------|----------------------------|-------------------------------------------|
        | User Access | channel:read:subscriptions | Token holder is broadcaster or subscriber |

        Parameters
        ----------
        broadcaster_id: str
            The ID of the broadcaster.

        Returns
        -------
        UserSubscription
            The subscription information.

        Raises
        ------
        TokenError
            If missing user token with scope.
        BadRequest
            If broadcaster_id or user_id are invalid.
        Unauthorized
            If token invalid.
        Forbidden
            If the token user is not the broadcaster or the subscriber.
        NotFound
            If no subscription found.
        """
        data = await self._state.http.check_user_subscription(
            self.id,
            broadcaster_id=broadcaster_id,
            user_id_check=self.id
        )
        return UserSubscription(data['data'][0])

    async def update_user(self, description: str = MISSING) -> UserInfo:
        """
        Updates the user's information.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes | Authorization Requirements |
        |-------------|-----------------|----------------------------|
        | User Access | user:edit       | Token holder is the user   |

        Parameters
        ----------
        description: str, Optional
            The new description.

        Returns
        -------
        UserInfo
            The updated user information.

        Raises
        ------
        TokenError
            If missing user token with scope.
        BadRequest
            If description is invalid.
        Unauthorized
            If token invalid.
        """
        data = await self._state.http.update_user(self.id, description=description)
        return UserInfo(data['data'][0])

    def get_user_block_list(
            self,
            limit: int | None = 100
    ) -> PaginatedRequest[Any, User]:
        """
        Gets the user's block list.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes         | Authorization Requirements |
        |-------------|-------------------------|----------------------------|
        | User Access | user:read:blocked_users | Token holder is the user   |

        Parameters
        ----------
        limit: int | None
            The maximum number of blocked users to return.

        Returns
        -------
        PaginatedRequest[Any, User]
            A paginated collection of User objects.

        Raises
        ------
        TokenError
            If missing user token with scope.
        BadRequest
            If broadcaster_id is invalid.
        Unauthorized
            If token invalid.
        """
        paginated_request = self._state.http.get_user_block_list(
            self.id,
            broadcaster_id=self.id,
            fetch_limit=limit
        )
        return paginated_request.transform(lambda data: list(
            User({'id': item['user_id'], 'login': item['user_login'], 'name': item['display_name']}) for item in
            data['data']
        ))

    async def block_user(self,
                         target_user_id: str,
                         source_context: Literal['chat', 'whisper'] = MISSING,
                         reason: Literal['spam', 'harassment', 'other'] = MISSING
                         ) -> None:
        """
        Blocks a user.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes           | Authorization Requirements |
        |-------------|---------------------------|----------------------------|
        | User Access | user:manage:blocked_users | Token holder is the user   |

        Parameters
        ----------
        target_user_id: str
            The ID of the user to block.
        source_context: Literal['chat', 'whisper'], Optional
            The source context.
        reason: Literal['spam', 'harassment', 'other'], Optional
            The reason.

        Raises
        ------
        TokenError
            If missing user token with scope.
        BadRequest
            If target_user_id, source_context, or reason are invalid.
        Unauthorized
            If token invalid.
        """
        await self._state.http.block_user(
            self.id,
            target_user_id=target_user_id,
            source_context=source_context,
            reason=reason
        )

    async def unblock_user(self, target_user_id: str) -> None:
        """
        Unblocks a user.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes           | Authorization Requirements |
        |-------------|---------------------------|----------------------------|
        | User Access | user:manage:blocked_users | Token holder is the user   |

        Parameters
        ----------
        target_user_id: str
            The ID of the user to unblock.

        Raises
        ------
        TokenError
            If missing user token with scope.
        BadRequest
            If target_user_id is invalid.
        Unauthorized
            If token invalid.
        NotFound
            If the block was not found.
        """
        await self._state.http.unblock_user(self.id, target_user_id=target_user_id)

    async def get_user_extensions(self) -> List[UserExtension]:
        """
        Gets the user's installed extensions.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes      | Authorization Requirements |
        |-------------|----------------------|----------------------------|
        | User Access | user:read:extensions | Token holder is the user   |

        Returns
        -------
        List[UserExtension]
            A list of UserExtension objects.

        Raises
        ------
        TokenError
            If missing user token with scope.
        Unauthorized
            If token invalid.
        """
        data = await self._state.http.get_user_extensions(self.id)
        return list(UserExtension(item) for item in data['data'])

    async def get_user_active_extensions(self) -> UserActiveExtensions:
        """
        Gets the user's active extensions.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes      | Authorization Requirements |
        |-------------|----------------------|----------------------------|
        | User Access | user:read:extensions | Token holder is the user   |

        Returns
        -------
        UserActiveExtensions
            The active extensions.

        Raises
        ------
        TokenError
            If missing user token with scope.
        BadRequest
            If user_id is invalid.
        Unauthorized
            If token invalid.
        """
        data = await self._state.http.get_user_active_extensions(self.id, user_id_ext=self.id)
        return UserActiveExtensions(data['data'])

    async def update_user_extensions(self, data: Dict[str, Any]) -> UserActiveExtensions:
        """
        Updates the user's active extensions.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes      | Authorization Requirements |
        |-------------|----------------------|----------------------------|
        | User Access | user:edit:extensions | Token holder is the user   |

        Parameters
        ----------
        data: Dict[str, Any]
            The extension configuration data.

        Returns
        -------
        UserActiveExtensions
            The updated active extensions.

        Raises
        ------
        TokenError
            If missing user token with scope.
        BadRequest
            If data is invalid.
        Unauthorized
            If token invalid.
        """
        data = await self._state.http.update_user_extensions(self.id, data=data)
        return UserActiveExtensions(data['data'])

    async def modify_channel_information(self,
                                         game_id: str = MISSING,
                                         language: str = MISSING,
                                         title: str = MISSING,
                                         delay: int = MISSING,
                                         tags: List[str] = MISSING,
                                         content_classification_labels: List[str] = MISSING,
                                         is_branded_content: bool = MISSING
                                         ) -> None:
        """
        Modifies channel information for users.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes          | Authorization Requirements      |
        |-------------|--------------------------|---------------------------------|
        | User Access | channel:manage:broadcast | Token holder is the broadcaster |

        Parameters
        ----------
        game_id: str, Optional
            The current game ID being played on the channel.
        language: str, Optional
            The language of the stream.
        title: str, Optional
            The title of the stream.
        delay: int, Optional
            Stream delay in seconds.
        tags: List[str], Optional
            List of labels to tag the stream.
        content_classification_labels: List[str], Optional
            List of CCL IDs.
        is_branded_content: bool, Optional
            Indicates if the stream is branded content.

        Raises
        ------
        TokenError
            If missing user token with scope.
        BadRequest
            If parameters are invalid.
        Unauthorized
            If token invalid.
        Forbidden
            If the token user is not the broadcaster.
        """
        await self._state.http.modify_channel_information(
            self.id,
            broadcaster_id=self.id,
            game_id=game_id,
            language=language,
            title=title,
            delay=delay,
            tags=tags,
            content_classification_labels=content_classification_labels,
            is_branded_content=is_branded_content,
        )

    async def get_channel_editors(self) -> List[ChannelEditor]:
        """
        Gets the channel editors for the broadcaster.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes      | Authorization Requirements      |
        |-------------|----------------------|---------------------------------|
        | User Access | channel:read:editors | Token holder is the broadcaster |

        Returns
        -------
        List[ChannelEditor]
            A list of ChannelEditor objects.

        Raises
        ------
        TokenError
            If missing user token with scope.
        BadRequest
            If broadcaster_id is invalid.
        Unauthorized
            If token invalid.
        Forbidden
            If the token user is not the broadcaster.
        """
        data = await self._state.http.get_channel_editors(self.id, broadcaster_id=self.id)
        return list(ChannelEditor(item) for item in data['data'])

    def get_followed_channels(
            self,
            broadcaster_id: str = MISSING,
            limit: int | None = 100
    ) -> PaginatedRequest[Any, FollowedChannel]:
        """
        Gets the channels followed by the user.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes   | Authorization Requirements |
        |-------------|-------------------|----------------------------|
        | User Access | user:read:follows | Token holder is the user   |

        Parameters
        ----------
        broadcaster_id: str, Optional
            The ID of the broadcaster to check if followed.
        limit: int | None
            The maximum number of followed channels to return.

        Returns
        -------
        PaginatedRequest[Any, FollowedChannel]
            A paginated collection of FollowedChannel objects.

        Raises
        ------
        TokenError
            If missing user token with scope.
        BadRequest
            If user_id or broadcaster_id are invalid.
        Unauthorized
            If token invalid.
        """
        paginated_request = self._state.http.get_followed_channels(
            self.id,
            user_id_follows=self.id,
            broadcaster_id=broadcaster_id,
            fetch_limit=limit
        )
        return paginated_request.transform(lambda data: list(
            FollowedChannel(item) for item in data['data']
        ))

    def get_channel_followers(
            self,
            user_id: str = MISSING,
            limit: int | None = 100
    ) -> PaginatedRequest[Any, ChannelFollower]:
        """
        Gets the followers of the channel.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes          | Authorization Requirements               |
        |-------------|--------------------------|------------------------------------------|
        | User Access | moderator:read:followers | Token holder is broadcaster or moderator |

        Parameters
        ----------
        user_id: str, Optional
            The ID of the user to check if following.
        limit: int | None
            The maximum number of followers to return.

        Returns
        -------
        PaginatedRequest[Any, ChannelFollower]
            A paginated collection of ChannelFollower objects.

        Raises
        ------
        TokenError
            If missing user token with scope.
        BadRequest
            If broadcaster_id or user_id are invalid.
        Unauthorized
            If token invalid.
        Forbidden
            If the token user is not the broadcaster or moderator.
        """
        paginated_request = self._state.http.get_channel_followers(
            self.id,
            broadcaster_id=self.id,
            user_id_check=user_id,
            fetch_limit=limit
        )
        return paginated_request.transform(lambda data: list(
            ChannelFollower(item) for item in data['data']
        ))

    async def get_stream_key(self) -> StreamKey:
        """
        Gets the stream key for the broadcaster.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes         | Authorization Requirements      |
        |-------------|-------------------------|---------------------------------|
        | User Access | channel:read:stream_key | Token holder is the broadcaster |

        Returns
        -------
        StreamKey
            The stream key.

        Raises
        ------
        TokenError
            If missing user token with scope.
        BadRequest
            If broadcaster_id is invalid.
        Unauthorized
            If token invalid.
        Forbidden
            If the token user is not the broadcaster.
        """
        data = await self._state.http.get_stream_key(self.id, broadcaster_id=self.id)
        return StreamKey(data['data'][0])

    async def get_custom_rewards(
            self,
            reward_ids: List[str] = MISSING,
            only_manageable_rewards: bool = MISSING
    ) -> List[CustomReward]:
        """
        Gets a list of custom rewards that the broadcaster created.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes                                        | Authorization Requirements      |
        |-------------|--------------------------------------------------------|---------------------------------|
        | User Access | channel:read:redemptions or channel:manage:redemptions | Token holder is the broadcaster |

        Parameters
        ----------
        reward_ids: List[str], Optional
            IDs that identify the rewards to get. You may specify a maximum of 50 IDs.
            Duplicate IDs are ignored and only rewards that were found are returned.
        only_manageable_rewards: bool, Optional
            Whether to return only the rewards that the app may manage (the app is
            identified by the Client-Id header). If MISSING, the Twitch default of
            ``False`` is used.

        Returns
        -------
        List[CustomReward]
            A list of CustomReward objects in ascending order by ID. The list is
            empty if the broadcaster hasn't created custom rewards.

        Raises
        ------
        ValueError
            If reward_ids contains more than 50 items.
        TokenError
            If missing a valid user access token with the required scope.
        BadRequest
            If broadcaster_id is missing or too many reward IDs were specified.
        Unauthorized
            If the token is invalid or does not match the broadcaster.
        Forbidden
            If the broadcaster is not a partner or affiliate.
        NotFound
            If none of the specified reward IDs were found.
        """
        reward_ids = reward_ids or []
        if len(reward_ids) > 50:
            raise ValueError("reward_ids must not exceed 50 items")

        data = await self._state.http.get_custom_rewards(
            self.id,
            broadcaster_id=self.id,
            reward_ids=reward_ids,
            only_manageable_rewards=only_manageable_rewards
        )
        return list(CustomReward(reward) for reward in data['data'])

    async def create_custom_reward(
            self,
            title: str,
            cost: int,
            prompt: str = MISSING,
            is_enabled: bool = MISSING,
            background_color: str = MISSING,
            is_user_input_required: bool = MISSING,
            is_max_per_stream_enabled: bool = MISSING,
            max_per_stream: int = MISSING,
            is_max_per_user_per_stream_enabled: bool = MISSING,
            max_per_user_per_stream: int = MISSING,
            is_global_cooldown_enabled: bool = MISSING,
            global_cooldown_seconds: int = MISSING,
            should_redemptions_skip_request_queue: bool = MISSING
    ) -> CustomReward:
        """
        Creates a custom reward in the broadcaster's channel.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes             | Authorization Requirements      |
        |-------------|-----------------------------|---------------------------------|
        | User Access | channel:manage:redemptions  | Token holder is the broadcaster |

        Parameters
        ----------
        title: str
            The custom reward's title. Maximum of 45 characters and must be unique
            (case-insensitive) among all the broadcaster's custom rewards.
        cost: int
            The cost of the reward, in Channel Points. Minimum 1, maximum 1,000,000,000.
        prompt: str, Optional
            The prompt shown to the viewer when they redeem the reward. Specify a
            prompt if ``is_user_input_required`` is ``True``.
        is_enabled: bool, Optional
            Whether the reward is enabled. Viewers see only enabled rewards.
            If MISSING, the Twitch default of ``True`` is used.
        background_color: str, Optional
            The background color in hex format (for example, ``'#9147FF'``). If
            omitted, the reward gets a randomly chosen color.
        is_user_input_required: bool, Optional
            Whether the user must enter information when redeeming the reward.
            If MISSING, the Twitch default of ``False`` is used.
        is_max_per_stream_enabled: bool, Optional
            Whether to limit redemptions per live stream. If MISSING, the Twitch
            default of ``False`` is used.
        max_per_stream: int, Optional
            Maximum redemptions allowed per live stream. Applied only if
            ``is_max_per_stream_enabled`` is ``True``. Minimum 1.
        is_max_per_user_per_stream_enabled: bool, Optional
            Whether to limit redemptions per user per live stream. If MISSING, the
            Twitch default of ``False`` is used.
        max_per_user_per_stream: int, Optional
            Maximum redemptions allowed per user per live stream. Applied only if
            ``is_max_per_user_per_stream_enabled`` is ``True``. Minimum 1.
        is_global_cooldown_enabled: bool, Optional
            Whether to apply a cooldown period between redemptions. If MISSING, the
            Twitch default of ``False`` is used.
        global_cooldown_seconds: int, Optional
            The cooldown period in seconds. Applied only if
            ``is_global_cooldown_enabled`` is ``True``. Minimum 1.
        should_redemptions_skip_request_queue: bool, Optional
            Whether redemptions should be set to ``FULFILLED`` immediately when
            redeemed. If ``False``, they are set to ``UNFULFILLED`` and follow the
            normal request queue process. If MISSING, the Twitch default of ``False``
            is used.

        Returns
        -------
        CustomReward
            The custom reward that was created.

        Raises
        ------
        TokenError
            If missing a valid user access token with the required scope.
        BadRequest
            If the channel already has 50 rewards, the title or cost is invalid,
            the title is not unique, AutoMod rejected the content, or a limit
            value is invalid.
        Unauthorized
            If the token is invalid or does not match the broadcaster.
        Forbidden
            If the broadcaster is not a partner or affiliate.
        """
        data = await self._state.http.create_custom_reward(
            self.id,
            broadcaster_id=self.id,
            title=title,
            cost=cost,
            prompt=prompt,
            is_enabled=is_enabled,
            background_color=background_color,
            is_user_input_required=is_user_input_required,
            is_max_per_stream_enabled=is_max_per_stream_enabled,
            max_per_stream=max_per_stream,
            is_max_per_user_per_stream_enabled=is_max_per_user_per_stream_enabled,
            max_per_user_per_stream=max_per_user_per_stream,
            is_global_cooldown_enabled=is_global_cooldown_enabled,
            global_cooldown_seconds=global_cooldown_seconds,
            should_redemptions_skip_request_queue=should_redemptions_skip_request_queue
        )
        return CustomReward(data['data'][0])

    async def update_custom_reward(
            self,
            reward_id: str,
            title: str = MISSING,
            prompt: str = MISSING,
            cost: int = MISSING,
            background_color: str = MISSING,
            is_enabled: bool = MISSING,
            is_user_input_required: bool = MISSING,
            is_max_per_stream_enabled: bool = MISSING,
            max_per_stream: int = MISSING,
            is_max_per_user_per_stream_enabled: bool = MISSING,
            max_per_user_per_stream: int = MISSING,
            is_global_cooldown_enabled: bool = MISSING,
            global_cooldown_seconds: int = MISSING,
            is_paused: bool = MISSING,
            should_redemptions_skip_request_queue: bool = MISSING
    ) -> CustomReward:
        """
        Updates a custom reward.

        ??? note

            Each limit setting is updated as a pair: ``is_max_per_stream_enabled``
            with ``max_per_stream``, ``is_max_per_user_per_stream_enabled`` with
            ``max_per_user_per_stream``, and ``is_global_cooldown_enabled`` with
            ``global_cooldown_seconds``. If you specify one field of a pair, also
            specify the other; the omitted field is set to ``False`` or 0.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes             | Authorization Requirements      |
        |-------------|-----------------------------|---------------------------------|
        | User Access | channel:manage:redemptions  | Token holder is the broadcaster |

        Parameters
        ----------
        reward_id: str
            The ID of the reward to update.
        title: str, Optional
            The reward's title. Maximum of 45 characters and must be unique
            (case-insensitive) among all of the broadcaster's custom rewards.
        prompt: str, Optional
            The prompt shown to the viewer when they redeem the reward. If the
            prompt is empty or contains only whitespace, the current prompt isn't
            changed.
        cost: int, Optional
            The cost of the reward, in Channel Points. Minimum 1, maximum 1,000,000,000.
        background_color: str, Optional
            The background color in hex format (for example, ``'#00E5CB'``).
        is_enabled: bool, Optional
            Whether the reward is enabled. Viewers see only enabled rewards.
        is_user_input_required: bool, Optional
            Whether users must enter information to redeem the reward.
        is_max_per_stream_enabled: bool, Optional
            Whether to limit redemptions per live stream.
        max_per_stream: int, Optional
            Maximum redemptions allowed per live stream. Applied only if
            ``is_max_per_stream_enabled`` is ``True``. Minimum 1.
        is_max_per_user_per_stream_enabled: bool, Optional
            Whether to limit redemptions per user per live stream.
        max_per_user_per_stream: int, Optional
            Maximum redemptions allowed per user per live stream. Applied only if
            ``is_max_per_user_per_stream_enabled`` is ``True``. Minimum 1.
        is_global_cooldown_enabled: bool, Optional
            Whether to apply a cooldown period between redemptions.
        global_cooldown_seconds: int, Optional
            The cooldown period in seconds. Applied only if
            ``is_global_cooldown_enabled`` is ``True``. Minimum 1.
        is_paused: bool, Optional
            Whether to pause the reward. Viewers can't redeem paused rewards.
        should_redemptions_skip_request_queue: bool, Optional
            Whether redemptions should be set to ``FULFILLED`` immediately when
            redeemed.

        Returns
        -------
        CustomReward
            The custom reward that was updated.

        Raises
        ------
        TokenError
            If missing a valid user access token with the required scope.
        BadRequest
            If the title, cost, color, prompt, or a limit value is invalid.
        Unauthorized
            If the token is invalid or does not match the broadcaster.
        Forbidden
            If the app didn't create the reward, or the broadcaster is not a
            partner or affiliate.
        NotFound
            If the reward was not found.
        """
        data = await self._state.http.update_custom_reward(
            self.id,
            broadcaster_id=self.id,
            reward_id=reward_id,
            title=title,
            prompt=prompt,
            cost=cost,
            background_color=background_color,
            is_enabled=is_enabled,
            is_user_input_required=is_user_input_required,
            is_max_per_stream_enabled=is_max_per_stream_enabled,
            max_per_stream=max_per_stream,
            is_max_per_user_per_stream_enabled=is_max_per_user_per_stream_enabled,
            max_per_user_per_stream=max_per_user_per_stream,
            is_global_cooldown_enabled=is_global_cooldown_enabled,
            global_cooldown_seconds=global_cooldown_seconds,
            is_paused=is_paused,
            should_redemptions_skip_request_queue=should_redemptions_skip_request_queue
        )
        return CustomReward(data['data'][0])

    async def delete_custom_reward(self, reward_id: str) -> None:
        """
        Deletes a custom reward that the broadcaster created.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes             | Authorization Requirements      |
        |-------------|-----------------------------|---------------------------------|
        | User Access | channel:manage:redemptions  | Token holder is the broadcaster |

        Parameters
        ----------
        reward_id: str
            The ID of the custom reward to delete.

        Raises
        ------
        TokenError
            If missing a valid user access token with the required scope.
        BadRequest
            If broadcaster_id or reward_id is missing.
        Unauthorized
            If the token is invalid or does not match the broadcaster.
        Forbidden
            If the app didn't create the reward, or the broadcaster is not a
            partner or affiliate.
        NotFound
            If the reward was not found.
        """
        await self._state.http.delete_custom_reward(
            self.id,
            broadcaster_id=self.id,
            reward_id=reward_id
        )

    def get_custom_reward_redemptions(
            self,
            reward_id: str,
            status: Literal['CANCELED', 'FULFILLED', 'UNFULFILLED'] = 'UNFULFILLED',
            sort: Literal['OLDEST', 'NEWEST'] = 'OLDEST',
            redemption_ids: List[str] = MISSING,
            limit: int | None = 50
    ) -> PaginatedRequest[Any, CustomRewardRedemption]:
        """
        Gets a list of redemptions for the specified custom reward.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes                                     | Authorization Requirements         |
        |-------------|-----------------------------------------------------|------------------------------------|
        | User Access | channel:read:redemptions or channel:manage:redemptions | Token holder is the broadcaster |

        Parameters
        ----------
        reward_id: str
            The ID of the custom reward whose redemptions you want to get.
        status: Literal['CANCELED', 'FULFILLED', 'UNFULFILLED'], Optional
            The status of the redemptions to return. Required if ``redemption_ids``
            is not specified; ignored when it is. Defaults to ``'UNFULFILLED'``.
        sort: Literal['OLDEST', 'NEWEST'], Optional
            The order to sort redemptions by. Ignored when ``redemption_ids`` is
            specified. Defaults to ``'OLDEST'``.
        redemption_ids: List[str], Optional
            IDs that identify the redemptions to get. Maximum of 50 IDs. If
            specified, the response contains the redemptions regardless of their
            status.
        limit: int | None
            The maximum total number of redemptions to fetch.

        Returns
        -------
        PaginatedRequest[Any, CustomRewardRedemption]
            A paginated collection of CustomRewardRedemption objects.

        Raises
        ------
        ValueError
            If redemption_ids contains more than 50 items.
        TokenError
            If missing a valid user access token with the required scope.
        BadRequest
            If broadcaster_id or reward_id is missing, status or sort is invalid,
            or the cursor is invalid.
        Unauthorized
            If the token is invalid or does not match the broadcaster.
        Forbidden
            If the app didn't create the reward, or the broadcaster is not a
            partner or affiliate.
        NotFound
            If the reward was not found or none of the redemptions were found.
        """
        redemption_ids = redemption_ids or []
        if len(redemption_ids) > 50:
            raise ValueError("redemption_ids must not exceed 50 items")

        if redemption_ids:
            status = MISSING
            sort = MISSING

        paginated_request = self._state.http.get_custom_reward_redemptions(
            self.id,
            broadcaster_id=self.id,
            reward_id=reward_id,
            redemption_ids=redemption_ids,
            status=status,
            sort=sort,
            fetch_limit=limit
        )
        return paginated_request.transform(lambda data: list(
            CustomRewardRedemption(item) for item in data['data']
        ))

    async def update_redemption_status(
            self,
            reward_id: str,
            redemption_ids: List[str],
            status: Literal['CANCELED', 'FULFILLED']
    ) -> List[CustomRewardRedemption]:
        """
        Updates the status of one or more redemptions.

        You may update a redemption only if its status is ``UNFULFILLED``.

        Token and Authorization Requirements::

        | Token Type  | Required Scopes             | Authorization Requirements      |
        |-------------|-----------------------------|---------------------------------|
        | User Access | channel:manage:redemptions  | Token holder is the broadcaster |

        Parameters
        ----------
        reward_id: str
            The ID of the reward that was redeemed.
        redemption_ids: List[str]
            The IDs of the redemptions to update. Minimum 1, maximum 50 IDs.
        status: Literal['CANCELED', 'FULFILLED']
            The status to set the redemptions to.

        Returns
        -------
        List[CustomRewardRedemption]
            The redemptions that were updated. The list doesn't include
            redemptions that weren't found, weren't ``UNFULFILLED``, or belong to
            a different reward.

        Raises
        ------
        ValueError
            If redemption_ids doesn't contain between 1 and 50 items.
        TokenError
            If missing a valid user access token with the required scope.
        BadRequest
            If broadcaster_id, reward_id, redemption_ids, or status is invalid.
        Unauthorized
            If the token is invalid or does not match the broadcaster.
        Forbidden
            If the app didn't create the reward, or the broadcaster is not a
            partner or affiliate.
        NotFound
            If the reward was not found or none of the redemptions were found.
        """
        if not (1 <= len(redemption_ids) <= 50):
            raise ValueError("redemption_ids must contain between 1 and 50 items")

        data = await self._state.http.update_redemption_status(
            self.id,
            broadcaster_id=self.id,
            reward_id=reward_id,
            redemption_ids=redemption_ids,
            status=status
        )
        return list(CustomRewardRedemption(item) for item in data['data'])
