# Zillow v2 with the Tapline Python SDK

Use the Zillow v2 client (`zillow_v2`) to read US homes for sale, for rent and recently sold on Zillow, with their price and tax records, agents, schools, value history and comparables.

[Package guide](../../../README.md) · [Zillow API reference](https://tapline.sh/docs?utm_source=python_client&utm_medium=referral&utm_campaign=developer_acquisition&utm_content=zillow_v2_readme#/zillow)

## Get started

[Create a Tapline account](https://tapline.sh/sign-up?utm_source=python_client&utm_medium=referral&utm_campaign=developer_acquisition&utm_content=zillow_v2_readme) and create an API key on the [API keys page](https://tapline.sh/dashboard?tab=api-keys&utm_source=python_client&utm_medium=referral&utm_campaign=developer_acquisition&utm_content=zillow_v2_readme).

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

The property methods take `zpid`, Zillow's property id. It is the number before `_zpid` in a home's Zillow URL.

**Homes**

| Method | Key inputs | Credits | Returns |
| --- | --- | --- | --- |
| `search_homes` | `location` or `region_id`, `status`, `sort`, the filters, `cursor` | 3 | up to 41 homes per page with price, facts, address, photos and broker, plus the region searched |
| `search_homes_by_bounds` | `north`, `south`, `east`, `west`, the `search_homes` filters, `cursor` | 3 | a page of the homes inside a map box |
| `search_homes_by_polygon` | `polygon`, the `search_homes` filters, `cursor` | 3 | a page of the homes inside a polygon you draw |
| `search_homes_by_radius` | `latitude`, `longitude`, `radius_miles`, the filters, `cursor` | 3 | a page of the homes inside a circle, with each home's distance |
| `search_homes_in_bulk` | `location`, `region_id` or a map box, the filters, `limit` | 2 to 5 | up to about 500 homes as light map pins |
| `search_homes_by_mls` | `mls_id`, `status`, `home_types` | 3 | the homes that match an MLS number anywhere in the US |
| `search_homes_by_url` | `url`, `cursor` | 3 | one page of a Zillow search page URL |
| `search_homes_by_prompt` | `prompt`, `latitude`, `longitude`, `cursor` | 3 | a page of homes for a plain-language search |
| `parse_search_prompt` | `prompt`, `latitude`, `longitude` | 3 | the place and search filters read from a plain-language search |
| `list_map_homes` | `zip` or a map box or point, `status` | 3 | the off-market or listed homes drawn on a small map area |
| `list_feed_homes` | `status`, `since`, `limit`, `cursor` | 2 | the homes that changed in one listing status since a time, newest first, from Zillow's daily status sitemap |

**Properties**

| Method | Key inputs | Credits | Returns |
| --- | --- | --- | --- |
| `get_property` | `zpid` | 3 | one home: status, price, Zestimates, facts and features, photos, listing agent and Zillow's home insights |
| `get_property_by_address` | `address` | 3 | one home by street address, in the `get_property` shape |
| `get_property_by_url` | `url` | 3 | one home by its Zillow URL, in the `get_property` shape |
| `list_properties_by_zpids` | `zpids` (up to 25) | 3 | up to 25 homes in the `get_property` shape, in the order sent |
| `get_property_records` | `zpid` | 2 | the home's price history with agents, last sale, tax history, listing and buyer attribution, schools and nearby homes |
| `get_property_history` | `zpid`, `metric`, `period` | 2 | one series: Zestimate, rent Zestimate, value change, listing price, tax paid or assessed value |
| `list_comparables` | `zpid` | 2 | the comparable homes behind the Zestimate |
| `list_similar_homes` | `zpid`, `status` | 2 | the homes for sale or rent shown as similar |
| `list_nearby_homes` | `zpid`, `limit` | 2 | the nearest homes, of any status |
| `get_property_payment` | `zpid`, `down_payment`, `credit_score` | 2 | the estimated monthly payment |
| `get_property_scores` | `zpid` | 2 | Walk Score, Transit Score and Bike Score |
| `get_rent_estimate` | `street`, `city`, `state`, `zip`, `bedrooms` | 3 | the estimated monthly rent with comparable rentals nearby |
| `estimate_home_value_at_point` | `latitude`, `longitude` | 3 | the value and rent estimates of the home nearest a point, with its distance and the other homes within 55 m |
| `search_locations` | `query`, `type`, `limit` | 1 | regions and addresses matching partly typed text, with region ids and zpids |
| `match_addresses` | `addresses` (up to 50) | 2 | one zpid match per address, in input order |

**Buildings**

| Method | Key inputs | Credits | Returns |
| --- | --- | --- | --- |
| `get_building` | `lot_id` | 2 | one apartment building or community with its units |
| `find_buildings_by_address` | `address` | 2 | the apartment buildings and communities at an address, with their `lot_id` |
| `list_similar_buildings` | `lot_id` | 2 | the rental buildings shown as similar |

**Agents and lenders**

| Method | Key inputs | Credits | Returns |
| --- | --- | --- | --- |
| `search_agents` | `location`, `name`, the agent filters, `cursor` | 2 | 15 agents per page |
| `get_agent` | `screen_name` | 2 | an agent's profile |
| `list_agent_listings` | `encoded_zuid`, `status`, `cursor` | 2 | an agent's homes for sale, for rent or sold |
| `list_agent_reviews` | `encoded_zuid`, `sort`, `service`, `cursor` | 2 | the reviews of any real estate professional |
| `search_lenders` | `location`, `lender_name`, `sort`, `cursor` | 3 | 20 mortgage lenders per page |
| `get_lender` | `screen_name` | 3 | a lender's profile |
| `list_lender_reviews` | `lender_id`, `cursor` | 3 | a lender's reviews, newest first |

**Markets and rates**

| Method | Key inputs | Credits | Returns |
| --- | --- | --- | --- |
| `get_home_values` | `location` or `region_id` | 3 | a region's home value index, rent index and market stats |
| `get_home_value_history` | `location` or `region_id`, `home_type` | 3 | a region's monthly home value index history |
| `get_rental_market` | `location`, `bedrooms`, `property_types` | 3 | rent trends for a city, ZIP code or state |
| `get_mortgage_rates` | `programs`, `state`, `credit_score`, `days` | 3 | current mortgage rates, or their history, per loan program |
| `get_region_boundary` | `region_id` | 3 | a state's, county's, city's, ZIP code's or neighborhood's boundary as a GeoJSON MultiPolygon |

Methods that take a `cursor` cost their credits per page. `match_addresses` costs 2 credits per address. `search_homes_in_bulk` costs 1 credit plus 1 per 128 homes returned: 2 up to 128 homes, 3 up to 256, 4 up to 384 and 5 up to 512. Pass `limit` to cap the homes and the cost. An empty answer is free.

## Search homes and page through them

```python
cursor = ""
while True:
    page = tapline.zillow_v2.search_homes(
        location="Austin, TX",
        status="for_sale",
        min_beds=3,
        max_price=600000,
        cursor=cursor,
    )
    for listing in page.items:
        print(listing.zpid, listing.formatted_price, listing.address.display, listing.bedrooms)
    if page.pagination.next_cursor is None:
        break
    cursor = page.pagination.next_cursor
```

Send the same location and filters with every cursor. Zillow serves 20 pages of 41 homes at most. `pagination.completion` is `depth_limit` on page 20 and `exhausted` on a true last page, so narrow the filters when `total_results` is above 820.

`location` takes what you would type into Zillow, such as `Austin, TX`, `94110` or `Brooklyn`, and `region` in the answer says which region Zillow matched. To search one exact region, pass a `search_locations` region's `region_id` and `region_type`.

## Read a property

```python
home = tapline.zillow_v2.get_property(15067360)
print(home.home_status, home.price, home.zestimate, home.rent_zestimate)
print(home.address and home.address.street_address)
print(home.bedrooms, home.bathrooms, home.living_area_sqft)
print(home.attribution_info and home.attribution_info.agent_name)
```

Every `zpid` in a response is a string, so pass a search result's as `int(listing.zpid)`.

## Read its price and tax records

```python
records = tapline.zillow_v2.get_property_records(15067360)
print(records.last_sold_price, records.sold_at)
for event in records.price_history:
    print(event.date, event.event, event.price, event.seller_agent and event.seller_agent.name)
for tax in records.tax_history or []:
    print(tax.date, tax.tax_paid, tax.value)
for school in records.schools:
    print(school.name, school.level, school.rating, school.is_assigned)
```

## Read the response

- Every field name is snake_case, such as `formatted_price`, `home_status` and `living_area_sqft`.
- In search results, `price` is a number and `formatted_price` Zillow's text for it. `is_price_disclosed` is `False` when the listing asks you to request the price.
- Rental buildings in search have `is_building` set, a coordinate key in `zpid` instead of a property id, and their rents by bedroom count in `units`.
- Dates and times are ISO 8601 strings: `sold_at`, `price_history[].date`, `tax_history[].date` and the `date` of history points. A tax entry's `date` is the start of its tax year.
- In states that keep sale prices private, such as Texas, a sold home's search `price`, its `Sold` events and `last_sold_price` are `None`.
- `get_property` returns the price history Zillow's page carries, which is empty for many homes. `get_property_records` returns every event with its buyer's and seller's agent.
- `schools` lists each school once. `is_assigned` marks the ones the home is zoned for, and `reso_facts` holds the MLS's school assignment (`elementary_school`, `middle_or_junior_school`, `high_school`) when the listing names one.
- `get_property_history` with `metric="tax_assessment"` returns two series, `Land` and `Structure`.
- `node_id` is Zillow's GraphQL id for the property, not a zpid.

## Handle errors and check costs

Failed calls raise the errors described in the [package guide](../../../README.md#handle-errors), including 401 `unauthenticated`, 402 `insufficient_credits`, 403 `forbidden`, 429 `rate_limited` and 500 `internal_error`. Validation errors answer 422 `invalid_request` and are not charged: a `zpid` that is not a Zillow property id, an unknown enum value, a minimum above its maximum, or a `limit` above 12 on `search_locations`. A cursor this API did not issue, or one past the last page, answers 400 `invalid_cursor` and is not charged. A zpid Zillow has no home for answers 404 `not_found` and is not charged; `get_property_history` and `list_comparables` answer some unknown zpids with an empty `series` or `items` instead. On `search_homes`, a `location` Zillow cannot match to a region, or matches only to a custom area such as `Bay Area`, answers 404 and is not charged. When Zillow blocks every proxy attempt, is down or answers a page without its data, the call answers 503 (`upstream_blocked`, `upstream_unavailable` or `upstream_response_invalid`) and is not charged; retry it.

The [Zillow API reference](https://tapline.sh/docs?utm_source=python_client&utm_medium=referral&utm_campaign=developer_acquisition&utm_content=zillow_v2_readme#/zillow) lists the inputs, response fields, and credit cost for each method.
