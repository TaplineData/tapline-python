# tapline

Use `tapline` to collect live data from YouTube, Airbnb, GMGN, GeckoTerminal, GoPlus Security, Pons Family, Twitter (X), Pinterest, Pinterest v2, Instagram, Pump.fun, TikTok, Birdeye, LinkedIn, imovelweb, Zillow, Zillow v2, Expedia, Brave Search, Bing, Indeed, Facebook Ad Library, Facebook Marketplace, Facebook, Google Maps, Google News, Google Trends, DuckDuckGo, Gemini, and ChatGPT in Python., ChatGPT, and Pexels in Python., and Unsplash in Python.

[![PyPI](https://img.shields.io/pypi/v/tapline)](https://pypi.org/project/tapline/)
[![Python](https://img.shields.io/pypi/pyversions/tapline)](https://pypi.org/project/tapline/)
[![License](https://img.shields.io/pypi/l/tapline)](https://github.com/TaplineData/tapline-python/blob/main/LICENSE)

## What you can do

| Service | Use it to | Full guide |
| --- | --- | --- |
| YouTube | Get transcripts, search videos, read video and channel details, list playlists, collect comments, inspect formats, and read replay heatmaps | [YouTube guide](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/youtube/README.md) |
| Airbnb | Find locations and listings, check prices and availability, and read listing details and reviews | [Airbnb guide](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/airbnb/README.md) |
| GMGN | Find tokens, check security and market data, inspect holders and traders, and analyze wallets | [GMGN guide](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/gmgn/README.md) |
| GeckoTerminal | Find pools, read candlesticks and swaps, inspect holders and traders, and follow market trends | [GeckoTerminal guide](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/geckoterminal/README.md) |
| GoPlus Security | Check EVM and Tron tokens and Solana mints for honeypots, taxes, owner and mint powers, holders, and liquidity | [GoPlus guide](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/goplus/README.md) |
| Pons Family | Browse and search launches, read token markets, trades and holders, follow wallets and creator fees, and read the memestock forum | [Pons Family guide](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/ponsfamily/README.md) |
| Pump.fun | Read coins, trades, holders, wallets, profiles, callouts, fees, leaderboards, competitions, perps, predictions and card packs | [Pump.fun guide](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/pumpfun/README.md) |
| Twitter (X) | Read public X profiles by handle or id, an account's newest posts, single posts with media and quotes, and X Communities with their top posts | [Twitter guide](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/twitter/README.md) |
| Pinterest | Search pins, read one pin with every image size, its video and idea-pin pages, list a user's boards, and read the pins on a board | [Pinterest guide](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/pinterest/README.md) |
| Pinterest v2 | Search pins, read a pin, list a user's boards and read a board, with one normalized pin, board and user shape across all four | [Pinterest v2 guide](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/pinterest_v2/README.md) |
| Instagram | Read profiles, posts, reels, comments, highlights, audio pages, popular topics, embeds, and post counts, and search accounts, reels and posts by keyword | [Instagram guide](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/instagram/README.md) |
| TikTok | Read profiles and videos, comments and replies, followers, sounds, hashtags, captions, collections, account search, suggestions, and regional trending feeds | [TikTok guide](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/tiktok/README.md) |
| Birdeye | Read token overviews, security checks, trades, candles, pools, trending tokens and launchpad listings on Solana and seven EVM chains, plus trader leaderboards and wallet PnL | [Birdeye guide](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/birdeye/README.md) |
| LinkedIn | Read public member profiles, company, school and showcase pages with their posts, posts and Pulse articles with video transcripts, job search and postings, and search people, posts and Ad Library ads | [LinkedIn guide](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/linkedin/README.md) |
| imovelweb | Search Brazilian homes and commercial property for sale, rent, short stays, auction and new developments, map a search, read full listings, and get each agency's phone numbers and ratings | [imovelweb guide](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/imovelweb/README.md) |
| Zillow (v1, deprecated) | Search homes for sale, for rent or recently sold, read a property, its price and tax records with schools and agents, its value history and comparables, and look up locations | [Zillow guide](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/zillow/README.md) |
| Zillow v2 | Search homes for sale, for rent or recently sold by place, map box, polygon, radius, MLS number, search URL or plain-language prompt; list the homes that changed status each day; read a property by zpid, address or URL, or up to 25 by zpid, with its price and tax records, value history, comparables, similar and nearby homes, monthly payment, walk scores and rent estimate; estimate the home at a map point; read buildings by lot id or address, agents and lenders with their reviews; read home values, rent trends and mortgage rates; look up locations and addresses; and read region boundaries | [Zillow v2 guide](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/zillow_v2/README.md) |
| Expedia | Search hotels and vacation homes, read hotel details, reviews and price calendars, price every room and rate plan, find things to do, and search flights with their fares and a fare calendar | [Expedia guide](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/expedia/README.md) |
| Brave Search | Search the web, news, videos and images, get Brave's AI answers with their sources, find places, get driving and transit directions, and read sports standings, games and box scores | [Brave Search guide](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/brave_search/README.md) |
| Bing | Search the web, images, videos, news and products, ask Copilot with its sources, read places and products with their reviews, and search hotel rates and flight fares | [Bing guide](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/bing/README.md) |
| Indeed | Search job postings with pay, attributes and apply details on 62 country sites, read companies with their ratings and jobs, look up reported pay, and get search suggestions | [Indeed guide](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/indeed/README.md) |
| Facebook Ad Library | Search the Ad Library by keyword or advertiser, read ads with their versions and who paid for them, look up advertisers and their audiences, and read the political and issue ads report | [Facebook Ad Library guide](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/facebook_ad_library/README.md) |
| Facebook Marketplace | Find Marketplace locations, search and browse listings around a point, read a listing with its seller, photos and videos, and map rentals | [Facebook Marketplace guide](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/facebook_marketplace/README.md) |
| Facebook | Turn facebook.com URLs into ids, read pages and profiles, posts, photos, videos, reels and comments, search videos and events, and read public groups | [Facebook guide](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/facebook/README.md) |
| Google Maps | Search places, read a place with its reviews, photos, owner posts and popular times, get directions and search suggestions, find the address at a point, and read contributors, shared lists, Street View panoramas, area traffic and weather | [Google Maps guide](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/google_maps/README.md) |
| Google News | Search news articles, and read the headlines, topics, full-coverage stories and publisher feeds of any of 90 editions | [Google News guide](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/google_news/README.md) |
| Google Trends | Track search interest over time and by place, find related queries, and list what is trending now with the news behind it | [Google Trends guide](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/google_trends/README.md) |
| DuckDuckGo | Search the web, images, videos, news, shopping and places, get instant and AI answers, search Hacker News, and look up weather, currency and crypto rates, stocks and translations | [DuckDuckGo guide](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/duckduckgo/README.md) |
| ChatGPT | Ask ChatGPT a question from one of 34 countries and get its answer in markdown with the sources it cites | [ChatGPT guide](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/chatgpt/README.md) |
| Unsplash | Search Unsplash photos, illustrations, collections and users, and read photos, profiles, collections, topics and their view and download statistics | [Unsplash guide](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/unsplash/README.md) |
| Gemini | Ask Gemini a question from one of 34 countries and get its answer in markdown with the sources it cites | [Gemini guide](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/gemini/README.md) |
| Pexels | Search Pexels photos by text, with orientation, colour, people, date and size filters | [Pexels guide](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/pexels/README.md) |

One API key and credit balance work across every service above.

## Get started

[Create a Tapline account](https://tapline.sh/sign-up?utm_source=python_client&utm_medium=referral&utm_campaign=developer_acquisition&utm_content=main_readme) and create an API key on the [API keys page](https://tapline.sh/dashboard?tab=api-keys&utm_source=python_client&utm_medium=referral&utm_campaign=developer_acquisition&utm_content=main_readme).

Install the package and save your key in `TAPLINE_API_KEY`:

```sh
pip install tapline
export TAPLINE_API_KEY="your-api-key"
```

Pass a key from your environment or secret manager as `api_key=` when you create either the blocking or async client:

```python
import os

from tapline import SyncTaplineClient, TaplineClient

api_key = os.environ["TAPLINE_API_KEY"]
sync_tapline = SyncTaplineClient(api_key=api_key)
async_tapline = TaplineClient(api_key=api_key)
```

If you omit `api_key`, both clients read `TAPLINE_API_KEY`. Python 3.10 or newer is required.

## Get a transcript

```python
import os

from tapline import SyncTaplineClient

with SyncTaplineClient(api_key=os.environ["TAPLINE_API_KEY"]) as tapline:
    subtitles = tapline.youtube.subtitles(
        "https://www.youtube.com/watch?v=jNQXAC9IVRw",
        language="en",
        subtitle_format="txt",
    )

print(subtitles.transcript)
```

See the [YouTube guide](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/youtube/README.md) for search, metadata, channels, playlists, comments, formats, and replay heatmaps.

## Search Airbnb listings

```python
from tapline import SyncTaplineClient

with SyncTaplineClient() as tapline:
    places = tapline.airbnb.search_locations(query="London")
    place_id = places.suggestions[0].place_id
    if place_id is None:
        raise RuntimeError("Airbnb returned a location without a place_id")
    results = tapline.airbnb.search(
        place_id=place_id,
        adults=2,
    )

for listing in results.listings:
    print(listing.room_id, listing.name)
```

Listing IDs can stop resolving when a host removes a property. See the [Airbnb guide](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/airbnb/README.md) for prices, availability, details, reviews, and search filters.

## Search GMGN token data

```python
from tapline import SyncTaplineClient

with SyncTaplineClient() as tapline:
    results = tapline.gmgn.search("sol", q="bonk")

for token in results.data.coins[:5]:
    print(token.symbol, token.address)
```

See the [GMGN guide](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/gmgn/README.md) for discovery, rankings, security, candles, holders, traders, liquidity, and wallet analytics.

## Discover GeckoTerminal pools

```python
from tapline import SyncTaplineClient

with SyncTaplineClient() as tapline:
    pools = tapline.geckoterminal.network_latest_pools("solana")

for pool in pools.data[:5]:
    print(pool.attributes.address, pool.attributes.name)
```

See the [GeckoTerminal guide](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/geckoterminal/README.md) for pool, token, trend, and developer history data.

## Check token security with GoPlus

```python
from tapline import SyncTaplineClient

address = "0x6982508145454ce325ddbe47a25d4ec3d2311933"

with SyncTaplineClient() as tapline:
    security = tapline.goplus.get_evm_token_security("1", address)

token = (security.result or {}).get(address)
if token is None:
    print("GoPlus has no token at this address on this chain")
else:
    print(token.token_symbol, token.is_honeypot, token.buy_tax, token.sell_tax)
```

The first argument, `chain_id`, takes any of the 43 EVM chains GoPlus supports, such as `"56"` for BNB Chain or `"42161"` for Arbitrum. `result` is empty when GoPlus has no token at that address on that chain. Each call costs 3 credits, even one that comes back empty. `""` means GoPlus does not know a value, so do not read it as zero. See the [GoPlus guide](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/goplus/README.md) for Solana mints, Tron tokens, and how to read the response.

## Browse Pons Family launches

```python
from tapline import SyncTaplineClient

with SyncTaplineClient() as tapline:
    board = tapline.ponsfamily.list_launches(sort="volume", page_size=5)

active = board.active.items if board.active else None
for launch in active or []:
    print(launch.symbol, launch.token, launch.marketCapUsd)
```

See the [Pons Family guide](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/ponsfamily/README.md) for token markets, charts, holders, wallets, creator fees, and the memestock forum.

## Go beyond the free tier

Your free account starts with 100 credits and can use every live endpoint. When you need more credits or higher rate limits, choose a paid plan under [Billing](https://tapline.sh/dashboard?tab=billing&utm_source=python_client&utm_medium=referral&utm_campaign=developer_acquisition&utm_content=main_readme). Your API key and code stay the same.

`sync_tapline.account.get_account_credits()` returns the key's credit balance and costs no credits.

## Async client

Every service method has the same name and arguments on `TaplineClient`; only the call becomes awaitable.

```python
import asyncio

from tapline import TaplineClient


async def main() -> None:
    async with TaplineClient() as tapline:
        metadata = await tapline.youtube.metadata("dQw4w9WgXcQ")
        print(metadata.title)


asyncio.run(main())
```

## Read responses

Responses support nested attribute access, such as `response.data.coins`, without runtime schema validation. Missing required fields read as `None`. Unexpected values and new fields are preserved, so type hints describe the expected response, not a guarantee about the data returned. If an object or list has an unexpected JSON shape, that value is returned unchanged.

Use `model_fields_set` to see which fields the server sent. `response.model_dump(mode="json", by_alias=True, exclude_unset=True)` returns the response exactly as the server sent it, including values that differ from their annotations, and `model_dump_json` does the same as text. Neither emits a serializer warning for such values. Explicit calls to a model's `model_validate()` still validate data when you choose to do so; they raise `pydantic.ValidationError` when the data does not match.

## Handle errors

Failed requests raise an `APIStatusError`. Use its status, error code, and request ID to decide what to do or to contact support.

```python
from tapline import APIStatusError, SyncTaplineClient

try:
    with SyncTaplineClient() as tapline:
        tapline.youtube.metadata("not-a-video")
except APIStatusError as error:
    print(error.status_code, error.code, error.request_id)
```

Authentication, credit, rate-limit, timeout, and connection failures also have their own exception classes. The client retries temporary network and server failures.

A successful response with an invalid or empty JSON body raises `APIResponseValidationError`. Schema differences do not raise this error.

## Full API reference

Use the [Tapline API reference](https://tapline.sh/docs?utm_source=python_client&utm_medium=referral&utm_campaign=developer_acquisition&utm_content=main_readme) to check inputs, response fields, and the credit cost of each call.

- [YouTube](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/youtube/README.md)
- [Airbnb](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/airbnb/README.md)
- [GMGN](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/gmgn/README.md)
- [GeckoTerminal](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/geckoterminal/README.md)
- [GoPlus Security](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/goplus/README.md)
- [Pons Family](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/ponsfamily/README.md)
- [Pump.fun](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/pumpfun/README.md)
- [Twitter (X)](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/twitter/README.md)
- [Pinterest](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/pinterest/README.md)
- [Pinterest v2](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/pinterest_v2/README.md)
- [Instagram](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/instagram/README.md)
- [TikTok](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/tiktok/README.md)
- [Birdeye](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/birdeye/README.md)
- [LinkedIn](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/linkedin/README.md)
- [imovelweb](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/imovelweb/README.md)
- [Zillow](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/zillow/README.md)
- [Zillow v2](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/zillow_v2/README.md)
- [Expedia](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/expedia/README.md)
- [Brave Search](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/brave_search/README.md)
- [Bing](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/bing/README.md)
- [Indeed](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/indeed/README.md)
- [Facebook Ad Library](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/facebook_ad_library/README.md)
- [Facebook Marketplace](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/facebook_marketplace/README.md)
- [Facebook](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/facebook/README.md)
- [Google Maps](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/google_maps/README.md)
- [Google News](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/google_news/README.md)
- [Google Trends](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/google_trends/README.md)
- [DuckDuckGo](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/duckduckgo/README.md)
- [Gemini](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/gemini/README.md)
- [ChatGPT](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/chatgpt/README.md)
- [Pexels](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/pexels/README.md)
- [Unsplash](https://github.com/TaplineData/tapline-python/blob/main/src/tapline/unsplash/README.md)

## License

MIT
