from twitch import App, BadRequest
from twitch.auth import Scope
import asyncio


async def main():
    async with App('CLIENT_ID', 'CLIENT_SECRET') as flow:
        # Request device code with required scopes
        device_code = await flow.application.request_device_code([Scope.USER_BOT])

        # Display authorization instructions to user
        print(f"Go to: {device_code.verification_uri}")
        print(f"Enter code: {device_code.user_code}")

        # Wait for user to authorize and receive access token
        while True:
            try:
                token = await flow.application.exchange_device_code(device_code.device_code)
                print(f"Access token: {token.access_token}")
                break
            except BadRequest:
                await asyncio.sleep(3)

        # Add user to the flow with tokens for future use
        await flow.add_user(token.access_token, token.refresh_token)


asyncio.run(main())