# Gemini with the Tapline Python SDK

Use the Gemini client to ask gemini.google.com a question from one of 34 countries and get the answer in markdown with the sources it cites.

[Package guide](../../../README.md) · [Gemini API reference](https://tapline.sh/docs?utm_source=python_client&utm_medium=referral&utm_campaign=developer_acquisition&utm_content=gemini_readme#/gemini)

## Get started

[Create a Tapline account](https://tapline.sh/sign-up?utm_source=python_client&utm_medium=referral&utm_campaign=developer_acquisition&utm_content=gemini_readme) and create an API key on the [API keys page](https://tapline.sh/dashboard?tab=api-keys&utm_source=python_client&utm_medium=referral&utm_campaign=developer_acquisition&utm_content=gemini_readme).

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
| `answer` | Ask Gemini a question and get its answer with the sources it cites | `prompt`, optional `country` and `retry_on_refusal` | 5 |

## Ask a question

```python
answer = tapline.gemini.answer(
    prompt="What are the best CRM tools for a small startup?", country="gb"
)
print(answer.markdown)
for source in answer.cited_sources:
    print(source.citation_number, source.title, source.url)
for question in answer.follow_up_questions:
    print(question)
```

An answer takes 10 to 30 seconds, and a failed answer can take up to about 90 seconds, so set `max_retries` low (for example `max_retries=0`). `answer` waits up to 120 seconds; pass `timeout=` to change it. On the async `TaplineClient`, send several at once with `asyncio.gather`.

## Read the response

- `markdown` has `[n]` after each cited passage. The source in `cited_sources` whose `citation_number` is n is the page behind `[n]`, and each source's `citations` give the cited text with its offsets in `markdown`. `text` is the same answer without markdown or marks.
- `retrieved_sources` lists every page Gemini's search returned, cited or not.
- Tables, steps, images, videos, finance cards and follow-up questions have their own fields. A field Gemini did not send is an empty list or `null`.
- `country` sets where Gemini thinks you are (`location`). Write the prompt in the language you want the answer in.
- Keys shared with the other AI-answer APIs that Gemini never fills, such as `usage` and `products`, are always `null` or empty.
- `is_refused` is true when Gemini sent a canned refusal or declined to make an image for a signed-out user. Pass `retry_on_refusal=True` to ask once more after a canned refusal; an image decline is never retried. Each answered attempt is charged.

## Handle errors and check costs

Failed calls raise the errors described in the [package guide](../../../README.md#handle-errors). Only an answer is charged. A blank or too-long prompt or an unknown country answers 422 `invalid_request`, an empty answer answers 404 `not_found`, and upstream failures answer 503. None of these are charged.

The [Gemini API reference](https://tapline.sh/docs?utm_source=python_client&utm_medium=referral&utm_campaign=developer_acquisition&utm_content=gemini_readme#/gemini) lists the inputs, response fields, and credit cost.
