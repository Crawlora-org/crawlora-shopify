# Shopify API endpoint reference and client usage

This reference lists all 11 public Shopify API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/shopify`, `crawlora-shopify`, and `crawlora-shopify` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Shopify locally; Crawlora is independent from and not endorsed by Shopify or its owners.

The package tracks the public API contract revision `sha256:cf95a449d5b0d49054d27c9e840c277a99ab67a05805eaf230c5704817ba60b3` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `shopify`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `collectionProducts` | `collection_products` | `shopify.collection_products` | `GET /shopify/collections/{handle}/products` | `handle` (path, required), `url` (query, required), `page` (query, optional), `limit` (query, optional), `sortBy` (query, optional; values: `sortLTH`, `sortHTL`, `newest`), `sort_by` (query, optional; values: `manual`, `best-selling`, `title-ascending`, `title-descending`, `price-ascending`, `price-descending`, `created-ascending`, `created-descending`), `min_price` (query, optional), `max_price` (query, optional), `product_type` (query, optional), `in_stock_only` (query, optional), `option_size` (query, optional) | List Shopify collection products |
| `collections` | `collections` | `shopify.collections` | `GET /shopify/collections` | `url` (query, required), `page` (query, optional), `limit` (query, optional) | List Shopify collections |
| `page` | `page` | `shopify.page` | `GET /shopify/pages/{handle}` | `handle` (path, required), `url` (query, required) | Get Shopify page |
| `pages` | `pages` | `shopify.pages` | `GET /shopify/pages` | `url` (query, required), `page` (query, optional), `limit` (query, optional) | List Shopify pages |
| `product` | `product` | `shopify.product` | `GET /shopify/products/{handle}` | `handle` (path, required), `url` (query, required) | Get Shopify product |
| `productRecommendations` | `product_recommendations` | `shopify.product_recommendations` | `GET /shopify/products/{handle}/recommendations` | `handle` (path, required), `url` (query, required), `limit` (query, optional), `intent` (query, optional; values: `related`, `complementary`) | List Shopify product recommendations |
| `products` | `products` | `shopify.products` | `GET /shopify/products` | `url` (query, required), `page` (query, optional), `limit` (query, optional), `sortBy` (query, optional; values: `sortLTH`, `sortHTL`, `newest`), `sort_by` (query, optional; values: `manual`, `best-selling`, `title-ascending`, `title-descending`, `price-ascending`, `price-descending`, `created-ascending`, `created-descending`), `min_price` (query, optional), `max_price` (query, optional), `product_type` (query, optional), `in_stock_only` (query, optional), `option_size` (query, optional) | List Shopify products |
| `searchSuggest` | `search_suggest` | `shopify.search_suggest` | `GET /shopify/search/suggest` | `url` (query, required), `q` (query, required), `types` (query, optional), `limit` (query, optional) | Get Shopify search suggestions |
| `sitemaps` | `sitemaps` | `shopify.sitemaps` | `GET /shopify/sitemaps` | `url` (query, required) | List Shopify sitemaps |
| `sitemapUrls` | `sitemap_urls` | `shopify.sitemap_urls` | `GET /shopify/sitemap/urls` | `url` (query, required), `type` (query, optional; values: `all`, `products`, `collections`, `pages`, `blogs`, `agentic_discovery`, `other`), `limit` (query, optional) | List Shopify sitemap URLs |
| `store` | `store` | `shopify.store` | `GET /shopify/store` | `url` (query, required) | Get Shopify store metadata |

## Client forms

- JavaScript: import `ShopifyClient` (also exported as `Client`) from `@crawlora-org/shopify`; use `new ShopifyClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `ShopifyClient` (also exported as `Client`) from `crawlora_shopify`; use `with ShopifyClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncShopifyClient`, used with `async with` and `await`.
- Rust: add `crawlora-shopify` with Cargo; import `Client` and the generated operation parameter struct, then call `client.shopify.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-shopify/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
