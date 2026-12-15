# Crawlora Shopify Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `11`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| shopify | `shopify.collections` | `shopify-collections` | `GET /shopify/collections` | `url` (query String required)<br>`page` (query i64)<br>`limit` (query i64) | `ApiKeyAuth` | `ShopifyCollectionsResponse` |  |
| shopify | `shopify.collection_products` | `shopify-collection-products` | `GET /shopify/collections/{handle}/products` | `handle` (path String required)<br>`url` (query String required)<br>`page` (query i64)<br>`limit` (query i64)<br>`sortBy` (query String enum{sortLTH, sortHTL, newest})<br>`sort_by` (query String enum{manual, best-selling, title-ascending, title-descending, price-ascending, price-descending, created-ascending, created-descending})<br>`min_price` (query f64)<br>`max_price` (query f64)<br>`product_type` (query String)<br>`in_stock_only` (query bool)<br>`option_size` (query String) | `ApiKeyAuth` | `ShopifyCollectionProductsResponse` |  |
| shopify | `shopify.pages` | `shopify-pages` | `GET /shopify/pages` | `url` (query String required)<br>`page` (query i64)<br>`limit` (query i64) | `ApiKeyAuth` | `ShopifyPagesResponse` |  |
| shopify | `shopify.page` | `shopify-page` | `GET /shopify/pages/{handle}` | `handle` (path String required)<br>`url` (query String required) | `ApiKeyAuth` | `ShopifyPageResponse` |  |
| shopify | `shopify.products` | `shopify-products` | `GET /shopify/products` | `url` (query String required)<br>`page` (query i64)<br>`limit` (query i64)<br>`sortBy` (query String enum{sortLTH, sortHTL, newest})<br>`sort_by` (query String enum{manual, best-selling, title-ascending, title-descending, price-ascending, price-descending, created-ascending, created-descending})<br>`min_price` (query f64)<br>`max_price` (query f64)<br>`product_type` (query String)<br>`in_stock_only` (query bool)<br>`option_size` (query String) | `ApiKeyAuth` | `ShopifyProductsResponse` |  |
| shopify | `shopify.product` | `shopify-product` | `GET /shopify/products/{handle}` | `handle` (path String required)<br>`url` (query String required) | `ApiKeyAuth` | `ShopifyProductResponse` |  |
| shopify | `shopify.product_recommendations` | `shopify-product-recommendations` | `GET /shopify/products/{handle}/recommendations` | `handle` (path String required)<br>`url` (query String required)<br>`limit` (query i64)<br>`intent` (query String enum{related, complementary}) | `ApiKeyAuth` | `ShopifyProductRecommendationsResponse` |  |
| shopify | `shopify.search_suggest` | `shopify-search-suggest` | `GET /shopify/search/suggest` | `url` (query String required)<br>`q` (query String required)<br>`types` (query String)<br>`limit` (query i64) | `ApiKeyAuth` | `ShopifySearchSuggestResponse` |  |
| shopify | `shopify.sitemap_urls` | `shopify-sitemap-urls` | `GET /shopify/sitemap/urls` | `url` (query String required)<br>`type` (query String enum{all, products, collections, pages, blogs, agentic_discovery, other})<br>`limit` (query i64) | `ApiKeyAuth` | `ShopifySitemapUrlsResponse` |  |
| shopify | `shopify.sitemaps` | `shopify-sitemaps` | `GET /shopify/sitemaps` | `url` (query String required) | `ApiKeyAuth` | `ShopifySitemapsResponse` |  |
| shopify | `shopify.store` | `shopify-store` | `GET /shopify/store` | `url` (query String required) | `ApiKeyAuth` | `ShopifyStoreResponse` |  |
