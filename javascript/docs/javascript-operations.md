# Crawlora Shopify JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `11`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| shopify | `shopify.collections` | `shopify-collections` | `GET /shopify/collections` | `url` (query string required)<br>`page` (query number)<br>`limit` (query number) | `ApiKeyAuth` | `ShopifyCollectionsResponse` |  |
| shopify | `shopify.collectionProducts` | `shopify-collection-products` | `GET /shopify/collections/{handle}/products` | `handle` (path string required)<br>`url` (query string required)<br>`page` (query number)<br>`limit` (query number)<br>`sortBy` (query "sortLTH" \| "sortHTL" \| "newest")<br>`sort_by` (query "manual" \| "best-selling" \| "title-ascending" \| "title-descending" \| "price-ascending" \| "price-descending" \| "created-ascending" \| "created-descending")<br>`min_price` (query number)<br>`max_price` (query number)<br>`product_type` (query string)<br>`in_stock_only` (query boolean)<br>`option_size` (query string) | `ApiKeyAuth` | `ShopifyCollectionProductsResponse` |  |
| shopify | `shopify.pages` | `shopify-pages` | `GET /shopify/pages` | `url` (query string required)<br>`page` (query number)<br>`limit` (query number) | `ApiKeyAuth` | `ShopifyPagesResponse` |  |
| shopify | `shopify.page` | `shopify-page` | `GET /shopify/pages/{handle}` | `handle` (path string required)<br>`url` (query string required) | `ApiKeyAuth` | `ShopifyPageResponse` |  |
| shopify | `shopify.products` | `shopify-products` | `GET /shopify/products` | `url` (query string required)<br>`page` (query number)<br>`limit` (query number)<br>`sortBy` (query "sortLTH" \| "sortHTL" \| "newest")<br>`sort_by` (query "manual" \| "best-selling" \| "title-ascending" \| "title-descending" \| "price-ascending" \| "price-descending" \| "created-ascending" \| "created-descending")<br>`min_price` (query number)<br>`max_price` (query number)<br>`product_type` (query string)<br>`in_stock_only` (query boolean)<br>`option_size` (query string) | `ApiKeyAuth` | `ShopifyProductsResponse` |  |
| shopify | `shopify.product` | `shopify-product` | `GET /shopify/products/{handle}` | `handle` (path string required)<br>`url` (query string required) | `ApiKeyAuth` | `ShopifyProductResponse` |  |
| shopify | `shopify.productRecommendations` | `shopify-product-recommendations` | `GET /shopify/products/{handle}/recommendations` | `handle` (path string required)<br>`url` (query string required)<br>`limit` (query number)<br>`intent` (query "related" \| "complementary") | `ApiKeyAuth` | `ShopifyProductRecommendationsResponse` |  |
| shopify | `shopify.searchSuggest` | `shopify-search-suggest` | `GET /shopify/search/suggest` | `url` (query string required)<br>`q` (query string required)<br>`types` (query string)<br>`limit` (query number) | `ApiKeyAuth` | `ShopifySearchSuggestResponse` |  |
| shopify | `shopify.sitemapUrls` | `shopify-sitemap-urls` | `GET /shopify/sitemap/urls` | `url` (query string required)<br>`type` (query "all" \| "products" \| "collections" \| "pages" \| "blogs" \| "agentic_discovery" \| "other")<br>`limit` (query number) | `ApiKeyAuth` | `ShopifySitemapUrlsResponse` |  |
| shopify | `shopify.sitemaps` | `shopify-sitemaps` | `GET /shopify/sitemaps` | `url` (query string required) | `ApiKeyAuth` | `ShopifySitemapsResponse` |  |
| shopify | `shopify.store` | `shopify-store` | `GET /shopify/store` | `url` (query string required) | `ApiKeyAuth` | `ShopifyStoreResponse` |  |
