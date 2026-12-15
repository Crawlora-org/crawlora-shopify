# Shopify clients for Crawlora

Official Crawlora client packages for the hosted Shopify API. Access 11 API endpoints covering store metadata, products, collections, pages, and sitemaps from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape Shopify locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by Shopify or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopify-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopify-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopify-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopify-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/shopify`](javascript/README.md)
- Python: [`crawlora-shopify`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-shopify`](go.mod)
- Ruby: [`crawlora-shopify`](ruby/README.md)
- Java: [`net.crawlora:crawlora-shopify:0.1.0`](java/README.md)
- PHP: [`crawlora/shopify`](php/README.md)
- Rust: [`crawlora-shopify`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopify-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopify-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopify-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 11 selected public Shopify API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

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

## License

MIT. See [LICENSE](LICENSE).
