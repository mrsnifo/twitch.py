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

from datetime import datetime, timezone
from typing import Any, TYPE_CHECKING
import json
import logging
import time

if TYPE_CHECKING:
    import aiohttp

__all__ = (
    'ExponentialBackoff',
    'MISSING',
    'json_or_text',
    'parse_datetime',
    'parse_timestamp',
    'setup_logging',
    'to_rfc3339_string',
    'utcnow'
)


class _MissingSentinel:
    """
    Sentinel type for optional parameters that were not provided.
    """

    __slots__ = ()

    def __eq__(self, other) -> bool:
        return False

    def __bool__(self) -> bool:
        return False

    def __hash__(self) -> int:
        return 0

    def __repr__(self):
        return ''


MISSING: Any = _MissingSentinel()


def utcnow() -> datetime:
    """
    Return the current timezone-aware UTC ``datetime``.

    Returns
    -------
    datetime.datetime
        Current UTC ``datetime``.
    """
    return datetime.now(timezone.utc)


def parse_datetime(timestamp: str) -> datetime:
    """
    Convert an RFC 3339 / ISO 8601 timestamp string to a UTC ``datetime``.

    Parameters
    ----------
    timestamp: str
        ISO 8601 / RFC 3339 formatted timestamp string.

    Returns
    -------
    datetime.datetime
        Timezone-aware ``datetime`` in UTC.
    """
    if timestamp.endswith('Z'):
        timestamp = f"{timestamp[:-1]}+00:00"
    dt = datetime.fromisoformat(timestamp)
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(timezone.utc)


def parse_timestamp(timestamp: int) -> datetime | None:
    """
    Convert a Unix timestamp in seconds to a UTC ``datetime``.

    Parameters
    ----------
    timestamp: int
        Unix timestamp in seconds.

    Returns
    -------
    datetime.datetime | None
        Timezone-aware UTC ``datetime`` for positive timestamps, or ``None``
        if ``timestamp`` is ``0`` or negative.
    """
    if timestamp <= 0:
        return None
    return datetime.fromtimestamp(timestamp, tz=timezone.utc)


def to_rfc3339_string(dt: datetime) -> str:
    """Convert a ``datetime`` to a UTC RFC 3339 string for the Twitch API."""
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(timezone.utc).isoformat()


async def json_or_text(response: aiohttp.ClientResponse) -> dict[str, Any] | str:
    """Return parsed JSON if possible, otherwise return plain text."""
    body = await response.text(encoding='utf-8')
    content_type = response.headers.get('content-type', '').lower()
    try:
        if 'application/json' in content_type:
            return json.loads(body) if body else {}
        else:
            return json.loads(body)
    except (ValueError, json.JSONDecodeError):
        return body


def setup_logging(handler: logging.Handler = MISSING,
                  level: int = MISSING,
                  root: bool = True
                  ) -> None:
    """Setup logging configuration."""

    # Use provided handler or default to console
    handler = handler or logging.StreamHandler()

    # Set formatter with timestamp, level, and message
    handler.setFormatter(logging.Formatter(
        '[{asctime}] [{levelname}] {name}: {message}',
        '%Y-%m-%d %H:%M:%S',
        style='{'
    ))

    logger = logging.getLogger() if root else logging.getLogger(__name__.split('.')[0])
    logger.setLevel(level if level is not MISSING else logging.INFO)
    logger.addHandler(handler)


class ExponentialBackoff:
    """Handles retry intervals with exponential backoff."""

    __slots__ = ('base_delay', 'max_delay', 'reset_interval', 'retry_count', 'last_failure_time')

    def __init__(self, base_delay: int = 1, max_delay: int = 180, reset_interval: int = 300) -> None:
        self.base_delay: int = base_delay
        self.max_delay: int = max_delay
        self.reset_interval: int = reset_interval
        self.retry_count: int = 0
        self.last_failure_time: float = time.monotonic()

    def get_delay(self) -> int:
        """ Determine the delay before the next retry attempt."""
        current_time = time.monotonic()
        elapsed_time = current_time - self.last_failure_time

        if elapsed_time > self.reset_interval:
            self.retry_count = 0

        delay = min(self.base_delay * 2 ** self.retry_count, self.max_delay)
        self.retry_count += 1
        self.last_failure_time = current_time
        return delay
