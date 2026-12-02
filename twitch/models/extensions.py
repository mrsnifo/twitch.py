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

from typing import Literal, overload, TYPE_CHECKING, List
from .bits import ExtensionProductCost
from ..utils import parse_datetime

if TYPE_CHECKING:
    from datetime import datetime
    from ..types.api.bits import ExtensionProductCostDict
    from ..types.api.extensions import (
        ExtensionBitsProductDict,
        ExtensionBitsProductKey,
        ExtensionComponentViewDict,
        ExtensionComponentViewKey,
        ExtensionConfigViewDict,
        ExtensionConfigViewKey,
        ExtensionConfigurationSegmentDict,
        ExtensionConfigurationSegmentKey,
        ExtensionDict,
        ExtensionKey,
        ExtensionLiveChannelDict,
        ExtensionLiveChannelKey,
        ExtensionMobileViewDict,
        ExtensionMobileViewKey,
        ExtensionPanelViewDict,
        ExtensionPanelViewKey,
        ExtensionSecretDict,
        ExtensionSecretKey,
        ExtensionSecretSetDict,
        ExtensionSecretSetKey,
        ExtensionVideoOverlayViewDict,
        ExtensionVideoOverlayViewKey,
        ExtensionViewsDict,
        ExtensionViewsKey,
    )

__all__ = (
    'Extension',
    'ExtensionBitsProduct',
    'ExtensionComponentView',
    'ExtensionConfigView',
    'ExtensionConfigurationSegment',
    'ExtensionLiveChannel',
    'ExtensionMobileView',
    'ExtensionPanelView',
    'ExtensionSecret',
    'ExtensionSecretSet',
    'ExtensionVideoOverlayView',
    'ExtensionViews',
)


class ExtensionBitsProduct:
    """
    Bits product belonging to a Twitch Extension.

    Methods
    -------
    sku
        Product SKU unique across the extension's products.
    cost
        Product cost information, if defined.
    in_development
        Whether the product is in development and unavailable for public use.
    display_name
        Product's name as displayed in the extension.
    expiration
        UTC timestamp when the product expires, if it expires.
    is_broadcast
        Whether purchase events are broadcast to all extension instances.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ExtensionBitsProductDict) -> None:
        self._data: ExtensionBitsProductDict = data

    @overload
    def __getitem__(self, key: Literal['sku']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['cost']) -> ExtensionProductCostDict | None: ...

    @overload
    def __getitem__(self, key: Literal['in_development']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['display_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['expiration']) -> str | None: ...

    @overload
    def __getitem__(self, key: Literal['is_broadcast']) -> bool: ...

    def __getitem__(self, key: ExtensionBitsProductKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ExtensionBitsProduct(sku={self.sku!r}, "
            f"cost={self.cost!r}, "
            f"in_development={self.in_development!r}, "
            f"display_name={self.display_name!r}, "
            f"expiration={self.expiration!r}, "
            f"is_broadcast={self.is_broadcast!r})"
        )

    @property
    def sku(self) -> str:
        """
        Product's SKU, unique across the extension's products.

        Returns
        -------
        str
            Product SKU.
        """
        return self._data['sku']

    @property
    def cost(self) -> ExtensionProductCost | None:
        """
        Product's cost information.

        Returns
        -------
        ExtensionProductCost | None
            Product cost details, or ``None`` if the product has no cost.
        """
        cost = self._data['cost']
        return ExtensionProductCost(cost) if cost is not None else None

    @property
    def in_development(self) -> bool:
        """
        Whether the product is in development.

        Returns
        -------
        bool
            ``True`` if in development and not available for public use.
        """
        return self._data['in_development']

    @property
    def display_name(self) -> str:
        """
        Product's name as displayed in the extension.

        Returns
        -------
        str
            Product display name.
        """
        return self._data['display_name']

    @property
    def expiration(self) -> datetime | None:
        """
        UTC timestamp when the product expires.

        Returns
        -------
        datetime.datetime | None
            UTC-aware expiration timestamp, or ``None`` if the product does
            not expire.
        """
        expiration = self._data['expiration']
        return parse_datetime(expiration) if expiration else None

    @property
    def is_broadcast(self) -> bool:
        """
        Whether purchase events are broadcast to all extension instances.

        Returns
        -------
        bool
            ``True`` if broadcast to all extension instances on a channel.
        """
        return self._data['is_broadcast']

    def to_dict(self) -> ExtensionBitsProductDict:
        """
        Return a shallow copy of the underlying Bits product dictionary.

        Returns
        -------
        ExtensionBitsProductDict
            Copy of the Extension Bits product data.
        """
        return self._data.copy()


class ExtensionMobileView:
    """
    Mobile view configuration for a Twitch Extension.

    Methods
    -------
    viewer_url
        HTML page URL shown to viewers on mobile devices.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ExtensionMobileViewDict) -> None:
        self._data: ExtensionMobileViewDict = data

    def __getitem__(self, key: ExtensionMobileViewKey) -> str:
        return self._data[key]

    def __repr__(self) -> str:
        return f"ExtensionMobileView(viewer_url={self.viewer_url!r})"

    @property
    def viewer_url(self) -> str:
        """
        HTML file shown to viewers on mobile devices.

        Returns
        -------
        str
            Mobile viewer HTML URL.
        """
        return self._data['viewer_url']

    def to_dict(self) -> ExtensionMobileViewDict:
        """
        Return a shallow copy of the underlying mobile view dictionary.

        Returns
        -------
        ExtensionMobileViewDict
            Copy of the mobile view data.
        """
        return self._data.copy()


class ExtensionPanelView:
    """
    Panel view configuration for a Twitch Extension.

    Methods
    -------
    viewer_url
        HTML page URL shown to viewers when activated in a Panel slot.
    height
        Height in pixels of the panel component.
    can_link_external_content
        Whether the extension can link to non-Twitch domains.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ExtensionPanelViewDict) -> None:
        self._data: ExtensionPanelViewDict = data

    @overload
    def __getitem__(self, key: Literal['viewer_url']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['height']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['can_link_external_content']) -> bool: ...

    def __getitem__(self, key: ExtensionPanelViewKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ExtensionPanelView(viewer_url={self.viewer_url!r}, "
            f"height={self.height!r}, "
            f"can_link_external_content={self.can_link_external_content!r})"
        )

    @property
    def viewer_url(self) -> str:
        """
        HTML file shown to viewers when activated in a Panel slot.

        Returns
        -------
        str
            Panel viewer HTML URL.
        """
        return self._data['viewer_url']

    @property
    def height(self) -> int:
        """
        Height of the panel component that the extension is rendered in.

        Returns
        -------
        int
            Panel height in pixels.
        """
        return self._data['height']

    @property
    def can_link_external_content(self) -> bool:
        """
        Whether the extension can link to non-Twitch domains.

        Returns
        -------
        bool
            ``True`` if external content linking is permitted.
        """
        return self._data['can_link_external_content']

    def to_dict(self) -> ExtensionPanelViewDict:
        """
        Return a shallow copy of the underlying panel view dictionary.

        Returns
        -------
        ExtensionPanelViewDict
            Copy of the panel view data.
        """
        return self._data.copy()


class ExtensionVideoOverlayView:
    """
    Video-overlay view configuration for a Twitch Extension.

    Methods
    -------
    viewer_url
        HTML page URL shown to viewers on the Video - Overlay slot.
    can_link_external_content
        Whether the extension can link to non-Twitch domains.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ExtensionVideoOverlayViewDict) -> None:
        self._data: ExtensionVideoOverlayViewDict = data

    @overload
    def __getitem__(self, key: Literal['viewer_url']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['can_link_external_content']) -> bool: ...

    def __getitem__(self, key: ExtensionVideoOverlayViewKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ExtensionVideoOverlayView(viewer_url={self.viewer_url!r}, "
            f"can_link_external_content={self.can_link_external_content!r})"
        )

    @property
    def viewer_url(self) -> str:
        """
        HTML file shown to viewers on the Video - Overlay slot.

        Returns
        -------
        str
            Video-overlay viewer HTML URL.
        """
        return self._data['viewer_url']

    @property
    def can_link_external_content(self) -> bool:
        """
        Whether the extension can link to non-Twitch domains.

        Returns
        -------
        bool
            ``True`` if external content linking is permitted.
        """
        return self._data['can_link_external_content']

    def to_dict(self) -> ExtensionVideoOverlayViewDict:
        """
        Return a shallow copy of the underlying video-overlay view dictionary.

        Returns
        -------
        ExtensionVideoOverlayViewDict
            Copy of the video-overlay view data.
        """
        return self._data.copy()


class ExtensionComponentView:
    """
    Video-component view configuration for a Twitch Extension.

    Methods
    -------
    viewer_url
        HTML page URL shown to viewers on the Video - Component slot.
    aspect_width
        Deprecated aspect width value.
    aspect_height
        Deprecated aspect height value.
    aspect_ratio_x
        Width value of the aspect ratio used for iframe sizing.
    aspect_ratio_y
        Height value of the aspect ratio used for iframe sizing.
    autoscale
        Whether CSS zoom scaling is applied using ``scale_pixels``.
    scale_pixels
        Base width in pixels used when ``autoscale`` is enabled.
    target_height
        Height as a percentage of the maximum video component height.
    size
        Deprecated size value.
    zoom
        Deprecated zoom flag.
    zoom_pixels
        Deprecated zoom pixels value.
    can_link_external_content
        Whether the extension can link to non-Twitch domains.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ExtensionComponentViewDict) -> None:
        self._data: ExtensionComponentViewDict = data

    @overload
    def __getitem__(self, key: Literal['viewer_url']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['aspect_width']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['aspect_height']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['aspect_ratio_x']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['aspect_ratio_y']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['autoscale']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['scale_pixels']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['target_height']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['size']) -> float: ...

    @overload
    def __getitem__(self, key: Literal['zoom']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['zoom_pixels']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['can_link_external_content']) -> bool: ...

    def __getitem__(self, key: ExtensionComponentViewKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ExtensionComponentView(viewer_url={self.viewer_url!r}, "
            f"aspect_width={self.aspect_width!r}, "
            f"aspect_height={self.aspect_height!r}, "
            f"aspect_ratio_x={self.aspect_ratio_x!r}, "
            f"aspect_ratio_y={self.aspect_ratio_y!r}, "
            f"autoscale={self.autoscale!r}, "
            f"scale_pixels={self.scale_pixels!r}, "
            f"target_height={self.target_height!r}, "
            f"size={self.size!r}, "
            f"zoom={self.zoom!r}, "
            f"zoom_pixels={self.zoom_pixels!r}, "
            f"can_link_external_content={self.can_link_external_content!r})"
        )

    @property
    def viewer_url(self) -> str:
        """
        HTML file shown to viewers on the Video - Component slot.

        Returns
        -------
        str
            Video-component viewer HTML URL.
        """
        return self._data['viewer_url']

    @property
    def aspect_width(self) -> int:
        """
        Deprecated aspect width value.

        Returns
        -------
        int
            Aspect width.
        """
        return self._data['aspect_width']

    @property
    def aspect_height(self) -> int:
        """
        Deprecated aspect height value.

        Returns
        -------
        int
            Aspect height.
        """
        return self._data['aspect_height']

    @property
    def aspect_ratio_x(self) -> int:
        """
        Width component of the aspect ratio used to resize the iframe.

        Returns
        -------
        int
            Aspect ratio width.
        """
        return self._data['aspect_ratio_x']

    @property
    def aspect_ratio_y(self) -> int:
        """
        Height component of the aspect ratio used to resize the iframe.

        Returns
        -------
        int
            Aspect ratio height.
        """
        return self._data['aspect_ratio_y']

    @property
    def autoscale(self) -> bool:
        """
        Whether CSS zoom is applied so inner dimensions stay fixed.

        Returns
        -------
        bool
            ``True`` if CSS zoom scaling is enabled.
        """
        return self._data['autoscale']

    @property
    def scale_pixels(self) -> int:
        """
        Base width in pixels used when scaling.

        Returns
        -------
        int
            Base pixel width (ignored if ``autoscale`` is ``False``).
        """
        return self._data['scale_pixels']

    @property
    def target_height(self) -> int:
        """
        Height as a percentage of the maximum height of a video component.

        Returns
        -------
        int
            Target height percentage.
        """
        return self._data['target_height']

    @property
    def size(self) -> float:
        """
        Deprecated component size value.

        Returns
        -------
        float
            Component size.
        """
        return self._data['size']

    @property
    def zoom(self) -> bool:
        """
        Deprecated zoom flag.

        Returns
        -------
        bool
            Zoom setting.
        """
        return self._data['zoom']

    @property
    def zoom_pixels(self) -> int:
        """
        Deprecated zoom pixels value.

        Returns
        -------
        int
            Zoom pixel width.
        """
        return self._data['zoom_pixels']

    @property
    def can_link_external_content(self) -> bool:
        """
        Whether the extension can link to non-Twitch domains.

        Returns
        -------
        bool
            ``True`` if external content linking is permitted.
        """
        return self._data['can_link_external_content']

    def to_dict(self) -> ExtensionComponentViewDict:
        """
        Return a shallow copy of the underlying component view dictionary.

        Returns
        -------
        ExtensionComponentViewDict
            Copy of the component view data.
        """
        return self._data.copy()


class ExtensionConfigView:
    """
    Broadcaster configuration or live dashboard view for a Twitch Extension.

    Methods
    -------
    viewer_url
        HTML page URL shown to broadcasters for configuring or managing the extension.
    can_link_external_content
        Whether the extension can link to non-Twitch domains.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ExtensionConfigViewDict) -> None:
        self._data: ExtensionConfigViewDict = data

    @overload
    def __getitem__(self, key: Literal['viewer_url']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['can_link_external_content']) -> bool: ...

    def __getitem__(self, key: ExtensionConfigViewKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ExtensionConfigView(viewer_url={self.viewer_url!r}, "
            f"can_link_external_content={self.can_link_external_content!r})"
        )

    @property
    def viewer_url(self) -> str:
        """
        HTML file shown to broadcasters for configuring or managing the extension.

        Returns
        -------
        str
            Configuration view HTML URL.
        """
        return self._data['viewer_url']

    @property
    def can_link_external_content(self) -> bool:
        """
        Whether the extension can link to non-Twitch domains.

        Returns
        -------
        bool
            ``True`` if external content linking is permitted.
        """
        return self._data['can_link_external_content']

    def to_dict(self) -> ExtensionConfigViewDict:
        """
        Return a shallow copy of the underlying configuration view dictionary.

        Returns
        -------
        ExtensionConfigViewDict
            Copy of the configuration view data.
        """
        return self._data.copy()


class ExtensionViews:
    """
    Supported view configurations for a Twitch Extension.

    Methods
    -------
    mobile
        Mobile view configuration, if supported.
    panel
        Panel view configuration, if supported.
    video_overlay
        Video-overlay view configuration, if supported.
    component
        Video-component view configuration, if supported.
    config
        Extension Manager configuration view, if supported.
    live_config
        Dashboard Live module configuration view, if supported.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ExtensionViewsDict) -> None:
        self._data: ExtensionViewsDict = data

    @overload
    def __getitem__(self, key: Literal['mobile']) -> ExtensionMobileViewDict: ...

    @overload
    def __getitem__(self, key: Literal['panel']) -> ExtensionPanelViewDict: ...

    @overload
    def __getitem__(self, key: Literal['video_overlay']) -> ExtensionVideoOverlayViewDict: ...

    @overload
    def __getitem__(self, key: Literal['component']) -> ExtensionComponentViewDict: ...

    @overload
    def __getitem__(self, key: Literal['config']) -> ExtensionConfigViewDict: ...

    @overload
    def __getitem__(self, key: Literal['live_config']) -> ExtensionConfigViewDict: ...

    def __getitem__(self, key: ExtensionViewsKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ExtensionViews(mobile={self.mobile!r}, "
            f"panel={self.panel!r}, "
            f"video_overlay={self.video_overlay!r}, "
            f"component={self.component!r}, "
            f"config={self.config!r}, "
            f"live_config={self.live_config!r})"
        )

    @property
    def mobile(self) -> ExtensionMobileView | None:
        """
        Mobile view configuration for the extension.

        Returns
        -------
        ExtensionMobileView | None
            Mobile view details, or ``None`` if unsupported.
        """
        view = self._data.get('mobile')
        return ExtensionMobileView(view) if view is not None else None

    @property
    def panel(self) -> ExtensionPanelView | None:
        """
        Panel view configuration for the extension.

        Returns
        -------
        ExtensionPanelView | None
            Panel view details, or ``None`` if unsupported.
        """
        view = self._data.get('panel')
        return ExtensionPanelView(view) if view is not None else None

    @property
    def video_overlay(self) -> ExtensionVideoOverlayView | None:
        """
        Video-overlay view configuration for the extension.

        Returns
        -------
        ExtensionVideoOverlayView | None
            Video-overlay view details, or ``None`` if unsupported.
        """
        view = self._data.get('video_overlay')
        return ExtensionVideoOverlayView(view) if view is not None else None

    @property
    def component(self) -> ExtensionComponentView | None:
        """
        Video-component view configuration for the extension.

        Returns
        -------
        ExtensionComponentView | None
            Video-component view details, or ``None`` if unsupported.
        """
        view = self._data.get('component')
        return ExtensionComponentView(view) if view is not None else None

    @property
    def config(self) -> ExtensionConfigView | None:
        """
        Configuration view shown in the Extension Manager.

        Returns
        -------
        ExtensionConfigView | None
            Configuration view details, or ``None`` if unsupported.
        """
        view = self._data.get('config')
        return ExtensionConfigView(view) if view is not None else None

    @property
    def live_config(self) -> ExtensionConfigView | None:
        """
        Configuration view shown in the dashboard Live module.

        Returns
        -------
        ExtensionConfigView | None
            Live configuration view details, or ``None`` if unsupported.
        """
        view = self._data.get('live_config')
        return ExtensionConfigView(view) if view is not None else None

    def to_dict(self) -> ExtensionViewsDict:
        """
        Return a shallow copy of the underlying extension views dictionary.

        Returns
        -------
        ExtensionViewsDict
            Copy of the extension views data.
        """
        return self._data.copy()


class Extension:
    """
    Metadata and view configuration for a Twitch Extension.

    Methods
    -------
    author_name
        Name of the user or organization that owns the extension.
    bits_enabled
        Whether the extension has features that use Bits.
    can_install
        Whether a user can install the extension on their channel.
    configuration_location
        Location where the extension's configuration is stored.
    description
        Long description displayed on the extension's details page.
    eula_tos_url
        URL to the extension's Terms of Service.
    has_chat_support
        Whether the extension can communicate with the channel's chat room.
    icon_url
        URL to the default icon displayed in the Extensions directory.
    icon_urls
        Dictionary mapping icon sizes to their URLs.
    id
        Extension ID.
    name
        Extension name.
    privacy_policy_url
        URL to the extension's privacy policy.
    request_identity_link
        Whether the extension explicitly asks viewers to link their Twitch identity.
    screenshot_urls
        URLs to screenshots shown in the Extensions marketplace.
    state
        Current release state of the extension.
    subscriptions_support_level
        Level of access to the viewer's subscription status.
    summary
        Short description shown on the Extensions manager discovery splash screen.
    support_email
        Support email address for the extension.
    version
        Extension version number.
    viewer_summary
        Brief description displayed on channels to explain how the extension works.
    views
        View configurations supported by the extension.
    allowlisted_config_urls
        Allowlisted configuration URLs for displaying the extension.
    allowlisted_panel_urls
        Allowlisted panel URLs for displaying the extension.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ExtensionDict) -> None:
        self._data: ExtensionDict = data

    @overload
    def __getitem__(self, key: Literal['author_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['bits_enabled']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['can_install']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['configuration_location']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['description']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['eula_tos_url']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['has_chat_support']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['icon_url']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['icon_urls']) -> dict[str, str]: ...

    @overload
    def __getitem__(self, key: Literal['id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['privacy_policy_url']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['request_identity_link']) -> bool: ...

    @overload
    def __getitem__(self, key: Literal['screenshot_urls']) -> List[str]: ...

    @overload
    def __getitem__(self, key: Literal['state']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['subscriptions_support_level']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['summary']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['support_email']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['version']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['viewer_summary']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['views']) -> ExtensionViewsDict: ...

    @overload
    def __getitem__(self, key: Literal['allowlisted_config_urls']) -> List[str]: ...

    @overload
    def __getitem__(self, key: Literal['allowlisted_panel_urls']) -> List[str]: ...

    def __getitem__(self, key: ExtensionKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"Extension(author_name={self.author_name!r}, "
            f"bits_enabled={self.bits_enabled!r}, "
            f"can_install={self.can_install!r}, "
            f"configuration_location={self.configuration_location!r}, "
            f"description={self.description!r}, "
            f"eula_tos_url={self.eula_tos_url!r}, "
            f"has_chat_support={self.has_chat_support!r}, "
            f"icon_url={self.icon_url!r}, "
            f"icon_urls={self.icon_urls!r}, "
            f"id={self.id!r}, "
            f"name={self.name!r}, "
            f"privacy_policy_url={self.privacy_policy_url!r}, "
            f"request_identity_link={self.request_identity_link!r}, "
            f"screenshot_urls={self.screenshot_urls!r}, "
            f"state={self.state!r}, "
            f"subscriptions_support_level={self.subscriptions_support_level!r}, "
            f"summary={self.summary!r}, "
            f"support_email={self.support_email!r}, "
            f"version={self.version!r}, "
            f"viewer_summary={self.viewer_summary!r}, "
            f"views={self.views!r}, "
            f"allowlisted_config_urls={self.allowlisted_config_urls!r}, "
            f"allowlisted_panel_urls={self.allowlisted_panel_urls!r})"
        )

    @property
    def author_name(self) -> str:
        """
        Name of the user or organization that owns the extension.

        Returns
        -------
        str
            Extension author name.
        """
        return self._data['author_name']

    @property
    def bits_enabled(self) -> bool:
        """
        Whether the extension has features that use Bits.

        Returns
        -------
        bool
            ``True`` if Bits features are enabled.
        """
        return self._data['bits_enabled']

    @property
    def can_install(self) -> bool:
        """
        Whether a user can install the extension on their channel.

        Returns
        -------
        bool
            ``True`` if users can install the extension.
        """
        return self._data['can_install']

    @property
    def configuration_location(self) -> str:
        """
        Location where the extension's configuration is stored.

        Returns
        -------
        str
            One of ``'hosted'``, ``'custom'``, or ``'none'``.
        """
        return self._data['configuration_location']

    @property
    def description(self) -> str:
        """
        Long description of the extension appearing on the details page.

        Returns
        -------
        str
            Extension description.
        """
        return self._data['description']

    @property
    def eula_tos_url(self) -> str:
        """
        URL to the extension's Terms of Service.

        Returns
        -------
        str
            Terms of Service URL, or an empty string if unset.
        """
        return self._data['eula_tos_url']

    @property
    def has_chat_support(self) -> bool:
        """
        Whether the extension can communicate with the channel's chat room.

        Returns
        -------
        bool
            ``True`` if chat communication is supported.
        """
        return self._data['has_chat_support']

    @property
    def icon_url(self) -> str:
        """
        URL to the default icon displayed in the Extensions directory.

        Returns
        -------
        str
            Default icon URL.
        """
        return self._data['icon_url']

    @property
    def icon_urls(self) -> dict[str, str]:
        """
        URLs to different sizes of the default icon keyed by dimensions.

        Returns
        -------
        dict[str, str]
            Mapping of icon size string (such as ``'24x24'``) to icon URL.
        """
        return self._data['icon_urls']

    @property
    def id(self) -> str:
        """
        Extension's ID.

        Returns
        -------
        str
            Extension client ID.
        """
        return self._data['id']

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Extension):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @property
    def name(self) -> str:
        """
        Extension's name.

        Returns
        -------
        str
            Extension display name.
        """
        return self._data['name']

    @property
    def privacy_policy_url(self) -> str:
        """
        URL to the extension's privacy policy.

        Returns
        -------
        str
            Privacy policy URL, or an empty string if unset.
        """
        return self._data['privacy_policy_url']

    @property
    def request_identity_link(self) -> bool:
        """
        Whether the extension asks viewers to link their Twitch identity.

        Returns
        -------
        bool
            ``True`` if identity linking is requested.
        """
        return self._data['request_identity_link']

    @property
    def screenshot_urls(self) -> List[str]:
        """
        URLs to screenshots shown in the Extensions marketplace.

        Returns
        -------
        List[str]
            List of screenshot URLs.
        """
        return self._data['screenshot_urls']

    @property
    def state(self) -> str:
        """
        Extension's current review or release state.

        Returns
        -------
        str
            State string (such as ``'Released'``, ``'Testing'``, or
            ``'Approved'``).
        """
        return self._data['state']

    @property
    def subscriptions_support_level(self) -> str:
        """
        Whether the extension can view a user's channel subscription level.

        Returns
        -------
        str
            ``'none'`` or ``'optional'``.
        """
        return self._data['subscriptions_support_level']

    @property
    def summary(self) -> str:
        """
        Short description shown on the Extensions manager discovery screen.

        Returns
        -------
        str
            Short extension summary.
        """
        return self._data['summary']

    @property
    def support_email(self) -> str:
        """
        Email address that users use to get support for the extension.

        Returns
        -------
        str
            Support email address.
        """
        return self._data['support_email']

    @property
    def version(self) -> str:
        """
        Extension's version number.

        Returns
        -------
        str
            Version string.
        """
        return self._data['version']

    @property
    def viewer_summary(self) -> str:
        """
        Brief description displayed on the channel explaining the extension.

        Returns
        -------
        str
            Viewer-facing summary.
        """
        return self._data['viewer_summary']

    @property
    def views(self) -> ExtensionViews:
        """
        Supported view configurations for the extension.

        Returns
        -------
        ExtensionViews
            Extension view configurations.
        """
        return ExtensionViews(self._data['views'])

    @property
    def allowlisted_config_urls(self) -> List[str]:
        """
        Allowlisted configuration URLs for displaying the extension.

        Returns
        -------
        List[str]
            List of allowlisted configuration URLs.
        """
        return self._data['allowlisted_config_urls']

    @property
    def allowlisted_panel_urls(self) -> List[str]:
        """
        Allowlisted panel URLs for displaying the extension.

        Returns
        -------
        List[str]
            List of allowlisted panel URLs.
        """
        return self._data['allowlisted_panel_urls']

    def to_dict(self) -> ExtensionDict:
        """
        Return a shallow copy of the underlying extension dictionary.

        Returns
        -------
        ExtensionDict
            Copy of the extension data.
        """
        return self._data.copy()


class ExtensionConfigurationSegment:
    """
    Configuration segment stored for a Twitch Extension.

    Methods
    -------
    segment
        Type of configuration segment (``'broadcaster'``, ``'developer'``, or
        ``'global'``).
    broadcaster_id
        ID of the broadcaster that installed the extension, or ``''`` for global.
    content
        Contents of the segment as plain text or JSON string.
    version
        Version number identifying the segment's data definition.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ExtensionConfigurationSegmentDict) -> None:
        self._data: ExtensionConfigurationSegmentDict = data

    @overload
    def __getitem__(self, key: Literal['segment']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['content']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['version']) -> str: ...

    def __getitem__(self, key: ExtensionConfigurationSegmentKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ExtensionConfigurationSegment(segment={self.segment!r}, "
            f"broadcaster_id={self.broadcaster_id!r}, "
            f"content={self.content!r}, "
            f"version={self.version!r})"
        )

    @property
    def segment(self) -> str:
        """
        Type of configuration segment.

        Returns
        -------
        str
            Segment name (``'broadcaster'``, ``'developer'``, or ``'global'``).
        """
        return self._data['segment']

    @property
    def broadcaster_id(self) -> str:
        """
        ID of the broadcaster that installed the extension.

        Returns
        -------
        str
            Broadcaster user ID, or an empty string when ``segment`` is
            ``'global'``.
        """
        return self._data['broadcaster_id']

    @property
    def content(self) -> str:
        """
        Contents of the configuration segment.

        Returns
        -------
        str
            Plain-text string or string-encoded JSON object.
        """
        return self._data['content']

    @property
    def version(self) -> str:
        """
        Version number that identifies this definition of the segment's data.

        Returns
        -------
        str
            Configuration version string.
        """
        return self._data['version']

    def to_dict(self) -> ExtensionConfigurationSegmentDict:
        """
        Return a shallow copy of the underlying configuration segment dictionary.

        Returns
        -------
        ExtensionConfigurationSegmentDict
            Copy of the configuration segment data.
        """
        return self._data.copy()


class ExtensionSecret:
    """
    Shared secret used to sign and verify Extension JWT tokens.

    Methods
    -------
    content
        Base64-encoded shared secret.
    active_at
        UTC timestamp when you may begin using this secret to sign JWTs.
    expires_at
        UTC timestamp when you must stop using this secret to decode JWTs.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ExtensionSecretDict) -> None:
        self._data: ExtensionSecretDict = data

    @overload
    def __getitem__(self, key: Literal['content']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['active_at']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['expires_at']) -> str: ...

    def __getitem__(self, key: ExtensionSecretKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ExtensionSecret(content={self.content!r}, "
            f"active_at={self.active_at!r}, "
            f"expires_at={self.expires_at!r})"
        )

    @property
    def content(self) -> str:
        """
        Base64-encoded shared secret.

        Returns
        -------
        str
            Base64-encoded signing key.
        """
        return self._data['content']

    @property
    def active_at(self) -> datetime:
        """
        UTC timestamp when the secret may begin being used to sign a JWT.

        Returns
        -------
        datetime.datetime
            UTC-aware activation timestamp.
        """
        return parse_datetime(self._data['active_at'])

    @property
    def expires_at(self) -> datetime:
        """
        UTC timestamp when you must stop using this secret to decode a JWT.

        Returns
        -------
        datetime.datetime
            UTC-aware expiration timestamp.
        """
        return parse_datetime(self._data['expires_at'])

    def to_dict(self) -> ExtensionSecretDict:
        """
        Return a shallow copy of the underlying extension secret dictionary.

        Returns
        -------
        ExtensionSecretDict
            Copy of the extension secret data.
        """
        return self._data.copy()


class ExtensionSecretSet:
    """
    Collection of shared JWT secrets belonging to a Twitch Extension.

    Methods
    -------
    format_version
        Version number identifying this definition of the secret data.
    secrets
        List of shared secrets.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ExtensionSecretSetDict) -> None:
        self._data: ExtensionSecretSetDict = data

    @overload
    def __getitem__(self, key: Literal['format_version']) -> int: ...

    @overload
    def __getitem__(self, key: Literal['secrets']) -> List[ExtensionSecretDict]: ...

    def __getitem__(self, key: ExtensionSecretSetKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ExtensionSecretSet(format_version={self.format_version!r}, "
            f"secrets={self.secrets!r})"
        )

    @property
    def format_version(self) -> int:
        """
        Version number that identifies this definition of the secret's data.

        Returns
        -------
        int
            Secret format version.
        """
        return self._data['format_version']

    @property
    def secrets(self) -> List[ExtensionSecret]:
        """
        List of shared secrets for the extension.

        Returns
        -------
        List[ExtensionSecret]
            Extension shared secrets.
        """
        return [ExtensionSecret(secret) for secret in self._data['secrets']]

    def to_dict(self) -> ExtensionSecretSetDict:
        """
        Return a shallow copy of the underlying extension secret set dictionary.

        Returns
        -------
        ExtensionSecretSetDict
            Copy of the extension secret set data.
        """
        return self._data.copy()


class ExtensionLiveChannel:
    """
    Live channel streaming with a specified Extension installed or activated.

    Methods
    -------
    broadcaster_id
        ID of the live broadcaster using the extension.
    broadcaster_name
        Broadcaster's display name.
    game_name
        Name of the category or game being streamed.
    game_id
        ID of the category or game being streamed.
    title
        Title of the broadcaster's stream.
    """

    __slots__ = ('_data',)

    def __init__(self, data: ExtensionLiveChannelDict) -> None:
        self._data: ExtensionLiveChannelDict = data

    @overload
    def __getitem__(self, key: Literal['broadcaster_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['broadcaster_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['game_name']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['game_id']) -> str: ...

    @overload
    def __getitem__(self, key: Literal['title']) -> str: ...

    def __getitem__(self, key: ExtensionLiveChannelKey) -> object:
        return self._data[key]

    def __repr__(self) -> str:
        return (
            f"ExtensionLiveChannel(broadcaster_id={self.broadcaster_id!r}, "
            f"broadcaster_name={self.broadcaster_name!r}, "
            f"game_name={self.game_name!r}, "
            f"game_id={self.game_id!r}, "
            f"title={self.title!r})"
        )

    @property
    def broadcaster_id(self) -> str:
        """
        ID of the live broadcaster that has installed or activated the extension.

        Returns
        -------
        str
            Broadcaster user ID.
        """
        return self._data['broadcaster_id']

    @property
    def broadcaster_name(self) -> str:
        """
        Broadcaster's display name.

        Returns
        -------
        str
            Broadcaster display name.
        """
        return self._data['broadcaster_name']

    @property
    def game_name(self) -> str:
        """
        Name of the category or game being streamed.

        Returns
        -------
        str
            Game or category name.
        """
        return self._data['game_name']

    @property
    def game_id(self) -> str:
        """
        ID of the category or game being streamed.

        Returns
        -------
        str
            Game or category ID, or an empty string if unidentifiable.
        """
        return self._data['game_id']

    @property
    def title(self) -> str:
        """
        Title of the broadcaster's stream.

        Returns
        -------
        str
            Stream title, or an empty string if not specified.
        """
        return self._data['title']

    def to_dict(self) -> ExtensionLiveChannelDict:
        """
        Return a shallow copy of the underlying live channel dictionary.

        Returns
        -------
        ExtensionLiveChannelDict
            Copy of the live channel data.
        """
        return self._data.copy()
