---
description: "Runnable OAuth examples for twitch.py covering the device code, client credentials, authorization code, PKCE, and implicit grant flows."
icon: lucide/code
---

# Examples

Copy-paste ready examples for every OAuth flow supported by twitch.py. Replace the `CLIENT_ID` and `CLIENT_SECRET` placeholders with your app's credentials.

For the methods used here, see [Helpers](helpers.md) and [Tokens](tokens.md).

## Device Code Grant Flow

Use this for bots, consoles, and other devices without a browser. The user authorizes the app on their phone or computer.

```python
from twitch import App, BadRequest
from twitch.auth import Scope
import asyncio


async def main():
    async with App('CLIENT_ID', 'CLIENT_SECRET') as app:
        # Request a device code with the scopes your app needs
        device_code = await app.application.request_device_code([
            Scope.USER_READ_CHAT,
            Scope.USER_WRITE_CHAT,
        ])

        # Show the user where to authorize
        print(f"Go to: {device_code.verification_uri}")
        print(f"Enter code: {device_code.user_code}")

        # Poll until the user authorizes the app
        while True:
            try:
                token = await app.application.exchange_device_code(device_code.device_code)
                break
            except BadRequest:
                await asyncio.sleep(device_code.interval)

        # Store the tokens for later API calls
        await app.add_user(token.access_token, token.refresh_token)


asyncio.run(main())
```

!!! note

    `exchange_device_code` raises `BadRequest` while the user has not authorized
    yet. Keep polling at the interval Twitch returned.

## Client Credentials Grant Flow

Use this when you only need an **app access token** for server-to-server requests. App access tokens cannot access user data.

```python
from twitch import App
import asyncio


async def main():
    async with App('CLIENT_ID', 'CLIENT_SECRET') as app:
        token = await app.application.get_client_credentials_token()
        print(token.access_token)


asyncio.run(main())
```

## Authorization Code Grant Flow

Use this for apps with a server that can securely store a client secret. Redirect the user to Twitch, then exchange the returned `code` for tokens.

```python
from urllib.parse import urlencode
from twitch import App
from twitch.auth import Scope
import asyncio

AUTHORIZE_URL = 'https://id.twitch.tv/oauth2/authorize'
REDIRECT_URI = 'https://example.com/callback'


def authorization_url(client_id: str, state: str) -> str:
    query = urlencode({
        'response_type': 'code',
        'client_id': client_id,
        'redirect_uri': REDIRECT_URI,
        'scope': ' '.join([Scope.USER_READ_EMAIL]),
        'state': state,
    })
    return f'{AUTHORIZE_URL}?{query}'


async def main(code: str) -> None:
    async with App('CLIENT_ID', 'CLIENT_SECRET') as app:
        token = await app.application.exchange_authorization_code(code, REDIRECT_URI)
        await app.add_user(token.access_token, token.refresh_token)


# `code` comes from the redirect URI: https://example.com/callback?code=...
print(authorization_url('CLIENT_ID', 'your-random-state'))
asyncio.run(main('CODE_FROM_REDIRECT'))
```

## PKCE-enhanced Authorization Code Grant Flow

Use this for apps that cannot keep a client secret, such as single-page apps, mobile apps, and desktop apps. Create a new verifier and challenge for every authorization request.

```python
import base64
import hashlib
import secrets
from urllib.parse import urlencode
from twitch import App
from twitch.auth import Scope
import asyncio

AUTHORIZE_URL = 'https://id.twitch.tv/oauth2/authorize'
REDIRECT_URI = 'https://example.com/callback'


def create_pkce_pair() -> tuple[str, str]:
    verifier = base64.urlsafe_b64encode(secrets.token_bytes(32)).decode().rstrip('=')
    digest = hashlib.sha256(verifier.encode()).digest()
    challenge = base64.urlsafe_b64encode(digest).decode().rstrip('=')
    return verifier, challenge


def authorization_url(client_id: str, state: str, challenge: str) -> str:
    query = urlencode({
        'response_type': 'code',
        'client_id': client_id,
        'redirect_uri': REDIRECT_URI,
        'scope': ' '.join([Scope.USER_READ_EMAIL]),
        'state': state,
        'code_challenge': challenge,
        'code_challenge_method': 'S256',
    })
    return f'{AUTHORIZE_URL}?{query}'


async def main(code: str, code_verifier: str) -> None:
    async with App('CLIENT_ID', 'CLIENT_SECRET') as app:
        token = await app.application.exchange_pkce_authorization_code(
            code,
            REDIRECT_URI,
            code_verifier,
        )
        await app.add_user(token.access_token, token.refresh_token)


# Keep the verifier for the exchange and pass the code from the redirect URI.
code_verifier, code_challenge = create_pkce_pair()
print(authorization_url('CLIENT_ID', 'your-random-state', code_challenge))
asyncio.run(main('CODE_FROM_REDIRECT', code_verifier))
```

!!! note

    Public clients do not send a client secret. The PKCE token exchange never
    includes it; the example above uses a confidential client for brevity.

## Implicit Grant Flow

Use this for browser-based apps that cannot keep a client secret. Twitch returns the access token in the URL fragment, and the flow does not provide a refresh token.

```python
from flask import Flask, redirect, request
from twitch.auth import ImplicitGrantFlow

app = Flask(__name__)
flow = ImplicitGrantFlow('CLIENT_ID')


@app.get('/login')
def login():
    return redirect(flow.get_authorization_url(
        redirect_uri='https://example.com/callback',
        scopes={'user:read:email'},
        state='your-random-state',
    ))


@app.get('/callback')
def callback():
    token = flow.parse_redirect(request.url)
    return f"Access token: {token.access_token}"
```

!!! warning

    The access token is visible in the browser's URL fragment, and no refresh
    token is returned. Prefer the PKCE flow when possible.

## Token Management

Validate, refresh, and revoke tokens with the application API.

```python
from twitch import App
import asyncio


async def main():
    async with App('CLIENT_ID', 'CLIENT_SECRET') as app:
        info = await app.application.validate_access_token('ACCESS_TOKEN')
        print(info.user_id, info.scopes, info.expires_in)

        token = await app.application.refresh_access_token('REFRESH_TOKEN')
        print(token.access_token, token.refresh_token)

        await app.application.revoke_access_token('ACCESS_TOKEN')


asyncio.run(main())
```
