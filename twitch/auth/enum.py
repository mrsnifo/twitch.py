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

from enum import StrEnum

__all__ = ('Scope',)


class Scope(StrEnum):
    """OAuth scopes required to access Twitch API and EventSub resources.

    Each scope grants specific permissions to an authenticated user.

    Notes
    -----
    App access tokens do not use scopes. Request only the scopes required
    by your application.
    """

    # Analytics

    ANALYTICS_READ_EXTENSIONS = "analytics:read:extensions"
    """View analytics data for extensions owned by the authenticated account."""

    ANALYTICS_READ_GAMES = "analytics:read:games"
    """View analytics data for games owned by the authenticated account."""

    # Bits

    BITS_READ = "bits:read"
    """View Bits-related products and redemptions for a channel."""

    # Channel

    CHANNEL_BOT = "channel:bot"
    """Join your channel's chatroom as a bot user and perform chat-related actions."""

    CHANNEL_EDIT_COMMERCIAL = "channel:edit:commercial"
    """Run commercials on a channel."""

    CHANNEL_MANAGE_ADS = "channel:manage:ads"
    """Manage the ad schedule on a channel."""

    CHANNEL_MANAGE_BROADCAST = "channel:manage:broadcast"
    """Manage a channel's broadcast configuration, stream markers, and tags."""

    CHANNEL_MANAGE_CLIPS = "channel:manage:clips"
    """Manage clips for a channel."""

    CHANNEL_MANAGE_EXTENSIONS = "channel:manage:extensions"
    """Manage a channel's extension configuration."""

    CHANNEL_MANAGE_GUEST_STAR = "channel:manage:guest_star"
    """Manage Guest Star for your channel."""

    CHANNEL_MANAGE_MODERATORS = "channel:manage:moderators"
    """Add or remove moderators from your channel."""

    CHANNEL_MANAGE_POLLS = "channel:manage:polls"
    """Manage a channel's polls."""

    CHANNEL_MANAGE_POWER_UPS = "channel:manage:power_ups"
    """Manage Custom Power-ups for a channel."""

    CHANNEL_MANAGE_PREDICTIONS = "channel:manage:predictions"
    """Manage a channel's Channel Points predictions."""

    CHANNEL_MANAGE_RAIDS = "channel:manage:raids"
    """Manage raids initiated by a channel."""

    CHANNEL_MANAGE_REDEMPTIONS = "channel:manage:redemptions"
    """Manage Channel Points custom rewards and their redemptions."""

    CHANNEL_MANAGE_SCHEDULE = "channel:manage:schedule"
    """Manage a channel's stream schedule."""

    CHANNEL_MANAGE_VIDEOS = "channel:manage:videos"
    """Manage a channel's videos, including deleting them."""

    CHANNEL_MANAGE_VIPS = "channel:manage:vips"
    """Add or remove VIPs from your channel."""

    CHANNEL_MODERATE = "channel:moderate"
    """Perform moderation actions in a channel."""

    CHANNEL_READ_ADS = "channel:read:ads"
    """Read the ad schedule and details for your channel."""

    CHANNEL_READ_CHARITY = "channel:read:charity"
    """Read charity campaign details and donations for your channel."""

    CHANNEL_READ_EDITORS = "channel:read:editors"
    """View a list of editors for a channel."""

    CHANNEL_READ_GOALS = "channel:read:goals"
    """View creator goals for a channel."""

    CHANNEL_READ_GUEST_STAR = "channel:read:guest_star"
    """Read Guest Star details for your channel."""

    CHANNEL_READ_HYPE_TRAIN = "channel:read:hype_train"
    """View Hype Train information for a channel."""

    CHANNEL_READ_POLLS = "channel:read:polls"
    """View a channel's polls."""

    CHANNEL_READ_PREDICTIONS = "channel:read:predictions"
    """View a channel's Channel Points predictions."""

    CHANNEL_READ_REDEMPTIONS = "channel:read:redemptions"
    """Read Channel Points custom rewards and their redemptions."""

    CHANNEL_READ_STREAM_KEY = "channel:read:stream_key"
    """View an authorized user's stream key."""

    CHANNEL_READ_SUBSCRIPTIONS = "channel:read:subscriptions"
    """View subscribers and check subscription status for a channel."""

    CHANNEL_READ_VIPS = "channel:read:vips"
    """Read the list of VIPs in a channel."""

    # Clips

    CLIPS_EDIT = "clips:edit"
    """Create clips for a channel."""

    EDITOR_MANAGE_CLIPS = "editor:manage:clips"
    """Manage clips as an editor."""

    # Moderation

    MODERATION_READ = "moderation:read"
    """View channel moderation data, including bans, moderators, and AutoMod settings."""

    MODERATOR_MANAGE_ANNOUNCEMENTS = "moderator:manage:announcements"
    """Send announcements in channels where you have moderator privileges."""

    MODERATOR_MANAGE_AUTOMOD = "moderator:manage:automod"
    """Manage messages held for review by AutoMod."""

    MODERATOR_MANAGE_AUTOMOD_SETTINGS = "moderator:manage:automod_settings"
    """Manage a broadcaster's AutoMod settings."""

    MODERATOR_MANAGE_BANNED_USERS = "moderator:manage:banned_users"
    """Ban and unban users in channels where you have moderator privileges."""

    MODERATOR_MANAGE_BLOCKED_TERMS = "moderator:manage:blocked_terms"
    """Manage a broadcaster's list of blocked terms."""

    MODERATOR_MANAGE_CHAT_MESSAGES = "moderator:manage:chat_messages"
    """Delete chat messages and manage pinned messages."""

    MODERATOR_MANAGE_CHAT_SETTINGS = "moderator:manage:chat_settings"
    """Manage a broadcaster's chat room settings."""

    MODERATOR_MANAGE_GUEST_STAR = "moderator:manage:guest_star"
    """Manage Guest Star for channels where you have moderator privileges."""

    MODERATOR_MANAGE_SHIELD_MODE = "moderator:manage:shield_mode"
    """Manage a broadcaster's Shield Mode status."""

    MODERATOR_MANAGE_SHOUTOUTS = "moderator:manage:shoutouts"
    """Manage shoutouts for a broadcaster."""

    MODERATOR_MANAGE_SUSPICIOUS_USERS = "moderator:manage:suspicious_users"
    """Manage suspicious user statuses in channels where you have moderator privileges."""

    MODERATOR_MANAGE_UNBAN_REQUESTS = "moderator:manage:unban_requests"
    """Manage unban requests for channels where you have moderator privileges."""

    MODERATOR_MANAGE_WARNINGS = "moderator:manage:warnings"
    """Warn users in channels where you have moderator privileges."""

    MODERATOR_READ_AUTOMOD_SETTINGS = "moderator:read:automod_settings"
    """View a broadcaster's AutoMod settings."""

    MODERATOR_READ_BANNED_USERS = "moderator:read:banned_users"
    """Read bans and unbans in channels where you have moderator privileges."""

    MODERATOR_READ_BLOCKED_TERMS = "moderator:read:blocked_terms"
    """View a broadcaster's list of blocked terms."""

    MODERATOR_READ_CHAT_MESSAGES = "moderator:read:chat_messages"
    """Read deleted chat messages and view pinned chat messages."""

    MODERATOR_READ_CHAT_SETTINGS = "moderator:read:chat_settings"
    """View a broadcaster's chat room settings."""

    MODERATOR_READ_CHATTERS = "moderator:read:chatters"
    """View the chatters in a broadcaster's chat room."""

    MODERATOR_READ_FOLLOWERS = "moderator:read:followers"
    """Read the followers of a broadcaster."""

    MODERATOR_READ_GUEST_STAR = "moderator:read:guest_star"
    """Read Guest Star details for channels where you have moderator privileges."""

    MODERATOR_READ_MODERATORS = "moderator:read:moderators"
    """Read the moderators of channels where you have moderator privileges."""

    MODERATOR_READ_SHIELD_MODE = "moderator:read:shield_mode"
    """View a broadcaster's Shield Mode status."""

    MODERATOR_READ_SHOUTOUTS = "moderator:read:shoutouts"
    """View a broadcaster's shoutouts."""

    MODERATOR_READ_SUSPICIOUS_USERS = "moderator:read:suspicious_users"
    """Read suspicious user statuses and messages."""

    MODERATOR_READ_UNBAN_REQUESTS = "moderator:read:unban_requests"
    """View unban requests for channels where you have moderator privileges."""

    MODERATOR_READ_VIPS = "moderator:read:vips"
    """Read VIPs in channels where you have moderator privileges."""

    MODERATOR_READ_WARNINGS = "moderator:read:warnings"
    """Read warnings in channels where you have moderator privileges."""

    # User

    USER_BOT = "user:bot"
    """Join a specified chat channel as a bot and perform chat-related actions."""

    USER_EDIT = "user:edit"
    """Manage a user object."""

    USER_EDIT_BROADCAST = "user:edit:broadcast"
    """View and edit a user's broadcasting and extension configuration."""

    USER_MANAGE_BLOCKED_USERS = "user:manage:blocked_users"
    """Manage a user's block list."""

    USER_MANAGE_CHAT_COLOR = "user:manage:chat_color"
    """Update the color used for the user's name in chat."""

    USER_MANAGE_WHISPERS = "user:manage:whispers"
    """Receive and send whispers on behalf of a user."""

    USER_READ_BLOCKED_USERS = "user:read:blocked_users"
    """View a user's block list."""

    USER_READ_BROADCAST = "user:read:broadcast"
    """View a user's broadcasting and extension configuration."""

    USER_READ_CHAT = "user:read:chat"
    """Receive chat messages and informational chat notifications."""

    USER_READ_EMAIL = "user:read:email"
    """View a user's email address."""

    USER_READ_EMOTES = "user:read:emotes"
    """View emotes available to a user."""

    USER_READ_FOLLOWS = "user:read:follows"
    """View the list of channels a user follows."""

    USER_READ_MODERATED_CHANNELS = "user:read:moderated_channels"
    """Read the channels where a user has moderator privileges."""

    USER_READ_SUBSCRIPTIONS = "user:read:subscriptions"
    """Check whether an authorized user is subscribed to specific channels."""

    USER_READ_WHISPERS = "user:read:whispers"
    """Receive whispers sent to a user."""

    USER_WRITE_CHAT = "user:write:chat"
    """Send chat messages to a chatroom."""

    # IRC

    CHAT_EDIT = "chat:edit"
    """Send chat messages using a Twitch IRC connection."""

    CHAT_READ = "chat:read"
    """View chat messages using a Twitch IRC connection."""
