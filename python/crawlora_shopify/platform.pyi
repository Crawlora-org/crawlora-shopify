from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelShopifyStoreResponseDoc = TypedDict('ModelShopifyStoreResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelShopifyStoreResponse],
    'msg': NotRequired[str],
}, total=False)

ModelShopifyStoreResponse = TypedDict('ModelShopifyStoreResponse', {
    'city': NotRequired[str],
    'country': NotRequired[str],
    'currency': NotRequired[str],
    'description': NotRequired[str],
    'domain': NotRequired[str],
    'myshopify_domain': NotRequired[str],
    'name': NotRequired[str],
    'province': NotRequired[str],
    'published_collections_count': NotRequired[int],
    'published_products_count': NotRequired[int],
    'requested_url': NotRequired[str],
    'source_domain': NotRequired[str],
    'source_url': NotRequired[str],
    'transport_mode': NotRequired[Literal['ssr_embedded']],
}, total=False)

ModelShopifySitemapIndexResponseDoc = TypedDict('ModelShopifySitemapIndexResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelShopifySitemapIndexResponse],
    'msg': NotRequired[str],
}, total=False)

ModelShopifySitemapIndexResponse = TypedDict('ModelShopifySitemapIndexResponse', {
    'sitemaps': NotRequired[list[ModelShopifySitemapItem]],
    'source_url': NotRequired[str],
    'store_url': NotRequired[str],
}, total=False)

ModelShopifySitemapItem = TypedDict('ModelShopifySitemapItem', {
    'loc': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelShopifySitemapUrlsResponseDoc = TypedDict('ModelShopifySitemapUrlsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelShopifySitemapUrlsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelShopifySitemapUrlsResponse = TypedDict('ModelShopifySitemapUrlsResponse', {
    'limit': NotRequired[int],
    'source_url': NotRequired[str],
    'store_url': NotRequired[str],
    'type': NotRequired[str],
    'urls': NotRequired[list[ModelShopifySitemapUrlitem]],
}, total=False)

ModelShopifySitemapUrlitem = TypedDict('ModelShopifySitemapUrlitem', {
    'changefreq': NotRequired[str],
    'handle': NotRequired[str],
    'images': NotRequired[list[ModelShopifySitemapImage]],
    'lastmod': NotRequired[str],
    'loc': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelShopifySitemapImage = TypedDict('ModelShopifySitemapImage', {
    'caption': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelShopifySearchSuggestResponseDoc = TypedDict('ModelShopifySearchSuggestResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelShopifySearchSuggestResponse],
    'msg': NotRequired[str],
}, total=False)

ModelShopifySearchSuggestResponse = TypedDict('ModelShopifySearchSuggestResponse', {
    'collections': NotRequired[list[ModelShopifyCollectionItem]],
    'limit': NotRequired[int],
    'products': NotRequired[list[ModelShopifyProductItem]],
    'queries': NotRequired[list[ModelShopifySearchQueryItem]],
    'query': NotRequired[str],
    'source_url': NotRequired[str],
    'store_url': NotRequired[str],
    'types': NotRequired[list[str]],
}, total=False)

ModelShopifySearchQueryItem = TypedDict('ModelShopifySearchQueryItem', {
    'text': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelShopifyProductItem = TypedDict('ModelShopifyProductItem', {
    'available': NotRequired[bool],
    'body_html': NotRequired[str],
    'canonical_colour': NotRequired[str],
    'collection_tags': NotRequired[list[str]],
    'colour': NotRequired[str],
    'compare_at_price': NotRequired[float],
    'condition': NotRequired[str],
    'created_at': NotRequired[str],
    'description': NotRequired[str],
    'discount_percentage': NotRequired[float],
    'featured_image': NotRequired[str],
    'handle': NotRequired[str],
    'id': NotRequired[str],
    'images': NotRequired[list[ModelShopifyImageItem]],
    'labels': NotRequired[list[str]],
    'options': NotRequired[list[ModelShopifyOptionItem]],
    'price': NotRequired[float],
    'product_type': NotRequired[str],
    'published_at': NotRequired[str],
    'rating': NotRequired[float],
    'rating_count': NotRequired[int],
    'tags': NotRequired[list[str]],
    'title': NotRequired[str],
    'updated_at': NotRequired[str],
    'url': NotRequired[str],
    'variants': NotRequired[list[ModelShopifyVariantItem]],
    'vendor': NotRequired[str],
}, total=False)

ModelShopifyVariantItem = TypedDict('ModelShopifyVariantItem', {
    'available': NotRequired[bool],
    'barcode': NotRequired[str],
    'compare_at_price': NotRequired[float],
    'created_at': NotRequired[str],
    'featured_image': NotRequired[str],
    'grams': NotRequired[int],
    'id': NotRequired[str],
    'inventory_quantity': NotRequired[int],
    'option1': NotRequired[str],
    'option2': NotRequired[str],
    'option3': NotRequired[str],
    'position': NotRequired[int],
    'price': NotRequired[float],
    'product_id': NotRequired[str],
    'requires_shipping': NotRequired[bool],
    'sku': NotRequired[str],
    'taxable': NotRequired[bool],
    'title': NotRequired[str],
    'updated_at': NotRequired[str],
}, total=False)

ModelShopifyOptionItem = TypedDict('ModelShopifyOptionItem', {
    'name': NotRequired[str],
    'position': NotRequired[int],
    'values': NotRequired[list[str]],
}, total=False)

ModelShopifyImageItem = TypedDict('ModelShopifyImageItem', {
    'alt': NotRequired[str],
    'created_at': NotRequired[str],
    'height': NotRequired[int],
    'id': NotRequired[str],
    'position': NotRequired[int],
    'updated_at': NotRequired[str],
    'url': NotRequired[str],
    'variant_ids': NotRequired[list[str]],
    'width': NotRequired[int],
}, total=False)

ModelShopifyCollectionItem = TypedDict('ModelShopifyCollectionItem', {
    'body_html': NotRequired[str],
    'created_at': NotRequired[str],
    'description': NotRequired[str],
    'handle': NotRequired[str],
    'id': NotRequired[str],
    'products_count': NotRequired[int],
    'published_at': NotRequired[str],
    'title': NotRequired[str],
    'updated_at': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelShopifyProductRecommendationsResponseDoc = TypedDict('ModelShopifyProductRecommendationsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelShopifyProductRecommendationsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelShopifyProductRecommendationsResponse = TypedDict('ModelShopifyProductRecommendationsResponse', {
    'handle': NotRequired[str],
    'intent': NotRequired[str],
    'limit': NotRequired[int],
    'product_id': NotRequired[str],
    'products': NotRequired[list[ModelShopifyProductItem]],
    'source_url': NotRequired[str],
    'store_url': NotRequired[str],
    'transport_mode': NotRequired[Literal['ssr_embedded']],
}, total=False)

ModelShopifyProductResponseDoc = TypedDict('ModelShopifyProductResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelShopifyProductResponse],
    'msg': NotRequired[str],
}, total=False)

ModelShopifyProductResponse = TypedDict('ModelShopifyProductResponse', {
    'product': NotRequired[ModelShopifyProductItem],
    'source_url': NotRequired[str],
    'store_url': NotRequired[str],
    'transport_mode': NotRequired[Literal['ssr_embedded']],
}, total=False)

ModelShopifyProductsResponseDoc = TypedDict('ModelShopifyProductsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelShopifyProductsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelShopifyProductsResponse = TypedDict('ModelShopifyProductsResponse', {
    'facets': NotRequired[dict[str, dict[str, int]]],
    'facets_stats': NotRequired[dict[str, ModelShopifyFacetStat]],
    'filters': NotRequired[dict[str, list[str]]],
    'in_stock_only': NotRequired[bool],
    'limit': NotRequired[int],
    'max_price': NotRequired[float],
    'min_price': NotRequired[float],
    'page': NotRequired[int],
    'product_type': NotRequired[list[str]],
    'products': NotRequired[list[ModelShopifyProductItem]],
    'sort': NotRequired[Literal['sortLTH', 'sortHTL', 'newest']],
    'sort_by': NotRequired[Literal['manual', 'best-selling', 'title-ascending', 'title-descending', 'price-ascending', 'price-descending', 'created-ascending', 'created-descending']],
    'source_url': NotRequired[str],
    'store_url': NotRequired[str],
    'total_items': NotRequired[int],
    'total_pages': NotRequired[int],
    'transport_mode': NotRequired[Literal['ssr_embedded', 'storefront_filtered']],
    'variant_options': NotRequired[dict[str, list[str]]],
}, total=False)

ModelShopifyFacetStat = TypedDict('ModelShopifyFacetStat', {
    'avg': NotRequired[float],
    'max': NotRequired[float],
    'min': NotRequired[float],
}, total=False)

ModelShopifyPageResponseDoc = TypedDict('ModelShopifyPageResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelShopifyPageResponse],
    'msg': NotRequired[str],
}, total=False)

ModelShopifyPageResponse = TypedDict('ModelShopifyPageResponse', {
    'page': NotRequired[ModelShopifyPageItem],
    'source_url': NotRequired[str],
    'store_url': NotRequired[str],
    'transport_mode': NotRequired[Literal['ssr_embedded']],
}, total=False)

ModelShopifyPageItem = TypedDict('ModelShopifyPageItem', {
    'body_html': NotRequired[str],
    'content': NotRequired[str],
    'created_at': NotRequired[str],
    'handle': NotRequired[str],
    'id': NotRequired[str],
    'published_at': NotRequired[str],
    'title': NotRequired[str],
    'updated_at': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelShopifyPagesResponseDoc = TypedDict('ModelShopifyPagesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelShopifyPagesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelShopifyPagesResponse = TypedDict('ModelShopifyPagesResponse', {
    'limit': NotRequired[int],
    'page': NotRequired[int],
    'pages': NotRequired[list[ModelShopifyPageItem]],
    'source_url': NotRequired[str],
    'store_url': NotRequired[str],
    'transport_mode': NotRequired[Literal['ssr_embedded']],
}, total=False)

ModelShopifyCollectionProductsResponseDoc = TypedDict('ModelShopifyCollectionProductsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelShopifyCollectionProductsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelShopifyCollectionProductsResponse = TypedDict('ModelShopifyCollectionProductsResponse', {
    'collection': NotRequired[str],
    'facets': NotRequired[dict[str, dict[str, int]]],
    'facets_stats': NotRequired[dict[str, ModelShopifyFacetStat]],
    'filters': NotRequired[dict[str, list[str]]],
    'in_stock_only': NotRequired[bool],
    'limit': NotRequired[int],
    'max_price': NotRequired[float],
    'min_price': NotRequired[float],
    'page': NotRequired[int],
    'product_type': NotRequired[list[str]],
    'products': NotRequired[list[ModelShopifyProductItem]],
    'sort': NotRequired[Literal['sortLTH', 'sortHTL', 'newest']],
    'sort_by': NotRequired[Literal['manual', 'best-selling', 'title-ascending', 'title-descending', 'price-ascending', 'price-descending', 'created-ascending', 'created-descending']],
    'source_url': NotRequired[str],
    'store_url': NotRequired[str],
    'total_items': NotRequired[int],
    'total_pages': NotRequired[int],
    'transport_mode': NotRequired[Literal['ssr_embedded', 'storefront_filtered']],
    'variant_options': NotRequired[dict[str, list[str]]],
}, total=False)

ModelShopifyCollectionsResponseDoc = TypedDict('ModelShopifyCollectionsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelShopifyCollectionsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelShopifyCollectionsResponse = TypedDict('ModelShopifyCollectionsResponse', {
    'collections': NotRequired[list[ModelShopifyCollectionItem]],
    'limit': NotRequired[int],
    'page': NotRequired[int],
    'source_url': NotRequired[str],
    'store_url': NotRequired[str],
    'transport_mode': NotRequired[Literal['ssr_embedded']],
}, total=False)

ShopifyCollectionsResponse = ModelShopifyCollectionsResponseDoc
ShopifyCollectionsParams = TypedDict('ShopifyCollectionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'url': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

ShopifyCollectionProductsResponse = ModelShopifyCollectionProductsResponseDoc
ShopifyCollectionProductsParams = TypedDict('ShopifyCollectionProductsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'handle': Required[str],
    'url': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'sortBy': NotRequired[Literal['sortLTH', 'sortHTL', 'newest']],
    'sort_by': NotRequired[Literal['manual', 'best-selling', 'title-ascending', 'title-descending', 'price-ascending', 'price-descending', 'created-ascending', 'created-descending']],
    'min_price': NotRequired[float],
    'max_price': NotRequired[float],
    'product_type': NotRequired[str],
    'in_stock_only': NotRequired[bool],
    'option_size': NotRequired[str],
}, total=False)

ShopifyPagesResponse = ModelShopifyPagesResponseDoc
ShopifyPagesParams = TypedDict('ShopifyPagesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'url': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

ShopifyPageResponse = ModelShopifyPageResponseDoc
ShopifyPageParams = TypedDict('ShopifyPageParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'handle': Required[str],
    'url': Required[str],
}, total=False)

ShopifyProductsResponse = ModelShopifyProductsResponseDoc
ShopifyProductsParams = TypedDict('ShopifyProductsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'url': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'sortBy': NotRequired[Literal['sortLTH', 'sortHTL', 'newest']],
    'sort_by': NotRequired[Literal['manual', 'best-selling', 'title-ascending', 'title-descending', 'price-ascending', 'price-descending', 'created-ascending', 'created-descending']],
    'min_price': NotRequired[float],
    'max_price': NotRequired[float],
    'product_type': NotRequired[str],
    'in_stock_only': NotRequired[bool],
    'option_size': NotRequired[str],
}, total=False)

ShopifyProductResponse = ModelShopifyProductResponseDoc
ShopifyProductParams = TypedDict('ShopifyProductParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'handle': Required[str],
    'url': Required[str],
}, total=False)

ShopifyProductRecommendationsResponse = ModelShopifyProductRecommendationsResponseDoc
ShopifyProductRecommendationsParams = TypedDict('ShopifyProductRecommendationsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'handle': Required[str],
    'url': Required[str],
    'limit': NotRequired[int],
    'intent': NotRequired[Literal['related', 'complementary']],
}, total=False)

ShopifySearchSuggestResponse = ModelShopifySearchSuggestResponseDoc
ShopifySearchSuggestParams = TypedDict('ShopifySearchSuggestParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'url': Required[str],
    'q': Required[str],
    'types': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

ShopifySitemapUrlsResponse = ModelShopifySitemapUrlsResponseDoc
ShopifySitemapUrlsParams = TypedDict('ShopifySitemapUrlsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'url': Required[str],
    'type': NotRequired[Literal['all', 'products', 'collections', 'pages', 'blogs', 'agentic_discovery', 'other']],
    'limit': NotRequired[int],
}, total=False)

ShopifySitemapsResponse = ModelShopifySitemapIndexResponseDoc
ShopifySitemapsParams = TypedDict('ShopifySitemapsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'url': Required[str],
}, total=False)

ShopifyStoreResponse = ModelShopifyStoreResponseDoc
ShopifyStoreParams = TypedDict('ShopifyStoreParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'url': Required[str],
}, total=False)

class ShopifyGroup:
    @overload
    def collections(self, **params: Unpack[ShopifyCollectionsStreamParams]) -> BinaryIO: ...
    @overload
    def collections(self, **params: Unpack[ShopifyCollectionsTextResponseParams]) -> str: ...
    @overload
    def collections(self, **params: Unpack[ShopifyCollectionsDefaultParams]) -> ShopifyCollectionsResponse: ...
    @overload
    def collection_products(self, **params: Unpack[ShopifyCollectionProductsStreamParams]) -> BinaryIO: ...
    @overload
    def collection_products(self, **params: Unpack[ShopifyCollectionProductsTextResponseParams]) -> str: ...
    @overload
    def collection_products(self, **params: Unpack[ShopifyCollectionProductsDefaultParams]) -> ShopifyCollectionProductsResponse: ...
    @overload
    def pages(self, **params: Unpack[ShopifyPagesStreamParams]) -> BinaryIO: ...
    @overload
    def pages(self, **params: Unpack[ShopifyPagesTextResponseParams]) -> str: ...
    @overload
    def pages(self, **params: Unpack[ShopifyPagesDefaultParams]) -> ShopifyPagesResponse: ...
    @overload
    def page(self, **params: Unpack[ShopifyPageStreamParams]) -> BinaryIO: ...
    @overload
    def page(self, **params: Unpack[ShopifyPageTextResponseParams]) -> str: ...
    @overload
    def page(self, **params: Unpack[ShopifyPageDefaultParams]) -> ShopifyPageResponse: ...
    @overload
    def products(self, **params: Unpack[ShopifyProductsStreamParams]) -> BinaryIO: ...
    @overload
    def products(self, **params: Unpack[ShopifyProductsTextResponseParams]) -> str: ...
    @overload
    def products(self, **params: Unpack[ShopifyProductsDefaultParams]) -> ShopifyProductsResponse: ...
    @overload
    def product(self, **params: Unpack[ShopifyProductStreamParams]) -> BinaryIO: ...
    @overload
    def product(self, **params: Unpack[ShopifyProductTextResponseParams]) -> str: ...
    @overload
    def product(self, **params: Unpack[ShopifyProductDefaultParams]) -> ShopifyProductResponse: ...
    @overload
    def product_recommendations(self, **params: Unpack[ShopifyProductRecommendationsStreamParams]) -> BinaryIO: ...
    @overload
    def product_recommendations(self, **params: Unpack[ShopifyProductRecommendationsTextResponseParams]) -> str: ...
    @overload
    def product_recommendations(self, **params: Unpack[ShopifyProductRecommendationsDefaultParams]) -> ShopifyProductRecommendationsResponse: ...
    @overload
    def search_suggest(self, **params: Unpack[ShopifySearchSuggestStreamParams]) -> BinaryIO: ...
    @overload
    def search_suggest(self, **params: Unpack[ShopifySearchSuggestTextResponseParams]) -> str: ...
    @overload
    def search_suggest(self, **params: Unpack[ShopifySearchSuggestDefaultParams]) -> ShopifySearchSuggestResponse: ...
    @overload
    def sitemap_urls(self, **params: Unpack[ShopifySitemapUrlsStreamParams]) -> BinaryIO: ...
    @overload
    def sitemap_urls(self, **params: Unpack[ShopifySitemapUrlsTextResponseParams]) -> str: ...
    @overload
    def sitemap_urls(self, **params: Unpack[ShopifySitemapUrlsDefaultParams]) -> ShopifySitemapUrlsResponse: ...
    @overload
    def sitemaps(self, **params: Unpack[ShopifySitemapsStreamParams]) -> BinaryIO: ...
    @overload
    def sitemaps(self, **params: Unpack[ShopifySitemapsTextResponseParams]) -> str: ...
    @overload
    def sitemaps(self, **params: Unpack[ShopifySitemapsDefaultParams]) -> ShopifySitemapsResponse: ...
    @overload
    def store(self, **params: Unpack[ShopifyStoreStreamParams]) -> BinaryIO: ...
    @overload
    def store(self, **params: Unpack[ShopifyStoreTextResponseParams]) -> str: ...
    @overload
    def store(self, **params: Unpack[ShopifyStoreDefaultParams]) -> ShopifyStoreResponse: ...

OperationId = Literal[
    'shopify-collections',
    'shopify-collection-products',
    'shopify-pages',
    'shopify-page',
    'shopify-products',
    'shopify-product',
    'shopify-product-recommendations',
    'shopify-search-suggest',
    'shopify-sitemap-urls',
    'shopify-sitemaps',
    'shopify-store',
]

class CrawloraClient:
    shopify: ShopifyGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['shopify-collections'],
        params: ShopifyCollectionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopifyCollectionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['shopify-collection-products'],
        params: ShopifyCollectionProductsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopifyCollectionProductsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['shopify-pages'],
        params: ShopifyPagesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopifyPagesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['shopify-page'],
        params: ShopifyPageParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopifyPageResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['shopify-products'],
        params: ShopifyProductsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopifyProductsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['shopify-product'],
        params: ShopifyProductParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopifyProductResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['shopify-product-recommendations'],
        params: ShopifyProductRecommendationsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopifyProductRecommendationsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['shopify-search-suggest'],
        params: ShopifySearchSuggestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopifySearchSuggestResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['shopify-sitemap-urls'],
        params: ShopifySitemapUrlsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopifySitemapUrlsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['shopify-sitemaps'],
        params: ShopifySitemapsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopifySitemapsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['shopify-store'],
        params: ShopifyStoreParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopifyStoreResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['shopify-collections'],
        params: ShopifyCollectionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopifyCollectionsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['shopify-collection-products'],
        params: ShopifyCollectionProductsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopifyCollectionProductsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['shopify-pages'],
        params: ShopifyPagesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopifyPagesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['shopify-page'],
        params: ShopifyPageParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopifyPageResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['shopify-products'],
        params: ShopifyProductsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopifyProductsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['shopify-product'],
        params: ShopifyProductParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopifyProductResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['shopify-product-recommendations'],
        params: ShopifyProductRecommendationsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopifyProductRecommendationsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['shopify-search-suggest'],
        params: ShopifySearchSuggestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopifySearchSuggestResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['shopify-sitemap-urls'],
        params: ShopifySitemapUrlsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopifySitemapUrlsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['shopify-sitemaps'],
        params: ShopifySitemapsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopifySitemapsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['shopify-store'],
        params: ShopifyStoreParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopifyStoreResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class ShopifyClient(CrawloraClient):
    def __enter__(self) -> ShopifyClient: ...
    @overload
    def collections(self, **params: Unpack[ShopifyCollectionsStreamParams]) -> BinaryIO: ...
    @overload
    def collections(self, **params: Unpack[ShopifyCollectionsTextResponseParams]) -> str: ...
    @overload
    def collections(self, **params: Unpack[ShopifyCollectionsDefaultParams]) -> ShopifyCollectionsResponse: ...
    @overload
    def collection_products(self, **params: Unpack[ShopifyCollectionProductsStreamParams]) -> BinaryIO: ...
    @overload
    def collection_products(self, **params: Unpack[ShopifyCollectionProductsTextResponseParams]) -> str: ...
    @overload
    def collection_products(self, **params: Unpack[ShopifyCollectionProductsDefaultParams]) -> ShopifyCollectionProductsResponse: ...
    @overload
    def pages(self, **params: Unpack[ShopifyPagesStreamParams]) -> BinaryIO: ...
    @overload
    def pages(self, **params: Unpack[ShopifyPagesTextResponseParams]) -> str: ...
    @overload
    def pages(self, **params: Unpack[ShopifyPagesDefaultParams]) -> ShopifyPagesResponse: ...
    @overload
    def page(self, **params: Unpack[ShopifyPageStreamParams]) -> BinaryIO: ...
    @overload
    def page(self, **params: Unpack[ShopifyPageTextResponseParams]) -> str: ...
    @overload
    def page(self, **params: Unpack[ShopifyPageDefaultParams]) -> ShopifyPageResponse: ...
    @overload
    def products(self, **params: Unpack[ShopifyProductsStreamParams]) -> BinaryIO: ...
    @overload
    def products(self, **params: Unpack[ShopifyProductsTextResponseParams]) -> str: ...
    @overload
    def products(self, **params: Unpack[ShopifyProductsDefaultParams]) -> ShopifyProductsResponse: ...
    @overload
    def product(self, **params: Unpack[ShopifyProductStreamParams]) -> BinaryIO: ...
    @overload
    def product(self, **params: Unpack[ShopifyProductTextResponseParams]) -> str: ...
    @overload
    def product(self, **params: Unpack[ShopifyProductDefaultParams]) -> ShopifyProductResponse: ...
    @overload
    def product_recommendations(self, **params: Unpack[ShopifyProductRecommendationsStreamParams]) -> BinaryIO: ...
    @overload
    def product_recommendations(self, **params: Unpack[ShopifyProductRecommendationsTextResponseParams]) -> str: ...
    @overload
    def product_recommendations(self, **params: Unpack[ShopifyProductRecommendationsDefaultParams]) -> ShopifyProductRecommendationsResponse: ...
    @overload
    def search_suggest(self, **params: Unpack[ShopifySearchSuggestStreamParams]) -> BinaryIO: ...
    @overload
    def search_suggest(self, **params: Unpack[ShopifySearchSuggestTextResponseParams]) -> str: ...
    @overload
    def search_suggest(self, **params: Unpack[ShopifySearchSuggestDefaultParams]) -> ShopifySearchSuggestResponse: ...
    @overload
    def sitemap_urls(self, **params: Unpack[ShopifySitemapUrlsStreamParams]) -> BinaryIO: ...
    @overload
    def sitemap_urls(self, **params: Unpack[ShopifySitemapUrlsTextResponseParams]) -> str: ...
    @overload
    def sitemap_urls(self, **params: Unpack[ShopifySitemapUrlsDefaultParams]) -> ShopifySitemapUrlsResponse: ...
    @overload
    def sitemaps(self, **params: Unpack[ShopifySitemapsStreamParams]) -> BinaryIO: ...
    @overload
    def sitemaps(self, **params: Unpack[ShopifySitemapsTextResponseParams]) -> str: ...
    @overload
    def sitemaps(self, **params: Unpack[ShopifySitemapsDefaultParams]) -> ShopifySitemapsResponse: ...
    @overload
    def store(self, **params: Unpack[ShopifyStoreStreamParams]) -> BinaryIO: ...
    @overload
    def store(self, **params: Unpack[ShopifyStoreTextResponseParams]) -> str: ...
    @overload
    def store(self, **params: Unpack[ShopifyStoreDefaultParams]) -> ShopifyStoreResponse: ...

class AsyncShopifyClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncShopifyClient: ...
    shopify: _AsyncShopifyGroup
    @overload
    async def collections(self, **params: Unpack[ShopifyCollectionsStreamParams]) -> BinaryIO: ...
    @overload
    async def collections(self, **params: Unpack[ShopifyCollectionsTextResponseParams]) -> str: ...
    @overload
    async def collections(self, **params: Unpack[ShopifyCollectionsDefaultParams]) -> ShopifyCollectionsResponse: ...
    @overload
    async def collection_products(self, **params: Unpack[ShopifyCollectionProductsStreamParams]) -> BinaryIO: ...
    @overload
    async def collection_products(self, **params: Unpack[ShopifyCollectionProductsTextResponseParams]) -> str: ...
    @overload
    async def collection_products(self, **params: Unpack[ShopifyCollectionProductsDefaultParams]) -> ShopifyCollectionProductsResponse: ...
    @overload
    async def pages(self, **params: Unpack[ShopifyPagesStreamParams]) -> BinaryIO: ...
    @overload
    async def pages(self, **params: Unpack[ShopifyPagesTextResponseParams]) -> str: ...
    @overload
    async def pages(self, **params: Unpack[ShopifyPagesDefaultParams]) -> ShopifyPagesResponse: ...
    @overload
    async def page(self, **params: Unpack[ShopifyPageStreamParams]) -> BinaryIO: ...
    @overload
    async def page(self, **params: Unpack[ShopifyPageTextResponseParams]) -> str: ...
    @overload
    async def page(self, **params: Unpack[ShopifyPageDefaultParams]) -> ShopifyPageResponse: ...
    @overload
    async def products(self, **params: Unpack[ShopifyProductsStreamParams]) -> BinaryIO: ...
    @overload
    async def products(self, **params: Unpack[ShopifyProductsTextResponseParams]) -> str: ...
    @overload
    async def products(self, **params: Unpack[ShopifyProductsDefaultParams]) -> ShopifyProductsResponse: ...
    @overload
    async def product(self, **params: Unpack[ShopifyProductStreamParams]) -> BinaryIO: ...
    @overload
    async def product(self, **params: Unpack[ShopifyProductTextResponseParams]) -> str: ...
    @overload
    async def product(self, **params: Unpack[ShopifyProductDefaultParams]) -> ShopifyProductResponse: ...
    @overload
    async def product_recommendations(self, **params: Unpack[ShopifyProductRecommendationsStreamParams]) -> BinaryIO: ...
    @overload
    async def product_recommendations(self, **params: Unpack[ShopifyProductRecommendationsTextResponseParams]) -> str: ...
    @overload
    async def product_recommendations(self, **params: Unpack[ShopifyProductRecommendationsDefaultParams]) -> ShopifyProductRecommendationsResponse: ...
    @overload
    async def search_suggest(self, **params: Unpack[ShopifySearchSuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def search_suggest(self, **params: Unpack[ShopifySearchSuggestTextResponseParams]) -> str: ...
    @overload
    async def search_suggest(self, **params: Unpack[ShopifySearchSuggestDefaultParams]) -> ShopifySearchSuggestResponse: ...
    @overload
    async def sitemap_urls(self, **params: Unpack[ShopifySitemapUrlsStreamParams]) -> BinaryIO: ...
    @overload
    async def sitemap_urls(self, **params: Unpack[ShopifySitemapUrlsTextResponseParams]) -> str: ...
    @overload
    async def sitemap_urls(self, **params: Unpack[ShopifySitemapUrlsDefaultParams]) -> ShopifySitemapUrlsResponse: ...
    @overload
    async def sitemaps(self, **params: Unpack[ShopifySitemapsStreamParams]) -> BinaryIO: ...
    @overload
    async def sitemaps(self, **params: Unpack[ShopifySitemapsTextResponseParams]) -> str: ...
    @overload
    async def sitemaps(self, **params: Unpack[ShopifySitemapsDefaultParams]) -> ShopifySitemapsResponse: ...
    @overload
    async def store(self, **params: Unpack[ShopifyStoreStreamParams]) -> BinaryIO: ...
    @overload
    async def store(self, **params: Unpack[ShopifyStoreTextResponseParams]) -> str: ...
    @overload
    async def store(self, **params: Unpack[ShopifyStoreDefaultParams]) -> ShopifyStoreResponse: ...

class _AsyncShopifyGroup:
    @overload
    async def collections(self, **params: Unpack[ShopifyCollectionsStreamParams]) -> BinaryIO: ...
    @overload
    async def collections(self, **params: Unpack[ShopifyCollectionsTextResponseParams]) -> str: ...
    @overload
    async def collections(self, **params: Unpack[ShopifyCollectionsDefaultParams]) -> ShopifyCollectionsResponse: ...
    @overload
    async def collection_products(self, **params: Unpack[ShopifyCollectionProductsStreamParams]) -> BinaryIO: ...
    @overload
    async def collection_products(self, **params: Unpack[ShopifyCollectionProductsTextResponseParams]) -> str: ...
    @overload
    async def collection_products(self, **params: Unpack[ShopifyCollectionProductsDefaultParams]) -> ShopifyCollectionProductsResponse: ...
    @overload
    async def pages(self, **params: Unpack[ShopifyPagesStreamParams]) -> BinaryIO: ...
    @overload
    async def pages(self, **params: Unpack[ShopifyPagesTextResponseParams]) -> str: ...
    @overload
    async def pages(self, **params: Unpack[ShopifyPagesDefaultParams]) -> ShopifyPagesResponse: ...
    @overload
    async def page(self, **params: Unpack[ShopifyPageStreamParams]) -> BinaryIO: ...
    @overload
    async def page(self, **params: Unpack[ShopifyPageTextResponseParams]) -> str: ...
    @overload
    async def page(self, **params: Unpack[ShopifyPageDefaultParams]) -> ShopifyPageResponse: ...
    @overload
    async def products(self, **params: Unpack[ShopifyProductsStreamParams]) -> BinaryIO: ...
    @overload
    async def products(self, **params: Unpack[ShopifyProductsTextResponseParams]) -> str: ...
    @overload
    async def products(self, **params: Unpack[ShopifyProductsDefaultParams]) -> ShopifyProductsResponse: ...
    @overload
    async def product(self, **params: Unpack[ShopifyProductStreamParams]) -> BinaryIO: ...
    @overload
    async def product(self, **params: Unpack[ShopifyProductTextResponseParams]) -> str: ...
    @overload
    async def product(self, **params: Unpack[ShopifyProductDefaultParams]) -> ShopifyProductResponse: ...
    @overload
    async def product_recommendations(self, **params: Unpack[ShopifyProductRecommendationsStreamParams]) -> BinaryIO: ...
    @overload
    async def product_recommendations(self, **params: Unpack[ShopifyProductRecommendationsTextResponseParams]) -> str: ...
    @overload
    async def product_recommendations(self, **params: Unpack[ShopifyProductRecommendationsDefaultParams]) -> ShopifyProductRecommendationsResponse: ...
    @overload
    async def search_suggest(self, **params: Unpack[ShopifySearchSuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def search_suggest(self, **params: Unpack[ShopifySearchSuggestTextResponseParams]) -> str: ...
    @overload
    async def search_suggest(self, **params: Unpack[ShopifySearchSuggestDefaultParams]) -> ShopifySearchSuggestResponse: ...
    @overload
    async def sitemap_urls(self, **params: Unpack[ShopifySitemapUrlsStreamParams]) -> BinaryIO: ...
    @overload
    async def sitemap_urls(self, **params: Unpack[ShopifySitemapUrlsTextResponseParams]) -> str: ...
    @overload
    async def sitemap_urls(self, **params: Unpack[ShopifySitemapUrlsDefaultParams]) -> ShopifySitemapUrlsResponse: ...
    @overload
    async def sitemaps(self, **params: Unpack[ShopifySitemapsStreamParams]) -> BinaryIO: ...
    @overload
    async def sitemaps(self, **params: Unpack[ShopifySitemapsTextResponseParams]) -> str: ...
    @overload
    async def sitemaps(self, **params: Unpack[ShopifySitemapsDefaultParams]) -> ShopifySitemapsResponse: ...
    @overload
    async def store(self, **params: Unpack[ShopifyStoreStreamParams]) -> BinaryIO: ...
    @overload
    async def store(self, **params: Unpack[ShopifyStoreTextResponseParams]) -> str: ...
    @overload
    async def store(self, **params: Unpack[ShopifyStoreDefaultParams]) -> ShopifyStoreResponse: ...

ShopifyCollectionsDefaultParams = TypedDict('ShopifyCollectionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'url': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

ShopifyCollectionsTextResponseParams = TypedDict('ShopifyCollectionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'url': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

ShopifyCollectionsStreamParams = TypedDict('ShopifyCollectionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'url': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

ShopifyCollectionProductsDefaultParams = TypedDict('ShopifyCollectionProductsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'handle': Required[str],
    'url': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'sortBy': NotRequired[Literal['sortLTH', 'sortHTL', 'newest']],
    'sort_by': NotRequired[Literal['manual', 'best-selling', 'title-ascending', 'title-descending', 'price-ascending', 'price-descending', 'created-ascending', 'created-descending']],
    'min_price': NotRequired[float],
    'max_price': NotRequired[float],
    'product_type': NotRequired[str],
    'in_stock_only': NotRequired[bool],
    'option_size': NotRequired[str],
}, total=False)

ShopifyCollectionProductsTextResponseParams = TypedDict('ShopifyCollectionProductsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'handle': Required[str],
    'url': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'sortBy': NotRequired[Literal['sortLTH', 'sortHTL', 'newest']],
    'sort_by': NotRequired[Literal['manual', 'best-selling', 'title-ascending', 'title-descending', 'price-ascending', 'price-descending', 'created-ascending', 'created-descending']],
    'min_price': NotRequired[float],
    'max_price': NotRequired[float],
    'product_type': NotRequired[str],
    'in_stock_only': NotRequired[bool],
    'option_size': NotRequired[str],
}, total=False)

ShopifyCollectionProductsStreamParams = TypedDict('ShopifyCollectionProductsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'handle': Required[str],
    'url': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'sortBy': NotRequired[Literal['sortLTH', 'sortHTL', 'newest']],
    'sort_by': NotRequired[Literal['manual', 'best-selling', 'title-ascending', 'title-descending', 'price-ascending', 'price-descending', 'created-ascending', 'created-descending']],
    'min_price': NotRequired[float],
    'max_price': NotRequired[float],
    'product_type': NotRequired[str],
    'in_stock_only': NotRequired[bool],
    'option_size': NotRequired[str],
}, total=False)

ShopifyPagesDefaultParams = TypedDict('ShopifyPagesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'url': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

ShopifyPagesTextResponseParams = TypedDict('ShopifyPagesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'url': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

ShopifyPagesStreamParams = TypedDict('ShopifyPagesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'url': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

ShopifyPageDefaultParams = TypedDict('ShopifyPageDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'handle': Required[str],
    'url': Required[str],
}, total=False)

ShopifyPageTextResponseParams = TypedDict('ShopifyPageTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'handle': Required[str],
    'url': Required[str],
}, total=False)

ShopifyPageStreamParams = TypedDict('ShopifyPageStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'handle': Required[str],
    'url': Required[str],
}, total=False)

ShopifyProductsDefaultParams = TypedDict('ShopifyProductsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'url': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'sortBy': NotRequired[Literal['sortLTH', 'sortHTL', 'newest']],
    'sort_by': NotRequired[Literal['manual', 'best-selling', 'title-ascending', 'title-descending', 'price-ascending', 'price-descending', 'created-ascending', 'created-descending']],
    'min_price': NotRequired[float],
    'max_price': NotRequired[float],
    'product_type': NotRequired[str],
    'in_stock_only': NotRequired[bool],
    'option_size': NotRequired[str],
}, total=False)

ShopifyProductsTextResponseParams = TypedDict('ShopifyProductsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'url': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'sortBy': NotRequired[Literal['sortLTH', 'sortHTL', 'newest']],
    'sort_by': NotRequired[Literal['manual', 'best-selling', 'title-ascending', 'title-descending', 'price-ascending', 'price-descending', 'created-ascending', 'created-descending']],
    'min_price': NotRequired[float],
    'max_price': NotRequired[float],
    'product_type': NotRequired[str],
    'in_stock_only': NotRequired[bool],
    'option_size': NotRequired[str],
}, total=False)

ShopifyProductsStreamParams = TypedDict('ShopifyProductsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'url': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'sortBy': NotRequired[Literal['sortLTH', 'sortHTL', 'newest']],
    'sort_by': NotRequired[Literal['manual', 'best-selling', 'title-ascending', 'title-descending', 'price-ascending', 'price-descending', 'created-ascending', 'created-descending']],
    'min_price': NotRequired[float],
    'max_price': NotRequired[float],
    'product_type': NotRequired[str],
    'in_stock_only': NotRequired[bool],
    'option_size': NotRequired[str],
}, total=False)

ShopifyProductDefaultParams = TypedDict('ShopifyProductDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'handle': Required[str],
    'url': Required[str],
}, total=False)

ShopifyProductTextResponseParams = TypedDict('ShopifyProductTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'handle': Required[str],
    'url': Required[str],
}, total=False)

ShopifyProductStreamParams = TypedDict('ShopifyProductStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'handle': Required[str],
    'url': Required[str],
}, total=False)

ShopifyProductRecommendationsDefaultParams = TypedDict('ShopifyProductRecommendationsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'handle': Required[str],
    'url': Required[str],
    'limit': NotRequired[int],
    'intent': NotRequired[Literal['related', 'complementary']],
}, total=False)

ShopifyProductRecommendationsTextResponseParams = TypedDict('ShopifyProductRecommendationsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'handle': Required[str],
    'url': Required[str],
    'limit': NotRequired[int],
    'intent': NotRequired[Literal['related', 'complementary']],
}, total=False)

ShopifyProductRecommendationsStreamParams = TypedDict('ShopifyProductRecommendationsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'handle': Required[str],
    'url': Required[str],
    'limit': NotRequired[int],
    'intent': NotRequired[Literal['related', 'complementary']],
}, total=False)

ShopifySearchSuggestDefaultParams = TypedDict('ShopifySearchSuggestDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'url': Required[str],
    'q': Required[str],
    'types': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

ShopifySearchSuggestTextResponseParams = TypedDict('ShopifySearchSuggestTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'url': Required[str],
    'q': Required[str],
    'types': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

ShopifySearchSuggestStreamParams = TypedDict('ShopifySearchSuggestStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'url': Required[str],
    'q': Required[str],
    'types': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

ShopifySitemapUrlsDefaultParams = TypedDict('ShopifySitemapUrlsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'url': Required[str],
    'type': NotRequired[Literal['all', 'products', 'collections', 'pages', 'blogs', 'agentic_discovery', 'other']],
    'limit': NotRequired[int],
}, total=False)

ShopifySitemapUrlsTextResponseParams = TypedDict('ShopifySitemapUrlsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'url': Required[str],
    'type': NotRequired[Literal['all', 'products', 'collections', 'pages', 'blogs', 'agentic_discovery', 'other']],
    'limit': NotRequired[int],
}, total=False)

ShopifySitemapUrlsStreamParams = TypedDict('ShopifySitemapUrlsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'url': Required[str],
    'type': NotRequired[Literal['all', 'products', 'collections', 'pages', 'blogs', 'agentic_discovery', 'other']],
    'limit': NotRequired[int],
}, total=False)

ShopifySitemapsDefaultParams = TypedDict('ShopifySitemapsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'url': Required[str],
}, total=False)

ShopifySitemapsTextResponseParams = TypedDict('ShopifySitemapsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'url': Required[str],
}, total=False)

ShopifySitemapsStreamParams = TypedDict('ShopifySitemapsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'url': Required[str],
}, total=False)

ShopifyStoreDefaultParams = TypedDict('ShopifyStoreDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'url': Required[str],
}, total=False)

ShopifyStoreTextResponseParams = TypedDict('ShopifyStoreTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'url': Required[str],
}, total=False)

ShopifyStoreStreamParams = TypedDict('ShopifyStoreStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'url': Required[str],
}, total=False)
