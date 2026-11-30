# Bing with the Tapline Python SDK

Use the Bing client to read bing.com: web, image, video, news and shopping results, Copilot answers with their sources, places, products, and flight fares.

[Package guide](../../../README.md) · [Bing API reference](https://tapline.sh/docs?utm_source=python_client&utm_medium=referral&utm_campaign=developer_acquisition&utm_content=bing_readme#/bing)

## Get started

[Create a Tapline account](https://tapline.sh/sign-up?utm_source=python_client&utm_medium=referral&utm_campaign=developer_acquisition&utm_content=bing_readme) and create an API key on the [API keys page](https://tapline.sh/dashboard?tab=api-keys&utm_source=python_client&utm_medium=referral&utm_campaign=developer_acquisition&utm_content=bing_readme).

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

Most methods take a `market`, such as `en-us` (the default), `en-gb` or `de-de`. Bing then answers in that language from a location in that country.

Shopping, trending products, news search, top stories and news sections take only the markets where Bing has that page; each lists them in its `market` type.

| Method | Key inputs | Returns | Credits |
| --- | --- | --- | --- |
| `search` | `query`, `safe_search`, `freshness`, `cursor` | web results with the ads, AI summary, answers and cards Bing shows beside them | 4 |
| `related_questions` | `query`, `safe_search`, `freshness` | the questions people also ask about a search, each with its answer | 8 |
| `article_sections` | `query`, `safe_search`, `freshness` | every section excerpt of the encyclopedia articles a search expands | 10 |
| `search_images` | `query`, `size`, `color`, `type`, `layout`, `people`, `freshness`, `license`, `cursor` | image results | 5 |
| `visual_search` | `image_url` | pages and images that match a picture | 4 |
| `search_videos` | `query`, `duration`, `resolution`, `freshness`, `price`, `source`, `cursor` | video results | 5 |
| `search_shorts` | `query`, `safe_search` | short vertical videos | 2 |
| `search_news` | `query`, `cursor` | news articles | 5 |
| `news_articles` | `query`, `limit` | news articles with each one's full text from its publisher | 7 per article read |
| `top_stories` | | today's top stories | 2 |
| `news_category` | `category` | the latest articles in a news section | 3 |
| `search_shopping` | `query`, `cursor` | products with prices and sellers | 3 |
| `trending_products` | | trending products | 2 |
| `product` | `offer_id`, `query` | a product's offers, images, description and price history | 5 |
| `product_ratings` | `offer_id`, `query` | a product's ratings, reviews and specifications | 5 |
| `product_description` | `offer_id`, `query` | a product's full description | 1 |
| `search_places` | `query`, `cursor` | local businesses and places | 2 |
| `place` | `place_id`, `name` | one place's details | 3 |
| `place_reviews` | `place_id`, `name` | the review sites on a place's Reviews tab | 1 |
| `search_hotels` | `query`, `check_in`, `check_out`, `guests`, `cursor` | hotels with their nightly rates for a stay | 1 |
| `suggestions` | `query` | autocomplete suggestions | 1 |
| `daily_images` | `offset`, `limit` | the homepage images, newest first | 1 |
| `copilot` | `query` | a Copilot answer in markdown with its sources | 9 |
| `flight_places` | `query` | routes and airport codes for a city or airport | 1 |
| `flight_search` | `origin`, `destination`, `departure_date`, `return_date`, `cabin`, passengers | a `search_id` to poll | 5 |
| `flight_results` | `search_id` | itineraries and fare quotes | 5 |

Paged methods and every flight poll cost their credits per call.

## Search the web

```python
page = tapline.bing.search(query="best espresso machine", market="en-gb")
for result in page.results:
    print(result.position, result.title, result.url)
```

Queries take quotes and `-term`. Bing's phone search doesn't apply `site:`, so web, news, image, video and shorts searches refuse it with an uncharged 422, as web search does `inurl:`.

## Page through results

```python
for page in tapline.bing.pages(
    lambda cursor: tapline.bing.search_news(query="openai", cursor=cursor)
):
    for article in page.results:
        print(article.title, article.source)
```

Every page costs the method's credits, so break out once you have enough. The walk sends the same query and filters with every page. A web search cursor lasts 30 minutes.

## Ask Copilot

```python
answer = tapline.bing.copilot(query="what is the capital of france")
print(answer.markdown)
for source in answer.cited_sources:
    print(source.citation_number, source.title, source.url)
```

## Read a product

```python
shopping = tapline.bing.search_shopping(query="laptop")
offer_id = shopping.products[0].offer_id if shopping.products else None
if offer_id:
    product = tapline.bing.product(offer_id, query="laptop")
    for offer in product.offers:
        print(offer.seller, offer.price and offer.price.amount)
```

The product methods need the search the offer came from as `query`. For an offer from `trending_products`, pass its `title`.

## Read a place

```python
places = tapline.bing.search_places(query="pizza chicago")
first = places.results[0] if places.results else None
if first and first.place_id and first.title:
    place = tapline.bing.place(first.place_id, name=first.title)
    print(place.address, place.phone, place.open_state)
```

`place` and `place_reviews` take the place's `title` as `name` beside its id.

## Search flights

```python
import time
from datetime import date, timedelta

departure = date.today() + timedelta(days=45)
started = tapline.bing.flight_search(
    origin="JFK",
    destination="LHR",
    departure_date=departure.isoformat(),
    return_date=(departure + timedelta(days=7)).isoformat(),
)
results = tapline.bing.flight_results(started.search_id)
while results.results_are_partial:
    time.sleep(12)
    results = tapline.bing.flight_results(started.search_id)

offers = {offer.offer_id: offer for offer in results.offers}
itineraries = results.legs[0].itineraries[:5] if results.legs else []
for itinerary in itineraries:
    fares = [offers[offer_id].price for offer_id in itinerary.offer_ids if offer_id in offers]
    print(itinerary.airlines, itinerary.departure_local_time, fares[:1])
```

A `search_id` lasts 30 minutes from its last call. Most searches finish within 30 seconds. A party seats at most 9: adults plus children, with infants on a lap.

## Read the response

- Prices are `{amount, currency}`. Counts are numbers, with Bing's own text in a `_text` sibling such as `rating_count_text`.
- Ad and merchant links are unwrapped from Bing's click trackers; the tracker itself is in `tracking_url` where Bing sends one.
- Web result `position` continues across cursor pages.
- A flight offer is a fare quote from one fare network (`skyscanner` or `kayak`). Bing gives no booking link and names no agent per offer; `providers` lists the agents each network searched. Itineraries reach their fares through `offer_ids`. A one-way search prices each itinerary in its `one_way_offer`.
- `copilot` returns the answer as `markdown` and as `blocks`. `cited_sources` are the numbered sources the answer shows; `retrieved_sources` is every page Bing's search step read.

## Handle errors and check costs

Failed calls raise the errors described in the [package guide](../../../README.md#handle-errors). Validation errors are not charged: an unknown enum value, a `site:` or `inurl:` operator the route refuses, a market Bing has no such page in, a malformed id or date, more infants than adults, more than 9 adults and children, or a cursor from another search. An unknown or expired `search_id` answers 400 `invalid_cursor` and is not charged. An unknown product or place, an image Bing finds nothing for, a question Copilot leaves unanswered, and a flight search still empty after 2 minutes answer 404 and are charged, as is a flight search Bing rejects (400 `invalid_request`).

The [Bing API reference](https://tapline.sh/docs?utm_source=python_client&utm_medium=referral&utm_campaign=developer_acquisition&utm_content=bing_readme#/bing) lists the inputs, response fields, and credit cost for each method.
