# DuckDuckGo with the Tapline Python SDK

Use the DuckDuckGo client to read duckduckgo.com: web, image, video, news, shopping and place search, instant and AI answers, Hacker News search, and the weather, currency, crypto, stock and translation lookups DuckDuckGo shows beside its results.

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
| `search_with_places` | Search the web and list the local places around a point, in one call | `query`, `latitude`, `longitude`, optional `region`, `safe_search`, `freshness`, `date_from`, `date_to` | 3 |
| `search_images` | Search images, up to 100 per page | `query`, optional `region`, `safe_search`, `freshness`, `size`, `color`, `type`, `layout`, `license`, `cursor` | 2 |
| `search_videos` | Search videos, up to 60 per page | `query`, optional `region`, `safe_search`, `freshness`, `duration`, `cursor` | 1 |
| `search_news` | Search news articles, up to 30 per page | `query`, optional `region`, `safe_search`, `freshness`, `source`, `cursor` | 1 |
| `news_articles` | Search news and read each article's full text from its publisher | `query`, optional `region`, `safe_search`, `freshness`, `source`, `limit` | 3 per article read |
| `search_shopping` | Search products on sale | `query`, optional `cursor` | 2 |
| `list_product_offers` | List the merchants offering a product from a shopping search | `offers_id` | 1 |
| `search_places` | Search places and businesses around a point or inside a map box | `query`, optional `latitude`, `longitude`, `bbox_top_left`, `bbox_bottom_right`, `strict_bbox` | 1 |
| `list_suggestions` | Suggest search completions for partial text | `query`, optional `region` | 1 |
| `get_instant_answer` | Look up the instant answer for a query | `query`, optional `skip_disambiguation` | 1 |
| `get_ai_answer` | Get the AI-written answer to a question | `query` | 1 |
| `search_hacker_news` | Search Hacker News stories | `query` | 1 |

### Weather, money and translation

| Method | What it does | Inputs | Credits |
| --- | --- | --- | --- |
| `get_weather` | Get the weather and forecast for a place or a point | optional `place`, `latitude`, `longitude` | 3 |
| `convert_currency` | Convert an amount between two currencies at the mid-market rate | `from_`, `to`, optional `amount` | 1 |
| `convert_crypto` | Convert an amount of a cryptocurrency into another coin or currency | `from_`, optional `to`, `amount` | 1 |
| `get_stock_quote` | Get a stock's latest price and day range | `symbol` | 1 |
| `get_stock_intraday` | Get a stock's minute-by-minute prices for the latest session | `symbol` | 1 |
| `get_stock_fundamentals` | Get a stock's market cap and average daily volume | `symbol` | 1 |
| `translate` | Translate text into another language, detecting the source language when `from_` is omitted | `text`, `to`, optional `from_` | 1 |

## Search the web and page through results

```python
for page in tapline.duckduckgo.pages(
    lambda cursor: tapline.duckduckgo.search(
        query="breaking bad", region="uk-en", freshness="past_month", cursor=cursor
    )
):
    for result in page.results:
        print(result.position, result.title, result.url, result.domain)
```

Each page costs its credits, so break out of the walk once you have enough. On the async `TaplineClient`, drive the same walk with `async for`.

Send the same query and filters with every page. A cursor is bound to the query it came from, and one sent with another query answers an uncharged 400 `invalid_cursor`. `pagination.completion` is `exhausted` on the last page.

Web search takes `-term` to exclude a word. DuckDuckGo answers quoted phrases and operators such as `site:`, `intitle:` and `filetype:` with a challenge, so the API refuses them with an uncharged 422 before calling DuckDuckGo.

Images page by 100, videos by 60 and news by 30, up to an offset of 1,000. The last page before that cap ends with `pagination.completion` set to `depth_limit`.

## Search news

```python
news = tapline.duckduckgo.search_news(query="tesla", source="you", freshness="past_week")
for article in news.results:
    print(article.title, article.source, article.published_at)

read = tapline.duckduckgo.news_articles(query="tesla", limit=3)
for article in read.results:
    print(article.title, article.text)
```

`freshness` works only with `source="you"`. DuckDuckGo's default Bing news source returns no articles for any freshness, so the API answers that combination with an uncharged 422.

`news_articles` reads up to 5 of the top results in full and charges only the articles whose text it read.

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
    print(product.title, product.price and product.price.text, product.merchant, product.url)

if shop.results and shop.results[0].offers_id:
    offers = tapline.duckduckgo.list_product_offers(offers_id=shop.results[0].offers_id)
    for offer in offers.offers:
        print(offer.merchant, offer.price and offer.price.text, offer.url)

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

## Read the response

- Fields are snake_case, except on weather and stock answers, which keep DuckDuckGo's own names such as `currentWeather` and `latestPrice`.
- On web search, `results` holds the organic results in order. The ads, news, images, videos, products, knowledge panel and AI answer DuckDuckGo shows beside them have their own fields, and `result_order` lists the blocks in DuckDuckGo's order.
- An ad's or product's `url` is the page it opens, and `tracking_url` is DuckDuckGo's redirect.
- Fields DuckDuckGo left empty in every answer we captured are typed as optional strings and kept.

## Handle errors and check costs

Failed calls raise the errors described in the [package guide](../../../README.md#handle-errors). Validation errors are not charged. They cover malformed inputs, refused operators and filter combinations, and cursors this API did not issue. A lookup with no answer (an unknown stock symbol, a question with no answer) answers 404 `not_found` and is charged. A translation DuckDuckGo rejects (`translate`) answers 400 `invalid_request` and is charged. A lookup DuckDuckGo has retired answers 410 `endpoint_retired` and upstream failures answer 503; neither is charged.

The [DuckDuckGo API reference](https://tapline.sh/docs?utm_source=python_client&utm_medium=referral&utm_campaign=developer_acquisition&utm_content=duckduckgo_readme#/duckduckgo) lists the inputs, response fields, and credit cost for each method.
