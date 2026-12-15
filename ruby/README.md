# Crawlora Shopify API client for Ruby (`crawlora-shopify`)

This Ruby gem calls Crawlora's hosted Shopify API at `https://api.crawlora.net/api/v1`. It exposes 11 endpoints covering store metadata, products, collections, pages, and sitemaps; it does not call or scrape Shopify directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopify-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopify-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopify-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopify-ruby-pricing)

## Install

```ruby
gem "crawlora-shopify"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopify-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopify-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/shopify"

client = Crawlora::Shopify::Client.new
result = client.request("shopify-store", JSON.parse("{\"url\": \"https://www.allbirds.com\"}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 11 API operations.

```ruby
client = Crawlora::Shopify::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported Shopify API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-shopify/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopify-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopify-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-shopify) for account setup, the API operation reference, and release history.
