# Pexels with the Tapline Python SDK

Use the Pexels client to search pexels.com photos by text and get each photo's image links, photographer, tags and colours.

[Package guide](../../../README.md) · [Pexels API reference](https://tapline.sh/docs?utm_source=python_client&utm_medium=referral&utm_campaign=developer_acquisition&utm_content=pexels_readme#/pexels)

## Get started

[Create a Tapline account](https://tapline.sh/sign-up?utm_source=python_client&utm_medium=referral&utm_campaign=developer_acquisition&utm_content=pexels_readme) and create an API key on the [API keys page](https://tapline.sh/dashboard?tab=api-keys&utm_source=python_client&utm_medium=referral&utm_campaign=developer_acquisition&utm_content=pexels_readme).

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
| `search_photos` | Search photos by text | `query`, optional filters, `limit`, `cursor` | 1, plus 3 per 2 photos returned (37 for 24 photos) |

## Search photos

```python
page = tapline.pexels.search_photos(
    query="mountain lake", orientation="landscape", people_count="0", limit=24
)
for photo in page.data:
    print(photo.attributes.url, photo.attributes.image.large, photo.attributes.user.name)

if page.pagination.next_cursor:
    page = tapline.pexels.search_photos(
        query="mountain lake",
        orientation="landscape",
        people_count="0",
        limit=24,
        cursor=page.pagination.next_cursor,
    )
```

Send the next page with the same query, filters and `limit`; a cursor from another search answers 400 `invalid_cursor`. Pexels serves only the first 480 results of a search, so `next_cursor` is `None` there.

## Read the response

- `data` holds the photos. `attributes.image` has the download link and the original, large, medium and small sizes.
- `attributes.user` is the photographer. Pass its `id` as `user_id` to search only their photos.
- `meta` has the result counts and related searches. It is set on the first page only.
- `pagination.completion` says why a search ended: `exhausted` or `depth_limit`.

## Handle errors and check costs

Failed calls raise the errors described in the [package guide](../../../README.md#handle-errors). Only photos are charged; an empty result is free. Bad inputs answer 422 `invalid_request`, query text Pexels' firewall refuses answers 400 `invalid_request`, and upstream failures answer 503. None of these are charged.

The [Pexels API reference](https://tapline.sh/docs?utm_source=python_client&utm_medium=referral&utm_campaign=developer_acquisition&utm_content=pexels_readme#/pexels) lists the inputs, response fields, and credit cost.
