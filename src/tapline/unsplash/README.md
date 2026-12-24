# Unsplash with the Tapline Python SDK

Use the Unsplash client to search Unsplash photos, illustrations, collections and users, and to read photos, profiles, collections, topics and their view and download statistics.

[Package guide](../../../README.md) · [Unsplash API reference](https://tapline.sh/docs?utm_source=python_client&utm_medium=referral&utm_campaign=developer_acquisition&utm_content=unsplash_readme#/unsplash)

## Get started

[Create a Tapline account](https://tapline.sh/sign-up?utm_source=python_client&utm_medium=referral&utm_campaign=developer_acquisition&utm_content=unsplash_readme) and create an API key on the [API keys page](https://tapline.sh/dashboard?tab=api-keys&utm_source=python_client&utm_medium=referral&utm_campaign=developer_acquisition&utm_content=unsplash_readme).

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
| `collection` | Get one collection with its owner, cover and preview photos | `collection_id` | 5 |
| `collection_photos` | List the photos in a collection | `collection_id`, optional `cursor`, `order_by`, `orientation`, `limit` | 1 + 4 per photo |
| `similar_collections` | List collections and keywords similar to a collection | `collection_id` | 4 |
| `collections_feed` | List Unsplash's feed of recently updated collections | optional `cursor`, `limit` | 4 |
| `illustrations_feed` | List Unsplash's feed of new illustrations | optional `cursor`, `limit` | 1 + 4 per result |
| `landing_page` | Get one landing page with its photos, copy and linked pages | `type`, optional `category`, `subcategory` | 4 |
| `landing_pages` | List Unsplash's featured landing pages by type and category | none | 2 |
| `photo` | Get one photo or illustration with its camera data, location, tags, views and downloads | `photo_id` | 4 |
| `photo_of_the_day` | Get Unsplash's photo of the day | none | 4 |
| `related_photos` | List the 20 photos Unsplash shows as related to a photo | `photo_id` | 1 + 4 per photo |
| `photo_series` | List the other photos of the series a photo belongs to | `photo_id` | 4 |
| `photo_statistics` | Get a photo's total views and downloads with daily counts | `photo_id`, optional `days` | 4 |
| `photos_feed` | List Unsplash's editorial feed of new photos | optional `cursor`, `limit` | 1 + 4 per photo |
| `random_photos` | Draw random photos, optionally matching a keyword, photographer, topic or collection | optional `limit`, `query`, `orientation`, `content_filter`, `username`, `topic_ids`, `collection_ids` | 1 + 4 per photo |
| `search_collections` | Search Unsplash collections by keyword | `query`, optional `cursor`, `limit` | 4 |
| `search_illustrations` | Search Unsplash illustrations by keyword and style | `query`, optional `cursor`, `limit`, `order_by`, `orientation`, `license`, `content_filter`, `user`, `styles` | 1 + 4 per result |
| `related_illustration_searches` | List the illustrations Unsplash suggests next to a keyword's results | `query` | 1 |
| `search_meta` | Count a keyword's photos, illustrations, collections and users, with related searches | `query`, optional `orientation`, `license`, `user`, `styles` | 1 |
| `search_photos` | Search Unsplash photos by keyword, with Unsplash's own filters | `query`, optional `cursor`, `limit`, `order_by`, `orientation`, `color`, `license`, `content_filter`, `user` | 1 + 4 per photo |
| `search_trends` | List trending search categories with their top keywords, demand and growth | none | 1 |
| `search_users` | Search Unsplash photographers and illustrators by name or keyword | `query`, optional `cursor`, `limit` | 4 |
| `site_month` | Get Unsplash's totals for the last 30 days | none | 1 |
| `site_totals` | Get Unsplash's all-time totals: photos, downloads, views, photographers and developers | none | 1 |
| `topic` | Get one topic with its owners and top contributors | `topic` | 1 |
| `topic_photos` | List the photos in a topic | `topic`, optional `cursor`, `order_by`, `orientation`, `limit` | 1 + 4 per photo |
| `topics` | List Unsplash's topics with their owners, cover and preview photos | optional `cursor`, `order_by`, `ids`, `limit` | 1 |
| `user` | Get a photographer's or illustrator's profile, totals, tags and social links | `username` | 5 |
| `user_collections` | List a user's public collections | `username`, optional `cursor`, `limit` | 4 |
| `user_illustrations` | List a user's illustrations | `username`, optional `cursor`, `order_by`, `limit` | 1 + 4 per result |
| `user_likes` | List the photos a user liked | `username`, optional `cursor`, `order_by`, `orientation`, `limit` | 1 + 4 per photo |
| `user_milestones` | Get a user's milestones: first upload, featured photos, views and downloads | `username` | 1 |
| `user_photos` | List a user's photos, optionally with each photo's daily views and downloads | `username`, optional `cursor`, `limit`, `order_by`, `orientation`, `stats_days` | 1 + 4 per photo |
| `user_statistics` | Get a user's total views and downloads with daily counts | `username`, optional `days` | 4 |
| `user_app_uses` | List each use one app made of a user's photos | `username`, `app_type`, `app_id`, optional `cursor`, `highlights_only`, `limit` | 1 |
| `user_app_list` | List the apps that use a user's photos, with use counts | `username`, optional `cursor`, `highlights_only`, `limit` | 1 |
| `user_statistics_views` | Get a user's views and downloads for the last 30 days and all time, with top photos and apps | `username` | 1 |

## Search photos

```python
page = tapline.unsplash.search_photos(query="coffee", orientation="landscape", limit=20)
print(page.results_meta.total)
for photo in page.results:
    print(photo.id, photo.alt_description, photo.urls.regular)
```

## Page through a user's photos

```python
cursor = ""
while True:
    page = tapline.unsplash.user_photos(username="monajain", order_by="popular", cursor=cursor)
    for photo in page.results:
        print(photo.id, photo.likes)
    if page.pagination.next_cursor is None:
        break
    cursor = page.pagination.next_cursor
```

## Read the response

- Methods that take `cursor` return `results`, `results_meta` with Unsplash's `total`, and `pagination`. Pass `pagination.next_cursor` back as `cursor` for the next page; it is `null` on the last page.
- A page can hold fewer results than `limit`. Keep paging while `next_cursor` is set.
- Each photo has its image links in `urls` (`raw`, `full`, `regular`, `small`, `thumb`) and its photographer in `user` when Unsplash sends one.
- Viewer fields such as `liked_by_user` and `current_user_collections` are always empty.

## Handle errors and check costs

Failed calls raise the errors described in the [package guide](../../../README.md#handle-errors). A method priced per photo or result costs 1 credit plus 4 for each one returned. A list that comes back empty is free. An unknown photo, user, collection or topic answers 404 `not_found`, a bad input answers 422 `invalid_request`, a cursor this API did not issue answers 400 `invalid_cursor`, and upstream failures answer 503. None of these are charged.

The [Unsplash API reference](https://tapline.sh/docs?utm_source=python_client&utm_medium=referral&utm_campaign=developer_acquisition&utm_content=unsplash_readme#/unsplash) lists the inputs, response fields, and credit cost.
