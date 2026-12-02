from twitch.eventsub import ClientUser, Event, ChannelPointsCustomRewardRedemptionAdd

client = ClientUser('CLIENT_ID', 'CLIENT_SECRET')

@client.event
async def on_channel_points_custom_reward_redemption_add_v1(message: Event[ChannelPointsCustomRewardRedemptionAdd]):
    """Handle channel point reward redemptions"""
    event = message.payload.event

    if event.status == 'fulfilled':
        await client.user.send_chat_message(f'{event.user.name} has redeemed {event.reward.title}!')

        # Special action for specific reward - grant VIP status
        if event.reward.title == 'MAXWIN':
            await client.user.add_channel_vip(event.user.id)

@client.event
async def on_ready():
    """Called when client is ready"""
    print("Client connected.")

client.run('ACCESS_TOKEN', 'REFRESH_TOKEN')