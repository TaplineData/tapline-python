# Google Trends with the Tapline Python SDK

Use the Google Trends client to read trends.google.com: search interest over time and by place, related queries, trending searches and Year in Search.

[Package guide](../../../README.md) · [Google Trends API reference](https://tapline.sh/docs?utm_source=python_client&utm_medium=referral&utm_campaign=developer_acquisition&utm_content=google_trends_readme#/google_trends)

## Get started

[Create a Tapline account](https://tapline.sh/sign-up?utm_source=python_client&utm_medium=referral&utm_campaign=developer_acquisition&utm_content=google_trends_readme) and create an API key on the [API keys page](https://tapline.sh/dashboard?tab=api-keys&utm_source=python_client&utm_medium=referral&utm_campaign=developer_acquisition&utm_content=google_trends_readme).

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

| Method | What it does | Inputs | Credits |
| --- | --- | --- | --- |
| `get_interest_over_time` | Read search interest over time for up to 5 terms, each in its own place and time range if you like | `query`, `geo`, `timeframe`, `category`, `property`, `hl`, `tz` | 1 |
| `get_interest_by_region` | Read search interest by country, region or US metro for up to 5 terms | `query`, `geo`, `timeframe`, `resolution`, `include_low_volume`, `category`, `property`, `hl` | 1 |
| `list_related_queries` | List the top and rising searches related to a term | `query`, `geo`, `timeframe`, `category`, `property`, `hl` | 1 |
| `list_trending_now` | List the searches trending now in a country or region | `geo`, `hours`, `category`, `active_only`, `sort`, `hl` | 5 |
| `list_trending_news` | List the latest trending searches with the news articles behind each | `geo` | 1 |
| `get_year_in_search` | Read a country's Year in Search lists | `year`, `country` | 2 |
| `list_locations` | List the place codes for `geo` | `country`, `hl` | 1 |
| `list_categories` | List the category ids for `get_interest_over_time`, `get_interest_by_region` and `list_related_queries` | `hl` | 1 |

A term is search text or a Google topic id such as `/m/05p0rrx`. `get_interest_over_time` and `list_related_queries` need a `query` or a `category`.

`geo` takes codes from `list_locations`, at these levels:

| Method | `geo` |
| --- | --- |
| `get_interest_over_time`, `list_related_queries` | Any country, region or US metro |
| `get_interest_by_region` | A country or a US state |
| `list_trending_now`, `list_trending_news` | A country or a region, no metros |

## Compare terms over time

```python
interest = tapline.google_trends.get_interest_over_time(
    query=["chatgpt", "gemini"], geo=["US"], timeframe=["today 3-m"]
)
for series in interest.series:
    if series.points:
        latest = series.points[-1]
        print(series.query, series.average, latest.time, latest.value)
```

Values run from 0 to 100, relative to the highest point of all series in the answer. Send one `geo` or `timeframe` for all terms, or one per term.

## See where and what else people search

```python
states = tapline.google_trends.get_interest_by_region(query=["coffee"], geo="US")
for region in states.regions[:5]:
    print(region.geo_name, region.values[0].value)

related = tapline.google_trends.list_related_queries(query="coffee", geo="US")
for rising in related.rising:
    print(rising.query, rising.increase_percentage)
```

With one term, a place's value is its interest from 0 to 100. With two or more, it is each term's percentage share in the place.

## Follow what is trending

```python
trending = tapline.google_trends.list_trending_now(geo="US", hours=24, sort="search_volume")
for trend in trending.trends[:10]:
    print(trend.title, trend.search_volume, trend.started_at)

if trending.trends:
    week = tapline.google_trends.get_interest_over_time(
        query=[trending.trends[0].query], geo=["US"], timeframe=["now 7-d"]
    )
```

`hours` takes 4, 24, 48 or 168. `list_trending_news` returns the latest trends with their news articles.

`list_trending_now` has its own `category` ids. Do not send ids from `list_categories`: 1 Autos and Vehicles, 2 Beauty and Fashion, 3 Business and Finance, 4 Entertainment, 5 Food and Drink, 6 Games, 7 Health, 8 Hobbies and Leisure, 9 Jobs and Education, 10 Law and Government, 11 Other, 13 Pets and Animals, 14 Politics, 15 Science, 16 Shopping, 17 Sports, 18 Technology, 19 Travel and Transportation, 20 Climate.

## Handle errors and check costs

Failed calls raise the errors described in the [package guide](../../../README.md#handle-errors). A bad parameter answers 422 or 400 `invalid_request`, a country or region Google does not list for trending searches, locations or Year in Search answers 404 `not_found`, and upstream failures answer 503. None of these are charged, and a result with no data is free.
