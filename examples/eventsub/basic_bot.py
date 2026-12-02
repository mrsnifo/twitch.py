from twitch import App
from twitch.auth import Scope
from twitch.eventsub import ClientUser, Event, ChannelFollow, ChannelChatMessage
import asyncio


class Bot(ClientUser):

    async def on_channel_follow_v2(self, message: Event[ChannelFollow]):
        """Called when someone follows your channel."""
        follower_name = message.payload.event.user.name
        welcome_message = f"Welcome to the stream, @{follower_name}! Thanks for hitting that follow button!"
        await self.user.send_chat_message(welcome_message)

    async def on_chat_message_v1(self, message: Event[ChannelChatMessage]):
        """Called when someone sends a chat message."""
        username = message.payload.event.chatter.name
        msg = message.payload.event.message.text.lower()

        if msg.startswith('!hello'):
            greeting = f"Hello there, @{username}! Hope you're enjoying the stream!"
            await self.user.send_chat_message(greeting)

        elif msg == "!info":
            info_msg = "This is an automated bot. Type !hello to get a greeting!"
            await self.user.send_chat_message(info_msg)

    async def on_ready(self):
        """Called when the bot connects successfully."""

        await self.eventsub.channel_follow()
        await self.eventsub.chat_message()

        print("Bot is ready and connected to Twitch!")



async def main():
    async with App('CLIENT_ID', 'CLIENT_SECRET') as app:
        # Request device code for user authorization
        device_code = await app.application.request_device_code([
            Scope.MODERATOR_READ_FOLLOWERS,
            Scope.USER_READ_CHAT,
            Scope.USER_WRITE_CHAT,
        ])

        # Display authorization instructions to user
        print(f"Go to: {device_code.verification_uri}")
        print(f"Enter code: {device_code.user_code}")

        token = await app.application.exchange_device_code(device_code.device_code)

    async with Bot('CLIENT_ID', 'CLIENT_SECRET') as bot:
        await bot.start(token.access_token, token.refresh_token)

asyncio.run(main())