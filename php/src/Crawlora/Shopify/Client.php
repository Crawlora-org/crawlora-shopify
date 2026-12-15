<?php

declare(strict_types=1);

namespace Crawlora\Shopify;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'shopify';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 11;
    public const OPERATION_IDS = ["shopify-collection-products", "shopify-collections", "shopify-page", "shopify-pages", "shopify-product", "shopify-product-recommendations", "shopify-products", "shopify-search-suggest", "shopify-sitemap-urls", "shopify-sitemaps", "shopify-store"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"shopify-collection-products": {"bodyParam": null, "bodyRequired": false, "id": "shopify-collection-products", "method": "GET", "params": [{"description": "Collection handle", "in": "path", "name": "handle", "required": true, "type": "string", "x-example": "mens"}, {"description": "Shopify storefront URL", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://www.allbirds.com"}, {"description": "1-based page, defaults to 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Maximum products, defaults to 50 and supports up to 250", "in": "query", "name": "limit", "type": "integer", "x-example": 50}, {"description": "SSR-fallback transport only (transport_mode ssr_embedded). Allowed values: sortLTH, sortHTL, newest. Omit for the storefront's default relevancy order. Rejected as an invalid param for classic-transport stores.", "enum": ["sortLTH", "sortHTL", "newest"], "in": "query", "name": "sortBy", "type": "string", "x-example": "sortLTH"}, {"description": "Storefront-filtering transport. Allowed values: manual, best-selling, title-ascending, title-descending, price-ascending, price-descending, created-ascending, created-descending. Omit for the collection's own default order.", "enum": ["manual", "best-selling", "title-ascending", "title-descending", "price-ascending", "price-descending", "created-ascending", "created-descending"], "in": "query", "name": "sort_by", "type": "string", "x-example": "price-ascending"}, {"description": "Storefront-filtering transport. Minimum price (inclusive), in the storefront's display currency's major unit.", "in": "query", "name": "min_price", "type": "number", "x-example": 10}, {"description": "Storefront-filtering transport. Maximum price (inclusive), in the storefront's display currency's major unit.", "in": "query", "name": "max_price", "type": "number", "x-example": 100}, {"description": "Storefront-filtering transport, comma-separated. Exact product-type display strings from the storefront's own Product Type facet -- see facets.product_type in an unfiltered response for the live value set.", "in": "query", "name": "product_type", "type": "string", "x-example": "Hats,T-Shirts"}, {"description": "Storefront-filtering transport. true restricts to currently in-stock items only.", "in": "query", "name": "in_stock_only", "type": "boolean", "x-example": true}, {"description": "Storefront-filtering transport. Example dynamic variant-option filter: comma-separated exact display values for the storefront's own size option (e.g. option_size=Small,Medium). Any variant option name is accepted the same way (option_color, ...) -- see facets in an unfiltered response for the live option names/values per store.", "in": "query", "name": "option_size", "type": "string", "x-example": "Small,Medium"}], "path": "/shopify/collections/{handle}/products", "pathParams": ["handle"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}, {"enum": ["sortLTH", "sortHTL", "newest"], "in": "query", "name": "sortBy", "type": "string"}, {"enum": ["manual", "best-selling", "title-ascending", "title-descending", "price-ascending", "price-descending", "created-ascending", "created-descending"], "in": "query", "name": "sort_by", "type": "string"}, {"in": "query", "name": "min_price", "type": "number"}, {"in": "query", "name": "max_price", "type": "number"}, {"in": "query", "name": "product_type", "type": "string"}, {"in": "query", "name": "in_stock_only", "type": "boolean"}, {"in": "query", "name": "option_size", "type": "string"}], "security": ["ApiKeyAuth"]}, "shopify-collections": {"bodyParam": null, "bodyRequired": false, "id": "shopify-collections", "method": "GET", "params": [{"description": "Shopify storefront URL", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://www.allbirds.com"}, {"description": "1-based page, defaults to 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Maximum collections, defaults to 50 and supports up to 250", "in": "query", "name": "limit", "type": "integer", "x-example": 50}], "path": "/shopify/collections", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "shopify-page": {"bodyParam": null, "bodyRequired": false, "id": "shopify-page", "method": "GET", "params": [{"description": "Page handle", "in": "path", "name": "handle", "required": true, "type": "string", "x-example": "accessibility"}, {"description": "Shopify storefront URL", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://www.allbirds.com"}], "path": "/shopify/pages/{handle}", "pathParams": ["handle"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "shopify-pages": {"bodyParam": null, "bodyRequired": false, "id": "shopify-pages", "method": "GET", "params": [{"description": "Shopify storefront URL", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://www.allbirds.com"}, {"description": "1-based page, defaults to 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Maximum pages, defaults to 50 and supports up to 250", "in": "query", "name": "limit", "type": "integer", "x-example": 50}], "path": "/shopify/pages", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "shopify-product": {"bodyParam": null, "bodyRequired": false, "id": "shopify-product", "method": "GET", "params": [{"description": "Product handle", "in": "path", "name": "handle", "required": true, "type": "string", "x-example": "mens-wool-runners"}, {"description": "Shopify storefront URL", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://www.allbirds.com"}], "path": "/shopify/products/{handle}", "pathParams": ["handle"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "shopify-product-recommendations": {"bodyParam": null, "bodyRequired": false, "id": "shopify-product-recommendations", "method": "GET", "params": [{"description": "Product handle", "in": "path", "name": "handle", "required": true, "type": "string", "x-example": "mens-wool-runners"}, {"description": "Shopify storefront URL", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://www.allbirds.com"}, {"description": "Maximum products, defaults to 10 and supports up to 20", "in": "query", "name": "limit", "type": "integer", "x-example": 10}, {"description": "Recommendation intent. Allowed values: related, complementary", "enum": ["related", "complementary"], "in": "query", "name": "intent", "type": "string", "x-example": "related"}], "path": "/shopify/products/{handle}/recommendations", "pathParams": ["handle"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"enum": ["related", "complementary"], "in": "query", "name": "intent", "type": "string"}], "security": ["ApiKeyAuth"]}, "shopify-products": {"bodyParam": null, "bodyRequired": false, "id": "shopify-products", "method": "GET", "params": [{"description": "Shopify storefront URL", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://www.allbirds.com"}, {"description": "1-based page, defaults to 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Maximum products, defaults to 50 and supports up to 250", "in": "query", "name": "limit", "type": "integer", "x-example": 50}, {"description": "SSR-fallback transport only (transport_mode ssr_embedded). Allowed values: sortLTH, sortHTL, newest. Omit for the storefront's default relevancy order. Rejected as an invalid param for classic-transport stores.", "enum": ["sortLTH", "sortHTL", "newest"], "in": "query", "name": "sortBy", "type": "string", "x-example": "sortLTH"}, {"description": "Storefront-filtering transport. Allowed values: manual, best-selling, title-ascending, title-descending, price-ascending, price-descending, created-ascending, created-descending. Omit for the collection's own default order.", "enum": ["manual", "best-selling", "title-ascending", "title-descending", "price-ascending", "price-descending", "created-ascending", "created-descending"], "in": "query", "name": "sort_by", "type": "string", "x-example": "price-ascending"}, {"description": "Storefront-filtering transport. Minimum price (inclusive), in the storefront's display currency's major unit.", "in": "query", "name": "min_price", "type": "number", "x-example": 10}, {"description": "Storefront-filtering transport. Maximum price (inclusive), in the storefront's display currency's major unit.", "in": "query", "name": "max_price", "type": "number", "x-example": 100}, {"description": "Storefront-filtering transport, comma-separated. Exact product-type display strings from the storefront's own Product Type facet -- see facets.product_type in an unfiltered response for the live value set.", "in": "query", "name": "product_type", "type": "string", "x-example": "Hats,T-Shirts"}, {"description": "Storefront-filtering transport. true restricts to currently in-stock items only.", "in": "query", "name": "in_stock_only", "type": "boolean", "x-example": true}, {"description": "Storefront-filtering transport. Example dynamic variant-option filter: comma-separated exact display values for the storefront's own size option (e.g. option_size=Small,Medium). Any variant option name is accepted the same way (option_color, ...) -- see facets in an unfiltered response for the live option names/values per store.", "in": "query", "name": "option_size", "type": "string", "x-example": "Small,Medium"}], "path": "/shopify/products", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}, {"enum": ["sortLTH", "sortHTL", "newest"], "in": "query", "name": "sortBy", "type": "string"}, {"enum": ["manual", "best-selling", "title-ascending", "title-descending", "price-ascending", "price-descending", "created-ascending", "created-descending"], "in": "query", "name": "sort_by", "type": "string"}, {"in": "query", "name": "min_price", "type": "number"}, {"in": "query", "name": "max_price", "type": "number"}, {"in": "query", "name": "product_type", "type": "string"}, {"in": "query", "name": "in_stock_only", "type": "boolean"}, {"in": "query", "name": "option_size", "type": "string"}], "security": ["ApiKeyAuth"]}, "shopify-search-suggest": {"bodyParam": null, "bodyRequired": false, "id": "shopify-search-suggest", "method": "GET", "params": [{"description": "Shopify storefront URL", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://www.allbirds.com"}, {"description": "Search query", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "wool"}, {"description": "Comma-separated suggestion types. Allowed values: product, collection, query", "in": "query", "name": "types", "type": "string", "x-example": "product,collection,query"}, {"description": "Maximum results per type, defaults to 10 and supports up to 20", "in": "query", "name": "limit", "type": "integer", "x-example": 10}], "path": "/shopify/search/suggest", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}, {"in": "query", "name": "q", "required": true, "type": "string"}, {"in": "query", "name": "types", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "shopify-sitemap-urls": {"bodyParam": null, "bodyRequired": false, "id": "shopify-sitemap-urls", "method": "GET", "params": [{"description": "Shopify storefront URL", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://www.allbirds.com"}, {"description": "Sitemap type. Allowed values: all, products, collections, pages, blogs, agentic_discovery, other", "enum": ["all", "products", "collections", "pages", "blogs", "agentic_discovery", "other"], "in": "query", "name": "type", "type": "string", "x-example": "products"}, {"description": "Maximum URL entries, defaults to 50 and supports up to 250", "in": "query", "name": "limit", "type": "integer", "x-example": 50}], "path": "/shopify/sitemap/urls", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}, {"enum": ["all", "products", "collections", "pages", "blogs", "agentic_discovery", "other"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "shopify-sitemaps": {"bodyParam": null, "bodyRequired": false, "id": "shopify-sitemaps", "method": "GET", "params": [{"description": "Shopify storefront URL", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://www.allbirds.com"}], "path": "/shopify/sitemaps", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "shopify-store": {"bodyParam": null, "bodyRequired": false, "id": "shopify-store", "method": "GET", "params": [{"description": "Shopify storefront URL", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://www.allbirds.com"}], "path": "/shopify/store", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-shopify-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function collections(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("shopify-collections", $params, $responseType);
    }
    public function collection_products(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("shopify-collection-products", $params, $responseType);
    }
    public function pages(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("shopify-pages", $params, $responseType);
    }
    public function page(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("shopify-page", $params, $responseType);
    }
    public function products(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("shopify-products", $params, $responseType);
    }
    public function product(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("shopify-product", $params, $responseType);
    }
    public function product_recommendations(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("shopify-product-recommendations", $params, $responseType);
    }
    public function search_suggest(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("shopify-search-suggest", $params, $responseType);
    }
    public function sitemap_urls(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("shopify-sitemap-urls", $params, $responseType);
    }
    public function sitemaps(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("shopify-sitemaps", $params, $responseType);
    }
    public function store(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("shopify-store", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
