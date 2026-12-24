"""The API namespaces hanging off a client, one module per product."""

from __future__ import annotations

from .account import Account, SyncAccount
from .airbnb import Airbnb, SyncAirbnb
from .bing import Bing, SyncBing
from .birdeye import Birdeye, SyncBirdeye
from .brave_search import BraveSearch, SyncBraveSearch
from .chatgpt import Chatgpt, SyncChatgpt
from .duckduckgo import Duckduckgo, SyncDuckduckgo
from .expedia import Expedia, SyncExpedia
from .facebook import Facebook, SyncFacebook
from .facebook_ad_library import FacebookAdLibrary, SyncFacebookAdLibrary
from .facebook_marketplace import FacebookMarketplace, SyncFacebookMarketplace
from .geckoterminal import Geckoterminal, SyncGeckoterminal
from .gemini import Gemini, SyncGemini
from .gmgn import Gmgn, SyncGmgn
from .google_maps import GoogleMaps, SyncGoogleMaps
from .google_news import GoogleNews, SyncGoogleNews
from .google_trends import GoogleTrends, SyncGoogleTrends
from .goplus import Goplus, SyncGoplus
from .imovelweb import Imovelweb, SyncImovelweb
from .indeed import Indeed, SyncIndeed
from .instagram import Instagram, SyncInstagram
from .linkedin import Linkedin, SyncLinkedin
from .pexels import Pexels, SyncPexels
from .pinterest import Pinterest, SyncPinterest
from .pinterest_v2 import PinterestV2, SyncPinterestV2
from .ponsfamily import Ponsfamily, SyncPonsfamily
from .pumpfun import Pumpfun, SyncPumpfun
from .tiktok import SyncTiktok, Tiktok
from .twitter import SyncTwitter, Twitter
from .unsplash import SyncUnsplash, Unsplash
from .youtube import SyncYouTube, YouTube
from .zillow import SyncZillow, Zillow
from .zillow_v2 import SyncZillowV2, ZillowV2

__all__ = [
    "Account",
    "Airbnb",
    "Bing",
    "Birdeye",
    "BraveSearch",
    "Chatgpt",
    "Duckduckgo",
    "Expedia",
    "Facebook",
    "FacebookAdLibrary",
    "FacebookMarketplace",
    "Geckoterminal",
    "Gemini",
    "Gmgn",
    "GoogleMaps",
    "GoogleNews",
    "GoogleTrends",
    "Goplus",
    "Imovelweb",
    "Indeed",
    "Instagram",
    "Linkedin",
    "Pexels",
    "Pinterest",
    "PinterestV2",
    "Ponsfamily",
    "Pumpfun",
    "SyncAccount",
    "SyncAirbnb",
    "SyncBing",
    "SyncBirdeye",
    "SyncBraveSearch",
    "SyncChatgpt",
    "SyncDuckduckgo",
    "SyncExpedia",
    "SyncFacebook",
    "SyncFacebookAdLibrary",
    "SyncFacebookMarketplace",
    "SyncGeckoterminal",
    "SyncGemini",
    "SyncGmgn",
    "SyncGoogleMaps",
    "SyncGoogleNews",
    "SyncGoogleTrends",
    "SyncGoplus",
    "SyncImovelweb",
    "SyncIndeed",
    "SyncInstagram",
    "SyncLinkedin",
    "SyncPexels",
    "SyncPinterest",
    "SyncPinterestV2",
    "SyncPonsfamily",
    "SyncPumpfun",
    "SyncTiktok",
    "SyncTwitter",
    "SyncUnsplash",
    "SyncYouTube",
    "SyncZillow",
    "SyncZillowV2",
    "Tiktok",
    "Twitter",
    "Unsplash",
    "YouTube",
    "Zillow",
    "ZillowV2",
]
