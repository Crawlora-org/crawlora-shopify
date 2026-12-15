# crawlora-shopify — Shopify API client for Python

Python client for Crawlora's hosted Shopify API. It exposes 11 API endpoints covering store metadata, products, collections, pages, and sitemaps. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopify-python-homepage); the package does not run a browser or scrape
Shopify locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
Shopify or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopify-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopify-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopify-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopify-python-pricing)

## Install

```sh
python -m pip install crawlora-shopify
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopify-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopify-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_shopify import ShopifyClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with ShopifyClient(api_key=api_key) as client:
    result_1 = client.store(url='https://www.allbirds.com')
    print(result_1)
    result_2 = client.products(url='https://www.allbirds.com', limit=3)
    print(result_2)
```

The package also exports `Client` as an alias for `ShopifyClient`. Operation
methods are available directly in snake_case and through the `shopify`
group. The async package client is `AsyncShopifyClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-shopify/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-shopify/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_shopify import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.store(url='https://www.allbirds.com')
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-shopify/blob/main/examples/python.py) for a complete usage example.

## Supported Shopify API endpoints

This package exposes every route below through direct snake_case methods and the `shopify` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-shopify/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/shopify/collections` | `shopify-collections` | List Shopify collections |
| `GET` | `/shopify/collections/{handle}/products` | `shopify-collection-products` | List Shopify collection products |
| `GET` | `/shopify/pages` | `shopify-pages` | List Shopify pages |
| `GET` | `/shopify/pages/{handle}` | `shopify-page` | Get Shopify page |
| `GET` | `/shopify/products` | `shopify-products` | List Shopify products |
| `GET` | `/shopify/products/{handle}` | `shopify-product` | Get Shopify product |
| `GET` | `/shopify/products/{handle}/recommendations` | `shopify-product-recommendations` | List Shopify product recommendations |
| `GET` | `/shopify/search/suggest` | `shopify-search-suggest` | Get Shopify search suggestions |
| `GET` | `/shopify/sitemap/urls` | `shopify-sitemap-urls` | List Shopify sitemap URLs |
| `GET` | `/shopify/sitemaps` | `shopify-sitemaps` | List Shopify sitemaps |
| `GET` | `/shopify/store` | `shopify-store` | Get Shopify store metadata |

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
