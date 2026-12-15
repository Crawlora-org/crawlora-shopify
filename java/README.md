# Crawlora Shopify API client for Java

The official Java client for Crawlora's hosted Shopify API. It exposes 11 endpoints covering store metadata, products, collections, pages, and sitemaps. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopify-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopify-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopify-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopify-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-shopify</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopify-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopify-java-console) to get an API key.

```java
import net.crawlora.shopify.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.store(Map.ofEntries(Map.entry("url", "https://www.allbirds.com")));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported Shopify API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-shopify/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopify-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-shopify)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopify-java-api-docs)
