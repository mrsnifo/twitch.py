---
icon: lucide/bell
---

# Events

Handle EventSub events with `@client.event` or by subclassing [`ClientUser`](client.md#twitch.eventsub.client.ClientUser), [`ClientApp`](client.md#twitch.eventsub.client.ClientApp), or [`MultiShardClientApp`](client.md#twitch.eventsub.shard.MultiShardClientApp).

Handlers receive an `Event[T]` object. Use `message.metadata` for message details and `message.payload.event` for the typed event data.

!!! tip "Auto-registration on `ClientUser`"

    [`ClientUser`](client.md#twitch.eventsub.client.ClientUser) automatically subscribes to `@client.event` handlers named `on_<method>_v<version>` when `register_events=True` (enabled by default in `login()`, `start()`, and `run()`):

    ```python
    client.run('ACCESS_TOKEN', 'REFRESH_TOKEN')  # register_events=True by default
    ```

    Pass `register_events=False` to subscribe manually inside `on_ready` instead.

??? info "When manual subscription is required"

    - **Subclasses** (`class MyBot(ClientUser)` without `@client.event`)
    - **`ClientApp` and `MultiShardClientApp`** (app clients always subscribe manually)
    - **Custom IDs or `_raw` handlers** (handler names must match the documented name, e.g. `on_channel_bits_use_v1`, to auto-subscribe)

Each notification event below lists its **client support**, a **handler** snippet, and a **subscribe** snippet. `auto` means `ClientUser` subscribes for you when the handler is decorated with `@client.event`; `manual` means you must call the subscribe method yourself.

If Twitch sends an event version without a typed model yet, listen for `on_<name>_v<version>_raw` and read `message.payload.event` as a `dict`.

## Quick reference

| Category | Events |
| :------- | :----- |
| Client & Lifecycle | [on_ready](#on_ready), [setup_hook](#setup_hook), [on_connect](#on_connect), [on_disconnect](#on_disconnect), [on_shard_connect](#on_shard_connect), [on_shard_disconnect](#on_shard_disconnect), [on_token_update](#on_token_update), [on_token_remove](#on_token_remove), [on_revocation](#on_revocation), [on_error](#on_error) |
| AutoMod | [automod.message.hold](#automodmessagehold), [automod.message.update](#automodmessageupdate), [automod.settings.update](#automodsettingsupdate), [automod.terms.update](#automodtermsupdate) |
| Bits & Extensions | [channel.bits.use](#channelbitsuse), [channel.cheer](#channelcheer), [extension.bits_transaction.create](#extensionbits_transactioncreate) |
| Channel | [channel.update](#channelupdate), [channel.follow](#channelfollow), [channel.ad_break.begin](#channelad_breakbegin), [channel.raid](#channelraid), [channel.subscribe](#channelsubscribe), [channel.subscription.end](#channelsubscriptionend), [channel.subscription.gift](#channelsubscriptiongift), [channel.subscription.message](#channelsubscriptionmessage) |
| Chat & Shared Chat | [channel.chat.message](#channelchatmessage), [channel.chat.message_delete](#channelchatmessage_delete), [channel.chat.clear](#channelchatclear), [channel.chat.clear_user_messages](#channelchatclear_user_messages), [channel.chat.notification](#channelchatnotification), [channel.chat_settings.update](#channelchat_settingsupdate), [channel.chat.user_message_hold](#channelchatuser_message_hold), [channel.chat.user_message_update](#channelchatuser_message_update), [channel.shared_chat.begin](#channelshared_chatbegin), [channel.shared_chat.update](#channelshared_chatupdate), [channel.shared_chat.end](#channelshared_chatend) |
| Moderation | [channel.ban](#channelban), [channel.unban](#channelunban), [channel.unban_request.create](#channelunban_requestcreate), [channel.unban_request.resolve](#channelunban_requestresolve), [channel.moderate](#channelmoderate), [channel.moderator.add](#channelmoderatoradd), [channel.moderator.remove](#channelmoderatorremove), [channel.suspicious_user.message](#channelsuspicious_usermessage), [channel.suspicious_user.update](#channelsuspicious_userupdate), [channel.vip.add](#channelvipadd), [channel.vip.remove](#channelvipremove), [channel.warning.acknowledge](#channelwarningacknowledge), [channel.warning.send](#channelwarningsend), [channel.shield_mode.begin](#channelshield_modebegin), [channel.shield_mode.end](#channelshield_modeend) |
| Channel Points | [channel.channel_points_automatic_reward_redemption.add](#channelchannel_points_automatic_reward_redemptionadd), [channel.channel_points_custom_reward.add](#channelchannel_points_custom_rewardadd), [channel.channel_points_custom_reward.update](#channelchannel_points_custom_rewardupdate), [channel.channel_points_custom_reward.remove](#channelchannel_points_custom_rewardremove), [channel.channel_points_custom_reward_redemption.add](#channelchannel_points_custom_reward_redemptionadd), [channel.channel_points_custom_reward_redemption.update](#channelchannel_points_custom_reward_redemptionupdate) |
| Polls & Predictions | [channel.poll.begin](#channelpollbegin), [channel.poll.progress](#channelpollprogress), [channel.poll.end](#channelpollend), [channel.prediction.begin](#channelpredictionbegin), [channel.prediction.progress](#channelpredictionprogress), [channel.prediction.lock](#channelpredictionlock), [channel.prediction.end](#channelpredictionend) |
| Charity, Drops & Goals | [channel.charity_campaign.start](#channelcharity_campaignstart), [channel.charity_campaign.progress](#channelcharity_campaignprogress), [channel.charity_campaign.stop](#channelcharity_campaignstop), [channel.charity_campaign.donate](#channelcharity_campaigndonate), [drop.entitlement.grant](#dropentitlementgrant), [channel.goal.begin](#channelgoalbegin), [channel.goal.progress](#channelgoalprogress), [channel.goal.end](#channelgoalend) |
| Hype Train, Shoutouts, Conduits & Guest Star | [channel.hype_train.begin](#channelhype_trainbegin), [channel.hype_train.progress](#channelhype_trainprogress), [channel.hype_train.end](#channelhype_trainend), [channel.shoutout.create](#channelshoutoutcreate), [channel.shoutout.receive](#channelshoutoutreceive), [conduit.shard.disabled](#conduitsharddisabled), [channel.guest_star_session.begin](#channelguest_star_sessionbegin), [channel.guest_star_session.end](#channelguest_star_sessionend), [channel.guest_star_guest.update](#channelguest_star_guestupdate), [channel.guest_star_settings.update](#channelguest_star_settingsupdate) |
| Stream & User | [stream.online](#streamonline), [stream.offline](#streamoffline), [user.authorization.grant](#userauthorizationgrant), [user.authorization.revoke](#userauthorizationrevoke), [user.update](#userupdate), [user.whisper.message](#userwhispermessage) |

## Client & Lifecycle Events

### on_ready

Fires once the client has finished logging in and any automatic event registrations are done.

```python
@client.event
async def on_ready():
    print("Bot is ready!")
```

### setup_hook

An async hook you can override in a subclass to run startup logic (like loading data or creating subscriptions) right after authorization.

```python
class MyBot(ClientUser):
    async def setup_hook(self) -> None:
        ...
```

### on_connect

Fires when the WebSocket connection is established.

```python
@client.event
async def on_connect():
    print("Connected to EventSub!")
```

### on_disconnect

Fires when the WebSocket connection drops or closes.

```python
@client.event
async def on_disconnect():
    print("Disconnected from EventSub.")
```

### on_shard_connect

Fires when a conduit shard finishes connecting (`ClientApp` and `MultiShardClientApp`).

```python
@client.event
async def on_shard_connect(shard_id: int):
    print(f"Shard {shard_id} connected")
```

### on_shard_disconnect

Fires when a conduit shard disconnects (`MultiShardClientApp`).

```python
@client.event
async def on_shard_disconnect(shard_id: int):
    print(f"Shard {shard_id} disconnected")
```

### on_token_update

Fires whenever a token is added or automatically refreshed, making it easy to save updated tokens.

```python
@client.event
async def on_token_update(user_id: str, access_token: str, refresh_token: str | None):
    ...
```

### on_token_remove

Fires when a user token is removed from the client.

```python
@client.event
async def on_token_remove(user_id: str):
    ...
```

### on_revocation

Fires when Twitch revokes one of your active EventSub subscriptions.

```python
@client.event
async def on_revocation(subscription, metadata):
    print(f"Revoked {subscription.type}: {subscription.status}")
```

### on_error

Fires if an uncaught exception happens inside one of your event handlers.

```python
@client.event
async def on_error(event_method: str, error: Exception, *args, **kwargs):
    print(f"Error in {event_method}: {error}")
```

## AutoMod

### automod.message.hold

Fires when AutoMod catches a message and holds it for moderator review.

`ClientUser`: **auto** · `ClientApp`: **manual**

**Handler**

=== "v2"

    ```python
    from twitch.eventsub import Event, AutoModMessageHoldV2

    @client.event
    async def on_automod_message_hold_v2(message: Event[AutoModMessageHoldV2]):
        ...
    ```

=== "v1"

    ```python
    from twitch.eventsub import Event, AutoModMessageHold

    @client.event
    async def on_automod_message_hold_v1(message: Event[AutoModMessageHold]):
        ...
    ```

**Subscribe**

=== "ClientUser"

    ```python
    await client.eventsub.automod_message_hold()  # optional: broadcaster_user_id=..., moderator_user_id=...
    ```

=== "ClientApp"

    ```python
    await client.eventsub.automod_message_hold(broadcaster_user_id='...', moderator_user_id='...')
    ```

### automod.message.update

Fires when a held AutoMod message is approved, denied, or expires.

`ClientUser`: **auto** · `ClientApp`: **manual**

**Handler**

=== "v2"

    ```python
    from twitch.eventsub import Event, AutoModMessageUpdateV2

    @client.event
    async def on_automod_message_update_v2(message: Event[AutoModMessageUpdateV2]):
        ...
    ```

=== "v1"

    ```python
    from twitch.eventsub import Event, AutoModMessageUpdate

    @client.event
    async def on_automod_message_update_v1(message: Event[AutoModMessageUpdate]):
        ...
    ```

**Subscribe**

=== "ClientUser"

    ```python
    await client.eventsub.automod_message_update()  # optional: broadcaster_user_id=..., moderator_user_id=...
    ```

=== "ClientApp"

    ```python
    await client.eventsub.automod_message_update(broadcaster_user_id='...', moderator_user_id='...')
    ```

### automod.settings.update

Fires when a channel updates its AutoMod settings.

`ClientUser`: **auto** · `ClientApp`: **manual**

**Handler**

```python
from twitch.eventsub import Event, AutoModSettingsUpdate

@client.event
async def on_automod_settings_update_v1(message: Event[AutoModSettingsUpdate]):
    ...
```

**Subscribe**

=== "ClientUser"

    ```python
    await client.eventsub.automod_settings_update()  # optional: broadcaster_user_id=..., moderator_user_id=...
    ```

=== "ClientApp"

    ```python
    await client.eventsub.automod_settings_update(broadcaster_user_id='...', moderator_user_id='...')
    ```

### automod.terms.update

Fires when blocked or permitted terms are added or removed in AutoMod.

`ClientUser`: **auto** · `ClientApp`: **manual**

**Handler**

```python
from twitch.eventsub import Event, AutoModTermsUpdate

@client.event
async def on_automod_terms_update_v1(message: Event[AutoModTermsUpdate]):
    ...
```

**Subscribe**

=== "ClientUser"

    ```python
    await client.eventsub.automod_terms_update()  # optional: broadcaster_user_id=..., moderator_user_id=...
    ```

=== "ClientApp"

    ```python
    await client.eventsub.automod_terms_update(broadcaster_user_id='...', moderator_user_id='...')
    ```

## Bits & Extensions

### channel.bits.use

Fires when a viewer spends Bits on a channel (cheers, power-ups, or combos).

`ClientUser`: **manual**

**Handler**

```python
from twitch.eventsub import Event, ChannelBitsUse

@client.event
async def on_channel_bits_use_v1(message: Event[ChannelBitsUse]):
    ...
```

**Subscribe**

```python
await client.eventsub.channel_bits_use()  # optional: broadcaster_user_id=...
```

### channel.cheer

Fires when a user cheers with Bits in a channel.

`ClientUser`: **auto**

**Handler**

```python
from twitch.eventsub import Event, ChannelCheer

@client.event
async def on_channel_cheer_v1(message: Event[ChannelCheer]):
    ...
```

**Subscribe**

```python
await client.eventsub.channel_cheer()  # optional: broadcaster_user_id=...
```

### extension.bits_transaction.create

Fires when a Bits transaction is completed in an extension on the channel.

`ClientUser`: **manual**

**Handler**

```python
from twitch.eventsub import Event, ExtensionBitsTransactionCreate

@client.event
async def on_extension_bits_transaction_create_v1(message: Event[ExtensionBitsTransactionCreate]):
    ...
```

**Subscribe**

```python
await client.eventsub.extension_bits_transaction_create(extension_client_id='...')
```

## Channel

### channel.update

Fires when a broadcaster updates channel properties such as title, game, or language.

`ClientUser`: **auto** · `ClientApp`: **manual**

**Handler**

```python
from twitch.eventsub import Event, ChannelUpdate

@client.event
async def on_channel_update_v2(message: Event[ChannelUpdate]):
    ...
```

**Subscribe**

=== "ClientUser"

    ```python
    await client.eventsub.channel_update()  # optional: broadcaster_user_id=...
    ```

=== "ClientApp"

    ```python
    await client.eventsub.channel_update(broadcaster_user_id='...')
    ```

### channel.follow

Fires when a user follows the specified channel.

`ClientUser`: **auto**

**Handler**

```python
from twitch.eventsub import Event, ChannelFollow

@client.event
async def on_channel_follow_v2(message: Event[ChannelFollow]):
    ...
```

**Subscribe**

```python
await client.eventsub.channel_follow()  # optional: broadcaster_user_id=..., moderator_user_id=...
```

### channel.ad_break.begin

Fires when a mid-roll ad break starts running on a channel.

`ClientUser`: **manual**

**Handler**

```python
from twitch.eventsub import Event, ChannelAdBreakBegin

@client.event
async def on_channel_ad_break_begin_v1(message: Event[ChannelAdBreakBegin]):
    ...
```

**Subscribe**

```python
await client.eventsub.channel_ad_break_begin()  # optional: broadcaster_user_id=...
```

### channel.raid

Fires when one broadcaster raids another broadcaster.

`ClientUser`: **auto** · `ClientApp`: **manual**

**Handler**

```python
from twitch.eventsub import Event, ChannelRaid

@client.event
async def on_channel_raid_v1(message: Event[ChannelRaid]):
    ...
```

**Subscribe**

=== "ClientUser"

    ```python
    await client.eventsub.channel_raid()  # optional: from_broadcaster_user_id=..., to_broadcaster_user_id=...
    ```

=== "ClientApp"

    ```python
    await client.eventsub.channel_raid()  # optional: from_broadcaster_user_id=..., to_broadcaster_user_id=...
    ```

### channel.subscribe

Fires when a viewer subscribes to a channel (excluding gift subs).

`ClientUser`: **auto**

**Handler**

```python
from twitch.eventsub import Event, ChannelSubscribe

@client.event
async def on_channel_subscribe_v1(message: Event[ChannelSubscribe]):
    ...
```

**Subscribe**

```python
await client.eventsub.channel_subscribe()  # optional: broadcaster_user_id=...
```

### channel.subscription.end

Fires when a user subscription to a channel expires.

`ClientUser`: **auto**

**Handler**

```python
from twitch.eventsub import Event, ChannelSubscriptionEnd

@client.event
async def on_channel_subscription_end_v1(message: Event[ChannelSubscriptionEnd]):
    ...
```

**Subscribe**

```python
await client.eventsub.channel_subscription_end()  # optional: broadcaster_user_id=...
```

### channel.subscription.gift

Fires when a viewer gifts one or more subscriptions in a channel.

`ClientUser`: **auto**

**Handler**

```python
from twitch.eventsub import Event, ChannelSubscriptionGift

@client.event
async def on_channel_subscription_gift_v1(message: Event[ChannelSubscriptionGift]):
    ...
```

**Subscribe**

```python
await client.eventsub.channel_subscription_gift()  # optional: broadcaster_user_id=...
```

### channel.subscription.message

Fires when a user sends a resubscription message in chat.

`ClientUser`: **auto**

**Handler**

```python
from twitch.eventsub import Event, ChannelSubscriptionMessage

@client.event
async def on_channel_subscription_message_v1(message: Event[ChannelSubscriptionMessage]):
    ...
```

**Subscribe**

```python
await client.eventsub.channel_subscription_message()  # optional: broadcaster_user_id=...
```

## Chat & Shared Chat

### channel.chat.message

Fires whenever a user sends a message in the channel chat.

`ClientUser`: **auto** · `ClientApp`: **manual**

**Handler**

```python
from twitch.eventsub import Event, ChannelChatMessage

@client.event
async def on_chat_message_v1(message: Event[ChannelChatMessage]):
    ...
```

**Subscribe**

=== "ClientUser"

    ```python
    await client.eventsub.chat_message()  # optional: broadcaster_user_id=..., user_id=...
    ```

=== "ClientApp"

    ```python
    await client.eventsub.chat_message(broadcaster_user_id='...', user_id='...')
    ```

### channel.chat.message_delete

Fires when a moderator deletes a specific chat message.

`ClientUser`: **manual** · `ClientApp`: **manual**

**Handler**

```python
from twitch.eventsub import Event, ChannelChatMessageDelete

@client.event
async def on_channel_chat_message_delete_v1(message: Event[ChannelChatMessageDelete]):
    ...
```

**Subscribe**

=== "ClientUser"

    ```python
    await client.eventsub.channel_chat_message_delete()  # optional: broadcaster_user_id=..., user_id=...
    ```

=== "ClientApp"

    ```python
    await client.eventsub.channel_chat_message_delete(broadcaster_user_id='...', user_id='...')
    ```

### channel.chat.clear

Fires when a moderator clears all messages in a channel chat.

`ClientUser`: **manual** · `ClientApp`: **manual**

**Handler**

```python
from twitch.eventsub import Event, ChannelChatClear

@client.event
async def on_channel_chat_clear_v1(message: Event[ChannelChatClear]):
    ...
```

**Subscribe**

=== "ClientUser"

    ```python
    await client.eventsub.channel_chat_clear()  # optional: broadcaster_user_id=..., user_id=...
    ```

=== "ClientApp"

    ```python
    await client.eventsub.channel_chat_clear(broadcaster_user_id='...', user_id='...')
    ```

### channel.chat.clear_user_messages

Fires when all chat messages from a specific user are cleared (timeout/ban).

`ClientUser`: **manual** · `ClientApp`: **manual**

**Handler**

```python
from twitch.eventsub import Event, ChannelChatClearUserMessages

@client.event
async def on_channel_chat_clear_user_messages_v1(message: Event[ChannelChatClearUserMessages]):
    ...
```

**Subscribe**

=== "ClientUser"

    ```python
    await client.eventsub.channel_chat_clear_user_messages()  # optional: broadcaster_user_id=..., user_id=...
    ```

=== "ClientApp"

    ```python
    await client.eventsub.channel_chat_clear_user_messages(broadcaster_user_id='...', user_id='...')
    ```

### channel.chat.notification

Fires on chat notices such as subs, resubs, raids, announcements, and charity donations.

`ClientUser`: **manual** · `ClientApp`: **manual**

**Handler**

```python
from twitch.eventsub import Event, ChannelChatNotification

@client.event
async def on_channel_chat_notification_v1(message: Event[ChannelChatNotification]):
    ...
```

**Subscribe**

=== "ClientUser"

    ```python
    await client.eventsub.channel_chat_notification()  # optional: broadcaster_user_id=..., user_id=...
    ```

=== "ClientApp"

    ```python
    await client.eventsub.channel_chat_notification(broadcaster_user_id='...', user_id='...')
    ```

### channel.chat_settings.update

Fires when chat settings (slow mode, follower-only, emote-only, etc.) are changed.

`ClientUser`: **manual** · `ClientApp`: **manual**

**Handler**

```python
from twitch.eventsub import Event, ChannelChatSettingsUpdate

@client.event
async def on_channel_chat_settings_update_v1(message: Event[ChannelChatSettingsUpdate]):
    ...
```

**Subscribe**

=== "ClientUser"

    ```python
    await client.eventsub.channel_chat_settings_update()  # optional: broadcaster_user_id=..., user_id=...
    ```

=== "ClientApp"

    ```python
    await client.eventsub.channel_chat_settings_update(broadcaster_user_id='...', user_id='...')
    ```

### channel.chat.user_message_hold

Fires when a user chat message is held by AutoMod.

`ClientUser`: **manual** · `ClientApp`: **manual**

**Handler**

```python
from twitch.eventsub import Event, ChannelChatUserMessageHold

@client.event
async def on_channel_chat_user_message_hold_v1(message: Event[ChannelChatUserMessageHold]):
    ...
```

**Subscribe**

=== "ClientUser"

    ```python
    await client.eventsub.channel_chat_user_message_hold()  # optional: broadcaster_user_id=..., user_id=...
    ```

=== "ClientApp"

    ```python
    await client.eventsub.channel_chat_user_message_hold(broadcaster_user_id='...', user_id='...')
    ```

### channel.chat.user_message_update

Fires when a user held chat message is approved or denied by a moderator.

`ClientUser`: **manual** · `ClientApp`: **manual**

**Handler**

```python
from twitch.eventsub import Event, ChannelChatUserMessageUpdate

@client.event
async def on_channel_chat_user_message_update_v1(message: Event[ChannelChatUserMessageUpdate]):
    ...
```

**Subscribe**

=== "ClientUser"

    ```python
    await client.eventsub.channel_chat_user_message_update()  # optional: broadcaster_user_id=..., user_id=...
    ```

=== "ClientApp"

    ```python
    await client.eventsub.channel_chat_user_message_update(broadcaster_user_id='...', user_id='...')
    ```

### channel.shared_chat.begin

Fires when a channel starts or joins a Shared Chat session.

`ClientUser`: **manual** · `ClientApp`: **manual**

**Handler**

```python
from twitch.eventsub import Event, ChannelSharedChatBegin

@client.event
async def on_channel_shared_chat_begin_v1(message: Event[ChannelSharedChatBegin]):
    ...
```

**Subscribe**

=== "ClientUser"

    ```python
    await client.eventsub.channel_shared_chat_begin()  # optional: broadcaster_user_id=...
    ```

=== "ClientApp"

    ```python
    await client.eventsub.channel_shared_chat_begin(broadcaster_user_id='...')
    ```

### channel.shared_chat.update

Fires when participants in an active Shared Chat session change.

`ClientUser`: **manual** · `ClientApp`: **manual**

**Handler**

```python
from twitch.eventsub import Event, ChannelSharedChatUpdate

@client.event
async def on_channel_shared_chat_update_v1(message: Event[ChannelSharedChatUpdate]):
    ...
```

**Subscribe**

=== "ClientUser"

    ```python
    await client.eventsub.channel_shared_chat_update()  # optional: broadcaster_user_id=...
    ```

=== "ClientApp"

    ```python
    await client.eventsub.channel_shared_chat_update(broadcaster_user_id='...')
    ```

### channel.shared_chat.end

Fires when a channel leaves a Shared Chat session or the session ends.

`ClientUser`: **manual** · `ClientApp`: **manual**

**Handler**

```python
from twitch.eventsub import Event, ChannelSharedChatEnd

@client.event
async def on_channel_shared_chat_end_v1(message: Event[ChannelSharedChatEnd]):
    ...
```

**Subscribe**

=== "ClientUser"

    ```python
    await client.eventsub.channel_shared_chat_end()  # optional: broadcaster_user_id=...
    ```

=== "ClientApp"

    ```python
    await client.eventsub.channel_shared_chat_end(broadcaster_user_id='...')
    ```

## Moderation

### channel.ban

Fires when a viewer is banned or timed out in a channel.

`ClientUser`: **auto**

**Handler**

```python
from twitch.eventsub import Event, ChannelBan

@client.event
async def on_channel_ban_v1(message: Event[ChannelBan]):
    ...
```

**Subscribe**

```python
await client.eventsub.channel_ban()  # optional: broadcaster_user_id=...
```

### channel.unban

Fires when a viewer is unbanned from a channel.

`ClientUser`: **auto**

**Handler**

```python
from twitch.eventsub import Event, ChannelUnban

@client.event
async def on_channel_unban_v1(message: Event[ChannelUnban]):
    ...
```

**Subscribe**

```python
await client.eventsub.channel_unban()  # optional: broadcaster_user_id=...
```

### channel.unban_request.create

Fires when a banned viewer submits an unban request.

`ClientUser`: **auto**

**Handler**

```python
from twitch.eventsub import Event, ChannelUnbanRequestCreate

@client.event
async def on_channel_unban_request_create_v1(message: Event[ChannelUnbanRequestCreate]):
    ...
```

**Subscribe**

```python
await client.eventsub.channel_unban_request_create()  # optional: broadcaster_user_id=..., moderator_user_id=...
```

### channel.unban_request.resolve

Fires when a moderator approves or denies an unban request.

`ClientUser`: **auto**

**Handler**

```python
from twitch.eventsub import Event, ChannelUnbanRequestResolve

@client.event
async def on_channel_unban_request_resolve_v1(message: Event[ChannelUnbanRequestResolve]):
    ...
```

**Subscribe**

```python
await client.eventsub.channel_unban_request_resolve()  # optional: broadcaster_user_id=..., moderator_user_id=...
```

### channel.moderate

Fires when a moderator performs a moderation action in the channel.

`ClientUser`: **auto**

**Handler**

=== "v2"

    ```python
    from twitch.eventsub import Event, ChannelModerateV2

    @client.event
    async def on_channel_moderate_v2(message: Event[ChannelModerateV2]):
        ...
    ```

=== "v1"

    ```python
    from twitch.eventsub import Event, ChannelModerate

    @client.event
    async def on_channel_moderate_v1(message: Event[ChannelModerate]):
        ...
    ```

**Subscribe**

```python
await client.eventsub.channel_moderate()  # optional: broadcaster_user_id=..., moderator_user_id=...
```

### channel.moderator.add

Fires when a user is granted moderator privileges in a channel.

`ClientUser`: **auto**

**Handler**

```python
from twitch.eventsub import Event, ChannelModeratorAdd

@client.event
async def on_channel_moderator_add_v1(message: Event[ChannelModeratorAdd]):
    ...
```

**Subscribe**

```python
await client.eventsub.channel_moderator_add()  # optional: broadcaster_user_id=...
```

### channel.moderator.remove

Fires when moderator privileges are removed from a user.

`ClientUser`: **auto**

**Handler**

```python
from twitch.eventsub import Event, ChannelModeratorRemove

@client.event
async def on_channel_moderator_remove_v1(message: Event[ChannelModeratorRemove]):
    ...
```

**Subscribe**

```python
await client.eventsub.channel_moderator_remove()  # optional: broadcaster_user_id=...
```

### channel.suspicious_user.message

Fires when a monitored or restricted suspicious user sends a chat message.

`ClientUser`: **auto**

**Handler**

```python
from twitch.eventsub import Event, ChannelSuspiciousUserMessage

@client.event
async def on_channel_suspicious_user_message_v1(message: Event[ChannelSuspiciousUserMessage]):
    ...
```

**Subscribe**

```python
await client.eventsub.channel_suspicious_user_message()  # optional: broadcaster_user_id=..., moderator_user_id=...
```

### channel.suspicious_user.update

Fires when a user suspicious-user status is updated by a moderator.

`ClientUser`: **auto**

**Handler**

```python
from twitch.eventsub import Event, ChannelSuspiciousUserUpdate

@client.event
async def on_channel_suspicious_user_update_v1(message: Event[ChannelSuspiciousUserUpdate]):
    ...
```

**Subscribe**

```python
await client.eventsub.channel_suspicious_user_update()  # optional: broadcaster_user_id=..., moderator_user_id=...
```

### channel.vip.add

Fires when a user is added as a VIP in a channel.

`ClientUser`: **auto**

**Handler**

```python
from twitch.eventsub import Event, ChannelVIPAdd

@client.event
async def on_channel_vip_add_v1(message: Event[ChannelVIPAdd]):
    ...
```

**Subscribe**

```python
await client.eventsub.channel_vip_add()  # optional: broadcaster_user_id=...
```

### channel.vip.remove

Fires when VIP status is removed from a user in a channel.

`ClientUser`: **manual**

**Handler**

```python
from twitch.eventsub import Event, ChannelVIPRemove

@client.event
async def on_channel_vip_remove_v1(message: Event[ChannelVIPRemove]):
    ...
```

**Subscribe**

```python
await client.eventsub.channel_vip_remove()  # optional: broadcaster_user_id=...
```

### channel.warning.acknowledge

Fires when a user acknowledges a chat warning sent by a moderator.

`ClientUser`: **auto**

**Handler**

```python
from twitch.eventsub import Event, ChannelWarningAcknowledge

@client.event
async def on_channel_warning_acknowledge_v1(message: Event[ChannelWarningAcknowledge]):
    ...
```

**Subscribe**

```python
await client.eventsub.channel_warning_acknowledge()  # optional: broadcaster_user_id=..., moderator_user_id=...
```

### channel.warning.send

Fires when a moderator sends a warning to a user in chat.

`ClientUser`: **auto**

**Handler**

```python
from twitch.eventsub import Event, ChannelWarningSend

@client.event
async def on_channel_warning_send_v1(message: Event[ChannelWarningSend]):
    ...
```

**Subscribe**

```python
await client.eventsub.channel_warning_send()  # optional: broadcaster_user_id=..., moderator_user_id=...
```

### channel.shield_mode.begin

Fires when Shield Mode is activated on a channel.

`ClientUser`: **auto**

**Handler**

```python
from twitch.eventsub import Event, ChannelShieldModeBegin

@client.event
async def on_channel_shield_mode_begin_v1(message: Event[ChannelShieldModeBegin]):
    ...
```

**Subscribe**

```python
await client.eventsub.channel_shield_mode_begin()  # optional: broadcaster_user_id=..., moderator_user_id=...
```

### channel.shield_mode.end

Fires when Shield Mode is deactivated on a channel.

`ClientUser`: **auto**

**Handler**

```python
from twitch.eventsub import Event, ChannelShieldModeEnd

@client.event
async def on_channel_shield_mode_end_v1(message: Event[ChannelShieldModeEnd]):
    ...
```

**Subscribe**

```python
await client.eventsub.channel_shield_mode_end()  # optional: broadcaster_user_id=..., moderator_user_id=...
```

## Channel Points

### channel.channel_points_automatic_reward_redemption.add

Fires when a viewer redeems an automatic Channel Points reward (e.g., highlight my message).

`ClientUser`: **manual**

**Handler**

=== "v2"

    ```python
    from twitch.eventsub import Event, ChannelPointsAutomaticRewardRedemptionAddV2

    @client.event
    async def on_channel_points_automatic_reward_redemption_add_v2(message: Event[ChannelPointsAutomaticRewardRedemptionAddV2]):
        ...
    ```

=== "v1"

    ```python
    from twitch.eventsub import Event, ChannelPointsAutomaticRewardRedemptionAdd

    @client.event
    async def on_channel_points_automatic_reward_redemption_add_v1(message: Event[ChannelPointsAutomaticRewardRedemptionAdd]):
        ...
    ```

**Subscribe**

```python
await client.eventsub.channel_points_automatic_reward_redemption_add()  # optional: broadcaster_user_id=...
```

### channel.channel_points_custom_reward.add

Fires when a new custom Channel Points reward is created.

`ClientUser`: **manual**

**Handler**

```python
from twitch.eventsub import Event, ChannelPointsCustomRewardAdd

@client.event
async def on_channel_points_custom_reward_add_v1(message: Event[ChannelPointsCustomRewardAdd]):
    ...
```

**Subscribe**

```python
await client.eventsub.channel_points_custom_reward_add()  # optional: broadcaster_user_id=...
```

### channel.channel_points_custom_reward.update

Fires when an existing custom Channel Points reward is updated.

`ClientUser`: **manual**

**Handler**

```python
from twitch.eventsub import Event, ChannelPointsCustomRewardUpdate

@client.event
async def on_channel_points_custom_reward_update_v1(message: Event[ChannelPointsCustomRewardUpdate]):
    ...
```

**Subscribe**

```python
await client.eventsub.channel_points_custom_reward_update()  # optional: broadcaster_user_id=..., reward_id=...
```

### channel.channel_points_custom_reward.remove

Fires when a custom Channel Points reward is deleted.

`ClientUser`: **manual**

**Handler**

```python
from twitch.eventsub import Event, ChannelPointsCustomRewardRemove

@client.event
async def on_channel_points_custom_reward_remove_v1(message: Event[ChannelPointsCustomRewardRemove]):
    ...
```

**Subscribe**

```python
await client.eventsub.channel_points_custom_reward_remove()  # optional: broadcaster_user_id=..., reward_id=...
```

### channel.channel_points_custom_reward_redemption.add

Fires when a viewer redeems a custom Channel Points reward.

`ClientUser`: **manual**

**Handler**

```python
from twitch.eventsub import Event, ChannelPointsCustomRewardRedemptionAdd

@client.event
async def on_channel_points_custom_reward_redemption_add_v1(message: Event[ChannelPointsCustomRewardRedemptionAdd]):
    ...
```

**Subscribe**

```python
await client.eventsub.channel_points_custom_reward_redemption_add()  # optional: broadcaster_user_id=..., reward_id=...
```

### channel.channel_points_custom_reward_redemption.update

Fires when a custom reward redemption is fulfilled or canceled.

`ClientUser`: **manual**

**Handler**

```python
from twitch.eventsub import Event, ChannelPointsCustomRewardRedemptionUpdate

@client.event
async def on_channel_points_custom_reward_redemption_update_v1(message: Event[ChannelPointsCustomRewardRedemptionUpdate]):
    ...
```

**Subscribe**

```python
await client.eventsub.channel_points_custom_reward_redemption_update()  # optional: broadcaster_user_id=..., reward_id=...
```

## Polls & Predictions

### channel.poll.begin

Fires when a poll begins on a channel.

`ClientUser`: **auto**

**Handler**

```python
from twitch.eventsub import Event, ChannelPollBegin

@client.event
async def on_channel_poll_begin_v1(message: Event[ChannelPollBegin]):
    ...
```

**Subscribe**

```python
await client.eventsub.channel_poll_begin()  # optional: broadcaster_user_id=...
```

### channel.poll.progress

Fires as votes come in during an active poll.

`ClientUser`: **auto**

**Handler**

```python
from twitch.eventsub import Event, ChannelPollProgress

@client.event
async def on_channel_poll_progress_v1(message: Event[ChannelPollProgress]):
    ...
```

**Subscribe**

```python
await client.eventsub.channel_poll_progress()  # optional: broadcaster_user_id=...
```

### channel.poll.end

Fires when a poll ends or is terminated.

`ClientUser`: **auto**

**Handler**

```python
from twitch.eventsub import Event, ChannelPollEnd

@client.event
async def on_channel_poll_end_v1(message: Event[ChannelPollEnd]):
    ...
```

**Subscribe**

```python
await client.eventsub.channel_poll_end()  # optional: broadcaster_user_id=...
```

### channel.prediction.begin

Fires when a Channel Points prediction begins.

`ClientUser`: **auto**

**Handler**

```python
from twitch.eventsub import Event, ChannelPredictionBegin

@client.event
async def on_channel_prediction_begin_v1(message: Event[ChannelPredictionBegin]):
    ...
```

**Subscribe**

```python
await client.eventsub.channel_prediction_begin()  # optional: broadcaster_user_id=...
```

### channel.prediction.progress

Fires as viewers place points on prediction outcomes.

`ClientUser`: **auto**

**Handler**

```python
from twitch.eventsub import Event, ChannelPredictionProgress

@client.event
async def on_channel_prediction_progress_v1(message: Event[ChannelPredictionProgress]):
    ...
```

**Subscribe**

```python
await client.eventsub.channel_prediction_progress()  # optional: broadcaster_user_id=...
```

### channel.prediction.lock

Fires when a prediction is locked and no more entries are accepted.

`ClientUser`: **auto**

**Handler**

```python
from twitch.eventsub import Event, ChannelPredictionLock

@client.event
async def on_channel_prediction_lock_v1(message: Event[ChannelPredictionLock]):
    ...
```

**Subscribe**

```python
await client.eventsub.channel_prediction_lock()  # optional: broadcaster_user_id=...
```

### channel.prediction.end

Fires when a prediction ends and an outcome is resolved or canceled.

`ClientUser`: **auto**

**Handler**

```python
from twitch.eventsub import Event, ChannelPredictionEnd

@client.event
async def on_channel_prediction_end_v1(message: Event[ChannelPredictionEnd]):
    ...
```

**Subscribe**

```python
await client.eventsub.channel_prediction_end()  # optional: broadcaster_user_id=...
```

## Charity, Drops & Goals

### channel.charity_campaign.start

Fires when a broadcaster starts a charity campaign.

`ClientUser`: **manual**

**Handler**

```python
from twitch.eventsub import Event, ChannelCharityCampaignStart

@client.event
async def on_channel_charity_campaign_start_v1(message: Event[ChannelCharityCampaignStart]):
    ...
```

**Subscribe**

```python
await client.eventsub.channel_charity_campaign_start()  # optional: broadcaster_user_id=...
```

### channel.charity_campaign.progress

Fires when progress is made toward a charity campaign goal.

`ClientUser`: **manual**

**Handler**

```python
from twitch.eventsub import Event, ChannelCharityCampaignProgress

@client.event
async def on_channel_charity_campaign_progress_v1(message: Event[ChannelCharityCampaignProgress]):
    ...
```

**Subscribe**

```python
await client.eventsub.channel_charity_campaign_progress()  # optional: broadcaster_user_id=...
```

### channel.charity_campaign.stop

Fires when a broadcaster stops a charity campaign.

`ClientUser`: **manual**

**Handler**

```python
from twitch.eventsub import Event, ChannelCharityCampaignStop

@client.event
async def on_channel_charity_campaign_stop_v1(message: Event[ChannelCharityCampaignStop]):
    ...
```

**Subscribe**

```python
await client.eventsub.channel_charity_campaign_stop()  # optional: broadcaster_user_id=...
```

### channel.charity_campaign.donate

Fires when a user donates to a channel charity campaign.

`ClientUser`: **manual**

**Handler**

```python
from twitch.eventsub import Event, ChannelCharityCampaignDonate

@client.event
async def on_channel_charity_campaign_donate_v1(message: Event[ChannelCharityCampaignDonate]):
    ...
```

**Subscribe**

```python
await client.eventsub.channel_charity_campaign_donate()  # optional: broadcaster_user_id=...
```

### drop.entitlement.grant

Fires when an entitlement for a Drop is granted to a user.

`ClientApp` / `MultiShardClientApp`: **manual**

**Handler**

```python
from twitch.eventsub import Event, DropEntitlementGrant

@client.event
async def on_drop_entitlement_grant_v1(message: Event[DropEntitlementGrant]):
    ...
```

**Subscribe**

```python
await client.eventsub.drop_entitlement_grant(organization_id='...')
```

### channel.goal.begin

Fires when a broadcaster starts a creator goal (followers, subs, etc.).

`ClientUser`: **auto**

**Handler**

```python
from twitch.eventsub import Event, ChannelGoalBegin

@client.event
async def on_channel_goal_begin_v1(message: Event[ChannelGoalBegin]):
    ...
```

**Subscribe**

```python
await client.eventsub.channel_goal_begin()  # optional: broadcaster_user_id=...
```

### channel.goal.progress

Fires when progress is made on an active creator goal.

`ClientUser`: **auto**

**Handler**

```python
from twitch.eventsub import Event, ChannelGoalProgress

@client.event
async def on_channel_goal_progress_v1(message: Event[ChannelGoalProgress]):
    ...
```

**Subscribe**

```python
await client.eventsub.channel_goal_progress()  # optional: broadcaster_user_id=...
```

### channel.goal.end

Fires when a creator goal ends.

`ClientUser`: **auto**

**Handler**

```python
from twitch.eventsub import Event, ChannelGoalEnd

@client.event
async def on_channel_goal_end_v1(message: Event[ChannelGoalEnd]):
    ...
```

**Subscribe**

```python
await client.eventsub.channel_goal_end()  # optional: broadcaster_user_id=...
```

## Hype Train, Shoutouts, Conduits & Guest Star

### channel.hype_train.begin

Fires when a Hype Train starts on a channel.

`ClientUser`: **manual**

**Handler**

```python
from twitch.eventsub import Event

@client.event
async def on_channel_hype_train_begin_v2_raw(message: Event[dict]):
    ...
```

**Subscribe**

```python
await client.eventsub.channel_hype_train_begin()  # optional: broadcaster_user_id=...
```

### channel.hype_train.progress

Fires when a Hype Train advances in level or contributions.

`ClientUser`: **manual**

**Handler**

```python
from twitch.eventsub import Event

@client.event
async def on_channel_hype_train_progress_v2_raw(message: Event[dict]):
    ...
```

**Subscribe**

```python
await client.eventsub.channel_hype_train_progress()  # optional: broadcaster_user_id=...
```

### channel.hype_train.end

Fires when a Hype Train ends on a channel.

`ClientUser`: **manual**

**Handler**

```python
from twitch.eventsub import Event

@client.event
async def on_channel_hype_train_end_v2_raw(message: Event[dict]):
    ...
```

**Subscribe**

```python
await client.eventsub.channel_hype_train_end()  # optional: broadcaster_user_id=...
```

### channel.shoutout.create

Fires when a broadcaster sends a shoutout to another channel.

`ClientUser`: **auto**

**Handler**

```python
from twitch.eventsub import Event, ChannelShoutoutCreate

@client.event
async def on_channel_shoutout_create_v1(message: Event[ChannelShoutoutCreate]):
    ...
```

**Subscribe**

```python
await client.eventsub.channel_shoutout_create()  # optional: broadcaster_user_id=..., moderator_user_id=...
```

### channel.shoutout.receive

Fires when a channel receives a shoutout from another broadcaster.

`ClientUser`: **auto**

**Handler**

```python
from twitch.eventsub import Event, ChannelShoutoutReceive

@client.event
async def on_channel_shoutout_receive_v1(message: Event[ChannelShoutoutReceive]):
    ...
```

**Subscribe**

```python
await client.eventsub.channel_shoutout_receive()  # optional: broadcaster_user_id=..., moderator_user_id=...
```

### conduit.shard.disabled

Fires when Twitch disables a conduit shard (for example, due to connection issues).

`ClientApp` / `MultiShardClientApp`: **manual**

**Handler**

```python
from twitch.eventsub import Event, ConduitShardDisabled

@client.event
async def on_conduit_shard_disabled_v1(message: Event[ConduitShardDisabled]):
    ...
```

**Subscribe**

```python
await client.eventsub.conduit_shard_disabled()  # optional: conduit_id=...
```

### channel.guest_star_session.begin

Fires when a Guest Star session begins on a channel.

`ClientUser`: **manual**

**Handler**

```python
from twitch.eventsub import Event

@client.event
async def on_channel_guest_star_session_begin_vbeta_raw(message: Event[dict]):
    ...
```

**Subscribe**

```python
await client.eventsub.channel_guest_star_session_begin()  # optional: broadcaster_user_id=..., moderator_user_id=...
```

### channel.guest_star_session.end

Fires when a Guest Star session ends on a channel.

`ClientUser`: **manual**

**Handler**

```python
from twitch.eventsub import Event

@client.event
async def on_channel_guest_star_session_end_vbeta_raw(message: Event[dict]):
    ...
```

**Subscribe**

```python
await client.eventsub.channel_guest_star_session_end()  # optional: broadcaster_user_id=..., moderator_user_id=...
```

### channel.guest_star_guest.update

Fires when a guest or slot changes during a Guest Star session.

`ClientUser`: **manual**

**Handler**

```python
from twitch.eventsub import Event

@client.event
async def on_channel_guest_star_guest_update_vbeta_raw(message: Event[dict]):
    ...
```

**Subscribe**

```python
await client.eventsub.channel_guest_star_guest_update()  # optional: broadcaster_user_id=..., moderator_user_id=...
```

### channel.guest_star_settings.update

Fires when Guest Star settings are updated for a channel.

`ClientUser`: **manual**

**Handler**

```python
from twitch.eventsub import Event

@client.event
async def on_channel_guest_star_settings_update_vbeta_raw(message: Event[dict]):
    ...
```

**Subscribe**

```python
await client.eventsub.channel_guest_star_settings_update()  # optional: broadcaster_user_id=..., moderator_user_id=...
```

## Stream & User

### stream.online

Fires when a broadcaster goes live.

`ClientUser`: **auto** · `ClientApp`: **manual**

**Handler**

```python
from twitch.eventsub import Event, StreamOnline

@client.event
async def on_stream_online_v1(message: Event[StreamOnline]):
    ...
```

**Subscribe**

=== "ClientUser"

    ```python
    await client.eventsub.stream_online()  # optional: broadcaster_user_id=...
    ```

=== "ClientApp"

    ```python
    await client.eventsub.stream_online(broadcaster_user_id='...')
    ```

### stream.offline

Fires when a broadcaster ends their stream.

`ClientUser`: **auto** · `ClientApp`: **manual**

**Handler**

```python
from twitch.eventsub import Event, StreamOffline

@client.event
async def on_stream_offline_v1(message: Event[StreamOffline]):
    ...
```

**Subscribe**

=== "ClientUser"

    ```python
    await client.eventsub.stream_offline()  # optional: broadcaster_user_id=...
    ```

=== "ClientApp"

    ```python
    await client.eventsub.stream_offline(broadcaster_user_id='...')
    ```

### user.authorization.grant

Fires when a user grants authorization to your client ID.

`ClientApp` / `MultiShardClientApp`: **manual**

**Handler**

```python
from twitch.eventsub import Event, UserAuthorizationGrant

@client.event
async def on_user_authorization_grant_v1(message: Event[UserAuthorizationGrant]):
    ...
```

**Subscribe**

```python
await client.eventsub.user_authorization_grant()  # optional: client_id=...
```

### user.authorization.revoke

Fires when a user revokes authorization for your client ID.

`ClientApp` / `MultiShardClientApp`: **manual**

**Handler**

```python
from twitch.eventsub import Event, UserAuthorizationRevoke

@client.event
async def on_user_authorization_revoke_v1(message: Event[UserAuthorizationRevoke]):
    ...
```

**Subscribe**

```python
await client.eventsub.user_authorization_revoke()  # optional: client_id=...
```

### user.update

Fires when a user updates their account details (username, email, or description).

`ClientUser`: **auto** · `ClientApp`: **manual**

**Handler**

```python
from twitch.eventsub import Event, UserUpdate

@client.event
async def on_user_update_v1(message: Event[UserUpdate]):
    ...
```

**Subscribe**

=== "ClientUser"

    ```python
    await client.eventsub.user_update()  # optional: user_id=...
    ```

=== "ClientApp"

    ```python
    await client.eventsub.user_update(user_id='...')
    ```

### user.whisper.message

Fires when a whisper message is received by the user.

`ClientUser`: **auto**

**Handler**

```python
from twitch.eventsub import Event, UserWhisperMessage

@client.event
async def on_user_whisper_message_v1(message: Event[UserWhisperMessage]):
    ...
```

**Subscribe**

```python
await client.eventsub.user_whisper_message()  # optional: user_id=...
```
