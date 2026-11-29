# DuckDuckGo with the Tapline Python SDK

Use the DuckDuckGo client to read duckduckgo.com: web, image, video, news, shopping and place search, instant and AI answers, and the lookups DuckDuckGo shows beside its results, from weather and stock quotes to dictionary entries, sports scores and package registries.

[Package guide](../../../README.md) · [DuckDuckGo API reference](https://tapline.sh/docs?utm_source=python_client&utm_medium=referral&utm_campaign=developer_acquisition&utm_content=duckduckgo_readme#/duckduckgo)

## Get started

[Create a Tapline account](https://tapline.sh/sign-up?utm_source=python_client&utm_medium=referral&utm_campaign=developer_acquisition&utm_content=duckduckgo_readme) and create an API key on the [API keys page](https://tapline.sh/dashboard?tab=api-keys&utm_source=python_client&utm_medium=referral&utm_campaign=developer_acquisition&utm_content=duckduckgo_readme).

Install the package and save your key in `TAPLINE_API_KEY`:

```sh
pip install tapline
export TAPLINE_API_KEY="your-api-key"
```

```python
import os

from tapline import SyncTaplineClient

tapline = SyncTaplineClient(api_key=os.environ["TAPLINE_API_KEY"])
```

The async `TaplineClient` accepts the same `api_key=` argument. If you omit it, both clients read `TAPLINE_API_KEY`.

## What you can do

Paged methods cost their credits per page.

### Search

| Method | What it does | Inputs | Credits |
| --- | --- | --- | --- |
| `search` | Search the web | `query`, optional `region`, `safe_search`, `freshness`, `date_from`, `date_to`, `cursor` | 2 |
| `search_images` | Search images, up to 100 per page | `query`, optional `region`, `safe_search`, `freshness`, `size`, `color`, `type`, `layout`, `license`, `cursor` | 2 |
| `search_videos` | Search videos, up to 60 per page | `query`, optional `region`, `safe_search`, `freshness`, `duration`, `cursor` | 1 |
| `search_news` | Search news articles, up to 30 per page | `query`, optional `region`, `safe_search`, `freshness`, `source`, `cursor` | 1 |
| `search_shopping` | Search products on sale | `query`, optional `cursor` | 2 |
| `search_places` | Search places and businesses around a point or inside a map box | `query`, optional `latitude`, `longitude`, `bbox_top_left`, `bbox_bottom_right`, `strict_bbox` | 1 |
| `list_suggestions` | Suggest search completions for partial text | `query`, optional `region` | 1 |
| `get_instant_answer` | Look up the instant answer for a query | `query`, optional `skip_disambiguation` | 1 |
| `get_ai_answer` | Get the AI-written answer to a question | `query` | 1 |

### Weather, time, money and travel

| Method | What it does | Inputs | Credits |
| --- | --- | --- | --- |
| `get_weather` | Get the weather and forecast for a place or a point | optional `place`, `latitude`, `longitude` | 3 |
| `get_time` | Get the local time at places matching a name | `place` | 1 |
| `convert_currency` | Convert an amount between two currencies at the mid-market rate | `from_`, `to`, optional `amount` | 1 |
| `convert_crypto` | Convert an amount of a cryptocurrency into another coin or currency | `from_`, optional `to`, `amount` | 1 |
| `get_stock_quote` | Get a stock's latest price and day range | `symbol` | 1 |
| `get_stock_intraday` | Get a stock's minute-by-minute prices for the latest session | `symbol` | 1 |
| `get_stock_fundamentals` | Get a stock's market cap and average daily volume | `symbol` | 1 |
| `get_holiday` | Get the dates of a public holiday in a country for a year | `country`, `holiday`, optional `year` | 1 |
| `get_flight_status` | Get a flight's status on a day | `airline`, `flight_number`, optional `arrival_date`, `hour` | 1 |
| `get_tfl_line_status` | Get the status of a London transport line | `line` | 1 |
| `reverse_geocode` | Find the address and area at a point | `latitude`, `longitude` | 1 |
| `translate` | Translate text into another language, detecting the source language when `from` is omitted | `text`, `to`, optional `from_` | 1 |

### Words

| Method | What it does | Inputs | Credits |
| --- | --- | --- | --- |
| `get_definitions` | Get dictionary definitions of an English word | `word` | 1 |
| `get_pronunciations` | Get pronunciations of an English word | `word` | 1 |
| `get_pronunciation_audio` | Get recordings of an English word's pronunciation | `word` | 1 |
| `get_thesaurus` | Get synonyms, antonyms and related words of a word | `word` | 1 |
| `get_rhymes` | Get words that rhyme with a word | `word` | 1 |
| `list_random_words` | Get random English words of one part of speech | optional `part_of_speech`, `count` | 1 |
| `get_word_of_the_day` | Get today's word of the day |  | 1 |

### Web and developer tools

| Method | What it does | Inputs | Credits |
| --- | --- | --- | --- |
| `expand_url` | Resolve a short URL to the address it points to | `url` | 1 |
| `get_link_preview` | Get a web page's link preview | `url` | 1 |
| `get_whois` | Get a domain's WHOIS record | `domain` | 1 |
| `list_tor_relays` | List Tor relays and bridges at an IP address | `ip` | 1 |
| `list_opennic_servers` | List OpenNIC DNS servers nearest a point in a country | `country`, `latitude`, `longitude` | 1 |
| `list_bangs` | List every !bang shortcut |  | 9 |
| `get_caniuse_feature` | Get browser support for a web feature by its caniuse.com slug | `feature` | 8 |
| `get_syntax_concepts` | Get syntax notes for a programming language | `language` | 1 |
| `get_hex_package` | Get an Elixir package from Hex | `package` | 1 |
| `search_packagist` | Search PHP packages on Packagist | `query` | 1 |
| `search_rubygems` | Search Ruby gems | `query` | 1 |
| `get_launchpad_bug` | Get a Launchpad bug report | `bug_id` | 1 |
| `search_launchpad_projects` | Search Launchpad projects | `query` | 1 |
| `get_travis_status` | Get Travis CI's service status |  | 1 |
| `get_keybase_user` | Get a Keybase user's profile | `username` | 1 |
| `search_hacker_news` | Search Hacker News stories | `query` | 1 |
| `search_product_hunt` | Search Product Hunt launches | `query` | 1 |

### Sports

| Method | What it does | Inputs | Credits |
| --- | --- | --- | --- |
| `list_sports_games` | List recent and upcoming games of a league | `league` | 1 |
| `get_sports_standings` | Get a league's standings table | `league` | 1 |
| `list_sports_matches` | List recent and upcoming tennis, cricket or rugby matches | `sport` | 3 |
| `list_sports_races` | List Formula 1 or NASCAR races | `series` | 2 |
| `list_golf_tournaments` | List PGA Tour tournaments |  | 2 |
| `get_olympic_medals` | Get the Olympic medal table of the latest Games |  | 1 |

### Film, TV and other reference

| Method | What it does | Inputs | Credits |
| --- | --- | --- | --- |
| `get_title` | Get a film or TV title by IMDb id | `imdb_id`, optional `country` | 1 |
| `get_latest_episode` | Get a TV show and its latest aired episode | `show` | 1 |
| `get_xkcd_comic` | Get an xkcd comic by number | `number` | 1 |
| `search_recipes` | Search recipes | `query` | 2 |
| `list_new_internationalist_issues` | List New Internationalist magazine issues |  | 3 |
| `list_near_earth_objects` | List asteroids passing near Earth this week |  | 1 |

## Search the web and page through results

```python
for page in tapline.duckduckgo.pages(
    lambda cursor: tapline.duckduckgo.search(
        query="breaking bad", region="uk-en", freshness="past_month", cursor=cursor
    )
):
    for result in page.results:
        print(result.title, result.url, result.domain)
```

Each page costs its credits, so break out of the walk once you have enough. On the async `TaplineClient`, drive the same walk with `async for`.

Send the same query and filters with every page. A cursor is bound to the query it came from, and one sent with another query answers an uncharged 400 `invalid_cursor`. `pagination.completion` is `exhausted` on the last page.

Web search takes `-term` to exclude a word. DuckDuckGo answers quoted phrases and operators such as `site:`, `intitle:` and `filetype:` with a challenge, so the API refuses them with an uncharged 422 before calling DuckDuckGo.

Images page by 100, videos by 60 and news by 30, up to an offset of 1,000. The last page before that cap ends with `pagination.completion` set to `depth_limit`.

## Search news

```python
news = tapline.duckduckgo.search_news(query="tesla", source="you", freshness="past_week")
for article in news.results:
    print(article.title, article.source, article.date)
```

`freshness` works only with `source="you"`. DuckDuckGo's default Bing news source returns no articles for any freshness, so the API answers that combination with an uncharged 422.

## Find places

```python
places = tapline.duckduckgo.search_places(query="coffee shops", latitude=40.7128, longitude=-74.006)
for place in places.results:
    print(place.name, place.address, place.rating)

boxed = tapline.duckduckgo.search_places(
    query="coffee shops",
    bbox_top_left="40.80,-74.02",
    bbox_bottom_right="40.70,-73.93",
    strict_bbox=True,
)
```

`search_places` needs a point (`latitude` and `longitude`) or a box (`bbox_top_left` and `bbox_bottom_right`, each `latitude,longitude`). DuckDuckGo ignores a place named in the query and searches around the caller's IP, so a call with neither answers an uncharged 422.

## Shop

```python
shop = tapline.duckduckgo.search_shopping(query="running shoes")
for product in shop.results:
    print(product.title, product.price.text, product.merchant, product.landing_url)

if shop.filters and shop.filters[0].options:
    brand = shop.filters[0].options[0]
    filtered = tapline.duckduckgo.search_shopping(query="running shoes", cursor=brand.cursor)
```

Each filter option and sort option carries a `cursor` that applies it; pass it back with the same `query`. `pagination.page` counts pages and `estimated_total_pages` is DuckDuckGo's own estimate. Shopping queries are at most 100 characters.

## Look things up

```python
weather = tapline.duckduckgo.get_weather(place="paris, france")
print(weather.location, weather.currentWeather.temperature)

rate = tapline.duckduckgo.convert_currency(from_="GBP", to="JPY", amount=250)
print(rate.to[0].quotecurrency, rate.to[0].mid)

quote = tapline.duckduckgo.get_stock_quote("AAPL")
print(quote.companyName, quote.latestPrice, quote.changePercent)
```

`from` is a Python keyword, so `convert_currency`, `convert_crypto` and `translate` take it as `from_`. The model reads it back as `rate.from_`.

- `get_weather` takes a `place` or a `latitude` and `longitude`, not both. The forecast comes from Apple WeatherKit in metric units (`currentWeather.metadata.units` is `m`). A place DuckDuckGo geocodes to somewhere unrelated answers 404; send coordinates instead.
- On `convert_currency`, `to[].mid` is the converted amount, not the rate. On `convert_crypto`, `quotes[].price` is the price of the whole `amount`.
- `get_pronunciation_audio` links expire after about an hour.
- `list_bangs` returns the full !bang list, which DuckDuckGo refreshes daily.
- Sports leagues are `nfl`, `nba`, `mlb`, `nhl`, `ncaafb`, `ncaamb`, `epl`, `la_liga`, `serie_a`, `bundesliga`, `ligue_1`, `mls` and `world_cup`. `list_sports_matches` covers `tennis`, `cricket` and `rugby`, and `list_sports_races` covers `f1` and `nascar`. `world_cup` games answer 404 outside the tournament.

## Read the response

- Web search, shopping, holidays, bangs, crypto, Hacker News, Product Hunt, caniuse and TfL answers are reshaped into snake_case fields. Every other method keeps DuckDuckGo's own field names and casing, such as `currentWeather`, `AbstractText` or `latestPrice`.
- On web search, `results` holds the organic results in order. The news, images, videos, products, about panel, instant answers and AI answer DuckDuckGo shows beside them have their own fields, and `result_order` lists the blocks in DuckDuckGo's order.
- An ad's or product's `url` is DuckDuckGo's redirect and `landing_url` the advertiser's page, or `null` when the redirect can't be read.
- Fields DuckDuckGo left empty in every answer we captured are typed as optional strings and kept.

## Handle errors and check costs

Failed calls raise the errors described in the [package guide](../../../README.md#handle-errors). Validation errors are not charged. They cover malformed inputs, refused operators and filter combinations, and cursors this API did not issue. A lookup with no answer (an unknown word, symbol, package or flight) answers 404 `not_found` and is charged. A link preview of an unreachable URL (`get_link_preview`) or a translation DuckDuckGo rejects (`translate`) answers 400 `invalid_request` and is charged. A lookup DuckDuckGo has retired answers 410 `endpoint_retired` and upstream failures answer 503; neither is charged.

The [DuckDuckGo API reference](https://tapline.sh/docs?utm_source=python_client&utm_medium=referral&utm_campaign=developer_acquisition&utm_content=duckduckgo_readme#/duckduckgo) lists the inputs, response fields, and credit cost for each method.
