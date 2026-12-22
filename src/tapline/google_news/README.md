# Google News with the Tapline Python SDK

Use the Google News client to read news.google.com: search articles, and read the headlines, topics, full-coverage stories and publisher feeds of any edition.

[Package guide](../../../README.md) · [Google News API reference](https://tapline.sh/docs?utm_source=python_client&utm_medium=referral&utm_campaign=developer_acquisition&utm_content=google_news_readme#/google_news)

## Get started

[Create a Tapline account](https://tapline.sh/sign-up?utm_source=python_client&utm_medium=referral&utm_campaign=developer_acquisition&utm_content=google_news_readme) and create an API key on the [API keys page](https://tapline.sh/dashboard?tab=api-keys&utm_source=python_client&utm_medium=referral&utm_campaign=developer_acquisition&utm_content=google_news_readme).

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
| `search` | Search articles by text | `query`, `timeframe`, `gl`, `hl`, `location`, `include_snippets`, `limit` | 1, +1 with `include_snippets` |
| `get_headlines` | Read an edition's home page | `gl`, `hl`, `limit` | 3 |
| `get_topic` | Read a topic page with its sections and market quotes | `topic_token` or `kgmid`, `section_token`, `gl`, `hl`, `limit` | 6 |
| `get_story` | Read a story's full coverage | `story_token`, `section_token`, `gl`, `hl`, `limit` | 3 |
| `get_publication` | Read a publisher's latest articles | `publication_token`, `section_token`, `gl`, `hl`, `limit` | 1 |
| `list_publication_sections` | List a publisher's sections | `publication_token`, `gl`, `hl` | 3 |
| `get_local_topic` | Find the local news topic for a place | `place`, `gl`, `hl` | 1 |
| `list_editions` | List every country and language edition |  | 1 |

`gl` and `hl` pick the edition. `list_editions` lists the 90 editions.

## Search articles

```python
page = tapline.google_news.search(query="openai", timeframe="7d", gl="us")
for article in page.articles:
    print(article.published_at, article.source.name, article.title, article.url)
```

Queries take `-word`, `OR`, `site:`, quotes, `when:`, `after:` and `before:`. `include_snippets` fills `snippet` on the first 20 articles from the publisher's page and adds about 2 seconds.

## Follow a story or a publisher

```python
home = tapline.google_news.get_headlines(gl="gb")
story_token = next(
    (a.story.story_token for a in home.articles if a.story and a.story.story_token), None
)
if story_token:
    story = tapline.google_news.get_story(story_token=story_token)
    for article in story.articles:
        print(article.source.name, article.title)
```

Tokens come from earlier answers: `story.story_token` and `source.publication_token` on articles, `section_token` on `sections`, `topic_token` on topics. Story tokens expire when Google News drops the story.

```python
bbc = "CAAqIAgKIhpDQklTRFFnTWFna0tCMkppWXk1amIyMG9BQVAB"
sections = tapline.google_news.list_publication_sections(publication_token=bbc)
first_section = sections.sections[0].section_token if sections.sections else None
feed = tapline.google_news.get_publication(publication_token=bbc, section_token=first_section)
```

## Handle errors and check costs

Failed calls raise the errors described in the [package guide](../../../README.md#handle-errors). A bad parameter answers 422 `invalid_request`, an unknown token, kgmid or place answers 404 `not_found`, and upstream failures answer 503. None of these are charged, and an empty list is free.
