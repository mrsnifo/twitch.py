"""
twitch.py

Real-time Twitch EventSub and Helix API Integration

:copyright: (c) 2026-present Snifo
:license: MIT, see LICENSE for more details.
"""

__title__ = 'twitch.py'
__version__ = '5.0.0'
__license__ = 'MIT License'
__author__ = 'Snifo'
__copyright__ = 'Copyright 2026-present Snifo'
__email__ = 'snifo@mail.com'
__url__ = 'https://github.com/mrsnifo/twitch.py'

from .errors import *
from .models import *
from .app import *
from .utils import MISSING

from . import (
    eventsub as eventsub,
    utils as utils,
)
