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

from typing import ClassVar, Iterable
from urllib.parse import parse_qs, urlencode, urlparse

from ..types.tokens import ImplicitGrantTokenDict
from ..utils import MISSING
from .tokens import ImplicitGrantToken

__all__ = ('ImplicitGrantFlow',)


class ImplicitGrantFlow:
    """
    Helper for Twitch's Implicit Grant Flow.

    The implicit grant flow is meant for browser-based applications that
    cannot keep a client secret, such as client-side JavaScript apps or mobile
    apps. Because there is no server-side token exchange, **no client secret is
    used**: you only need your client ID to build the authorization URL.

    Use `get_authorization_url` to generate the URL the user visits. Twitch then
    redirects the user back to your ``redirect_uri`` with the access token in
    the **URL fragment** (after the ``#``), not the query string. Pass the full
    callback URL to `parse_redirect` to read the token, scopes, and state.

    !!! note

        Twitch recommends the PKCE-enhanced Authorization Code Grant Flow over
        the implicit grant flow for apps that cannot keep a client secret.

    !!! warning

        The access token is returned in the URL fragment, where it is visible
        to the browser. The implicit grant flow does not return a refresh
        token, so the user has to authorize again when the token expires.

    Parameters
    ----------
    client_id: str
        The application's unique client identifier. No client secret is
        required for this flow.
    """

    _AUTHORIZE_URL: ClassVar[str] = 'https://id.twitch.tv/oauth2/authorize'

    def __init__(self, client_id: str) -> None:
        self.client_id: str = client_id

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(client_id={self.client_id!r})"

    def get_authorization_url(
            self,
            redirect_uri: str,
            scopes: Iterable[str] = (),
            state: str = MISSING,
            force_verify: bool = False,
    ) -> str:
        """
        Build the Twitch authorization URL for the implicit grant flow.

        Parameters
        ----------
        redirect_uri: str
            Your app's registered redirect URI. Twitch sends the user here
            after authorization.
        scopes: Iterable[str]
            The OAuth scopes to request. If empty, no scopes are requested.
        state: str, Optional
            An opaque value used to prevent CSRF attacks. It is returned in
            the redirect URI unchanged. Strongly recommended.
        force_verify: bool
            Whether to force the user to re-authorize the application.
            Defaults to False.

        Returns
        -------
        str
            The URL the user should visit to authorize the application.
        """
        params = {
            'response_type': 'token',
            'client_id': self.client_id,
            'redirect_uri': redirect_uri,
            'scope': ' '.join(scopes),
            'state': state,
            'force_verify': 'true' if force_verify else 'false',
        }
        query = urlencode({key: value for key, value in params.items() if value is not MISSING})
        return f'{self._AUTHORIZE_URL}?{query}'

    @staticmethod
    def parse_redirect(url: str) -> ImplicitGrantToken:
        """
        Parse the redirect URI returned by Twitch.

        Parameters
        ----------
        url: str
            The full redirect URI, including the URL fragment or query string.

        Returns
        -------
        ImplicitGrantToken
            The access token, granted scopes, state and token type.

        Raises
        ------
        ValueError
            If the URI does not contain an access token or contains an OAuth error.
        """

        parsed = urlparse(url)
        values = parse_qs(parsed.fragment or parsed.query)

        if error := values.get('error'):
            description = values.get('error_description', [''])[0]
            message = f"{error[0]}: {description}" if description else error[0]
            raise ValueError(message)

        if not (access_token := values.get('access_token')):
            raise ValueError("The redirect URI does not contain an access token.")

        scopes = values.get('scope', [''])[0]

        data: ImplicitGrantTokenDict = {
            'access_token': access_token[0],
            'scope': scopes.split() if scopes else [],
            'state': values.get('state', [''])[0],
            'token_type': values.get('token_type', [''])[0],
        }

        return ImplicitGrantToken(data)
