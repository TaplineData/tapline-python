"""The Tapline clients.

:class:`TaplineClient` is awaitable and :class:`SyncTaplineClient` blocks.
Async is the unprefixed name because that is how the API is expected to be
called: every endpoint fetches from its upstream site live, so a caller almost
always wants several in flight at once. Each client carries ``account``, for
the key's credit balance, and one namespace per service (``airbnb``,
``bing``, ``birdeye``, ``brave_search``, ``chatgpt``, ``duckduckgo``, ``expedia``, ``facebook``,
``facebook_ad_library``, ``facebook_marketplace``, ``geckoterminal``, ``gemini``, ``gmgn``,
``google_maps``, ``google_news``, ``goplus``, ``imovelweb``, ``indeed``, ``instagram``,
``google_maps``, ``google_trends``, ``goplus``, ``imovelweb``, ``indeed``, ``instagram``,
``linkedin``, ``pinterest``, ``pinterest_v2``, ``ponsfamily``, ``pumpfun``, ``tiktok``,
``twitter``, ``youtube``, ``zillow``, ``zillow_v2``),
``google_maps``, ``goplus``, ``imovelweb``, ``indeed``, ``instagram``, ``linkedin``, ``pexels``,
``pinterest``, ``pinterest_v2``, ``ponsfamily``, ``pumpfun``, ``tiktok``, ``twitter``, ``youtube``,
``google_maps``, ``goplus``, ``imovelweb``, ``indeed``, ``instagram``, ``linkedin``, ``pinterest``,
``pinterest_v2``, ``ponsfamily``, ``pumpfun``, ``tiktok``, ``twitter``, ``unsplash``, ``youtube``,
``zillow``, ``zillow_v2``),
all sharing its API key, connection pool and retry policy.
"""

from __future__ import annotations

import os

import httpx

from ._base_client import AsyncAPIClient, SyncAPIClient
from ._constants import DEFAULT_MAX_RETRIES
from ._types import Headers, NotGiven, Timeout, not_given
from .resources import (
    Account,
    Airbnb,
    Bing,
    Birdeye,
    BraveSearch,
    Chatgpt,
    Duckduckgo,
    Expedia,
    Facebook,
    FacebookAdLibrary,
    FacebookMarketplace,
    Geckoterminal,
    Gemini,
    Gmgn,
    GoogleMaps,
    GoogleNews,
    GoogleTrends,
    Goplus,
    Imovelweb,
    Indeed,
    Instagram,
    Linkedin,
    Pexels,
    Pinterest,
    PinterestV2,
    Ponsfamily,
    Pumpfun,
    SyncAccount,
    SyncAirbnb,
    SyncBing,
    SyncBirdeye,
    SyncBraveSearch,
    SyncChatgpt,
    SyncDuckduckgo,
    SyncExpedia,
    SyncFacebook,
    SyncFacebookAdLibrary,
    SyncFacebookMarketplace,
    SyncGeckoterminal,
    SyncGemini,
    SyncGmgn,
    SyncGoogleMaps,
    SyncGoogleNews,
    SyncGoogleTrends,
    SyncGoplus,
    SyncImovelweb,
    SyncIndeed,
    SyncInstagram,
    SyncLinkedin,
    SyncPexels,
    SyncPinterest,
    SyncPinterestV2,
    SyncPonsfamily,
    SyncPumpfun,
    SyncTiktok,
    SyncTwitter,
    SyncUnsplash,
    SyncYouTube,
    SyncZillow,
    SyncZillowV2,
    Tiktok,
    Twitter,
    Unsplash,
    YouTube,
    Zillow,
    ZillowV2,
)

__all__ = ["SyncTaplineClient", "TaplineClient"]


def _resolve_base_url(base_url: str | httpx.URL | None) -> str | httpx.URL | None:
    """The explicit argument, else ``TAPLINE_BASE_URL``, else ``None`` for the API root."""
    if base_url is not None:
        return base_url
    return os.environ.get("TAPLINE_BASE_URL")


class TaplineClient(AsyncAPIClient):
    """An awaitable client for the Tapline API.

    ::

        from tapline import TaplineClient

        tapline = TaplineClient(api_key=api_key)
        results = await tapline.youtube.search(query="game of thrones")

    The client owns a connection pool, so build one and keep it. Release it
    with ``await tapline.close()``, or scope it to a block::

        async with TaplineClient(api_key=api_key) as tapline:
            comments = await tapline.youtube.comments(video_id=video_id)
    """

    account: Account
    """The account endpoints."""

    airbnb: Airbnb
    """The Airbnb endpoints."""

    bing: Bing
    """The Bing endpoints."""

    birdeye: Birdeye
    """The Birdeye endpoints."""

    brave_search: BraveSearch
    """The Brave Search endpoints."""

    chatgpt: Chatgpt
    """The ChatGPT endpoints."""

    duckduckgo: Duckduckgo
    """The DuckDuckGo endpoints."""

    geckoterminal: Geckoterminal
    """The GeckoTerminal endpoints."""

    gemini: Gemini
    """The Gemini endpoints."""

    expedia: Expedia
    """The Expedia endpoints."""

    facebook: Facebook
    """The Facebook endpoints."""

    facebook_ad_library: FacebookAdLibrary
    """The Facebook Ad Library endpoints."""

    facebook_marketplace: FacebookMarketplace
    """The Facebook Marketplace endpoints."""

    gmgn: Gmgn
    """The GMGN endpoints."""

    google_maps: GoogleMaps
    """The Google Maps endpoints."""

    google_news: GoogleNews
    """The Google News endpoints."""
    google_trends: GoogleTrends
    """The Google Trends endpoints."""

    goplus: Goplus
    """The GoPlus Security endpoints."""

    imovelweb: Imovelweb
    """The imovelweb endpoints."""

    indeed: Indeed
    """The Indeed endpoints."""

    instagram: Instagram
    """The Instagram endpoints."""

    linkedin: Linkedin
    """The LinkedIn endpoints."""

    pexels: Pexels
    """The Pexels endpoints."""

    pinterest: Pinterest
    """The Pinterest endpoints."""

    pinterest_v2: PinterestV2
    """The Pinterest v2 endpoints."""

    ponsfamily: Ponsfamily
    """The Pons Family endpoints."""

    pumpfun: Pumpfun
    """The pump.fun endpoints."""

    tiktok: Tiktok
    """The TikTok endpoints."""

    twitter: Twitter
    """The Twitter (X) endpoints."""

    unsplash: Unsplash
    """The Unsplash endpoints."""

    youtube: YouTube
    """The YouTube endpoints."""

    zillow: Zillow
    """The Zillow v1 endpoints. Deprecated: use ``zillow_v2``."""

    zillow_v2: ZillowV2
    """The Zillow v2 endpoints."""

    def __init__(
        self,
        *,
        api_key: str | None = None,
        base_url: str | httpx.URL | None = None,
        timeout: float | Timeout | NotGiven | None = not_given,
        max_retries: int = DEFAULT_MAX_RETRIES,
        default_headers: Headers | None = None,
        http_client: httpx.AsyncClient | None = None,
    ) -> None:
        """Construct an awaitable Tapline client.

        Args:
            api_key: Your API key. Read from the ``TAPLINE_API_KEY``
                environment variable when omitted.
            base_url: Overrides the API root, for pointing the client at a
                proxy or a local server. A path prefix is kept and every request
                is mounted under it; a query string is refused, because each
                request writes its own. Read from the ``TAPLINE_BASE_URL``
                environment variable when omitted.
            timeout: Applies to every request that does not override it.
                Defaults to 60 seconds, 10 of them for connecting; ``None``
                waits indefinitely.
            max_retries: How many times a request may be retried after a
                connection failure, a 429, or a 5xx. Pass 0 to disable retries.
            default_headers: Headers to add to every request. They override the
                library's own where the names collide.
            http_client: An ``httpx.AsyncClient`` to send through, for custom
                proxies, transports, or connection limits. Closing this client
                closes it.

        Raises:
            MissingAPIKeyError: No key was passed and ``TAPLINE_API_KEY`` is
                unset.
            ValueError: ``base_url`` is not a URL or carries a query string, or
                ``max_retries`` is negative.
        """
        super().__init__(
            api_key=api_key,
            base_url=_resolve_base_url(base_url),
            timeout=timeout,
            max_retries=max_retries,
            default_headers=default_headers,
            http_client=http_client,
        )
        self.account = Account(self)
        self.airbnb = Airbnb(self)
        self.bing = Bing(self)
        self.birdeye = Birdeye(self)
        self.brave_search = BraveSearch(self)
        self.chatgpt = Chatgpt(self)
        self.duckduckgo = Duckduckgo(self)
        self.geckoterminal = Geckoterminal(self)
        self.gemini = Gemini(self)
        self.expedia = Expedia(self)
        self.facebook = Facebook(self)
        self.facebook_ad_library = FacebookAdLibrary(self)
        self.facebook_marketplace = FacebookMarketplace(self)
        self.gmgn = Gmgn(self)
        self.google_maps = GoogleMaps(self)
        self.google_news = GoogleNews(self)
        self.google_trends = GoogleTrends(self)
        self.goplus = Goplus(self)
        self.imovelweb = Imovelweb(self)
        self.indeed = Indeed(self)
        self.instagram = Instagram(self)
        self.linkedin = Linkedin(self)
        self.pexels = Pexels(self)
        self.pinterest = Pinterest(self)
        self.pinterest_v2 = PinterestV2(self)
        self.ponsfamily = Ponsfamily(self)
        self.pumpfun = Pumpfun(self)
        self.tiktok = Tiktok(self)
        self.twitter = Twitter(self)
        self.unsplash = Unsplash(self)
        self.youtube = YouTube(self)
        self.zillow = Zillow(self)
        self.zillow_v2 = ZillowV2(self)


class SyncTaplineClient(SyncAPIClient):
    """A blocking client for the Tapline API.

    ::

        from tapline import SyncTaplineClient

        tapline = SyncTaplineClient(api_key=api_key)
        results = tapline.youtube.search(query="game of thrones")

    The client owns a connection pool, so build one and keep it. Release it
    with ``tapline.close()``, or scope it to a block::

        with SyncTaplineClient(api_key=api_key) as tapline:
            comments = tapline.youtube.comments(video_id=video_id)
    """

    account: SyncAccount
    """The account endpoints."""

    airbnb: SyncAirbnb
    """The Airbnb endpoints."""

    bing: SyncBing
    """The Bing endpoints."""

    birdeye: SyncBirdeye
    """The Birdeye endpoints."""

    brave_search: SyncBraveSearch
    """The Brave Search endpoints."""

    chatgpt: SyncChatgpt
    """The ChatGPT endpoints."""

    duckduckgo: SyncDuckduckgo
    """The DuckDuckGo endpoints."""

    geckoterminal: SyncGeckoterminal
    """The GeckoTerminal endpoints."""

    gemini: SyncGemini
    """The Gemini endpoints."""

    expedia: SyncExpedia
    """The Expedia endpoints."""

    facebook: SyncFacebook
    """The Facebook endpoints."""

    facebook_ad_library: SyncFacebookAdLibrary
    """The Facebook Ad Library endpoints."""

    facebook_marketplace: SyncFacebookMarketplace
    """The Facebook Marketplace endpoints."""

    gmgn: SyncGmgn
    """The GMGN endpoints."""

    google_maps: SyncGoogleMaps
    """The Google Maps endpoints."""

    google_news: SyncGoogleNews
    """The Google News endpoints."""
    google_trends: SyncGoogleTrends
    """The Google Trends endpoints."""

    goplus: SyncGoplus
    """The GoPlus Security endpoints."""

    imovelweb: SyncImovelweb
    """The imovelweb endpoints."""

    indeed: SyncIndeed
    """The Indeed endpoints."""

    instagram: SyncInstagram
    """The Instagram endpoints."""

    linkedin: SyncLinkedin
    """The LinkedIn endpoints."""

    pexels: SyncPexels
    """The Pexels endpoints."""

    pinterest: SyncPinterest
    """The Pinterest endpoints."""

    pinterest_v2: SyncPinterestV2
    """The Pinterest v2 endpoints."""

    ponsfamily: SyncPonsfamily
    """The Pons Family endpoints."""

    pumpfun: SyncPumpfun
    """The pump.fun endpoints."""

    tiktok: SyncTiktok
    """The TikTok endpoints."""

    twitter: SyncTwitter
    """The Twitter (X) endpoints."""

    unsplash: SyncUnsplash
    """The Unsplash endpoints."""

    youtube: SyncYouTube
    """The YouTube endpoints."""

    zillow: SyncZillow
    """The Zillow v1 endpoints. Deprecated: use ``zillow_v2``."""

    zillow_v2: SyncZillowV2
    """The Zillow v2 endpoints."""

    def __init__(
        self,
        *,
        api_key: str | None = None,
        base_url: str | httpx.URL | None = None,
        timeout: float | Timeout | NotGiven | None = not_given,
        max_retries: int = DEFAULT_MAX_RETRIES,
        default_headers: Headers | None = None,
        http_client: httpx.Client | None = None,
    ) -> None:
        """Construct a blocking Tapline client.

        Args:
            api_key: Your API key. Read from the ``TAPLINE_API_KEY``
                environment variable when omitted.
            base_url: Overrides the API root, for pointing the client at a
                proxy or a local server. A path prefix is kept and every request
                is mounted under it; a query string is refused, because each
                request writes its own. Read from the ``TAPLINE_BASE_URL``
                environment variable when omitted.
            timeout: Applies to every request that does not override it.
                Defaults to 60 seconds, 10 of them for connecting; ``None``
                waits indefinitely.
            max_retries: How many times a request may be retried after a
                connection failure, a 429, or a 5xx. Pass 0 to disable retries.
            default_headers: Headers to add to every request. They override the
                library's own where the names collide.
            http_client: An ``httpx.Client`` to send through, for custom
                proxies, transports, or connection limits. Closing this client
                closes it.

        Raises:
            MissingAPIKeyError: No key was passed and ``TAPLINE_API_KEY`` is
                unset.
            ValueError: ``base_url`` is not a URL or carries a query string, or
                ``max_retries`` is negative.
        """
        super().__init__(
            api_key=api_key,
            base_url=_resolve_base_url(base_url),
            timeout=timeout,
            max_retries=max_retries,
            default_headers=default_headers,
            http_client=http_client,
        )
        self.account = SyncAccount(self)
        self.airbnb = SyncAirbnb(self)
        self.bing = SyncBing(self)
        self.birdeye = SyncBirdeye(self)
        self.brave_search = SyncBraveSearch(self)
        self.chatgpt = SyncChatgpt(self)
        self.duckduckgo = SyncDuckduckgo(self)
        self.geckoterminal = SyncGeckoterminal(self)
        self.gemini = SyncGemini(self)
        self.expedia = SyncExpedia(self)
        self.facebook = SyncFacebook(self)
        self.facebook_ad_library = SyncFacebookAdLibrary(self)
        self.facebook_marketplace = SyncFacebookMarketplace(self)
        self.gmgn = SyncGmgn(self)
        self.google_maps = SyncGoogleMaps(self)
        self.google_news = SyncGoogleNews(self)
        self.google_trends = SyncGoogleTrends(self)
        self.goplus = SyncGoplus(self)
        self.imovelweb = SyncImovelweb(self)
        self.indeed = SyncIndeed(self)
        self.instagram = SyncInstagram(self)
        self.linkedin = SyncLinkedin(self)
        self.pexels = SyncPexels(self)
        self.pinterest = SyncPinterest(self)
        self.pinterest_v2 = SyncPinterestV2(self)
        self.ponsfamily = SyncPonsfamily(self)
        self.pumpfun = SyncPumpfun(self)
        self.tiktok = SyncTiktok(self)
        self.twitter = SyncTwitter(self)
        self.unsplash = SyncUnsplash(self)
        self.youtube = SyncYouTube(self)
        self.zillow = SyncZillow(self)
        self.zillow_v2 = SyncZillowV2(self)
