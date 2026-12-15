# Crawlora Shopify API client for PHP (`crawlora/shopify`)

This PHP package calls Crawlora's hosted Shopify API at `https://api.crawlora.net/api/v1`. It exposes 11 endpoints covering store metadata, products, collections, pages, and sitemaps. It does not call or scrape Shopify directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopify-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopify-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopify-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopify-php-pricing)

## Install

```sh
composer require crawlora/shopify
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopify-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopify-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Shopify\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("shopify-store", ['url' => 'https://www.allbirds.com']);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 11 API operations.

## Supported Shopify API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-shopify/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopify-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopify-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-shopify). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-shopify/blob/main/docs/usage.md).
